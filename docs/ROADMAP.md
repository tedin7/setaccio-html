# Roadmap — `setaccio-html`

## What it does today (`v0.4.0`)

`setaccio-html` is a pure-Blood (`caps: []`), zero-dependency, zero-`unsafe`, zero-FFI deterministic HTML extractor compiled to a compact native binary (`~485 KiB` x86_64, `~378 KiB` aarch64):

- **Arena DOM parser (`html_dom.blood`):** Flat LCRS arena parser with `parse_html_dom` / `parse_html_dom_with`, `ExtractOptions` DoS caps (`max_input_bytes`, `max_nodes`), HTML entity decoding (`decode_html_entities`), and O(N) safe `<noscript>` SSR fallback.
- **Main-content & boilerplate pruning (`html_clean.blood`):** React 18/19 Fizz streaming SSR Suspense rescue (`{p}B:{k}` / `{p}S:{k}`), WHATWG `hidden="until-found"` rescue, `aria-hidden="true"` prose/table/tabpanel preservation, Schema.org `<p itemprop="articleBody">` prose-share guard, structured table preservation (`<thead>` or `>= 2` `<th>`), and multilingual related-posts/comment-form pruning.
- **Extraction & sanitization (`html_extract.blood`, `types.blood`):**
  - `extract_plain_text`, `extract_plain_text_with`, `extract_plain_text_detailed` (with `TruncationReason` reporting).
  - `extract_html`, `extract_html_with` producing `HtmlResult` (Markdown, headings, links, tables, metadata, byte/timing stats) with `std.Json` derivation.
  - Danger-tag stripping outside `<pre>`, NBSP/BOM/ZWSP normalization, dynamic backtick fences (`max(3, k + 1)`), and a `65,536`-cell table grid DoS clamp.
- **Verification:** `46` native Blood tests passing under Blood `0.0.28`, zero-regression benchmark profile across 9 academic corpora, near-linear adversarial scaling up to `16 MiB`, and `100,000`-case fuzzing history documented in `README.md`.

## How we're expanding it

### Near-term

- **Expanded public API coverage & fixtures:** Add targeted regression tests for edge-case HTML entities, malformed nested tables, SVG/MathML stripping, and `ExtractOptions` truncation boundaries.
- **Richer metadata extraction (`HtmlMeta`):** Expand structured metadata extraction (Open Graph, Twitter Card, JSON-LD `Article`/`NewsArticle` fields, canonical URL) while keeping zero-allocation fast paths and determinism.
- **Consistent CLI / stdin streaming example:** Document and test a minimal wrapper pattern for feeding `setaccio_html` from files or stdin without adding I/O capabilities to the core library.

### Medium-term

- **Markdown formatting fidelity:** Improve handling of nested lists, definition lists (`<dl>`/`<dt>`/`<dd>`), blockquotes with nested headings/code, inline emphasis edge cases, and caption alignment inside `<figure>`.
- **Corpus regression automation:** Extend `bench/` documentation and standalone self-contained regression HTML fixtures so external contributors can verify extraction F1 and edge cases without proprietary datasets.
- **Granular extraction options:** Consider opt-in controls for link rendering (inline vs stripped vs footnotes), image alt text, and heading level normalization while preserving `default_extract_options()` and `extract_options_for_markdown()`.

### Longer-term

- **Optional WASM build target:** Validate pure-Blood `wasm32-unknown-unknown` compilation for browser/edge use cases (leveraging `caps: []` and zero dependencies).
- **Incremental/fuzz harness in Blood:** Add a lightweight deterministic property/mutation test runner runnable directly with `blood test` or a standalone bench entry.
