# setaccio-html

[![BloodPkg](https://img.shields.io/badge/BloodPkg-setaccio__html-c41e3a.svg)](https://bloodpkg.org/pkg/tedin7/setaccio-html/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Blood](https://img.shields.io/badge/blood-0.0.28-e3142b.svg)](https://github.com/anomalyco/blood)
[![Capabilities](https://img.shields.io/badge/caps-%5B%5D%20zero%20I%2FO-2ea043.svg)](#capabilities--security-model)

**Fast, 100% deterministic HTML-to-Markdown, plain-text, table, and metadata extractor written in pure [Blood](https://github.com/anomalyco/blood).**

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`** (zero filesystem, network, or process capabilities). Compiles to a **`464.4 KiB` (`475,576` bytes)** stripped native binary designed for AI agents, web crawlers, search indexing, RAG pipelines, and native tooling that sit on the speed/memory/binary-size Pareto frontier without Python, Node.js, or Go GC overhead.

> **Independent project notice:** This is an independent open-source library, not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

---

## Highlights (`v0.3.0`)

- **Flat 48-byte LCRS DOM Arena — `-53%` to `-62%` Peak RSS reduction vs `v0.2.0`:**
  - Replaced per-node `Vec` allocations with a flat 48-byte Left-Child Right-Sibling (`HtmlNode`) arena, a shared allowlisted attribute pool (`23` structural/semantic attribute names, `16 KiB` cap **per individual attribute value** — not per document, zero document-level fail-open), and packed 32-byte `NodeStats` + `u16` flags.
  - **`card_50mb` (`N=5`):** Peak RSS dropped **`945.62 MB → 355.34 MB` (`-62.4%` / `-590 MB`, `7.1×` input size)** while accelerating from `8.75 → 9.43 MiB/s` (`3.65×` less RAM than Rust `dom_smoothie 1,298.2 MB`).
  - **`card_10mb` (`N=5`):** **`192.47 MB → 90.61 MB` (`-52.9%`)** @ `9.80 MiB/s`; **`nest_100k`:** **`25.5 MB → 11.79 MB` (`-53.8%`)** @ `25.58 MiB/s`.
  - **Bare-metal `aarch64` `live_20`:** streaming Peak RSS dropped **`16.62 MB → 6.88 MB` (`-58.6%`, `4.15×` less RAM than `dom_smoothie 28.55 MB` and `13.6×` less than `py-trafilatura 93.28 MB`)**.
  - **x86_64 VM `live_20`:** **`17.24 MB → 8.79 MB` (`-49.0%`)** @ `56.42 MiB/s`; isolated `2.04 MB` `sqlite_syntax`: `17.34 MB → 8.45 MB`.
- **Two Brand-New Untouched Blind WCXB Corpora (`N = 771` pages) + `v0.2.0` Failure Modes Cleared:**
  - **Untouched blind `cleanportaleval` (`N = 71`; `69` non-empty GT):** **`setaccio_markdown = 0.9485` (#1 overall)** and **`setaccio_plain = 0.9474` (#2 overall)** @ `65.98 MiB/s` & `2.98 MB` RSS, `0` empty, `0` leaks — both statistically beating all 6 rivals (`p_holm <= 0.0182`).
  - **Untouched blind `cetd` (`N = 700`):** **`setaccio_markdown = 0.9124`** (`51.11 MiB/s`, `5.46 MB` RSS, `0` leaks; 5th/7 harmonic-mean F1, 4th/7 `mean_doc_f1 = 0.9015`) and **`setaccio_plain = 0.9108`** (`57.28 MiB/s`, `5.82 MB` RSS, `0` leaks; 5th/7), significantly beating `go_matched_fast` (`p_holm = 0.002`) while running **`28.9×` faster** at **`10.9×` lower RSS** than `py-trafilatura` default (`0.9214`).
  - **Cleared `v0.2.0` failure modes (relabeled post-hoc):** WHATWG `<option>`/`<optgroup>`/`<select>`/`<body>` recovery eliminated all CleanEval `pc=6` collapses and empty output (`emp: 1 → 0`, `tiny: 3 → 0`; all 4 docs jumped from `F1 = 0.0 → 0.8851..0.9956`); nested layout-table & `colspan`/`rowspan` fix lifted CleanEval Markdown **`0.8723 → 0.9069` (`+3.46 pts`)**; GDPR CMP pruning + 512-byte Bloom 3-shingle novelty guard cleared the GT2017 `22.7 KB` vendor-modal hijacks (`2/4` substantial articles `F1 = 0.0 → 0.7969 / 0.7886`, descriptive `sp 0.8417 → 0.8505`).
- **Explicit `ExtractOptions` & Bounded DoS Telemetry:**
  - `extract_plain_text_with(raw_html, opts)`, `extract_html_with(raw_html, opts)`, and `extract_plain_text_detailed(raw_html, opts) -> PlainTextResult` with `include_h1`, `include_figures`, `max_input_bytes` (UTF-8 char-boundary safe), `max_nodes`, and `TruncationReason` (`None`, `MaxInputBytes`, `MaxNodes`, `MaxTokens`).
- **Hardened O(N) Parser & Fuzzing:**
  - **`100,000`** native Blood mutated HTML cases (`200,000` extractions, `108.8 MB`): **`2.14 s`**, **`0` crashes**, **`0` leaks**, **`1.95 MB` Peak RSS**.
  - **`1,003`** pathological HTML cases (`adv_1003`): `24.15 ms` total plain / `26.60 ms` markdown, `0` crashes, `0` danger-tag leaks.
- **Pure `caps: []` & bit-exact deterministic:** same HTML bytes always produce byte-for-byte identical output.

---

## Cross-Language Benchmarks (Honest Pareto Overview)

`setaccio_html` targets the **speed / Peak RSS / binary-size Pareto frontier** at competitive extraction accuracy — it does **not** claim universal F1 dominance over heavier multi-pass extractors on every corpus.

> **Work-scope, protocol & post-hoc discipline:** `setaccio_plain` extracts body prose directly without metadata, JSON-LD, or full-DOM serialization. `dom_smoothie` and `rs-trafilatura` perform full HTML5 DOM + metadata extraction; `go-trafilatura` and `py-trafilatura` default modes additionally run fallback, metadata, and comment passes (`matched_fast` disables fallback, comments, and metadata). All x86_64 VM runs use `taskset -c 0` (`N >= 5` runs, median + IQR, isolated `/usr/bin/time -v` Peak RSS). Formal hypothesis tests (`p_perm`, paired bootstrap `CI95`, Holm-Bonferroni `p_holm` per `(corpus, mode)` family `m = 6`) are reported **only** for pre-specified untouched blind corpora (`cleanportaleval`, `cetd`) and marked exploratory on `sh_hold91`/`sh_obf91`/`readability`; **no** formal `p_holm` claims are made on relabeled post-hoc corpora (`cleaneval`, `gt2017`, `l3s-gn1`, `dragnet`). Full tables, paired `v0.2.0 → v0.3.0` deltas, per-document `mean_doc_f1`, leak audits, and reproduction details live in [`bench/BENCHMARK.md`](bench/BENCHMARK.md).

### 1. New Untouched `v0.3.0` Blind WCXB Corpora (`N = 771`) & ScrapingHub Holdout (`N = 91`)

| Engine (Stripped Binary) | `cleanportaleval` Blind (`N=71`) F1 (`MiB/s` / RSS) | `cetd` Blind (`N=700`) F1 (`MiB/s` / RSS) | `sh_hold91` (`N=91`) F1 (`MiB/s` / RSS) | `sh_obf91` (`N=91`) F1 (`MiB/s`) |
|---|---:|---:|---:|---:|
| **`setaccio_plain` (`464.4 KiB`)** | **`0.9474`** (`66.0` / `3.0 MB`) | `0.9108` (`57.3` / `5.8 MB`) | `0.9524` (`111.1` / `5.7 MB`) | `0.9307` (`125.2`) |
| **`setaccio_markdown` (`464.4 KiB`)** | **`0.9485`** (`65.3` / `2.8 MB`) | `0.9124` (`51.1` / `5.5 MB`) | `0.9412` (`107.3` / `5.7 MB`) | `0.9162` (`112.2`) |
| `dom_smoothie 0.14.0` (`2.16 MB`) | `0.9345` (`16.3` / `7.1 MB`) | `0.9191` (`12.3` / `14.1 MB`) | `0.9421` (`31.9` / `9.7 MB`) | `0.9100` (`22.4`) |
| `rs-trafilatura 0.2.2` (`5.35 MB`) | `0.9287` (`2.9` / `11.8 MB`) | `0.9072` (`2.7` / `25.9 MB`) | `0.9522` (`6.9` / `19.9 MB`) | `0.8777` (`5.0`) |
| `go-trafilatura` default (`13.12 MB`) | `0.9125` (`2.4` / `94.8 MB`) | `0.9157` (`1.6` / `119.5 MB`) | `0.9517` (`4.4` / `108.3 MB`) | `0.9157` (`2.6`) |
| `go-trafilatura` `matched_fast` | `0.9055` (`3.2` / `88.0 MB`) | `0.8895` (`2.6` / `116.3 MB`) | **`0.9623`** (`7.1` / `104.7 MB`) | `0.9132` (`5.4`) |
| `py-trafilatura 2.4.0` default | `0.9201` (`2.3` / `47.3 MB`) | **`0.9214`** (`1.8` / `59.3 MB`) | `0.9496` (`6.2` / `57.2 MB`) | `0.9345` (`4.0`) |
| `py-trafilatura 2.4.0` `matched_fast` | `0.9350` (`3.4` / `45.1 MB`) | `0.9143` (`2.5` / `58.8 MB`) | `0.9613` (`8.5` / `55.9 MB`) | **`0.9393`** (`6.1`) |

- **Untouched `cleanportaleval` (`N = 71`; `69` non-empty GT):** `setaccio_markdown` (`0.9485`, `mean_doc_f1 = 0.9327` / `0.9597` on `N=69`) and `setaccio_plain` (`0.9474`, `mean_doc_f1 = 0.9316` / `0.9586`) rank **#1 and #2 overall**, significantly beating all 6 rivals (`p_holm <= 0.0074` for `sm`, `<= 0.0182` for `sp`) with `0` leaks.
- **Untouched `cetd` (`N = 700`):** `setaccio` ranks **5th of 7 systems** in harmonic-mean F1 (`sm = 0.9124` — 4th/7 in `mean_doc_f1 = 0.9015`; `sp = 0.9108`, `mean_doc_f1 = 0.8999`). Both modes significantly beat `go_fast` (`p_holm = 0.002`), are statistically indistinguishable from `rs-trafilatura`, `go_default`, `py_fast` (and for `sm`, `dom_smoothie`), and trail `py_default` (`sp: -0.0106, p_holm = 0.002`; `sm: -0.0090, p_holm = 0.0083`) while running **`4.65×–35.36×` faster** (`sp`) / **`4.15×–31.55×` faster** (`sm`) at **`2.41×–20.53×` lower RSS** (`sp`) / **`2.57×–21.88×` lower RSS** (`sm`).
- **Additional 5 corpora (`readability 115` + post-hoc `cleaneval 738`, `gt2017 180`, `l3s-gn1 621`, `dragnet 1,379` — descriptive deltas):** `cleaneval` `sp 0.8957 → 0.9044` (`emp 1 → 0`, `tiny 3 → 0`) & `sm 0.8723 → 0.9069`; `gt2017` `sp 0.8417 → 0.8505` (`lk = 0`) & `sm 0.8339 → 0.8434` (`lk = 1`); `l3s-gn1` `sp 0.8860 → 0.9016` & `sm 0.8759 → 0.9031`; `dragnet` `sp 0.8540` / `sm 0.8569` (trails `py_default 0.8972`); `readability` `sp 0.9526` / `sm 0.9613` (trails `dom_smoothie 0.9966`). See [`bench/BENCHMARK.md`](bench/BENCHMARK.md) for all 9 corpora.

### 2. Bare-Metal Linux `aarch64` (`live_20`, `5.806 MiB`, `N = 5`)

| Engine (Measurement Mode) | Median Latency | Throughput (IQR) | Peak RSS | Notes |
|---|---:|---:|---:|---|
| **`setaccio_plain` `v0.3.0` (1× streaming)** | `66.71 ms` | `87.05 MiB/s` (`17.84`) | **`6.88 MB`** | **`-58.6%` RSS vs `v0.2.0` (`16.62 MB`)**; `-5.2%` speed vs `v0.2.0` (`91.81`) |
| **`setaccio_markdown` `v0.3.0` (1× streaming)** | `76.80 ms` | `75.61 MiB/s` (`28.09`) | **`6.88 MB`** | **`-58.3%` RSS vs `v0.2.0` (`16.50 MB`)**; `-7.3%` speed vs `v0.2.0` (`81.57`) |
| `setaccio_plain` `v0.3.0` (25× preloaded loop) | `1,142.0 ms` | `127.11 MiB/s` (`4.16`, `3.3%` rel IQR) | `12.25 MB` | Holds all 20 HTMLs (`5.81 MiB`) in RAM simultaneously; `v0.3.0` only |
| `setaccio_markdown` `v0.3.0` (25× preloaded loop) | `1,230.8 ms` | `117.94 MiB/s` (`1.83`, `1.6%` rel IQR) | `12.12 MB` | Holds all 20 HTMLs (`5.81 MiB`) in RAM simultaneously; `v0.3.0` only |
| `dom_smoothie 0.14.0` (1× streaming, Rust LTO) | `220.16 ms` | `26.37 MiB/s` (`2.00`) | `28.55 MB` | `3.3×` slower, `4.15×` more RAM than `v0.3.0` 1× streaming |
| `py-trafilatura 2.4.0` (`matched_fast`, 1×) | `848.75 ms` | `6.84 MiB/s` (`0.60`) | `75.32 MB` | `12.7×` slower, `10.9×` more RAM |
| `py-trafilatura 2.4.0` (`default`, 1×) | `1,180.54 ms` | `4.92 MiB/s` (`0.24`) | `93.28 MB` | `17.7×` slower, `13.6×` more RAM |

---

## Install

Add `setaccio_html` directly from GitHub with Blood's package manager:

```sh
blood pkg add github:tedin7/setaccio-html@v0.3.0 --name setaccio_html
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
            source: .Git { url: "https://github.com/tedin7/setaccio-html.git", tag: "v0.3.0" }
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

### Low-Level DOM & Helper Functions (`0.3.0` Breaking Note)

> **Low-level `0.3.0` breaking change:** Primary high-level APIs (`extract_html`, `extract_plain_text`, `parse_html_dom`, `select_main_content`, `decode_html_entities`) are 100% backwards-compatible. To cut dense-DOM Peak RSS by `53%–62%`, low-level `HtmlNode` switched to a 48-byte flat LCRS layout (`text`, `parent`/`first_child`/`next_sibling`/`attr_start: u32`, `attr_len`/`depth: u16`) backed by `dom.attrs_pool`, and `html_get_attr`, `html_has_attr`, and `is_pruned_element` now take `(dom: HtmlDom, node_idx: u64, ...)`.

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
- **Dense-DOM Memory Profile & Built-In Caps:** The `v0.3.0` flat LCRS arena reduces Peak RSS on ultra-dense synthetic HTML from `~18.9×` to **`~7.1×` input size** (`90.61 MB` for `10 MB`, `355.34 MB` for `50 MB`). Because `default_extract_options()` keeps `max_input_bytes = 0` and `max_nodes = 0` (unbounded) for drop-in compatibility, multi-tenant or memory-constrained services should pass explicit `ExtractOptions { max_input_bytes, max_nodes, .. }` via `extract_plain_text_detailed` or `extract_html_with`.
- **Note on `elapsed_us`:** `extract_html` keeps `caps: []` and leaves `elapsed_us` at `0` so callers never have to grant `.Clock`.

---

## Known Limitations & Failure Modes (`v0.3.0`)

We disclose observed blind-evaluation and comparative limitations transparently:

- **No JavaScript execution (static HTML input only):** Client-side SPA shells must be rendered first via a browser driver before passing HTML to `setaccio_html`.
- **Not a full WHATWG adoption-agency tree builder:** Designed for fast deterministic content/table extraction rather than pixel-identical browser DOM reconstruction on exotic misnested formatting markup.
- **Non-ASCII / Multilingual recall deficit (tracked for `v0.4.0`):** Despite adding fixed-point SNEU cross-script scoring in `v0.3.0`, `setaccio_html` still finishes last among all 7 systems on `sh_non_ascii_8` (`0.8286` vs `0.9098–0.9243`) and blind `cetd.non_ascii_sub` (`N = 46`, `0.8816` plain / `0.8829` md vs `dom_smoothie 0.9453`, `go_default 0.9223`, `py_default 0.9189`). On `cetd`'s tiny `N = 3` CJK subset it scored `0.7780/0.7785` (`N = 3` is too small for statistical conclusions).
- **Recall tail on multi-section / comment-heavy corpora:**
  - On untouched blind `cetd` (`N = 700`), `setaccio_plain` has high precision (`0.9836`) but lower recall (`0.8480`), ranking 5th/7 overall and trailing `py_default` (`0.9214`).
  - On `dragnet` (`N = 1,379`), `setaccio` trails `py_default` (`0.8972`) and `go_default` (`0.8652`), has `1` empty output (`emp = 1`), and retains decoded `&lt;ul&gt;` comment-form boilerplate on `6` Schneier blog posts (`lk = 6` vs `1` for `ds`/`go`/`py`).
  - On `gt2017` (`N = 180`), `extract_html` (Markdown) retains `1` NPR visible "Embed" audio-player `<iframe...>` snippet (`lk = 1`, `sp` has `0`), and `2` of the `4` CMP-fixed pages had 39–50 char stub ground truths that remained `F1 = 0.0`.
  - On `sh_holdout_91` domain-disjoint subset (`N = 68`), `setaccio_plain` (`0.9464`) ranks 6th/7 and `setaccio_markdown` (`0.9364`) ranks 7th/7.
- **Throughput regressions on specific small corpora:** On x86_64 VM `sh_hold91`, `sp` measured `111.14 MiB/s` (IQR `20.93`) vs `130.12` in `v0.2.0` (`-14.6%`), and on 1-rep bare-metal ARM64 `live_20` `87.05` vs `91.81 MiB/s` (`-5.2%`), while `sh_obf91`, `readability`, `l3s-gn1`, `gt2017`, `cleaneval`, `dragnet`, x86 `live_20`, and `card_50mb` all sped up in `v0.3.0`.
- **UTF-8 input expected:** Decode non-UTF-8 byte streams to UTF-8 before calling the library.
- **Pre-alpha Blood toolchain:** Built and verified with Blood `0.0.28` (`#de7e0ab5`; `blood check --all-errors`, `blood lint` with `0` findings, `blood test --release` `38/38` passing).

---

## Reproducing Verification & Benchmarks

```sh
# 1. Verify library checks, lints, and release tests (38/38)
blood load . && blood check --all-errors && blood lint && blood test --release

# 2. Run the live-web benchmark (fetches 19 public pages into /tmp/setaccio_bench_pages)
python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages --iters 5
```

Install optional Python baselines (`pip install trafilatura readability-lxml beautifulsoup4 lxml`) to include side-by-side Python timings and token-F1 columns.

---

## License

[MIT License](LICENSE) © 2026 tedin7.
