# Portfolio

## Adding News

1. Open `app/data/site.js`.
2. Add a new entry at the **top** of the `news` list:

   ```js
   {
     date: '2026-12',
     type: 'paper',
     text: 'Paper accepted to ICSE 2027.',
     href: 'https://example.com',
   },
   ```

   | Field | Description |
   | :-- | :-- |
   | `date` | Year and month, as `YYYY-MM` |
   | `type` | One of `paper`, `award`, `career`, `service`, `milestone`, `release` |
   | `text` | One short sentence. Use `**bold**` or `*italic*` if needed |
   | `href` | Optional link. Leave it out if there is none |

3. Commit and push. The site updates automatically in about a minute.

## Adding a Project

1. Open `app/data/site.js`.
2. Add a new entry to the `projects` list, in the position it should appear:

   ```js
   {
     name: 'Readium',
     year: 2026,
     blurb: 'One short sentence about the project.',
     stack: ['Next.js', 'TypeScript', 'PostgreSQL'],
     github: 'https://github.com/shafiullahshafin/readium',
     demo: 'https://readium24.vercel.app/',
     preview: { image: '/Readium.svg' },
   },
   ```

   | Field | Description |
   | :-- | :-- |
   | `name` | Project name |
   | `year` | Year it was built |
   | `blurb` | One short sentence |
   | `stack` | Main languages and tools |
   | `github` | Repository link |
   | `demo` | Optional live link. Leave it out if there is none |
   | `preview` | Cover image in `public/` |

3. Make the cover. Add a drawing function, a colour theme and an entry in `COVERS` in `scripts/generate-project-logos.py`, then run:

   ```bash
   python3 scripts/generate-project-logos.py public
   ```

4. Commit and push.
