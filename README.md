# setaccio-html

[![BloodPkg](https://img.shields.io/badge/BloodPkg-setaccio__html-c41e3a.svg)](https://bloodpkg.org/pkg/tedin7/setaccio-html/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Blood](https://img.shields.io/badge/blood-0.0.28-e3142b.svg)](https://github.com/anomalyco/blood)
[![Capabilities](https://img.shields.io/badge/caps-%5B%5D%20zero%20I%2FO-2ea043.svg)](#capabilities--security-model)

**Fast, 100% deterministic HTML-to-Markdown, plain-text, table, and metadata extractor written in pure [Blood](https://github.com/anomalyco/blood).**

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`** (zero filesystem, network, or process capabilities). Compiles to a **`444.7 KiB` (`455,416` bytes)** stripped native binary designed for AI agents, web crawlers, search indexing, RAG pipelines, and native tooling that sit on the speed/memory/binary-size Pareto frontier without Python, Node.js, or Go GC overhead.

> **Independent project notice:** This is an independent open-source library, not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

---

## Highlights (`v0.2.0`)

- **Pareto speed, memory, and binary size:**
  - **Realistic mixed-web throughput:** **`44–54 MiB/s`** across large heterogeneous HTML corpora (`l3s-gn1`, `cleaneval`, `dragnet`, and `live20` on pinned x86_64 VM), **`81.6–91.8 MiB/s`** on bare-metal Linux `aarch64` (`live20`), up to **`130.1 MiB/s`** on ScrapingHub news/article pages, and **`8.5–9.6 MiB/s`** on ultra-dense synthetic DOMs up to `50 MB`.
  - **Tiny stripped binary & low Peak RSS:** **`444.7 KiB`** stripped binary (vs `2.16 MB` Rust `dom_smoothie`, `5.35 MB` Rust `rs-trafilatura`, `13.12 MB` Go `go-trafilatura`), **`4.8–13.3 MB`** Peak RSS across ScrapingHub & WCXB corpora (`16.5–17.4 MB` on `live20` incl. `2.04 MB` `sqlite_syntax`).
- **Two native extraction APIs:**
  - `extract_html(raw_html) -> HtmlResult` — Structured Markdown (preserving `<h1>`, `<header>`, `<figcaption>`, links, fenced code blocks, tables, headings, and metadata).
  - `extract_plain_text(raw_html) -> str` — Single-pass cleaned body prose extractor (omits `<h1>`, `<figcaption>`, and non-prose `<header>` in `v0.2.0`; see [API Contract](#public-api-reference)).
- **Hardened O(N) arena parser & adversarial fuzzing:**
  - Dead-subtree lexer elision (`<script>`, `<style>`, `<noscript>`, `<xmp>`), WHATWG Windows-1252 `0x80–0x9F` entity remapping, soft-hyphen/zero-width-space stripping, and implicit `</head>`/`<p>`/`<dt>`/`<dd>` closures.
  - Linear O(N) time and memory scaling verified up to **`50 MB`** dense DOMs and **`100,000`** nested `<div>`s (deep payload preserved without stack overflow).
  - **`100,000`** mutated adversarial HTML cases (`200,000` extractions across both APIs, `108.8 MB` total) with **`0` crashes** and **`0` leaks** across `<noscript>`, `<script>`, `<style>`, `<iframe>`, and hydration probes (`1.86 MB` Peak RSS).
- **Pure `caps: []` & bit-exact deterministic:** same HTML bytes always produce byte-for-byte identical output.

---

## Cross-Language Benchmarks (Honest Pareto Overview)

`setaccio_html` targets the **speed / Peak RSS / binary-size Pareto frontier** at competitive extraction accuracy — it does **not** claim universal F1 dominance over heavier multi-pass extractors on every corpus.

> **Work-scope & timing disclosure:** `setaccio_plain` extracts body prose directly without metadata, JSON-LD, or full-DOM serialization. `dom_smoothie` and `rs-trafilatura` perform full HTML5 DOM + metadata extraction; `go-trafilatura` and `py-trafilatura` default modes additionally run fallback, metadata, and comment passes (`matched_fast` disables fallback, comments, and metadata for closer scope parity). All x86_64 VM runs use `taskset -c 0` (`N >= 5` runs, median + IQR, isolated subprocess `/usr/bin/time -v` Peak RSS). Statistical tests use the exact ScrapingHub corpus macro-P/R harmonic mean F1 estimand with 2-sided paired permutation (`p_perm`), paired bootstrap `CI95`, and Holm-Bonferroni (`p_holm`) per `(corpus, mode)` family (`m = 6`). Full tables, `CI95` intervals, leak audits, and reproduction details live in [`bench/BENCHMARK.md`](bench/BENCHMARK.md).

### 1. ScrapingHub Holdout (`sh_holdout_91`, `N = 91`) & Blind External WCXB Corpora (`N = 2,297`)

Development tuning used only `sh_dev_90` (`setaccio_plain F1 = 0.9749`, `setaccio_markdown F1 = 0.9613`). `sh_holdout_91` (URL-level holdout; strictly domain-disjoint subset `N = 68` disclosed in [`bench/BENCHMARK.md`](bench/BENCHMARK.md)) and the three untouched WCXB corpora (`google-trends-2017`, `cleaneval`, `dragnet` — evaluated one-shot on frozen `v0.2.0` with zero subsequent code edits) measure generalization:

| Engine (Stripped Binary) | `sh_hold91` F1 (`MiB/s` / RSS) | `gt2017` Blind (`N=180`) F1 (`MiB/s`) | `cleaneval` Blind (`N=738`) F1 (`MiB/s`) | `dragnet` Blind (`N=1,379`) F1 (`MiB/s`) | `readability` (`N=115`) F1 | `l3s-gn1` Post-Hoc (`N=621`) F1 |
|---|---:|---:|---:|---:|---:|---:|
| **`setaccio_plain` (`444.7 KiB`)** | **`0.9524`** (`130.1` / `6.4 MB`) | **`0.8417`** (`97.1`) | **`0.8957`** (`47.5`) | `0.8537` (`49.9`) | `0.9534` | `0.8860` |
| **`setaccio_markdown` (`444.7 KiB`)** | `0.9412` (`111.7` / `6.9 MB`) | `0.8339` (`95.9`) | `0.8723` (`33.7`) | `0.8561` (`45.3`) | `0.9622` | `0.8759` |
| `dom_smoothie 0.14.0` (`2.16 MB`) | `0.9421` (`31.9` / `9.7 MB`) | `0.7906` (`28.4`) | `0.8900` (`8.0`) | `0.8442` (`15.4`) | **`0.9966`** | **`0.9273`** |
| `rs-trafilatura 0.2.2` (`5.35 MB`) | `0.9522` (`6.9` / `19.9 MB`) | `0.8420` (`6.1`) | `0.7975` (`1.9`) | `0.8240` (`2.7`) | `0.9284` | `0.8139` |
| `go-trafilatura` default (`13.12 MB`) | `0.9517` (`4.4` / `108.3 MB`) | `0.8293` (`4.9`) | `0.8770` (`0.7`) | `0.8652` (`1.8`) | `0.9435` | `0.9056` |
| `go-trafilatura` `matched_fast` | **`0.9623`** (`7.1` / `104.7 MB`) | `0.8305` (`7.9`) | `0.7578` (`1.6`) | `0.8559` (`2.9`) | `0.9287` | `0.8101` |
| `py-trafilatura 2.4.0` default | `0.9496` (`6.2` / `57.2 MB`) | `0.8407` (`4.4`) | `0.8799` (`1.3`) | **`0.8972`** (`1.9`) | `0.9346` | `0.8959` |
| `py-trafilatura 2.4.0` `matched_fast` | `0.9613` (`8.5` / `55.9 MB`) | **`0.8466`** (`5.5`) | `0.8460` (`1.9`) | `0.8414` (`3.2`) | `0.9364` | `0.8783` |

- **Key statistical takeaways (`p_holm`, `m = 6`):**
  - On `sh_hold91`, all pairwise F1 differences between `setaccio_plain` and rivals span `0` in `CI95` (e.g. vs `go_fast`: `diff = -0.0099`, `CI95 [-0.0400, +0.0126]`, `p_holm = 1.0`), so `N = 91` leaves up to `~4` F1 pts of uncertainty while `setaccio_plain` runs **`4.1×–29.6×` faster** at **`1.5×–16.9×` lower RSS**.
  - On untouched **`cleaneval` (`N = 738`)**, `setaccio_plain` (`0.8957`) significantly beats all 5 Trafilatura variants (`p_holm <= 0.0107`) while running **`23×–63×` faster**; `setaccio_markdown` (`0.8723`) significantly trails `dom_smoothie` (`0.8900`, `p_holm = 0.0160`).
  - On untouched **`google-trends-2017` (`N = 180`)**, `setaccio_plain` (`0.8417`) significantly beats `dom_smoothie` (`0.7906`, `p_holm = 0.0216`).
  - On untouched **`dragnet` (`N = 1,379`)**, `setaccio_markdown` (`0.8561`) significantly beats `dom_smoothie`, `rs-trafilatura`, and `py_fast` (`p_holm <= 0.024`), while both `setaccio` modes significantly trail `go_default` (`0.8652`) and `py_default` (`0.8972`, `p_holm = 0.003`).
  - On **`readability` (`N = 115`)** and post-hoc **`l3s-gn1` (`N = 621`)** (after WHATWG omitted-`</head>` fix dropped empties `65 -> 0`, `0.8420 -> 0.8860`), `dom_smoothie` leads significantly (`p_holm <= 0.002`).

### 2. Bare-Metal Linux `aarch64` Spot-Check (`live_20`, `5.806 MiB`, `N = 5`)

| Engine | Median Latency | Throughput (IQR) | Peak RSS | Speedup vs `setaccio_plain` |
|---|---:|---:|---:|---:|
| **`setaccio_plain` (`v0.2.0`)** | **`63.24 ms`** | **`91.81 MiB/s`** (`13.24`) | **`16.62 MB`** | **1.0×** |
| **`setaccio_markdown` (`v0.2.0`)** | **`71.18 ms`** | **`81.57 MiB/s`** (`15.66`) | **`16.50 MB`** | `1.1×` |
| `dom_smoothie 0.14.0` (Rust LTO+strip) | `220.16 ms` | `26.37 MiB/s` (`2.00`) | `28.55 MB` | `3.5×` slower |
| `py-trafilatura 2.4.0` (`matched_fast`) | `848.75 ms` | `6.84 MiB/s` (`0.60`) | `75.32 MB` | `13.4×` slower |
| `py-trafilatura 2.4.0` (`default`) | `1,180.54 ms` | `4.92 MiB/s` (`0.24`) | `93.28 MB` | `18.7×` slower |

---

## Install

Add `setaccio_html` directly from GitHub with Blood's package manager:

```sh
blood pkg add github:tedin7/setaccio-html@v0.2.0 --name setaccio_html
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
            source: .Git { url: "https://github.com/tedin7/setaccio-html.git", tag: "v0.2.0" }
            caps: []
        }
    ]
}
```

---

## Quickstart

### Extract Clean Plain Body Text (`extract_plain_text`)

```blood
namespace my_app

pub fn extract_body(raw_html: str) -> str {
    // Fast single-pass plain body prose (omits <h1>, <figcaption>, non-prose <header>)
    setaccio_html.extract_plain_text(raw_html)
}
```

### Extract Structured Markdown, Tables, Headings, Links & Metadata (`extract_html`)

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

`HtmlResult`, `HtmlTable`, `HtmlLink`, and `HtmlMeta` all derive `std.Json`:

```blood
pub fn extract_as_json(raw_html: str) -> str {
    let res = setaccio_html.extract_html(raw_html)
    std.json.encode(res)
}
```

---

## Public API Reference

### Primary Entry Points

- **`setaccio_html.extract_html(raw_html: str) -> HtmlResult`** — Runs the full 4-stage pipeline (DOM parse → boilerplate pruning → main-content & table extraction → Markdown normalization) and returns an `HtmlResult`. Preserves `<h1>`, `<header>`, `<figcaption>`, inline/block links, fenced code blocks, and structured `<table>` data for human/LLM reading.
- **`setaccio_html.extract_plain_text(raw_html: str) -> str`** — Fast single-pass body-text extractor over the pruned main-content subtree. **API Contract Note (`v0.2.0`):** `extract_plain_text` intentionally omits `<h1>` page titles, `<figcaption>`, and non-prose `<header>` blocks (matching article-body conventions such as ScrapingHub `articleBody`). Callers that need the page title or captions in plain text should read `extract_html(raw).title` or use `extract_html` (an explicit `include_h1` option is planned for `v0.3.0`).

### Types (`@derive(std.Json)`)

| Type | Fields |
|---|---|
| `HtmlResult` | `mode: str`, `title: str`, `markdown: str`, `raw_bytes: u64`, `clean_bytes: u64`, `elapsed_us: u64`, `headings: Vec<str>`, `links: Vec<HtmlLink>`, `tables: Vec<HtmlTable>`, `meta: HtmlMeta` |
| `HtmlTable` | `caption: str`, `headers: Vec<str>`, `rows: Vec<Vec<str>>` |
| `HtmlLink` | `text: str`, `href: str` |
| `HtmlMeta` | `description: str`, `author: str`, `published: str`, `price: str` |
| `HtmlDom` | Flat arena DOM (`nodes: Vec<HtmlNode>`) with `HtmlNode`, `HtmlNodeKind`, and `HtmlAttr` |

### DOM & Helper Functions

- `parse_html_dom(html: str) -> HtmlDom` — Error-tolerant O(N) HTML5 arena parser (512-depth cap, dead-subtree lexer elision, 64-attr cap/element, WHATWG implicit closures).
- `select_main_content(dom: HtmlDom) -> (u64, Vec<bool>)` — Multi-pass boilerplate pruning, semantic/density scoring, and contiguous prose envelope selection.
- `is_pruned_element(node: HtmlNode) -> bool` — Checks whether a node matches chrome/boilerplate pruning rules.
- `decode_html_entities(s: str) -> str` — Decodes 132 HTML5 named entities plus decimal/hex numeric references with Windows-1252 `0x80–0x9F` remapping and soft-hyphen/ZWS stripping.
- `html_get_attr(node: HtmlNode, attr_name: str) -> Option<str>` / `html_has_attr(node: HtmlNode, attr_name: str) -> bool`.

---

## Capabilities, Memory & Operational Guardrails

- **`caps: []`** — Strictly pure computation. Zero filesystem, network, clock, environment, or subprocess access.
- **Zero `unsafe`, zero FFI, zero third-party packages.**
- **Dense-DOM Memory Warning:** Because `parse_html_dom` materializes a flat DOM arena in memory, ultra-dense synthetic HTML expands to **~18.9× input size in Peak RSS** (`192.5 MB` for a `10 MB` dense-card page, `945.6 MB` for a `50 MB` page — still lower than all tested Rust/Go/Python baselines; see [`bench/BENCHMARK.md`](bench/BENCHMARK.md)). In memory-constrained containers or multi-tenant services, **enforce an upstream max-input-bytes limit** before calling `extract_html` / `extract_plain_text` (built-in `max_input_bytes` / `max_nodes` caps are planned for `v0.3.0`).
- **Note on `elapsed_us`:** `extract_html` keeps `caps: []` and leaves `elapsed_us` at `0` so callers never have to grant `.Clock`.

---

## Known Limitations & Failure Modes (`v0.2.0`)

We disclose observed blind-evaluation failure modes transparently:

- **No JavaScript execution (static HTML input only):** Client-side SPA shells must be rendered first via a browser driver before passing HTML to `setaccio_html`.
- **Not a full WHATWG adoption-agency tree builder:** Designed for fast deterministic content/table extraction rather than pixel-identical browser DOM reconstruction on exotic misnested formatting markup.
- **Tail collapse & boilerplate edge cases (tracked for `v0.3.0`):**
  - On untouched CleanEval (`738` pages), `3` large documents collapsed silently to `6` characters (`pc = 6`, F1 `0.0`) and `1` returned empty (`emp = 1`); Dragnet (`1,379` pages) also had `1` empty output (`emp = 1`).
  - On untouched `google-trends-2017` (`180` pages), `4` pages exhibited a repeated `~22.7 KB` boilerplate-hijack failure.
  - On `sh_holdout_91`, the `N = 8` non-ASCII subset scored `0.8286` vs `0.91–0.92` for baselines (whereas on CleanEval's `N = 16` non-ASCII subset, `setaccio_plain` led all 8 engines at `0.9293`). Broader multilingual/CJK/RTL evaluation (`N >= 100`) is planned for `v0.3.0`.
  - `extract_html` (Markdown) retains `<header>`, `<figcaption>`, and inline links, causing lower precision than `extract_plain_text` on HTML4/CleanEval (`0.8723` vs `0.8957`) and ScrapingHub (`0.9412` vs `0.9524`), while outperforming `extract_plain_text` on Readability-115 (`0.9622` vs `0.9534`) and Dragnet-1379 (`0.8561` vs `0.8537`).
- **UTF-8 input expected:** Decode non-UTF-8 byte streams to UTF-8 before calling the library.
- **Pre-alpha Blood toolchain:** Built and verified with Blood `0.0.28` (`#de7e0ab5`; `blood check --all-errors`, `blood lint` with `0` findings, `blood test --release` `28/28` passing).

---

## Reproducing Verification & Benchmarks

```sh
# 1. Verify library checks, lints, and release tests (28/28)
blood load . && blood check --all-errors && blood lint && blood test --release

# 2. Run the live-web benchmark (fetches 19 public pages into /tmp/setaccio_bench_pages)
python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages --iters 5
```

Install optional Python baselines (`pip install trafilatura readability-lxml beautifulsoup4 lxml`) to include side-by-side Python timings and token-F1 columns.

---

## License

[MIT License](LICENSE) © 2026 tedin7.
