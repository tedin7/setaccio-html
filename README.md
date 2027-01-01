# setaccio-html

[![CI](https://github.com/tedin7/setaccio-html/actions/workflows/ci.yml/badge.svg)](https://github.com/tedin7/setaccio-html/actions/workflows/ci.yml)
[![BloodPkg](https://img.shields.io/badge/BloodPkg-setaccio__html-c41e3a.svg)](https://bloodpkg.org/pkg/tedin7/setaccio-html/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Blood](https://img.shields.io/badge/blood-0.0.28%20pre--alpha-e3142b.svg)](https://github.com/anomalyco/blood)
[![Capabilities](https://img.shields.io/badge/caps-%5B%5D%20zero%20I%2FO-2ea043.svg)](#capabilities--security-model)

[Roadmap](docs/ROADMAP.md) · [Join with an agent](JOIN.md) · [Contributing](CONTRIBUTING.md) · [llms.txt](llms.txt)

**Fast, 100% deterministic HTML-to-Markdown, plain-text, table, and metadata extractor written in pure [Blood](https://github.com/anomalyco/blood).**

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`** (zero filesystem, network, or process capabilities). Compiles to a **`485.5 KiB` (`497,104` B / `0.47 MiB`, x86_64)** or **`378.5 KiB` (`387,536` B / `0.37 MiB`, aarch64)** stripped native binary designed for AI agents, web crawlers, search indexing, RAG pipelines, and native tooling that sit on the speed/memory/binary-size Pareto frontier without Python, Node.js, or Go GC overhead.

> **Independent project notice:** This is an independent open-source library, not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

---

## Highlights (`v0.4.0`)

- **Modern Streaming SSR, Hydration & Metered-Prose Rescue (Domain-Agnostic):**
  - **React 18/19 Fizz Streaming SSR (`{p}B:{k}` / `{p}S:{k}`):** Detects and rescues hidden Suspense payloads (`<div hidden id="S:N">` or prefixed `{p}S:{k}`) with an orphan guard against post-hydration `<template id="{p}B:{k}">` leftovers, alongside WHATWG `hidden="until-found"` and safe `<main hidden>` empty-body rescue.
  - **Zero-Fast-Path-Overhead Safe `<noscript>` SSR Fallback:** Keeps dead-subtree `<noscript>` lexer elision intact on normal pages, falling back to O(N) safe prose extraction from `<noscript>` (Discourse-style crawler views) only when the main DOM yields near-empty text (`< 80` chars) and rejecting tracker/script/JS-warning stubs.
  - **`aria-hidden="true"` Prose/Table/Tabpanel & Positive-Over-Negative Attribute Precedence:** Preserves visible prose/tables inside `<article>`/`<main>` and multi-paragraph tabpanel transcripts marked `aria-hidden="true"`, and resolves mixed attributes (e.g., `#article-body.paywall-locker`) lazily in favor of semantic content containers.
- **Schema.org, Multilingual & Structured Table Recall Improvements:**
  - Fixed Schema.org `<p itemprop="articleBody">` non-container handling with a `>= 60%` prose-share descent guard (`dragnet` `sp 0.8540 → 0.8582`, `p10 0.450 → 0.479`, **`18W / 0L`**; `cetd700` `6W / 1L`).
  - Tightened structured data table preservation (`<thead>` or `>= 2` `<th>`) while pruning boilerplate `navbox` tables, multilingual related-posts headings/cards, and `<p>` `"Allowed HTML:"` comment-form footers.
  - **Zero corpus-level F1 regressions** across all 9 academic corpora (`3,895` unique pages / `3,986` total evaluations): unique-page `W/L/T` (`|ΔF1| > 0.01`) is **`27W / 2L / 3,866T`** (`plain`) and **`28W / 4L / 3,863T`** (`markdown`).
- **Deterministic Markdown & Code-Block Sanitization:**
  - Combined post-concatenation danger-tag stripping outside `<pre>` (with zero-allocation `<`-presence fast-path guards) clears split-node tags (`gt2017` `sm` NPR `<iframe>` leak **`1 → 0`**, `dragnet` comment-form leaks **`6 → 0`**, and `live_1000` non-code raw HTML tag/NBSP/GDPR leaks **`7 → 0`**).
  - Context-split `\u00a0` NBSP / BOM / ZWSP normalization in plain & `<pre>` code blocks (`live_1000` plain NBSP **`5 → 0`**), dynamic backtick fences (`max(3, k + 1)`), photo-gallery `<figure>` plain rescue, and a `65,536`-cell table grid DoS clamp.
- **Near-Linear Adversarial Scaling up to `16 MiB` & Preemption-Filtered `100k` Fuzzing:**
  - All 8 hostile HTML shapes tested up to `4 MiB` (`misnested_fmt` & `colspan_bomb` extended to `16 MiB`) empirically rule out quadratic `O(N²)` blowup (`misnested_fmt 16 MiB sm = 1,468 ms, 3.98×` vs `4 MiB`; `colspan_bomb 16 MiB sm = 400 ms, 25.0 ms/MiB`).
  - **`100,000`** native Blood mutated HTML cases (`200,000` extractions, `108.8 MB`, avg `1,087 B`): **`0` crashes**, **`0` leaks**, `1.87 MB` Peak RSS (`1.38 MB` on `aarch64`), preemption-filtered max latency **`245 µs`** (x86_64 min-of-5 for cases `> 250 µs`). **`1,003`** pathological cases (`adv_1003`): `0` crashes, `0` danger-tag leaks.
- **Flat 48-byte LCRS Arena, `ExtractOptions` DoS Caps, Pure `caps: []` & Bit-Exact Determinism:**
  - Retains the `v0.3.0` `-53%` to `-62%` Peak RSS footprint (`card_50mb = 355.32 MB`, `aarch64 live_20 = 6.75 MB`), `ExtractOptions` (`include_h1`, `include_figures`, `max_input_bytes`, `max_nodes`), and `1000/1000` bit-exact determinism.

---

## Cross-Language Benchmarks (Honest Pareto Overview)

`setaccio_html` targets the **speed / Peak RSS / binary-size Pareto frontier** at competitive extraction accuracy — it does **not** claim universal F1 dominance over heavier multi-pass extractors on every corpus.

> **Work-scope, post-hoc & reference-baseline discipline:** `setaccio_plain` (`sp`) extracts body prose directly without metadata, JSON-LD, or full-DOM serialization. All `v0.4.0` academic metrics below are **paired `v0.3.0 → v0.4.0` descriptive comparisons** (no post-selection `p_holm` claimed). Only `3` legacy static corpora (`cpe71`, `read115`, `cleaneval` = `924` pages; `1W/0L/923T`, `0.11%` moved) were zero-inspected during `v0.4.0` development — they validate **non-regression on legacy static HTML**, not blind recall of `v0.4.0`'s modern SSR/hydration mechanisms. `sh_obf91` is an obfuscated mirror of `sh_hold91` (not an independent blind set). Rival benchmarks (`dom_smoothie`, `rs-trafilatura`, `go-trafilatura`, `py-trafilatura`) are carried forward from `v0.3.0` on the same corpora and hardware as reference baselines (not re-run in `v0.4.0`). Full paired `P`/`R`/`F1`/`p10`/`W/L/T` tables, interleaved same-load throughput deltas, leak proofs, and caveats live in [`bench/BENCHMARK.md`](bench/BENCHMARK.md).

### 1. Paired `v0.3.0 → v0.4.0` Across All 9 Academic Corpora (`3,895` Unique Pages / `3,986` Evals)

| Corpus (`N`, `v0.4.0` Role) | `sp` `v0.3.0 → v0.4.0` F1 | `sm` `v0.3.0 → v0.4.0` F1 | `sp` W/L/T (`|Δ|>1%`) | `lk` (`sp / sm`, `v0.4.0`) | Top Reference Rivals (`v0.3.0` F1) |
|---|---:|---:|---:|---:|---|
| `cleanportaleval` (`71`, `zero_inspected_v040`) | `0.9474 → 0.9474` | **`0.9485 → 0.9485`** | `0 / 0 / 71` | `0 / 0` | `pf 0.9350`, `ds 0.9345` |
| `readability` (`115`, `zero_inspected_v040`) | `0.9526 → 0.9528` | `0.9613 → 0.9615` | `1 / 0 / 114` | `2* / 2*` | `ds 0.9966`, `go 0.9435` |
| `cleaneval` (`738`, `zero_inspected_v040`) | `0.9044 → 0.9044` | **`0.9069 → 0.9069`** | `0 / 0 / 738` | `2* / 2*` | `ds 0.8900`, `py 0.8799` |
| `sh_hold91` (`91`, post-hoc) | `0.9524 → 0.9627` | `0.9412 → 0.9514` | `1 / 0 / 90`† | `0 / 0` | `gf 0.9623`, `pf 0.9613` |
| `sh_obf91` (`91`, mirror of `sh_hold91`) | `0.9307 → 0.9410` | `0.9162 → 0.9264` | `1 / 0 / 90`† | `0 / 0` | `pf 0.9393`, `py 0.9345` |
| `cetd` (`700`, post-hoc) | `0.9108 → 0.9115` | `0.9124 → 0.9131` | `6 / 1 / 693` | `0 / 0` | `py 0.9214`, `ds 0.9191` |
| `l3s-gn1` (`621`, post-hoc) | `0.9016 → 0.9016` | `0.9031 → 0.9032` | `1 / 1 / 619` | `0 / 0` | `ds 0.9273`, `go 0.9056` |
| `gt2017` (`180`, post-hoc) | **`0.8505 → 0.8505`** | `0.8434 → 0.8434` | `0 / 0 / 180` | **`0 / 0`** (was `0 / 1`) | `pf 0.8466`, `rs 0.8420` |
| `dragnet` (`1,379`, post-hoc) | `0.8540 → 0.8582` | `0.8569 → 0.8610` | **`18 / 0 / 1361`** | **`0 / 0`** (was `6 / 6`) | `py 0.8972`, `go 0.8652` |

- **Unique-page W/L/T (`3,895` unique pages, excluding `sh_obf91` mirror):** `sp = 27W / 2L / 3,866T` (worst per-page loss `min ΔF1 = -0.0609` on `l3s-gn1 8863d84cf8c1`), `sm = 28W / 4L / 3,863T` (`min ΔF1 = -0.0617`).
- † **Single-page attribution on ScrapingHub slices:** The same single rescued non-ASCII holdout page drives the `+0.0103` `sp` F1 gain in `sh_hold91` and its overlapping subsets (`sh_obf91`, `sh_dom_disj_68 0.9464 → 0.9603`, `sh_non_ascii_8 0.8286 → 0.9463`).
- `cetd.non_ascii_sub` (`N = 46`): improved `0.8816 → 0.8913` (`sp`) / `0.8925` (`sm`), but still trails reference rivals (`0.9006–0.9453`). `dragnet` retains `emp = 1` and trails `py_default` (`0.8972`) and `go_default` (`0.8652`); an independent SIGIR 2025 audit noted 48% of original Dragnet GT character mass is user comments, which `setaccio_html` intentionally prunes.
- `*` `readability` (`lk = 2`) and `cleaneval` (`lk = 2`) retain unchanged genuine HTML/JS documentation code examples.

### 2. Throughput, Binary Size & Peak RSS (Same-Load Interleaved `v0.3.0 vs v0.4.0` + Bare-Metal `aarch64`)

| Workload (`N`, Host) | `v0.3.0 → v0.4.0` `sp` `MiB/s` (`Δ%`) | `v0.3.0 → v0.4.0` `sm` `MiB/s` (`Δ%`) | `v0.4.0` Peak RSS | Notes |
|---|---:|---:|---:|---|
| `sh_hold91` (`N=10`, x86_64 interleaved) | `130.93 → 124.95` (`-4.6%`) | `114.34 → 108.53` (`-5.1%`) | `5.76 MB` | Pinned `taskset -c 0`, VM `loadavg 12.81` |
| `cetd700` (`N=10`, x86_64 interleaved) | `58.39 → 58.47` (`+0.1%`) | `51.46 → 51.23` (`-0.4%`) | `5.72 MB` | Pinned `taskset -c 0`, VM `loadavg 12.81` |
| `dragnet` (`N=3`, x86_64 interleaved) | `52.23 → 53.69` (`+2.8%`) | `47.97 → 46.66` (`-2.7%`) | `7.96 MB` | Pinned `taskset -c 0`, VM `loadavg 8.89` |
| `live_20` (`N=10`, x86_64 interleaved) | `59.94 → 55.93` (`-6.7%`) | `58.26 → 54.85` (`-5.9%`) | `8.79 MB` | Pinned `taskset -c 0`, VM `loadavg 12.81` |
| `live_1000` (`N=3`, x86_64 interleaved, `190.75 MiB`) | `115.20 → 108.33` (`-6.0%`) | `95.26 → 93.08` (`-2.3%`) | — | Single-pass `110.28 MiB/s` (`30.9×` vs `py-traf 1t` ref `3.57 MiB/s`) |
| `card_50mb` (`N=3`, x86_64 interleaved, synthetic) | `9.88 → 8.93` (`-9.6%`) | `8.94 → 8.35` (`-6.6%`) | `355.32 MB` | Synthetic stress slowdowns span `-3.4%` to `-25.2%` (`nest_100k -19%/-22%`) |
| **`live_20` 1× streaming (`N=5`, bare-metal `aarch64`)** | `87.05 → 91.21` (`+4.8%`*) | `75.61 → 68.85` (`-8.9%`) | **`6.75 MB`** | *High jitter (`rel IQR 16%–20%`); `v0.3.0` refs: `ds 26.37 / 28.55 MB`, `py 4.92 / 93.28 MB` |
| `live_20` 25× preloaded (`N=5`, bare-metal `aarch64`) | `103.12 MiB/s` (`v0.4.0` only) | `78.40 MiB/s` (`v0.4.0` only) | `11.50 MB` | All 20 HTMLs (`5.81 MiB`) preloaded in RAM; no `v0.3.0` baseline |

- **Stripped binary size comparison:** `setaccio_html v0.4.0` **`485.5 KiB` (`0.47 MiB`, x86_64)** / **`378.5 KiB` (`0.37 MiB`, aarch64)** vs `dom_smoothie 0.14.0` (`2.16 MB`), `rs-trafilatura 0.2.2` (`5.35 MB`), `go-trafilatura` (`13.12 MB`), and `py-trafilatura 2.4.0` (`CPython + lxml`).
- **Post-hoc 1,000-page live diagnostic regression suite (`396` domains, `190.75 MiB`, Trafilatura proxy — NOT blind human-annotated validation):** `1000/1000` bit-exact, `0` crashes, proxy mean F1 `sp 0.8721 → 0.8830` (med `0.9831`) / `sm 0.8713 → 0.8801` (med `0.9805`), collapses (`traf >= 400 B & setaccio < 100 B`) **`10 → 6`** (`0` editorial collapses; remaining `6` are `5` JS canvas apps/games + `1` hidden modal), `lk_md_noncode` raw HTML tags/NBSP/GDPR **`7 → 0`** (`2` `raw_entity` prose tutorials remain), `lk_plain` `raw_nbsp` **`5 → 0`** (`7/7` remaining tag hits verified inside fenced code blocks).

---

## Install

Add `setaccio_html` directly from GitHub with Blood's package manager:

```sh
blood pkg add github:tedin7/setaccio-html@v0.4.0 --name setaccio_html
```

Or declare it manually in `package.blood`:

```blood
Package {
    name: "my_app"
    version: "0.1.0"
    caps: []
    deps: [
        Dep {
            name: "setaccio_html"
            source: .Git { url: "https://github.com/tedin7/setaccio-html.git", tag: "v0.4.0" }
            caps: []
        }
    ]
}
```

---

## Quickstart

### Extract Clean Plain Body Text (`extract_plain_text` & `extract_plain_text_detailed`)

```blood
namespace my_app

pub fn extract_body(raw_html: str) -> str {
    // Fast single-pass plain body prose (omits <h1>, <figcaption>, non-prose <header>)
    setaccio_html.extract_plain_text(raw_html)
}

pub fn extract_bounded(raw_html: str) -> setaccio_html.PlainTextResult {
    let opts = setaccio_html.ExtractOptions {
        include_h1: true,
        include_figures: false,
        max_input_bytes: 2097152, // 2 MiB hard byte cap (UTF-8 safe)
        max_nodes: 100000,        // hard DOM node cap
    }
    setaccio_html.extract_plain_text_detailed(raw_html, opts)
}
```

### Extract Structured Markdown, Tables, Headings, Links & Metadata (`extract_html` / `extract_html_with`)

```blood
namespace my_app

pub fn summarize_page(raw_html: str) -> str {
    let res: setaccio_html.HtmlResult = setaccio_html.extract_html(raw_html)
    let title = res.title
    let table_count = res.tables.len()
    let ratio = if res.clean_bytes > 0 { res.raw_bytes / res.clean_bytes } else { 0 }
    "# ${title} (${table_count} tables, ${ratio}x compression)\n\n${res.markdown}"
}
```

### Serialize Full Structured Output to JSON

`HtmlResult`, `PlainTextResult`, `HtmlTable`, `HtmlLink`, and `HtmlMeta` all derive `std.Json`:

```blood
pub fn extract_as_json(raw_html: str) -> str {
    let res = setaccio_html.extract_html(raw_html)
    std.json.encode(res)
}
```

---

## Public API Reference

### Primary Entry Points

- **`setaccio_html.extract_html(raw_html: str) -> HtmlResult`** — Runs the full 4-stage pipeline (DOM parse → boilerplate pruning → main-content & table extraction → Markdown normalization). Uses `extract_options_for_markdown()` (`include_h1: true`, `include_figures: true`, unbounded input/nodes).
- **`setaccio_html.extract_html_with(raw_html: str, opts: ExtractOptions) -> HtmlResult`** — Same as `extract_html` with explicit `ExtractOptions`.
- **`setaccio_html.extract_plain_text(raw_html: str) -> str`** — Fast single-pass body-text extractor using `default_extract_options()` (`include_h1: false`, `include_figures: false`, matching article-body conventions such as ScrapingHub `articleBody`).
- **`setaccio_html.extract_plain_text_with(raw_html: str, opts: ExtractOptions) -> str`** — Plain-text extractor with explicit `ExtractOptions` (set `include_h1: true` to include `<h1>`, `include_figures: true` for `<figcaption>`, and `max_input_bytes` / `max_nodes` for DoS protection).
- **`setaccio_html.extract_plain_text_detailed(raw_html: str, opts: ExtractOptions) -> PlainTextResult`** — Returns extracted text alongside `truncated: bool`, `truncation_reason: str` (`"none"`, `"max_input_bytes"`, `"max_nodes"`, `"max_tokens"`), `bytes_scanned: u64`, and `nodes_allocated: u64`.

### Types

| Type | Fields / Variants |
|---|---|
| `ExtractOptions` | `include_h1: bool`, `include_figures: bool`, `max_input_bytes: u64` (`0` = unbounded), `max_nodes: u64` (`0` = unbounded). Helpers: `default_extract_options()`, `extract_options_for_markdown()` |
| `PlainTextResult` (`@derive(std.Json)`) | `text: str`, `truncated: bool`, `truncation_reason: str`, `bytes_scanned: u64`, `nodes_allocated: u64` |
| `TruncationReason` | `None`, `MaxInputBytes`, `MaxNodes`, `MaxTokens` (+ `truncation_reason_str(r) -> str`) |
| `HtmlResult` (`@derive(std.Json)`) | `mode: str`, `title: str`, `markdown: str`, `raw_bytes: u64`, `clean_bytes: u64`, `elapsed_us: u64`, `headings: Vec<str>`, `links: Vec<HtmlLink>`, `tables: Vec<HtmlTable>`, `meta: HtmlMeta` |
| `HtmlTable` (`@derive(std.Json)`) | `caption: str`, `headers: Vec<str>`, `rows: Vec<Vec<str>>` |
| `HtmlLink` (`@derive(std.Json)`) | `text: str`, `href: str` |
| `HtmlMeta` (`@derive(std.Json)`) | `description: str`, `author: str`, `published: str`, `price: str` |
| `HtmlDom` | Flat LCRS arena (`nodes: Vec<HtmlNode>`, `attrs_pool: Vec<HtmlAttr>`, `truncated: bool`, `truncation_reason: TruncationReason`, `bytes_scanned: u64`) |

### Low-Level DOM & Helper Functions (`0.3.0+`)

- `parse_html_dom(html: str) -> HtmlDom` / `parse_html_dom_with(html: str, max_input_bytes: u64, max_nodes: u64) -> HtmlDom`
- `select_main_content(dom: HtmlDom) -> (u64, Vec<bool>)`
- `html_node_tag(node: HtmlNode) -> str`
- `html_get_attr(dom: HtmlDom, node_idx: u64, attr_name: str) -> Option<str>` / `html_has_attr(dom: HtmlDom, node_idx: u64, attr_name: str) -> bool`
- `is_pruned_element(dom: HtmlDom, node_idx: u64) -> bool`
- `decode_html_entities(s: str) -> str`

---

## Capabilities, Memory & Operational Guardrails

- **`caps: []`** — Strictly pure computation. Zero filesystem, network, clock, environment, or subprocess access.
- **Zero `unsafe`, zero FFI, zero third-party packages.**
- **Dense-DOM Memory Profile & Built-In Caps:** Multi-megabyte dense or adversarial HTML inputs exhibit a `~7×–25×` Peak RSS expansion (`card_50mb = 355–371 MB`, `misnested_fmt 16 MiB = 314 MB`, `nested_ul_li 4 MiB = 102 MB`). Because `default_extract_options()` keeps `max_input_bytes = 0` and `max_nodes = 0` (unbounded) for drop-in compatibility, multi-tenant services handling untrusted multi-MiB HTML should always pass explicit `ExtractOptions { max_input_bytes, max_nodes, .. }` via `extract_plain_text_detailed` or `extract_html_with`.
- **Note on `elapsed_us`:** `extract_html` keeps `caps: []` and leaves `elapsed_us` at `0` so callers never have to grant `.Clock`.

---

## Known Limitations & Failure Modes (`v0.4.0`)

We disclose observed evaluation and architectural limitations transparently:

- **No JavaScript execution (static/SSR HTML input only):** Client-side SPA shells that render content exclusively in JS without SSR or `<noscript>` prose still require browser rendering before calling `setaccio_html`.
- **No blind modern-SSR holdout yet:** The 3 zero-inspected `v0.4.0` corpora (`924` legacy static pages) verify non-regression on static HTML, while all modern-web SSR/hydration gains (`live_1000`) and academic gains (`sh_hold91`, `cetd700`, `dragnet`) were evaluated post-hoc. A frozen blind modern-SSR holdout is planned for `v0.5.0`.
- **Not a full WHATWG adoption-agency tree builder:** Designed for fast deterministic content/table extraction rather than pixel-identical browser DOM reconstruction on exotic misnested formatting markup.
- **Throughput trade-off vs `v0.3.0`:** Same-load interleaved x86_64 runs show `+2.8%` to `-6.7%` deltas on real web corpora (`dragnet`, `cetd700`, `sh_hold91`, `live_1000`, `live_20`), `-8.9%` on bare-metal `aarch64` `live_20` Markdown, and larger `-3.4%` to `-25.2%` slowdowns on synthetic dense-card / `100k`-nesting stress fixtures.
- **Remaining multilingual & recall deficits:** On `cetd.non_ascii_sub` (`N = 46`), `v0.4.0` improved `0.8816 → 0.8913` (`sp`) but still trails reference rivals (`0.9006–0.9453`). On `dragnet` (`N = 1,379`), `v0.4.0` (`sp 0.8582` / `sm 0.8610`) still trails `py_default` (`0.8972`) and `go_default` (`0.8652`) and retains `emp = 1`. On `l3s-gn1`, worst single-page regression vs `v0.3.0` is `-0.0609` (`sp`, `8863d84cf8c1`).
- **UTF-8 input expected:** Decode non-UTF-8 byte streams to UTF-8 before calling the library.
- **Pre-alpha Blood toolchain:** Built and verified with Blood `0.0.28` (`#de7e0ab5 pre-alpha`; `blood check --all-errors`, `blood lint` with `0` findings, `blood test --release` `46/46` passing).

---

## Reproducing Verification & Benchmarks

```sh
# 1. Verify library checks, lints, and release tests (46/46)
blood load . && blood check --all-errors && blood lint && blood test --release

# 2. Run the live-web benchmark (fetches 19 public pages into /tmp/setaccio_bench_pages)
python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages --iters 5
```

Install optional Python baselines (`pip install trafilatura readability-lxml beautifulsoup4 lxml`) to include side-by-side Python timings and token-F1 columns.

---

## License

[MIT License](LICENSE) © 2026 tedin7.
