---
name: setaccio-html
description: Fast 100% deterministic pure-Blood (caps: []) HTML-to-Markdown, plain-text, table, and metadata extractor. Use for AI agent scraping, RAG ingestion, search indexing, React 18/19 Fizz SSR rescue, opt-in comment extraction, structured table extraction, and DoS-bounded untrusted HTML parsing in Blood.
---

# setaccio-html

Pure-Blood (`caps: []`, zero `unsafe`, zero FFI, zero external dependencies, zero ML) deterministic HTML extractor built on `blood 0.0.30` (`135/135` `--release` tests, `0` lint). Compiles (`sh_runner.main`) to `687.2 KiB` (`703,688 B`, x86_64 on `blood 0.0.30`), backed by a SpanDom fixed-slab arena with single-text-leaf fusion, `O(1)` stack-iterative emitters, SIMD SNEU + NUL stripping, HTML5 table-scope implicit close, and compact DAAC + 240-key PHF static matchers.

## Install

```sh
blood pkg add github:tedin7/setaccio-html@v0.6.0 --name setaccio_html
```

Run `blood map --sig` to inspect exported signatures across `types.blood`, `html_dom.blood`, `html_clean.blood`, and `html_extract.blood`.

## Primary Entry Points

- `extract_plain_text(raw_html: str) -> str`
- `extract_plain_text_with(raw_html: str, opts: ExtractOptions) -> str`
- `extract_plain_text_detailed(raw_html: str, opts: ExtractOptions) -> PlainTextResult`
- `extract_html(raw_html: str) -> HtmlResult`
- `extract_html_with(raw_html: str, opts: ExtractOptions) -> HtmlResult`
- Option constructors: `default_extract_options()`, `extract_options_for_markdown()`, `extract_options_with_comments()` (`ExtractOptions.include_comments: bool`)
- `parse_html_dom(html: str) -> HtmlDom` / `parse_html_dom_with(html, max_input_bytes, max_nodes)`
- `select_main_content`, `html_node_tag`, `html_get_attr`, `html_has_attr`, `is_pruned_element`, `decode_html_entities`

## Guardrails

- For untrusted multi-MiB HTML, always pass explicit `ExtractOptions { max_input_bytes, max_nodes, .. }`.
- Enable `include_comments: true` (or `extract_options_with_comments()`) only when reader discussion threads are desired; in `v0.6.0`, `plain_comments` carries `-13.6%` to `-36.4%` throughput and `-3.2%` to `+35.0%` Peak RSS overhead vs default `plain` (carried-forward `v0.5.0` `md+cmt`: `-13.4%` to `-33.9%` throughput, up to `+36.8%` RSS) and relies mainly on unobfuscated comment DOM tokens.
- Keep `caps: []`, zero `unsafe`, zero FFI, and deterministic bit-exact output.
- Verify with `blood load . && blood check --all-errors && blood lint && blood test --release`.
