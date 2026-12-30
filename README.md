# jokes-api

API חינמי ופתוח של בדיחות בעברית, באנגלית וברוסית. בלי הרשמה ובלי מפתח.
A free, static jokes API in Hebrew, English and Russian. No key, no sign-up.

**Base URL:** `https://rb077858.github.io/jokes-api/v1/` · **Demo:** https://rb077858.github.io/jokes-api/

| Path | Returns |
| --- | --- |
| `index.json` | Languages, joke counts, Hebrew categories |
| `{lang}/{id}.json` | One joke; `id` runs from 1 to `count` with no gaps |
| `{lang}/all.json` | Every joke in the language |
| `he/category/{name}.json` | Hebrew jokes by category (`kids`, `marriage`, `doctors`, ...) |

`lang` is `he`, `en` or `ru`.

```json
{"id": 7, "lang": "en", "text": "..."}
```

Hebrew jokes also carry `category` and `source`. Line breaks in `text` are `\n`.

## Random joke

The API is made of static files, so the client picks the random number:

```js
const base = 'https://rb077858.github.io/jokes-api/v1/';
const { languages } = await (await fetch(base + 'index.json')).json();
const id = 1 + Math.floor(Math.random() * languages.he.count);
const joke = await (await fetch(`${base}he/${id}.json`)).json();
```

## Adding or removing jokes

Edit `data/{lang}.json`, keep ids sequential, then run `python3 scripts/build.py`
and commit the result. The script checks ids, duplicates and the 1,000-joke minimum.

## Sources and licences

- **Hebrew:** *Sefer HaBedicha VeHaChidud* (ספר הבדיחה והחידוד) by Alter Druyanov, public domain,
  digitised by the volunteers of [Project Ben-Yehuda](https://benyehuda.org/collections/1925).
  Only jokes that need no footnotes are included. The language is literary, early 20th century Hebrew.
- **English and Russian:** [CleanComedy](https://github.com/gorovuha/CleanComedy) by Vikhorev,
  Galimzianova, Gorovaia, Zhemchuzhina and Yamshchikov, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  Changes: a subset was selected, and punctuation, spacing and capitalisation were tidied.
- **Ranking:** English and Russian jokes are ordered roughly best first, using CleanComedy's human scores,
  reader votes in [igorktech/anekdots](https://huggingface.co/datasets/igorktech/anekdots) (ODC-BY)
  and Reddit scores in [joke-dataset](https://github.com/taivop/joke-dataset).

CleanComedy was compiled from public joke sites, so its licence may not settle the rights to every
individual joke. To have one removed, open an issue.

Offensive and sexual jokes were filtered by keyword, not reviewed one by one. Some may remain,
so check the content before using it in a product for children.
