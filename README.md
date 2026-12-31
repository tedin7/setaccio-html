# setaccio-html

[![BloodPkg](https://img.shields.io/badge/BloodPkg-setaccio__html-c41e3a.svg)](https://bloodpkg.org/pkg/tedin7/setaccio-html/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Blood](https://img.shields.io/badge/blood-0.0.28-e3142b.svg)](https://github.com/anomalyco/blood)
[![Capabilities](https://img.shields.io/badge/caps-%5B%5D%20zero%20I%2FO-2ea043.svg)](#capabilities--security-model)

**Fast, 100% deterministic HTML-to-Markdown, main-content, table, and metadata extractor written in pure [Blood](https://github.com/anomalyco/blood).**

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`** (zero filesystem, network, or process capabilities). Built for AI agents, web crawlers, search indexing, RAG pipelines, and native browser/audit tooling that need clean Markdown and structured tables in milliseconds without Python, Node.js, or LLM token waste.

> **Independent project notice:** This is an independent open-source library, not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

---

## Highlights

- **10.6× faster than Trafilatura, 6.4× faster than Readability, 2.6× faster than BeautifulSoup+lxml** (`4.61 ms` median latency, **`68.46 MB/s`** aggregate throughput across 20 real live websites totaling `5.79 MiB`).
- **Tiny memory footprint:** `1.25–5.75 MB` peak RSS on standard pages and **`16.38 MB` max** even on a `2.04 MB` HTML specification (`sqlite.org/lang_select.html`).
- **Pure `caps: []` & bit-exact deterministic:** same HTML bytes always produce byte-for-byte identical Markdown, tables, links, headings, and JSON metadata. Safe to embed directly inside sandboxed apps, crawlers, or WebAssembly cores.
- **Built for real messy web HTML:** O(N) arena DOM parser with a 512-depth nesting guard (never stack-overflows on malformed or hostile div-soup), O(1) first-byte dispatch across **132 HTML5 named entities** plus decimal/hex numeric references, UTF-8 NBSP normalization, language-preserving fenced code blocks, and structured `<table>` extraction.
- **Resilient on non-article layouts:** handles modern Tailwind/React markup, documentation pages, GitHub repositories, Wikipedia tables, `<aside><article>` release pages (`kernel.org`), and link-hub aggregators (`Hacker News`, `Lobsters`, `BBC News`, `Rust Blog`) where classical readability heuristics return empty output.

---

## Benchmarks vs Trafilatura, Readability, and BeautifulSoup

Measured on Linux `aarch64` (Blood `0.0.28` `--release`, 5 iterations/page, `PYTHONPATH` baselines: `trafilatura 2.4.0`, `readability-lxml`, `beautifulsoup4 4.13.4` + `lxml 6.2.1`) across **20 diverse real live web pages** (`5.79 MiB` raw HTML total). Full 20-page matrix and reproduction script: [`bench/BENCHMARK.md`](bench/BENCHMARK.md) and [`bench/run_benchmark.py`](bench/run_benchmark.py).

### Aggregate Speed, Memory & Compression (20 Real Web Pages)

| Engine | Runtime | p50 Latency | p95 Latency | Throughput | Peak RSS (2.04 MB page) | Median Compression | Speedup vs Baseline |
|---|---|---:|---:|---:|---:|---:|---:|
| **`setaccio_html` `v0.1.0`** | **Pure Blood (`caps: []`, zero deps)** | **`4.61 ms`** | **`8.35 ms`** | **`68.46 MB/s`** | **`16.38 MB`** *(1.25–5.75 MB typical)* | **`14.25×`** | **1.0× (baseline)** |
| `BeautifulSoup 4.13.4` + `lxml` | Python + libxml2 C | `11.84 ms` | `75.17 ms` | `12.6 MB/s` | — | `12.1×` | `2.6×` slower |
| `readability-lxml` | Python + lxml C | `29.58 ms` | `109.24 ms` | `6.0 MB/s` | — | — | `6.4×` slower |
| `trafilatura 2.4.0` | Python + lxml C | `48.83 ms` | `134.36 ms` | `5.0 MB/s` | — | `18.5×` | `10.6×` slower |

### Selected Real-World Page Comparisons

| Live Web Page (Raw Size) | `setaccio_html` | `trafilatura 2.4.0` | `readability-lxml` | Token F1 vs Trafilatura | Notes |
|---|---:|---:|---:|---:|---|
| `python_docs_json` (`117 KB`) | **`25,864 B` (`4.70 ms`, 2 tbl)** | `25,404 B` (`58.76 ms`) | `3,809 B` (`28.78 ms`) | **`1.000`** | `readability` truncated 85% of docs |
| `mdn_fetch` (`190 KB`) | **`26,097 B` (`3.42 ms`)** | `25,484 B` (`37.88 ms`) | `22,594 B` (`30.61 ms`) | **`0.995`** | 11× faster than Trafilatura |
| `lobsters` (`55 KB`) | **`3,814 B` (`4.66 ms`)** | `3,914 B` (`49.20 ms`) | `65 B` (`22.06 ms`) | **`0.994`** | Link-hub fallback recovers full feed |
| `postgres_select` (`118 KB`) | **`62,624 B` (`5.75 ms`)** | `61,102 B` (`79.65 ms`) | `51,442 B` (`35.81 ms`) | **`0.991`** | 13.8× faster on long SQL reference |
| `sqlite_syntax` (`2.04 MB`) | **`36,669 B` (`10.64 ms`)** | `35,171 B` (`202.28 ms`) | `36,754 B` (`55.91 ms`) | **`0.983`** | **19× faster**, `55.6×` compression, `16.38 MB` RSS |
| `github_ripgrep` (`377 KB`) | **`17,806 B` (`4.90 ms`, 6 tbl)** | `16,420 B` (`46.56 ms`) | `15,904 B` (`51.28 ms`) | **`0.979`** | All 6 README tables preserved |
| `hackernews` (`33 KB`) | **`3,868 B` (`3.27 ms`, 1 tbl)** | `3,753 B` (`39.87 ms`) | `0 B` (`25.92 ms`) | **`0.971`** | Clean 30-story feed, footer stripped |
| `wiki_lighthouse` (`395 KB`) | **`37,376 B` (`4.70 ms`)** | `35,383 B` (`93.60 ms`) | `24,542 B` (`109.24 ms`) | **`0.970`** | **20× faster**, 0 raw NBSP leaks |
| `stripe_pricing` (`375 KB`) | **`4,005 B` (`3.80 ms`)** | `3,891 B` (`52.46 ms`) | `3,368 B` (`64.17 ms`) | **`0.925`** | `93.5×` compression on modern pricing page |
| `kernel_org` (`19 KB`) | **`1,373 B` (`0.59 ms`, 3 tbl)** | `347 B` (`6.55 ms`) | `35 B` (`13.46 ms`) | *beats both* | Extracts all 3 release tables inside `<aside><article>` |
| `rust_blog` (`100 KB`) | **`18,631 B` (`8.35 ms`, 1 tbl)** | `177 B` (`92.11 ms`) | `0 B` (`44.56 ms`) | *beats both* | Full blog archive extracted cleanly |
| `tailwindcss` (`878 KB`) | **`5,978 B` (`4.57 ms`)** | `4,335 B` (`64.98 ms`) | `6,031 B` (`97.49 ms`) | **`0.853`** | **`146.9×` compression** on utility-class HTML |

---

## Install

Add `setaccio_html` directly from GitHub with Blood's package manager:

```sh
blood pkg add github:tedin7/setaccio-html@v0.1.0 --name setaccio_html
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
            source: .Git { url: "https://github.com/tedin7/setaccio-html.git", tag: "v0.1.0" }
            caps: []
        }
    ]
}
```

---

## Quickstart

### Extract Clean Markdown, Tables, Headings, Links & Metadata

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

### Lower-Level DOM & Entity Utilities

```blood
pub fn inspect_dom(raw_html: str) -> u64 {
    let dom: setaccio_html.HtmlDom = setaccio_html.parse_html_dom(raw_html)
    let (main_root_id, _kept_mask) = setaccio_html.select_main_content(dom)
    let clean_text = setaccio_html.decode_html_entities("Price &middot; &euro;99&#160;&mdash; net")
    let _ = clean_text
    main_root_id
}
```

---

## Public API Reference

### Primary Entry Point

- **`setaccio_html.extract_html(raw_html: str) -> HtmlResult`** — Runs the complete 4-stage pipeline (DOM parse → boilerplate pruning → main-content & table extraction → Markdown normalization) and returns an `HtmlResult`.

### Types (`@derive(std.Json)`)

| Type | Fields |
|---|---|
| `HtmlResult` | `mode: str`, `title: str`, `markdown: str`, `raw_bytes: u64`, `clean_bytes: u64`, `elapsed_us: u64`, `headings: Vec<str>`, `links: Vec<HtmlLink>`, `tables: Vec<HtmlTable>`, `meta: HtmlMeta` |
| `HtmlTable` | `caption: str`, `headers: Vec<str>`, `rows: Vec<Vec<str>>` |
| `HtmlLink` | `text: str`, `href: str` |
| `HtmlMeta` | `description: str`, `author: str`, `published: str`, `price: str` |
| `HtmlDom` | Flat arena DOM (`nodes: Vec<HtmlNode>`) with `HtmlNode`, `HtmlNodeKind`, and `HtmlAttr` |

### DOM & Helper Functions

- `parse_html_dom(html: str) -> HtmlDom` — Error-tolerant O(N) HTML5 arena parser (512-depth nesting cap, void-element awareness, raw-text handling for `<script>`/`<style>`).
- `select_main_content(dom: HtmlDom) -> (u64, Vec<bool>)` — Multi-pass boilerplate pruning and main-content subtree selector.
- `is_pruned_element(node: HtmlNode) -> bool` — Checks whether a node matches chrome/boilerplate pruning rules.
- `decode_html_entities(s: str) -> str` — Decodes 132 HTML5 named entities plus decimal (`&#160;`) and hexadecimal (`&#x20AC;`) numeric character references.
- `html_get_attr(node: HtmlNode, attr_name: str) -> Option<str>` / `html_has_attr(node: HtmlNode, attr_name: str) -> bool`.

---

## Deterministic 4-Stage Architecture

```text
Raw HTML (&str)
   │
   ▼  1. html_dom.blood — Error-Tolerant Arena DOM Parser
   │     • Single-pass flat arena (zero recursive stack overflow, 512-depth cap)
   │     • O(1) first-byte dispatch over 132 HTML5 named entities + &#dec;/&#xhex;
   │
   ▼  2. html_clean.blood — Multi-Pass Boilerplate & Content Selection
   │     • Strips <script>, <style>, <noscript>, nav/footer/cookie/ad chrome
   │     • Preserves <aside><article> and <aside><main> containers
   │     • Text/tag/link-density + sibling-entropy scoring
   │     • Document-level Link-Hub / Aggregator fallback when prose < 220 chars
   │
   ▼  3. html_extract.blood — Structured Table, Code & Metadata Extraction
   │     • Data-table vs legacy layout-table classifier
   │     • Financial/SEC spacer & currency-cell coalescing
   │     • Fenced code blocks preserving language class & indentation
   │     • Metadata extraction (title, description, author, published date, price)
   │
   ▼  4. Markdown & Whitespace Normalization
         • UTF-8 NBSP (0xC2 0xA0) normalization outside fenced code blocks
         • Verbatim provenance (zero fabricated text or altered numbers)
```

---

## Capabilities & Security Model

- **`caps: []`** — Strictly pure computation. Zero filesystem, network, clock, environment, or subprocess access.
- **Zero `unsafe`, zero FFI, zero third-party packages.**
- **Untrusted input safety:** O(N) single-pass parser with a 512-level nesting cap handles malformed HTML, unclosed tags, and multi-megabyte minified DOMs without stack exhaustion.
- **Note on `elapsed_us`:** `extract_html` keeps `caps: []` and leaves `elapsed_us` at `0` so callers never have to grant `.Clock`; callers that want wall-clock timing measure around the call with `std.perf.now_ns()`.

---

## Limitations

Be aware of what `setaccio_html` intentionally does **not** do:

- **No JavaScript execution (static HTML input only):** If a website serves an empty client-side SPA shell (`<div id="root"></div><script src="app.js"></script>`), fetch the rendered DOM with a browser driver first (for example via Chromium/CDP or [`pharos`](https://github.com/tedin7/pharos) / [`bloodwright`](https://github.com/tedin7/bloodwright)), then pass the rendered HTML to `setaccio_html.extract_html`.
- **Adjacent CSS-separated inline `<span>` elements:** Two adjacent `<span>a.</span><span>b</span>` elements separated only via CSS margins (with no HTML whitespace between them) are concatenated faithfully per HTML5 text rules (`a.b`), avoiding corrupted tokens inside `<code>` spans.
- **Not a full WHATWG browser tree-builder:** Designed for fast, deterministic content and table extraction rather than pixel-identical browser adoption-agency tree construction on exotic foster-parented markup.
- **UTF-8 input expected:** Assumes valid UTF-8 `str` input (non-UTF-8 pages should be decoded to UTF-8 before calling `extract_html`).
- **Pre-alpha Blood toolchain:** Built and verified with Blood `0.0.28` (`blood check --all-errors`, `blood lint` with 0 findings, `blood test --release` 8/8 passing).

---

## Reproducing the Benchmark

```sh
# 1. Verify library tests and lints
blood load . && blood check --all-errors && blood lint && blood test --release

# 2. Run the live-web benchmark (fetches 19 public pages into /tmp/setaccio_bench_pages)
python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages --iters 5
```

Install optional Python baselines (`pip install trafilatura readability-lxml beautifulsoup4 lxml`) to include side-by-side Python timings and token-F1 columns.

---

## License

[MIT License](LICENSE) © 2026 tedin7.
