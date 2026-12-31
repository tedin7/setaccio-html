# `setaccio_html` v0.2.0 — Cross-Language Scientific Benchmark Report

This report documents the empirical evaluation of **`setaccio_html` v0.2.0** (Pure Blood `0.0.28 #de7e0ab5`, MIT, `caps: []`, zero `unsafe`, zero FFI, zero external deps, zero ML, **`444.7 KiB` / `455,416` bytes** stripped release binary) across **7 accuracy corpora (`3,205` total benchmark pages)**, **20 live modern web pages**, **linear scaling up to `50 MB` and `100k` nesting**, and **adversarial fuzzing**.

---

## 1. Environment, Baselines & Statistical Protocol

- **Pinned x86_64 VM Host:** Linux x86_64 QEMU VM, every run pinned to core 0 (`taskset -c 0`), isolated per-run subprocess Peak RSS via `/usr/bin/time -v`. Throughput is computed from in-process extraction wall-clock time over raw input HTML bytes (excluding CLI startup and output JSON serialization via discard mode). All 7 accuracy corpora and `live_20` use **`N >= 5` runs** (median + IQR).
- **Bare-Metal ARM64 Host:** Linux `aarch64`, `N = 5` runs with `/usr/bin/time -v` Peak RSS and IQR on the repaired 20-page live corpus (`5.806 MiB`).
- **Exact Baseline Versions & Stripped Binary Sizes:**
  - `setaccio_html v0.2.0` (`blood 0.0.28 #de7e0ab5`, `--release`, stripped): **`444.7 KiB`** (`455,416` B)
  - `dom_smoothie 0.14.0` (Rust LTO + strip, native `article.text_content`): **`2.16 MB`**
  - `rs-trafilatura 0.2.2` (git `#2a4f56ee`, Rust LTO + strip): **`5.35 MB`**
  - `go-trafilatura` (`v1.12.3-0.20250515093937-ae7ea0621e7c`, Go `1.25.0`, `-s -w`): **`13.12 MB`**
  - `py-trafilatura 2.4.0` (Python `3.14.8` on x86_64 VM / Python `3.13` on bare-metal `aarch64`)
- **Work-Scope Disclosure:** `setaccio_plain` extracts body prose directly without metadata, JSON-LD, or full-DOM serialization, and omits `<h1>`, `<figcaption>`, and non-prose `<header>` in `v0.2.0`. `dom_smoothie` and `rs-trafilatura` always build a full HTML5 DOM and extract metadata. `go-trafilatura` and `py-trafilatura` `default` additionally run fallback, metadata, and comment passes; `matched_fast` disables fallback, comments, and metadata (`EnableFallback:false, ExcludeComments:true` / `fast=True, include_comments=False, with_metadata=False`) for closer scope parity.
- **Exact Statistical Protocol:** Every accuracy score uses the official ScrapingHub 4-shingle corpus macro-P/R harmonic mean estimand (`F1 = 2 * mean(P) * mean(R) / (mean(P) + mean(R))`). `diff`, 2-sided paired permutation (`p_perm`, `2,000–5,000` permutations), and paired bootstrap `CI95` (`4,000–10,000` resamples) are computed on the **exact same estimand**. **Holm-Bonferroni** adjusted p-values (`p_holm`) are computed per `(corpus, mode)` family (`m = 6` rivals). No equivalence is claimed when `CI95` spans `0`.

---

## 2. ScrapingHub Holdout (`sh_holdout_91`), Domain-Disjoint Subset & CSS Obfuscation

Development tuning used only `sh_dev_90` (`setaccio_plain F1 = 0.9749`, `setaccio_markdown F1 = 0.9613`).

### `sh_holdout_91` (`N = 91`, `N = 10` fast / `N = 5` slow runs)

| Engine | F1 | P | R | Exact | Empty | p10 / p50 | Leaks | Throughput (IQR) | Peak RSS | `diff` vs `sp` [`CI95`], `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`setaccio_plain`** | **`0.9524`** | `0.9267` | `0.9796` | **`0.3077`** | `0` | **`0.888 / 0.989`** | `0` | **`130.12 MiB/s`** (`7.29`) | **`6.4 MB`** | baseline |
| **`setaccio_markdown`** | `0.9412` | `0.9058` | `0.9795` | `0.2747` | `0` | `0.872 / 0.982` | `0` | `111.69 MiB/s` (`7.82`) | `6.9 MB` | — |
| `dom_smoothie` | `0.9421` | `0.9047` | `0.9828` | `0.1648` | `0` | `0.854 / 0.969` | `0` | `31.85 MiB/s` (`3.04`) | `9.7 MB` | `+0.0103 [-0.0101, +0.0269]`, `1.000` |
| `rs-trafilatura` | `0.9522` | `0.9183` | `0.9888` | `0.2527` | `0` | `0.869 / 0.985` | `0` | `6.89 MiB/s` (`0.54`) | `19.9 MB` | `+0.0002 [-0.0221, +0.0224]`, `1.000` |
| `go_default` | `0.9517` | `0.9307` | `0.9737` | `0.2747` | `0` | `0.875 / 0.985` | `0` | `4.40 MiB/s` (`0.07`) | `108.3 MB` | `+0.0007 [-0.0194, +0.0202]`, `1.000` |
| `go_matched_fast` | **`0.9623`** | `0.9408` | `0.9847` | `0.2747` | `0` | `0.886 / 0.985` | `0` | `7.07 MiB/s` (`0.12`) | `104.7 MB` | `-0.0099 [-0.0400, +0.0126]`, `1.000` |
| `py_default` | `0.9496` | `0.9176` | `0.9839` | `0.2198` | `0` | `0.864 / 0.983` | `0` | `6.24 MiB/s` (`0.78`) | `57.2 MB` | `+0.0028 [-0.0173, +0.0227]`, `1.000` |
| `py_matched_fast` | `0.9613` | `0.9397` | `0.9839` | `0.2857` | `0` | `0.886 / 0.986` | `0` | `8.51 MiB/s` (`0.41`) | `55.9 MB` | `-0.0089 [-0.0391, +0.0142]`, `1.000` |

- **Domain-Disjoint Holdout Subset (`N = 68` of 91 pages with zero domain overlap against `sh_dev_90`):** `setaccio_plain = 0.9465`, `setaccio_markdown = 0.9364`, `dom_smoothie = 0.9386`, `rs-trafilatura = 0.9557`, `go_default = 0.9489`, `go_fast = 0.9630`, `py_default = 0.9501`, `py_fast = 0.9620`.
- **Non-ASCII Holdout Subset (`N = 8` of 91 pages):** `setaccio_plain = 0.8286`, `setaccio_markdown = 0.8259` vs `dom_smoothie = 0.9163`, `rs = 0.9098`, `go_default = 0.9213`, `go_fast = 0.9243`, `py_default = 0.9183`, `py_fast = 0.9243` (disclosed ~9-point deficit tracked for `v0.3.0`; the 1 CJK page scored `1.000`).
- **Markdown Diagnostic on `sh_holdout_91`:** Stripping Markdown syntax leaves `setaccio_markdown` unchanged (`0.9412 -> 0.9408`); removing `# H1` raises F1 to `0.9432` (vs `py-trafilatura(output_format="markdown")` raw `0.9470`, Exact `0.2088`). Inspecting the top-5 `sp` vs `sm` gap pages confirms `5/5` contain `<header>` and `4/5` contain `<figure>/<figcaption>`, which `extract_html` intentionally keeps and `extract_plain_text` skips.

### Total CSS Obfuscation Stress Test (`sh_hold91_css_obfuscated`, all `class`/`id` MD5-hashed, `N = 5` runs)

| Engine | F1 | P | R | Leaks | Throughput (IQR) | Peak RSS | `diff` vs `sp` [`CI95`], `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---|
| **`setaccio_plain`** | `0.9300` | `0.8866` | `0.9779` | `0` | **`104.70 MiB/s`** (`10.87`) | **`5.1 MB`** | baseline |
| **`setaccio_markdown`** | `0.9155` | `0.8609` | `0.9776` | `0` | `99.39 MiB/s` (`9.28`) | `5.0 MB` | — |
| `dom_smoothie` | `0.9100` | `0.8731` | `0.9502` | `0` | `22.42 MiB/s` (`1.25`) | `9.0 MB` | `+0.0200 [-0.0092, +0.0546]`, `1.000` |
| `rs-trafilatura` | `0.8777` | `0.7944` | `0.9805` | `0` | `4.97 MiB/s` (`0.56`) | `16.6 MB` | **`+0.0523 [+0.0235, +0.0862]`, `0.0012`** |
| `go_default` | `0.9157` | `0.8763` | `0.9588` | `0` | `2.64 MiB/s` (`0.09`) | `107.1 MB` | `+0.0143 [-0.0101, +0.0405]`, `1.000` |
| `go_matched_fast` | `0.9132` | `0.8717` | `0.9589` | `1` | `5.43 MiB/s` (`0.41`) | `98.3 MB` | `+0.0168 [-0.0199, +0.0552]`, `1.000` |
| `py_default` | `0.9345` | `0.8911` | `0.9824` | `0` | `3.98 MiB/s` (`0.46`) | `55.5 MB` | `-0.0045 [-0.0228, +0.0112]`, `1.000` |
| `py_matched_fast` | **`0.9393`** | `0.9003` | `0.9820` | `0` | `6.11 MiB/s` (`0.32`) | `53.2 MB` | `-0.0093 [-0.0393, +0.0140]`, `1.000` |

---

## 3. External WCXB Evaluation (3 Untouched Blind Corpora + Readability + Post-Hoc L3S-GN1)

The first three corpora (`2,297` pages) were evaluated **one-shot on frozen `v0.2.0` (`5249440`) with zero subsequent parser/heuristic changes**. All timings use `N = 5` runs (`taskset -c 0`).

### A. Untouched Blind: `google-trends-2017` (`N = 180`)

| Engine | F1 | P | R | Empty | p10 / p50 | Leaks | Throughput (IQR) | Peak RSS | `sp` `diff` [`CI95`], `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`setaccio_plain`** | `0.8417` | `0.8563` | `0.8275` | `0` | `0.401 / 0.928` | `0` | **`97.05 MiB/s`** (`11.42`) | **`12.9 MB`** | baseline |
| **`setaccio_markdown`** | `0.8339` | `0.8376` | `0.8303` | `0` | `0.375 / 0.929` | `1`* | `95.89 MiB/s` (`10.22`) | `12.6 MB` | — |
| `dom_smoothie` | `0.7906` | `0.8059` | `0.7758` | `0` | `0.229 / 0.889` | `0` | `28.35 MiB/s` (`2.70`) | `19.4 MB` | **`+0.0511 [+0.0173, +0.0864]`, `0.0216`** |
| `rs-trafilatura` | `0.8420` | `0.8463` | `0.8377` | `0` | `0.429 / 0.928` | `1` | `6.06 MiB/s` (`0.12`) | `44.0 MB` | `-0.0003 [-0.0278, +0.0275]`, `1.000` |
| `go_default` | `0.8293` | `0.8327` | `0.8259` | `0` | `0.302 / 0.926` | `4` | `4.90 MiB/s` (`0.22`) | `124.8 MB` | `+0.0124 [-0.0135, +0.0393]`, `1.000` |
| `go_matched_fast` | `0.8305` | `0.8621` | `0.8012` | `0` | `0.302 / 0.926` | `2` | `7.91 MiB/s` (`0.42`) | `118.5 MB` | `+0.0112 [-0.0194, +0.0409]`, `1.000` |
| `py_default` | `0.8407` | `0.8522` | `0.8295` | `0` | `0.439 / 0.928` | `0` | `4.39 MiB/s` (`0.12`) | `81.5 MB` | `+0.0010 [-0.0249, +0.0261]`, `1.000` |
| `py_matched_fast` | **`0.8466`** | `0.8836` | `0.8127` | `0` | `0.388 / 0.931` | `0` | `5.53 MiB/s` (`0.17`) | `81.5 MB` | `-0.0050 [-0.0338, +0.0235]`, `1.000` |

*Known tail failure mode:* `4` pages (`1060054fcc`, `98aa28b0d5`, `61f3c2b35f`, `ac99cf70dd`) suffered a repeated `~22.7 KB` boilerplate-hijack failure (tracked for `v0.3.0`).

### B. Untouched Blind: `cleaneval` (`N = 738`)

| Engine | F1 | P | R | Empty | p10 / p50 | Leaks | Throughput (IQR) | Peak RSS | `sp` `diff` [`CI95`], `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **`setaccio_plain`** | **`0.8957`** | `0.8717` | `0.9211` | `1` | **`0.666 / 0.960`** | `2`* | **`44.23 MiB/s`** (`2.67`) | **`4.8 MB`** | baseline |
| **`setaccio_markdown`** | `0.8723` | `0.8273` | `0.9225` | `1` | `0.572 / 0.950` | `2`* | `33.67 MiB/s` (`4.37`) | `7.2 MB` | trails `ds` (`-0.0177`, `p_holm=0.016`) |
| `dom_smoothie` | `0.8900` | `0.8908` | `0.8893` | `0` | `0.640 / 0.962` | `2`* | `8.02 MiB/s` (`0.63`) | `8.1 MB` | `+0.0057 [-0.0053, +0.0168]`, `0.317` |
| `rs-trafilatura` | `0.7975` | `0.7123` | `0.9059` | `0` | `0.218 / 0.884` | `3` | `1.90 MiB/s` (`0.10`) | `17.3 MB` | **`+0.0982 [+0.0808, +0.1151]`, `0.002`** |
| `go_default` | `0.8770` | `0.8842` | `0.8701` | `0` | `0.644 / 0.945` | `3` | `0.70 MiB/s` (`0.03`) | `109.2 MB` | **`+0.0187 [+0.0074, +0.0299]`, `0.002`** |
| `go_matched_fast` | `0.7578` | `0.7982` | `0.7213` | `0` | `0.052 / 0.871` | `24` | `1.64 MiB/s` (`0.09`) | `100.5 MB` | **`+0.1379 [+0.1178, +0.1580]`, `0.002`** |
| `py_default` | `0.8799` | `0.8742` | `0.8858` | `12` | `0.639 / 0.944` | `2`* | `1.30 MiB/s` (`0.05`) | `54.1 MB` | **`+0.0158 [+0.0045, +0.0265]`, `0.0107`** |
| `py_matched_fast` | `0.8460` | `0.8571` | `0.8351` | `13` | `0.423 / 0.928` | `3` | `1.88 MiB/s` (`0.08`) | `49.9 MB` | **`+0.0498 [+0.0352, +0.0638]`, `0.002`** |

- *Non-ASCII multilingual subset (`N = 16`):* `setaccio_plain = 0.9293` (#1), `py_default = 0.9077`, `dom_smoothie = 0.8987`, `go_default = 0.8951`, `setaccio_markdown = 0.8660`.
- *Known tail failure mode:* `3` large documents (`1ea9731683`, `395e729519`, `3ee20d6b2c`) silently collapsed to `6` characters (`F1 = 0.0`, bypassing `emp`) and `1` page returned empty (tracked for `v0.3.0`).

### C. Untouched Blind: `dragnet` (`N = 1,379`)

| Engine | F1 | P | R | Empty | p10 / p50 | Leaks | Throughput (IQR) | Peak RSS | `sp` `diff` [`CI95`], `p_holm` | `sm` `diff`, `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **`setaccio_plain`** | `0.8537` | `0.8954` | `0.8157` | `1` | `0.447 / 0.930` | `6`* | **`49.94 MiB/s`** (`3.16`) | **`13.3 MB`** | baseline | — |
| **`setaccio_markdown`** | `0.8561` | `0.8935` | `0.8217` | `1` | `0.451 / 0.930` | `6`* | `45.31 MiB/s` (`7.07`) | `13.1 MB` | — | baseline |
| `dom_smoothie` | `0.8442` | `0.9027` | `0.7927` | `0` | `0.391 / 0.929` | `1` | `15.39 MiB/s` (`1.04`) | `22.5 MB` | `+0.0095 [+0.0006,+0.0185]`, `0.075` | **`+0.0120`, `0.024`** |
| `rs-trafilatura` | `0.8240` | `0.8471` | `0.8022` | `0` | `0.340 / 0.906` | `2` | `2.72 MiB/s` (`0.11`) | `26.4 MB` | **`+0.0296 [+0.0191,+0.0407]`, `0.003`** | **`+0.0321`, `0.003`** |
| `go_default` | `0.8652` | `0.9105` | `0.8241` | `0` | `0.471 / 0.937` | `1` | `1.79 MiB/s` (`0.06`) | `172.0 MB` | **`-0.0115 [-0.0192,-0.0030]`, `0.030`** | **`-0.0090`, `0.044`** |
| `go_matched_fast` | `0.8559` | `0.9094` | `0.8084` | `0` | `0.412 / 0.935` | `6` | `2.88 MiB/s` (`0.07`) | `172.8 MB` | `-0.0022 [-0.0111,+0.0070]`, `0.597` | `+0.0002`, `0.961` |
| `py_default` | **`0.8972`** | `0.9002` | `0.8941` | `0` | **`0.703 / 0.953`** | `1` | `1.92 MiB/s` (`0.07`) | `82.7 MB` | **`-0.0435 [-0.0519,-0.0351]`, `0.003`** | **`-0.0410`, `0.003`** |
| `py_matched_fast` | `0.8414` | `0.9233` | `0.7729` | `0` | `0.330 / 0.936` | `2` | `3.20 MiB/s` (`0.21`) | `58.3 MB` | `+0.0123 [+0.0018,+0.0222]`, `0.060` | **`+0.0147`, `0.020`** |

### D. `readability` (`N = 115`) & Post-Hoc `l3s-gn1` (`N = 621`)

- **`readability` (`N = 115`, `N = 5` runs; Mozilla Readability test suite):** `dom_smoothie` leads at **`0.9966`** (`22.6 MiB/s`, `17.5 MB`); `setaccio_markdown` scores **`0.9622`** (`85.6 MiB/s`, `12.4 MB` — significantly beating `rs-trafilatura 0.9284`, `go_fast 0.9287`, `py_default 0.9346`, `py_fast 0.9364`, `p_holm <= 0.0304`); `setaccio_plain` scores `0.9534` (`96.2 MiB/s`, `11.5 MB`).
- **Post-hoc `l3s-gn1` (`N = 621`, `N = 5` runs):** Relabeled post-hoc after inspecting `65/621` initial empties (`F1 = 0.8420`) and adding WHATWG omitted-`</head>` auto-close (`0/621` empties, **`F1 = 0.8860`** @ `53.6 MiB/s` / `5.0 MB` RSS; `setaccio_markdown = 0.8759` @ `49.9 MiB/s`). Significantly beats `rs-trafilatura` (`0.8139`) and `go_fast` (`0.8101`, `p_holm = 0.002`), while trailing `dom_smoothie` (`0.9273`, `p_holm = 0.002`) and `go_default` (`0.9056`, `p_holm = 0.011`).

---

## 4. Deterministic Leak Detector Audit

All 8 engines were scanned on every corpus using four deterministic regexes:
1. **`danger_tag`**: `<(?:script|style|noscript|iframe|img|svg|meta|link|object|embed)\b[^>]*>`
2. **`struct_tag`**: `</?(?:div|span|p|table|tr|td|th|ul|li|header|footer|nav|section|article|aside|form|input|button)\b[^>]*>`
3. **`css_js`**: `@media\s*\(...\)\s*\{`, `document\.getElementById\(`, `window\.addEventListener\(`, or inline CSS `{...display:|background-color:|font-size:...}`
4. **`hydration`**: `__NEXT_DATA__`, `window.__INITIAL_STATE__`, or `"@context":"https?://schema.org"`

**Verified audit of every non-zero hit for `setaccio_html`:**
- **`sh_hold91`, `sh_obf91`, `l3s-gn1`, `gt2017` (`plain`):** **`0` hits** across all 4 categories.
- **`gt2017` (`markdown`, `1/180`):** page `e4d6e138425a9a28` retains NPR's visible "Embed" audio-player copy-paste widget text (`<iframe src="https://www.npr.org/player/embed/...">`), omitted by `extract_plain_text`.
- **`dragnet` (`6/1,379`):** all 6 hits (`24d26dac`, `5f429a42`, `81e99ab7`, `b058146c`, `b2875fec`, `cbdc651c`) are decoded `&lt;ul&gt;` comment-form allowed-HTML instructions (`<i> • <strong> • <ul> <ol> <li>`) on Schneier blog posts (`0` unstripped raw HTML tags, `0` danger/CSS/JS/hydration; `ds`/`go`/`py` stripped that comment footer on 5 of 6 posts).
- **`readability` (`2/115`), `cleaneval` (`2/738`), `live20` (`2/20`):** identical across all 8 engines — genuine HTML/CSS/PHP documentation code examples (`5593c6b7`, `f6a1c98f`, `0ecaa01d`, `4332b72b`, `tailwindcss`, `pharos_report_rust_lang`).

---

## 5. Live-Web 20-Page Corpus (`live_20`, `5.806 MiB`, `N = 5`)

Replaces `pypi_requests` (Fastly JS bot-stub) with `docs_rs_serde` (`https://docs.rs/serde/latest/serde/`).

### Bare-Metal Linux `aarch64` (`N = 5`) vs Pinned x86_64 QEMU VM (`N = 5`)

| Engine | Bare-Metal `aarch64` `MiB/s` (IQR) | `aarch64` Peak RSS | x86_64 VM `MiB/s` (IQR) | x86_64 VM Peak RSS |
|---|---:|---:|---:|---:|
| **`setaccio_plain`** | **`91.81 MiB/s`** (`13.24`) | **`16.62 MB`** | **`48.83 MiB/s`** (`8.89`) | **`17.24 MB`** |
| **`setaccio_markdown`** | **`81.57 MiB/s`** (`15.66`) | **`16.50 MB`** | **`47.32 MiB/s`** (`7.35`) | **`17.35 MB`** |
| `dom_smoothie 0.14.0` | `26.37 MiB/s` (`2.00`) | `28.55 MB` | `16.60 MiB/s` (`0.91`) | `24.69 MB` |
| `rs-trafilatura 0.2.2` | — | — | `3.66 MiB/s` (`0.13`) | `35.90 MB` |
| `go-trafilatura` `matched_fast` | — | — | `3.90 MiB/s` (`0.62`) | `122.44 MB` |
| `go-trafilatura` `default` | — | — | `1.41 MiB/s` (`0.10`) | `132.32 MB` |
| `py-trafilatura` `matched_fast` | `6.84 MiB/s` (`0.60`) | `75.32 MB` | `3.32 MiB/s` (`0.35`) | `76.26 MB` |
| `py-trafilatura` `default` | `4.92 MiB/s` (`0.24`) | `93.28 MB` | `2.23 MiB/s` (`0.11`) | `94.20 MB` |

Isolated `sqlite_syntax` (`2.04 MB` HTML) Peak RSS: **`17.34 MB`**. Manual page audits confirm `wiki_tables_gdp` retains `10/10` top countries in both `plain` and `markdown`, `stripe_pricing` extracts genuine product/plan headings (`8.6 KB`, matching `rs-trafilatura 8.4 KB`), and `svelte_dev` (`715 B`) cleanly matches `py-trafilatura` (`850 B`).

---

## 6. Linear O(N) Scaling (`100 KB → 50 MB`) & Adversarial Fuzzing

### Dense-Card Scaling (`N = 5` runs for `setaccio`; `N = 3` for `ds@1MB`, `N = 1` for slower baselines)

| Workload | `setaccio_plain` `MiB/s` (IQR) / RSS | `setaccio_markdown` `MiB/s` (IQR) / RSS | `dom_smoothie` `MiB/s` / RSS | `rs-traf` `MiB/s` / RSS | `py_default` `MiB/s` / RSS | `go_default` `MiB/s` / RSS |
|---|---:|---:|---:|---:|---:|---:|
| `card_100kb` | `12.11` (`0.68`) / `3.7 MB` | `12.34` (`0.60`) / `3.8 MB` | — | — | — | — |
| `card_1mb` | `10.18` (`1.31`) / **`20.9 MB`** | `9.08` (`0.50`) / `20.9 MB` | `2.60` / `29.3 MB` | `1.29` / `43.1 MB` | `0.33` / `87.2 MB` | `0.29` / `237.5 MB` |
| `card_10mb` | `9.60` (`0.70`) / **`192.5 MB`** | `8.03` (`0.56`) / `192.5 MB` | `2.32` / `260.3 MB` | `1.24` / `366.9 MB` | `0.20` / `527.8 MB` | `0.10` / **`5,292.8 MB`** |
| `card_25mb` | `8.51` (`1.13`) / `473.8 MB` | `7.90` (`0.91`) / `474.0 MB` | — | — | — | — |
| `card_50mb` | **`8.75`** (`0.58`) / **`945.6 MB`** | **`7.62`** (`0.63`) / `946.6 MB` | `1.91` / `1,298.2 MB` | — | — | — |

- Both `FIRST_CARD_SENTINEL` and `LAST_CARD_SENTINEL` survive on every tier up to `50 MB`.
- **Deep Nesting (`nest_1k`, `nest_10k`, `nest_100k`, `N = 3`):** `nest_100k` (`1.05 MB`, 100,000 nested `<div>`s) runs at `19.08 MiB/s` (`plain`) / `17.51 MiB/s` (`markdown`), `25.5 MB` RSS, with `DEEP_SENTINEL_PAYLOAD` preserved (`kept = true`) in both modes.
- **Adversarial Fuzzing:**
  - **`1,003` pathological HTML cases** (incl. `adv_0000`: `110 KB` 10k-nested `<div>` bomb): `26.5 ms` total (`max = 5.75 ms`) plain, `27.2 ms` (`max = 5.64 ms`) markdown, `0` crashes.
  - **`100,000` native Blood mutated HTML cases** (`200,000` extractions across both APIs, `108.8 MB` total, `1,087 B` avg/case): completed in `2.67 s`, `max = 11.08 ms`, `1.86 MB` Peak RSS, **`0` crashes**, **`0` leaks** across `<noscript>`, `<script>`, `<style>`, `<iframe>`, and hydration probes.
