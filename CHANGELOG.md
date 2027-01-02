# Changelog

## v0.5.0

- **SpanDom fixed-slab arena & 20B `SpanNode`:** Replaced heap-heavy node strings with zero-copy slice spans, slashing `16 MiB` adversarial Peak RSS by **`-58.7%` to `-89.1%`** (`deep_nest 34.5 MB`, `attr_storm 34.2 MB`, `misnested_fmt 34.2 MB`, `card_grid 43.0 MB`, `misnested_txt 47.8 MB`, `colspan_bomb 67.1 MB`) and verifying linear `O(N)` scaling to `32 MiB` (`colspan_bomb 16→32M = 1.91×`, `misnested_fmt 16→32M = 1.47×`).
- **Throughput & compact static matchers:** Introduced compact Double-Array Aho-Corasick (DAAC) + 8-bit pilot PHF boilerplate/comment tables, delivering **`+24.9%` to `+52.3%`** faster plain extraction (`sh_hold91 105.91 MiB/s`, `cetd700 60.78 MiB/s`, `blind68 56.73 MiB/s`, `dragnet 55.86 MiB/s`) and **`+44.4%` to `+61.6%`** faster materialized Markdown (`sh_hold91 100.15 MiB/s`, `dragnet 52.44 MiB/s`) on `blood 0.0.30` (`taskset -c 0`, `N=7` interleaved). On ARM64 userspace Linux (`live_20`, `blood 0.0.28`): `90.96 MiB/s` plain (`+52.5%`, `5.5 MB` RSS) / `79.08 MiB/s` Markdown (`+52.1%`, `5.9 MB` RSS).
- **Extraction accuracy upgrades:** Added Merkle card-schema recirculation sieve, 5-signal trailing author-bio discriminator, and Q3 UTF-8 SNEU + media-discounted `T_eff` scoring:
  - `sh_hold91`: `0.9627 → 0.9702` (`+0.75 pt`, `12/1/78`)
  - `sh_obf91`: `0.9410 → 0.9499` (`+0.89 pt`, `24/3/64`)
  - `gt2017`: `0.8505 → 0.8685` (`+1.80 pt`, `21/13/146`)
  - `l3s621`: `0.9016 → 0.9170` (`+1.54 pt`, `184/53/384`, md `0.9182`)
  - `cetd700`: `0.9115 → 0.9175` (`+0.60 pt`, md `0.9187`; non-ASCII `cetd700_na50c`: `0.8919 → 0.9165`, `+2.46 pt`)
  - `read115`: `0.9528 → 0.9550` (`+0.22 pt`, md `0.9634`)
  - `dragnet_content` (official content-only GT): `0.8760 → 0.8973` (`+2.13 pt`, macro `0.8487 → 0.8807`, `+3.20 pt`)
  - Minor default deltas on `cleanportaleval` (`0.9474 → 0.9447`, `-0.27 pt`, md `0.9481`) and `cleaneval` (`0.9044 → 0.9037`, `-0.07 pt`), and comment-pruned `dragnet` (`0.8404` default).
- **Public API additions (opt-in comment threads):** Added `ExtractOptions.include_comments`, `extract_options_with_comments()`, and `extract_options_for_markdown()`. Opt-in comment retention scores `0.9368 / 0.9382` on `cetd700`, `0.9076 / 0.9086` on `cleaneval`, and `0.8997 / 0.9018` on `dragnet` (`plain / md`), with disclosed `md+cmt` trade-offs (`-13.4%` to `-33.9%` throughput, up to `+36.8%` Peak RSS vs default Markdown).
- **Toolchain, verification & showcase:** Upgraded to `blood 0.0.30` (`104/104` `--release` tests, `0` lint findings, `caps: []`, zero `unsafe`, zero FFI, `0 / 16,216` bit-exact diffs across all 9 academic corpora + `blind68` × 4 modes). Verified `20,000` disjoint multi-size (`1–256 KiB`, `300.93 MB`) 4-mode template-combinatorial fuzz cases (`0` crashes, `0` danger leaks, `0` NBSP leaks, `0 / 4,000` determinism diffs). Stripped `sh_runner.main` benchmark binary: `664.6 KiB` (`680,504 B`, x86_64) / `662.5 KiB` (`678,408 B`, aarch64).
- Added GitHub Pages showcase with live interactive HTML-to-Markdown previewer (`index.html`, `.nojekyll`, `site/headline.png`, `site/share.png`, `site/demo.mp4`), `skills/setaccio-html/SKILL.md`, `AGENTS.md`, `SECURITY.md`, and `CHANGELOG.md`.
- **Known caveats:** Static matcher tables include legacy CMS, third-party CMP/ad/comment widget, and platform CSS tokens (zero publisher/benchmark domain URL rules); `blind_modern_holdout` (`68` pages) was evaluated post-hoc against a `trafilatura 2.4.0` silver reference (95% bootstrap CI spans zero).

## v0.4.0

- Added React 18/19 Fizz streaming SSR Suspense rescue (`{p}B:{k}` / `{p}S:{k}`), safe `<noscript>` SSR fallback, and `aria-hidden="true"` prose/table/tabpanel preservation.
- Improved Schema.org `<p itemprop="articleBody">` handling, structured table preservation, and post-concatenation danger-tag stripping outside `<pre>` (`dragnet` leaks `6 -> 0`, `live_1000` leaks `7 -> 0`).
- Zero corpus-level F1 regressions across 9 academic corpora (`3,895` unique pages), `0` crashes / `0` leaks in `100,000` mutated fuzz cases, and near-linear scaling up to `16 MiB`.
