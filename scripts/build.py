#!/usr/bin/env python3
"""Validate data/*.json and generate the static API under docs/v1/.

Usage: python3 scripts/build.py          (standard library only)
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "v1"
LANGS = {
    "he": {"name": "עברית", "dir": "rtl"},
    "en": {"name": "English", "dir": "ltr"},
    "ru": {"name": "Русский", "dir": "ltr"},
}
MIN_JOKES = 1000


def load(lang):
    jokes = json.loads((ROOT / "data" / f"{lang}.json").read_text("utf-8"))
    assert len(jokes) >= MIN_JOKES, f"{lang}: only {len(jokes)} jokes"
    # Clients pick a random joke by choosing a number from 1 to count, so ids must have no gaps.
    assert [j["id"] for j in jokes] == list(range(1, len(jokes) + 1)), f"{lang}: ids must be 1..N"
    assert len({j["text"] for j in jokes}) == len(jokes), f"{lang}: duplicate text"
    for j in jokes:
        assert j["text"].strip() == j["text"] != "", f"{lang}/{j['id']}: empty or untrimmed"
    return [{"id": j["id"], "lang": lang, **j} for j in jokes]


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n", "utf-8")


def main():
    loaded = {lang: load(lang) for lang in LANGS}  # validate everything before deleting output
    shutil.rmtree(OUT, ignore_errors=True)
    index = {"languages": {}}
    for lang, jokes in loaded.items():
        info = {**LANGS[lang], "count": len(jokes)}
        write(OUT / lang / "all.json", jokes)
        for joke in jokes:
            write(OUT / lang / f"{joke['id']}.json", joke)
        categories = {}
        for joke in jokes:
            if "category" in joke:
                categories.setdefault(joke["category"], []).append(joke)
        for name, items in categories.items():
            write(OUT / lang / "category" / f"{name}.json", items)
        if categories:
            info["categories"] = {k: len(v) for k, v in sorted(categories.items())}
        index["languages"][lang] = info
        print(f"{lang}: {len(jokes)} jokes")
    write(OUT / "index.json", index)


if __name__ == "__main__":
    main()
