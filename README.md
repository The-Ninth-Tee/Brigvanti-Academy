# Brigvanti website (brigvanti.com)

Static website in English and Dutch. The app itself lives in its own Netlify project on app.brigvanti.com.

| File | Holds |
|---|---|
| `build.py` | Page structure and all English texts |
| `src/nl.json` | Dutch texts. The key is the exact English text. |
| `src/skills.json` | The 29 skill names, copied from the app |
| `src/styles.css`, `src/site.js` | Look, the task picker and the company form |
| `public/` | The built website, plus images, redirects, headers, robots.txt and llms.txt |

Build with `python3 build.py --strict`. The build stops when a Dutch text is missing. After a change to an English text, change its key in `src/nl.json` too.

Change `UPDATED` in `build.py` and the date sentences when the content changes. `tools/share_images.py` rebuilds the two share images.
The font is Bricolage Grotesque, under the SIL Open Font License in `public/fonts`.
