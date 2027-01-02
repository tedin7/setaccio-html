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
  <a href="https://github.com/anomalyco/blood"><img src="https://img.shields.io/badge/blood-0.0.30%20pre--alpha-e3142b.svg" alt="Blood"></a>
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

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`**. Compiles to a **`687.2 KiB` (`703,688 B`, x86_64, `blood 0.0.30`)** stripped native benchmark binary designed for AI agents, crawlers, search indexing, and RAG pipelines.

> **Independent project notice:** Not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

## Install

```sh
blood pkg add github:tedin7/setaccio-html@v0.6.0 --name setaccio_html
```

## You need &nbsp;|&nbsp; You write

| You need | You write |
|---|---|
| Fast plain article body text | `setaccio_html.extract_plain_text(raw_html)` |
| Plain text including reader comments | `setaccio_html.extract_plain_text_with(raw_html, setaccio_html.extract_options_with_comments())` |
| DoS-bounded extraction with reason | `setaccio_html.extract_plain_text_detailed(html, ExtractOptions { max_input_bytes: 2097152, max_nodes: 100000, .. })` |
| Markdown, headings, tables, links & meta | `let res = setaccio_html.extract_html(raw_html)` |
| Markdown with explicit options | `setaccio_html.extract_html_with(raw_html, setaccio_html.extract_options_for_markdown())` |
| Full JSON payload for RAG / agents | `std.json.encode(setaccio_html.extract_html(raw_html))` |
| Flat SpanDom arena DOM access | `let dom = setaccio_html.parse_html_dom(raw_html)` |

## Agent Skill

```sh
npx skills add tedin7/setaccio-html
```

## Help build it

> Clone `tedin7/setaccio-html`, read `JOIN.md`, `AGENTS.md`, and `skills/setaccio-html/SKILL.md`, pick an open issue from `https://github.com/tedin7/setaccio-html/issues`, keep `caps: []` and bit-exact determinism, and verify with `blood load . && blood check --all-errors && blood lint && blood test --release`.

---

## Highlights (`v0.6.0`)

- **NUL Safety, `O(1)`-Stack Emitters & HTML5 Table-Scope Implicit Close:** Added SIMD `next_nul` NUL-byte stripping and C0/DEL SNEU handling, converted `emit_plain_text_node` and `emit_markdown_node` to bounded `O(1)`-stack iterative traversals (verified on `8,192`-level deep nesting with embedded `\x00` in both `plain` and `markdown`: `0` crashes, `0` NUL leaks, `15`-byte clean output), and implemented HTML5 table-scope implicit close for `<td>`/`<th>`/`<tr>`.
- **Single-Text-Leaf Fusion, Packed Spans & SIMD SNEU:** Packed `colspan`/`rowspan` into `SpanNode.other_tag_slot`, added `SLOT_INLINE_BIT` for simple `<tr>`, fused single-text-leaf elements (`SPAN_INLINE_TEXT_BIT`), vectorized `count_non_ws_and_punct` with bit-exact `std.simd.u8x32`, and added a lazy 64-slot L1d `AttrMemoCache` plus slab-hoisted sweeps — cutting `16 MiB` adversarial Peak RSS by up to **`-30.36 MB`** (`colspan_cells_16m`) / **`-24.07 MB`** (`colspan_rows_16m`) and speeding up `colspan_rows_16m` **`+28.6%`**, `misnested_txt_16m` **`+22.7%`**, `attr_storm_16m` **`+21.0%`**, and `colspan_cells_16m` **`+18.7%`** vs `v0.5.0`, with linear `O(N)` prose scaling to `32 MiB`.
- **Higher Extraction Accuracy (Apples-to-Apples vs `v0.5.0`):** JS comment-widget chrome stripping inside `F_COMMENT_BOX`, short-article vs sidebar/profile/author-bio dominance, atomic post-Pass-2b comment-section pruning with forum-safety proof, `<h1 class="comments">` pruning, short `hentry` photo-post protection, and corroborated flat-sibling comment-divider truncation lift `dragnet_content` **`+1.21 pt`** (`0.9092 → 0.9213`, macro `0.9005`), `l3s621` **`+0.77 pt`** (`0.9194 → 0.9271`), `dragnet +comments` **`+0.57 pt`** (`0.9074 → 0.9131`), `cpe71 +comments` **`+0.51 pt`** (`0.9088 → 0.9139`), `blind68` **`+0.34 pt`** (`0.9125 → 0.9159`), `cetd700 +comments` **`+0.13 pt`** (`0.9375 → 0.9388`), and `gt2017` **`+0.08 pt`** (`0.8745 → 0.8753`), with default **`plain`** `0/0` parity on `sh_hold91` (`plain_comments 4/0/87`), `sh_obf91`, `read115` (`markdown 1/0/114`, `plain_comments 2/1/112`, `markdown_comments 4/2/109`), and `cpe71`.
- **Compact Static Tables, Determinism & 4-Mode Fuzzing:** Extended PHF `187 → 240` keys and added `ENT_PHF`, `WIN1252_LUT`, flat `PAT_POOL`/`FLAT_CMT_POOL`, and single-pass `HOT_ATTR_DAAC`/`BP_ATTR_DAAC`. Verified on `blood 0.0.30` (`#b47e811c`, store vintage `#0a10e4f8`) with **`135/135` `--release` tests**, **`0` lint findings**, **`40/40`** corpus × mode 2-run bit-exact determinism (`16,936` file-runs / `16,216` GT-evals per pass × 2, `100%` SHA-256 bit-exact), and **`20,000` 4-mode fuzz executions** (`5,000` docs × `3.11 MB` per mode, seed `20270102`, `0` crashes, `0` NUL leaks, `0` NBSP leaks, `0` danger leaks, `100%` bit-exact).

## Benchmarks (`v0.5.0 → v0.6.0`)

Full methodology, paired `P`/`R`/`F1`/`p10`/`W/L/T` tables, and cross-language baselines live in [`bench/BENCHMARK.md`](bench/BENCHMARK.md). All `v0.5.0 → v0.6.0` comparisons below use apples-to-apples micro-F1 on `blood 0.0.30` (`40/40` corpus × mode pairs; `16,936` file-runs / `16,216` GT-evals per pass × 2, `100%` SHA-256 bit-exact).

| Corpus (`N`) | Plain `v0.5.0 → v0.6.0` F1 | Plain `Δ` (`W/L/T`) | Markdown `v0.6.0` F1 | `+comments` (`plain / md`) |
|---|---:|---:|---:|---:|
| `sh_hold91` (`91`) | `0.9702 → 0.9702` | `0.00 pt` (`0/0/91`) | `0.9587` | `0.9584 / 0.9469` |
| `sh_obf91` (`91`) | `0.9500 → 0.9500` | `0.00 pt` (`0/0/91`) | `0.9358` | `0.9500 / 0.9358` |
| `cpe71` (`71`) | `0.9435 → 0.9435` | `0.00 pt` (`0/0/71`) | `0.9471` | **`0.9139 / 0.9178`** (`+0.51 pt`) |
| `read115` (`115`) | `0.9590 → 0.9590` | `0.00 pt` (`0/0/115`) | `0.9660` (`1/0/114`) | `0.9517 / 0.9571` (`2/1/112` / `4/2/109`) |
| `cleaneval` (`738`) | `0.9095 → 0.9081` | `-0.14 pt` (`4/5/729`) | `0.9090` | **`0.9143 / 0.9152`** (`+0.03 / +0.04 pt`) |
| `gt2017` (`180`) | `0.8745 → 0.8753` | **`+0.08 pt`** (`6/1/173`) | `0.8681` | `0.8675 / 0.8601` (`+0.23 / +0.20 pt`) |
| `l3s621` (`621`) | `0.9194 → 0.9271` | **`+0.77 pt`** (`33/13/575`) | **`0.9282`** | `0.9162 / 0.9173` (`+0.60 / +0.61 pt`) |
| `cetd700` (`700`) | `0.9172 → 0.9172` | `0.00 pt` (`3/0/697`) | `0.9184` | **`0.9388 / 0.9402`** (`+0.13 pt`) |
| `dragnet_content` (`1,379`, content-only GT) | `0.9092 → 0.9213` | **`+1.21 pt`** (`114/15/1250`, macro `0.9005`, `emp 2 → 1`) | **`0.9235`** | `0.8435 / 0.8457` (`+0.74 / +0.72 pt`) |
| `dragnet` (`1,379`, content+comments GT) | `0.8438 → 0.8438` | `0.00 pt` (`94/34/1251`, `emp 2 → 1`) | `0.8459` (`-0.02 pt`, `99/38/1242`) | **`0.9131 / 0.9148`** (`+0.57 / +0.55 pt`) |
| `blind68` (`68`, silver ref) | `0.9125 → 0.9159` | **`+0.34 pt`** (`1/0/67`) | **`0.9088`** | `0.9079 / 0.9002` |

- **Single-core x86_64 throughput (`blood 0.0.30`, `taskset -c 0`, `N=9` interleaved, host loadavg `31.87`, IQR in `bench/BENCHMARK.md`):**
  - `sh_181`: plain **`97.45 → 107.51 MiB/s`** (`+10.3%`, overlapping IQRs under host loadavg `31.87`; RSS `6.05 → 5.96 MB`), markdown **`100.00 → 101.52 MiB/s`** (`+1.5%`, RSS `6.14 → 6.22 MB`), `plain_comments` **`60.23 → 74.55 MiB/s`** (**`+23.8%`**, disjoint IQRs, RSS `6.14 → 6.13 MB`).
  - `blind68`: plain **`49.72 → 50.77 MiB/s`** (**`+2.1%`**, RSS `15.11 → 15.13 MB`), markdown **`44.84 → 53.76 MiB/s`** (**`+19.9%`**, RSS `15.21 → 15.02 MB`), `plain_comments` **`35.40 → 43.85 MiB/s`** (**`+23.9%`**, RSS `15.12 → 14.64 MB`).
  - `cetd700`: plain **`51.17 → 51.19 MiB/s`** (`+0.0%`, RSS `10.87 → 10.76 MB`), markdown **`43.98 → 40.98 MiB/s`** (`-6.8%`, RSS `11.09 → 11.05 MB`), `plain_comments` **`38.44 → 38.33 MiB/s`** (`-0.3%`, RSS `11.37 → 11.33 MB`).
  - `dragnet`: plain **`61.67 → 58.99 MiB/s`** (`-4.3%`, RSS `9.48 → 9.51 MB`), markdown **`54.58 → 57.92 MiB/s`** (**`+6.1%`**, RSS `9.42 → 9.55 MB`), `plain_comments` **`43.22 → 37.53 MiB/s`** (`-13.2%`, RSS `12.99 → 12.84 MB`).
- **All 7 `16 MiB` adversarial Peak RSS & speed (`blood 0.0.30`, `taskset -c 0`, `N=3` interleaved, `plain`, vs `v0.5.0`):**
  - `colspan_cells_16m`: RSS `93.28 → 62.92 MB` (**`-30.36 MB / -32.5%`**), speed **`+18.7%`** (`1,395.5 → 1,175.9 ms`).
  - `colspan_rows_16m`: RSS `66.10 → 42.02 MB` (**`-24.07 MB / -36.4%`**), speed **`+28.6%`** (`1,018.2 → 791.4 ms`).
  - `card_attr_16m`: RSS `42.44 → 38.01 MB` (**`-4.43 MB / -10.4%`**), speed `-12.6%` (`896.5 → 1,026.1 ms`).
  - `attr_storm_16m`: RSS `40.60 → 36.79 MB` (**`-3.80 MB / -9.4%`**), speed **`+21.0%`** (`767.5 → 634.3 ms`).
  - `misnested_txt_16m`: RSS `34.28 → 34.28 MB` (`+0.00 MB`), speed **`+22.7%`** (`331.3 → 270.1 ms`).
  - `misnested_fmt_16m`: RSS `41.92 → 41.96 MB` (`+0.04 MB`), speed **`+2.2%`** (`478.0 → 467.8 ms`).
  - `deep_nest_16m` (`5.25 MiB` / `5,500,046 B`, 500k nested `<div>` pairs): RSS `12.80 → 12.75 MB` (`-0.04 MB`), speed `-1.8%` (`89.5 → 91.1 ms`).
- **Linear `O(N)` prose scaling (`1 MiB` → `32 MiB`, `blood 0.0.30`, `taskset -c 0`, `plain`):** `102.7 → 297.1 → 871.7 → 1,482.1 ms` (`9.7 → 13.5 → 18.4 → 21.6 MiB/s`), Peak RSS `6.16 → 14.05 → 50.42 → 97.02 MB`.
- **Stripped binary size (`sh_runner.main`, x86_64 on `blood 0.0.30`):** **`687.2 KiB`** (`703,688 B`, `+22.6 KiB` / `+23,184 B` vs `v0.5.0`'s `680,504 B`).

## Public API Reference

- `extract_html(raw_html: str) -> HtmlResult` / `extract_html_with(raw_html: str, opts: ExtractOptions) -> HtmlResult`
- `extract_plain_text(raw_html: str) -> str` / `extract_plain_text_with(...)` / `extract_plain_text_detailed(...) -> PlainTextResult`
- Option constructors: `default_extract_options()`, `extract_options_for_markdown()`, `extract_options_with_comments()` (`ExtractOptions.include_comments: bool`)
- Low-level: `parse_html_dom`, `parse_html_dom_with`, `select_main_content`, `html_node_tag`, `html_get_attr`, `html_has_attr`, `is_pruned_element`, `decode_html_entities`
- Types (`@derive(std.Json)`): `PlainTextResult`, `HtmlResult`, `HtmlTable`, `HtmlLink`, `HtmlMeta`, plus `ExtractOptions`, `TruncationReason`, `HtmlDom`.

## Capabilities, Memory & Operational Guardrails

- **`caps: []`**, zero `unsafe`, zero FFI, zero third-party packages.
- SpanDom keeps tested `~16 MiB` adversarial inputs to `34.28–62.92 MB` Peak RSS (`misnested_txt_16m`, `attr_storm_16m`, `card_attr_16m`, `misnested_fmt_16m`, `colspan_rows_16m`, `colspan_cells_16m`; plus `12.75 MB` on `5.25 MiB` `deep_nest_16m`), but multi-tenant services should still set explicit `ExtractOptions { max_input_bytes, max_nodes, .. }`.
- `elapsed_us` stays `0` inside `extract_html` so callers never have to grant `.Clock`.

## Known Limitations (`v0.6.0`)

- Static/SSR HTML input only (no JS execution); UTF-8 input expected.
- **Binary size & single-core speed trade-offs vs `v0.5.0`:** Stripped x86_64 `sh_runner.main` grows by `+23,184 B` (`+22.6 KiB`) to **`687.2 KiB`** (`703,688 B`). In `N=9` interleaved single-core timing (`blood 0.0.30`, `taskset -c 0`, measured under host loadavg `31.87`), `sh_181` (`plain +10.3%`, `markdown +1.5%`, `plain_comments +23.8%`), `blind68` (`plain +2.1%`, `markdown +19.9%`, `plain_comments +23.9%`), and `dragnet` `markdown` (`+6.1%`) improve, `cetd700` `plain` holds flat (`+0.0%`), while `cetd700` `markdown` (`-6.8%`), `dragnet` `plain` (`-4.3%`), `cetd700` `plain_comments` (`-0.3%`), `dragnet` `plain_comments` (`-13.2%`, from per-node comment-widget chrome stripping inside `F_COMMENT_BOX`), `card_attr_16m` (`-12.6%` speed for `-4.43 MB` RSS), and `deep_nest_16m` (`-1.8%` speed, `-0.04 MB` RSS) show regressions.
- **`cleaneval` default mode (`-0.14 pt`):** Default `plain` moves `0.9095 → 0.9081` (`4/5/729`; md `0.9104 → 0.9090`) because 4 verified user-comment threads are pruned in default mode (preserved when opting into `+comments`: `0.9143` plain / `0.9152` md) plus 1 minor `-0.3 pt` sidebar diff on a `30 KB` page.
- **`dragnet` default `markdown` (`-0.02 pt`):** Default `plain` holds `0.8438 → 0.8438` (`94/34/1251`, `emp 2 → 1`), while `markdown` moves `0.8461 → 0.8459` (`-0.02 pt`, `99/38/1242`).
- **`blind68` silver reference:** `blind68` (`68` pages, `20.40 MiB`) is a frozen modern-web holdout evaluated post-hoc against a `trafilatura 2.4.0` silver reference (not human ground truth).
- **Static matcher tokens:** Boilerplate and comment matcher tables include static legacy CMS, third-party CMP/ad/comment widget, and platform CSS tokens (zero publisher or benchmark domain URL rules; only generic social/author-profile URL patterns).
- Opt-in `include_comments` relies primarily on unobfuscated DOM comment class/id tokens.
- Verified with **`20,000` 4-mode fuzz executions** (`5,000` docs × `3.11 MB` per mode, seed `20270102`, `plain`, `plain_comments`, `markdown`, `markdown_comments` with embedded NULs, malformed UTF-8, unclosed tables, and deep nesting: `0` crashes, `0` NUL leaks, `0` NBSP leaks, `0` danger leaks, `100%` bit-exact).
- Built and verified with Blood `0.0.30` (`135/135` `--release` tests passing, `0` lint findings).

## Reproducing Verification & Benchmarks

```sh
blood load . && blood check --all-errors && blood lint && blood test --release
python3 bench/run_benchmark.py --fetch --html-dir ./bench_pages --iters 5
```

## License

[MIT License](LICENSE) © 2026 tedin7.
