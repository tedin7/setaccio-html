---
name: setaccio-html
description: Fast 100% deterministic pure-Blood (caps: []) HTML-to-Markdown, plain-text, table, and metadata extractor. Use for AI agent scraping, RAG ingestion, search indexing, React 18/19 Fizz SSR rescue, structured table extraction, and DoS-bounded untrusted HTML parsing in Blood.
---

# setaccio-html

Pure-Blood (`caps: []`, zero `unsafe`, zero FFI, zero dependencies) deterministic HTML extractor compiling to `485.5 KiB` (x86_64) / `378.5 KiB` (aarch64).

## Install

```sh
blood pkg add github:tedin7/setaccio-html@v0.4.0 --name setaccio_html
```

Run `blood map --sig` to inspect exported signatures across `types.blood`, `html_dom.blood`, `html_clean.blood`, and `html_extract.blood`.

## Primary Entry Points

- `extract_plain_text(raw_html: str) -> str`
- `extract_plain_text_with(raw_html: str, opts: ExtractOptions) -> str`
- `extract_plain_text_detailed(raw_html: str, opts: ExtractOptions) -> PlainTextResult`
- `extract_html(raw_html: str) -> HtmlResult`
- `extract_html_with(raw_html: str, opts: ExtractOptions) -> HtmlResult`
- `parse_html_dom(html: str) -> HtmlDom` / `parse_html_dom_with(html, max_input_bytes, max_nodes)`
- `select_main_content`, `html_node_tag`, `html_get_attr`, `html_has_attr`, `is_pruned_element`, `decode_html_entities`

## Guardrails

- For untrusted multi-MiB HTML, always pass explicit `ExtractOptions { max_input_bytes, max_nodes, .. }`.
- Keep `caps: []`, zero `unsafe`, zero FFI, and deterministic bit-exact output.
- Verify with `blood load . && blood check --all-errors && blood lint && blood test --release`.
