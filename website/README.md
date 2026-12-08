# website

Static Vite site for the study. `npm ci && npm run build` writes dist/; `npm run check` compares the shipped data.json with the results; `npm run preview` serves on 127.0.0.1. `SITE_BASE` sets the base path (default `./`).

- build/: data projection and its check.
- src/: TypeScript and CSS.
- tools/check_export.py: checks a JSON export from the seed bench.
