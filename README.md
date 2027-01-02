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

Zero neural networks, zero ML weights, zero external dependencies, zero `unsafe`, zero FFI, and **`caps: []`**. Compiles to a **`664.6 KiB` (x86_64, `blood 0.0.30`)** / **`662.5 KiB` (aarch64, `blood 0.0.28`)** stripped native benchmark binary designed for AI agents, crawlers, search indexing, and RAG pipelines.

> **Independent project notice:** Not part of Blood (`anomalyco/blood`). Built and benchmarked with AI assistance.

## Install

```sh
blood pkg add github:tedin7/setaccio-html@v0.5.0 --name setaccio_html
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

## Highlights (`v0.5.0`)

- **SpanDom Fixed-Slab Arena & 20B `SpanNode`:** Replaces heap-heavy per-node allocations with zero-copy slice spans, delivering **`+24.9%` to `+52.3%`** faster plain extraction and **`+44.4%` to `+61.6%`** faster materialized Markdown (`blood 0.0.30`, `taskset -c 0`, `N=7` interleaved), while slashing `16 MiB` adversarial Peak RSS by **`-58.7%` to `-89.1%`** (`34.2–67.1 MB`) with verified linear `O(N)` scaling to `32 MiB`.
- **Compact DAAC + 8-Bit Pilot PHF & Structural Precision:** Static Double-Array Aho-Corasick + 8-bit pilot PHF matchers pair with a Merkle card-schema recirculation sieve, a 5-signal trailing author-bio discriminator, and Q3 UTF-8 SNEU + media-discounted `T_eff` scoring (`dragnet_content` `+2.13 pt` / macro `+3.20 pt`, `cetd700_na50c` `+2.46 pt`, `gt2017` `+1.80 pt`, `l3s621` `+1.54 pt`, `sh_obf91` `+0.89 pt`, `sh_hold91` `+0.75 pt`).
- **Opt-In Comment Threads (`include_comments`):** New `ExtractOptions.include_comments`, `extract_options_with_comments()`, and `extract_options_for_markdown()` keep default article extraction clean while lifting comment-inclusive corpora (`dragnet` `0.8997` plain / `0.9018` md, `cetd700` `0.9368` / `0.9382`, `cleaneval` `0.9076` / `0.9086`).
- **Bit-Exact Determinism & 4-Mode Fuzzing:** **`0 / 16,216`** determinism diffs across all 9 academic corpora + `blind68` × 4 modes on `blood 0.0.30` (`104/104` `--release` tests, `0` lint), plus **`20,000`** disjoint multi-size (`1–256 KiB`, `300.93 MB`) 4-mode fuzz cases with `0` crashes, `0` danger leaks, `0` NBSP leaks, and `0 / 4,000` determinism diffs.

## Benchmarks (`v0.4.0 → v0.5.0`)

Full methodology, paired `P`/`R`/`F1`/`p10`/`W/L/T` tables, and cross-language baselines live in [`bench/BENCHMARK.md`](bench/BENCHMARK.md). All `v0.5.0` accuracy and determinism numbers are verified on `blood 0.0.30` (`0 / 16,216` diffs across all 9 academic corpora + `blind68` × 4 modes).

| Corpus (`N`) | Plain `v0.4.0 → v0.5.0` F1 | Plain `Δ` (`W/L/T`) | Markdown `v0.5.0` F1 | `+comments` (`plain / md`) |
|---|---:|---:|---:|---:|
| `sh_hold91` (`91`) | `0.9627 → 0.9702` | **`+0.75 pt`** (`12/1/78`) | `0.9585` | `0.9584 / 0.9466` |
| `sh_obf91` (`91`) | `0.9410 → 0.9499` | **`+0.89 pt`** (`24/3/64`) | `0.9356` | `0.9499 / 0.9356` |
| `gt2017` (`180`) | `0.8505 → 0.8685` | **`+1.80 pt`** (`21/13/146`) | `0.8600` | `0.8569 / 0.8486` |
| `l3s621` (`621`) | `0.9016 → 0.9170` | **`+1.54 pt`** (`184/53/384`) | `0.9182` | `0.9082 / 0.9092` |
| `cetd700` (`700`) | `0.9115 → 0.9175` | **`+0.60 pt`** (`126/61/513`) | `0.9187` | **`0.9368 / 0.9382`** |
| `cetd700_na50c` (`132`, non-ASCII) | `0.8919 → 0.9165` | **`+2.46 pt`** | — | — |
| `read115` (`115`) | `0.9528 → 0.9550` | **`+0.22 pt`** (`7/7/101`) | `0.9634` | `0.9475 / 0.9545` |
| `cleanportaleval` (`71`) | `0.9474 → 0.9447` | `-0.27 pt` (`4/5/62`) | `0.9481` | `0.9122 / 0.9156` |
| `cleaneval` (`738`) | `0.9044 → 0.9037` | `-0.07 pt` (`237/117/384`) | `0.9047` | **`0.9076 / 0.9086`** |
| `dragnet_content` (`1,379`, content-only GT) | `0.8760 → 0.8973` | **`+2.13 pt`** (`222/96/1061`, macro `+3.20 pt`) | `0.9000` | `0.8327 / 0.8353` |
| `dragnet` (`1,379`, content+comments GT) | `0.8582 → 0.8404` | `-1.78 pt` (comments pruned by default) | `0.8433` | **`0.8997 / 0.9018`** |

- **Single-core x86_64 throughput (`blood 0.0.30`, `taskset -c 0`, `N=7` interleaved):** **`+24.9%` to `+52.3%`** faster plain (`sh_hold91` **`105.91 MiB/s`**, `cetd700` **`60.78 MiB/s`**, `blind68` **`56.73 MiB/s`**, `dragnet` **`55.86 MiB/s`**) and **`+44.4%` to `+61.6%`** faster materialized Markdown (`sh_hold91` **`100.15 MiB/s`**, `cetd700` **`60.30 MiB/s`**, `blind68` **`56.26 MiB/s`**, `dragnet` **`52.44 MiB/s`**).
- **ARM64 userspace Linux (`live_20`, `N=5` interleaved, `blood 0.0.28`):** **`90.96 MiB/s`** plain (`+52.5%`, `5.5 MB` Peak RSS) / **`79.08 MiB/s`** Markdown (`+52.1%`, `5.9 MB` Peak RSS).
- **16–32 MiB Peak RSS & linear `O(N)` scaling (`blood 0.0.30`):** 16 MiB Peak RSS slashed `-58.7%` to `-89.1%` (`deep_nest 34.5 MB`, `attr_storm 34.2 MB`, `misnested_fmt 34.2 MB`, `card_grid 43.0 MB`, `misnested_txt 47.8 MB`, `colspan_bomb 67.1 MB`); 32 MiB scaling verified linear (`colspan_bomb 16→32M = 1.91×`, `misnested_fmt 16→32M = 1.47×`).
- **Stripped binary size (`sh_runner.main`):** **`664.6 KiB`** (`680,504 B`, x86_64 on `blood 0.0.30`) / **`662.5 KiB`** (`678,408 B`, aarch64 on `blood 0.0.28`).

## Public API Reference

- `extract_html(raw_html: str) -> HtmlResult` / `extract_html_with(raw_html: str, opts: ExtractOptions) -> HtmlResult`
- `extract_plain_text(raw_html: str) -> str` / `extract_plain_text_with(...)` / `extract_plain_text_detailed(...) -> PlainTextResult`
- Option constructors: `default_extract_options()`, `extract_options_for_markdown()`, `extract_options_with_comments()` (`ExtractOptions.include_comments: bool`)
- Low-level: `parse_html_dom`, `parse_html_dom_with`, `select_main_content`, `html_node_tag`, `html_get_attr`, `html_has_attr`, `is_pruned_element`, `decode_html_entities`
- Types (`@derive(std.Json)`): `PlainTextResult`, `HtmlResult`, `HtmlTable`, `HtmlLink`, `HtmlMeta`, plus `ExtractOptions`, `TruncationReason`, `HtmlDom`.

## Capabilities, Memory & Operational Guardrails

- **`caps: []`**, zero `unsafe`, zero FFI, zero third-party packages.
- SpanDom keeps 16 MiB adversarial inputs to `34.2–67.1 MB` Peak RSS (`-58.7%` to `-89.1%` vs `v0.4.0`), but multi-tenant services should still set explicit `ExtractOptions { max_input_bytes, max_nodes, .. }`.
- `elapsed_us` stays `0` inside `extract_html` so callers never have to grant `.Clock`.

## Known Limitations (`v0.5.0`)

- Static/SSR HTML input only (no JS execution); UTF-8 input expected.
- Opt-in `md+cmt` (`include_comments: true` with Markdown) incurs **`-13.4%` to `-33.9%`** throughput overhead and up to **`+36.8%`** Peak RSS vs default Markdown; comment recovery relies primarily on unobfuscated DOM comment class/id tokens and can retain small comment-widget chrome shells on some publisher templates.
- Static boilerplate/comment matcher tables contain legacy CMS, third-party CMP/ad/comment widget, and platform CSS tokens (e.g., MediaWiki, GitHub, WordPress, Blogger, MailOnline CMP/ad classes, OneTrust, Cookiebot, Disqus, Coral, Outbrain, Taboola); there are zero publisher/benchmark domain URL rules (only generic social/author-profile URL patterns).
- Multi-size 4-mode fuzzing (`20,000` cases, `300.93 MB`) uses a structured template-combinatorial grammar over valid UTF-8 (omits the `4–8 KiB` band and checks 2-run determinism on `4,000/20,000` cases), rather than coverage-guided mutation over arbitrary raw bytes.
- `blind_modern_holdout` (`68` pages, `20.40 MiB`) was frozen prior to `v0.5.0` extraction changes but evaluated post-hoc against a `trafilatura 2.4.0` silver reference (not human ground truth; plain macro-F1 `0.8690 → 0.8807`, 95% bootstrap CI `[-0.0039, +0.0336]`, spans zero).
- Built and verified with Blood `0.0.30` (`104/104` `--release` tests passing, `0` lint findings).

## Reproducing Verification & Benchmarks

```sh
blood load . && blood check --all-errors && blood lint && blood test --release
python3 bench/run_benchmark.py --fetch --html-dir ./bench_pages --iters 5
```

## License

[MIT License](LICENSE) © 2026 tedin7.
