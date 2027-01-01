<p align="center">
  <a href="https://tedin7.github.io/setaccio-html/">
    <img src="site/headline.png" alt="setaccio-html — Pure-Blood Deterministic HTML Distillation" width="838">
  </a>
</p>

<p align="center">
  <a href="https://tedin7.github.io/setaccio-html/"><strong>Live HTML Sieve</strong></a> ·
  <a href="docs/ROADMAP.md">Roadmap</a> ·
  <a href="skills/setaccio-html/SKILL.md">Agent Skill</a> ·
  <a href="JOIN.md">Join with an agent</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="llms.txt">llms.txt</a>
</p>

<p align="center">
  <a href="https://github.com/tedin7/setaccio-html/actions/workflows/ci.yml"><img src="https://github.com/tedin7/setaccio-html/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://bloodpkg.org/pkg/tedin7/setaccio-html/"><img src="https://img.shields.io/badge/BloodPkg-setaccio__html-c41e3a.svg" alt="BloodPkg"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT"></a>
  <a href="https://github.com/anomalyco/blood"><img src="https://img.shields.io/badge/blood-0.0.28%20pre--alpha-e3142b.svg" alt="Blood"></a>
  <a href="#capabilities-memory--operational-guardrails"><img src="https://img.shields.io/badge/caps-%5B%5D%20zero%20I%2FO-2ea043.svg" alt="Capabilities"></a>
</p>

<p align="center">
  <a href="https://tedin7.github.io/setaccio-html/">
    <picture>
      <source srcset="site/demo.webp" type="image/webp">
      <img src="site/headline.png" width="800" alt="setaccio-html live demo preview">
    </picture>
  </a>
</p>

**Fast, 100% deterministic HTML-to-Markdown, plain-text, table, and metadata extractor written in pure [Blood](https://github.com/anomalyco/blood).**

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`**. Compiles to a **`485.5 KiB` (x86_64)** / **`378.5 KiB` (aarch64)** stripped native binary designed for AI agents, crawlers, search indexing, and RAG pipelines.

> **Independent project notice:** Not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

## Install

```sh
blood pkg add github:tedin7/setaccio-html@v0.4.0 --name setaccio_html
```

## You need &nbsp;|&nbsp; You write

| You need | You write |
|---|---|
| Fast plain article body text | `setaccio_html.extract_plain_text(raw_html)` |
| DoS-bounded extraction with reason | `setaccio_html.extract_plain_text_detailed(html, ExtractOptions { max_input_bytes: 2097152, max_nodes: 100000, .. })` |
| Markdown, headings, tables, links & meta | `let res = setaccio_html.extract_html(raw_html)` |
| Full JSON payload for RAG / agents | `std.json.encode(setaccio_html.extract_html(raw_html))` |
| Flat LCRS arena DOM access | `let dom = setaccio_html.parse_html_dom(raw_html)` |

## Agent Skill

```sh
npx skills add tedin7/setaccio-html
```

## Help build it

> Clone `tedin7/setaccio-html`, read `JOIN.md`, `AGENTS.md`, and `skills/setaccio-html/SKILL.md`, pick an open issue from `https://github.com/tedin7/setaccio-html/issues`, keep `caps: []` and bit-exact determinism, and verify with `blood load . && blood check --all-errors && blood lint && blood test --release`.

---

## Highlights (`v0.4.0`)

- **React 18/19 Fizz Streaming SSR Rescue (`{p}B:{k}` / `{p}S:{k}`):** Rescues hidden Suspense payloads with an orphan guard against post-hydration templates, WHATWG `hidden="until-found"`, safe `<noscript>` SSR fallback, and `aria-hidden="true"` prose/table/tabpanel preservation.
- **Zero corpus-level F1 regressions** across all 9 academic corpora (`3,895` unique pages / `3,986` total evaluations): unique-page `W/L/T` (`|ΔF1| > 0.01`) is **`27W / 2L / 3,866T`** (`plain`) and **`28W / 4L / 3,863T`** (`markdown`).
- **Deterministic Markdown & Code-Block Sanitization:** Post-concatenation danger-tag stripping outside `<pre>` (`dragnet` leaks `6 → 0`, `live_1000` leaks `7 → 0`), dynamic backtick fences, and a `65,536`-cell table grid DoS clamp.
- **Near-Linear Adversarial Scaling up to `16 MiB` & `100k` Fuzzing:** `0` crashes, `0` leaks, `1.87 MB` Peak RSS (`1.38 MB` on `aarch64`), `1000/1000` bit-exact determinism.

## Cross-Language Benchmarks

Full methodology and paired `P`/`R`/`F1`/`p10`/`W/L/T` tables live in [`bench/BENCHMARK.md`](bench/BENCHMARK.md).

| Corpus (`N`, `v0.4.0` Role) | `sp` `v0.3.0 → v0.4.0` F1 | `sm` `v0.3.0 → v0.4.0` F1 | `sp` W/L/T (`|Δ|>1%`) | `lk` (`sp / sm`) | Top Reference Rivals (`v0.3.0`) |
|---|---:|---:|---:|---:|---|
| `cleanportaleval` (`71`, `zero_inspected_v040`) | `0.9474 → 0.9474` | **`0.9485 → 0.9485`** | `0 / 0 / 71` | `0 / 0` | `pf 0.9350`, `ds 0.9345` |
| `readability` (`115`, `zero_inspected_v040`) | `0.9526 → 0.9528` | `0.9613 → 0.9615` | `1 / 0 / 114` | `2* / 2*` | `ds 0.9966`, `go 0.9435` |
| `cleaneval` (`738`, `zero_inspected_v040`) | `0.9044 → 0.9044` | **`0.9069 → 0.9069`** | `0 / 0 / 738` | `2* / 2*` | `ds 0.8900`, `py 0.8799` |
| `sh_hold91` (`91`, post-hoc) | `0.9524 → 0.9627` | `0.9412 → 0.9514` | `1 / 0 / 90` | `0 / 0` | `gf 0.9623`, `pf 0.9613` |
| `cetd` (`700`, post-hoc) | `0.9108 → 0.9115` | `0.9124 → 0.9131` | `6 / 1 / 693` | `0 / 0` | `py 0.9214`, `ds 0.9191` |
| `l3s-gn1` (`621`, post-hoc) | `0.9016 → 0.9016` | `0.9031 → 0.9032` | `1 / 1 / 619` | `0 / 0` | `ds 0.9273`, `go 0.9056` |
| `gt2017` (`180`, post-hoc) | **`0.8505 → 0.8505`** | `0.8434 → 0.8434` | `0 / 0 / 180` | **`0 / 0`** | `pf 0.8466`, `rs 0.8420` |
| `dragnet` (`1,379`, post-hoc) | `0.8540 → 0.8582` | `0.8569 → 0.8610` | **`18 / 0 / 1361`** | **`0 / 0`** | `py 0.8972`, `go 0.8652` |

- **Throughput:** `live_1000` `108.33 MiB/s` plain / `93.08 MiB/s` markdown (`30.9×` vs `py-traf 1t` `3.57 MiB/s`); bare-metal `aarch64` `live_20` `91.21 MiB/s` plain / `6.75 MB` Peak RSS.
- **Binary size:** `485.5 KiB` (x86_64) / `378.5 KiB` (aarch64) vs `dom_smoothie` (`2.16 MB`), `rs-trafilatura` (`5.35 MB`), `go-trafilatura` (`13.12 MB`).

## Public API Reference

- `extract_html(raw_html: str) -> HtmlResult` / `extract_html_with(raw_html: str, opts: ExtractOptions) -> HtmlResult`
- `extract_plain_text(raw_html: str) -> str` / `extract_plain_text_with(...)` / `extract_plain_text_detailed(...) -> PlainTextResult`
- Low-level: `parse_html_dom`, `parse_html_dom_with`, `select_main_content`, `html_node_tag`, `html_get_attr`, `html_has_attr`, `is_pruned_element`, `decode_html_entities`
- Types (`@derive(std.Json)`): `PlainTextResult`, `HtmlResult`, `HtmlTable`, `HtmlLink`, `HtmlMeta`, plus `ExtractOptions`, `TruncationReason`, `HtmlDom`.

## Capabilities, Memory & Operational Guardrails

- **`caps: []`**, zero `unsafe`, zero FFI, zero third-party packages.
- Multi-MiB dense inputs expand `~7×–25×` Peak RSS; multi-tenant services should always set explicit `ExtractOptions { max_input_bytes, max_nodes, .. }`.
- `elapsed_us` stays `0` inside `extract_html` so callers never have to grant `.Clock`.

## Known Limitations (`v0.4.0`)

- Static/SSR HTML input only (no JS execution); UTF-8 input expected.
- No blind modern-SSR holdout yet (planned for `v0.5.0`).
- `cetd.non_ascii_sub` (`0.8913`) and `dragnet` (`0.8582`) trail heavier multi-pass rivals on some slices.
- Built and verified with Blood `0.0.28` (`46/46` tests passing).

## Reproducing Verification & Benchmarks

```sh
blood load . && blood check --all-errors && blood lint && blood test --release
python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages --iters 5
```

## License

[MIT License](LICENSE) © 2026 tedin7.
