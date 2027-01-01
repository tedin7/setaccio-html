# Changelog

## Unreleased

- Added GitHub Pages showcase with live interactive HTML-to-Markdown previewer (`index.html`, `.nojekyll`, `site/headline.png`, `site/share.png`, `site/demo.mp4`).
- Added `skills/setaccio-html/SKILL.md`, `AGENTS.md`, `SECURITY.md`, and `CHANGELOG.md`.

## v0.4.0

- Added React 18/19 Fizz streaming SSR Suspense rescue (`{p}B:{k}` / `{p}S:{k}`), safe `<noscript>` SSR fallback, and `aria-hidden="true"` prose/table/tabpanel preservation.
- Improved Schema.org `<p itemprop="articleBody">` handling, structured table preservation, and post-concatenation danger-tag stripping outside `<pre>` (`dragnet` leaks `6 -> 0`, `live_1000` leaks `7 -> 0`).
- Zero corpus-level F1 regressions across 9 academic corpora (`3,895` unique pages), `0` crashes / `0` leaks in `100,000` mutated fuzz cases, and near-linear scaling up to `16 MiB`.
