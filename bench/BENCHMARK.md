# `setaccio_html` v0.3.0 — Cross-Language Scientific Benchmark Report

This report documents the empirical evaluation of **`setaccio_html` v0.3.0** (frozen code commit `9dc64b2`, Pure Blood `0.0.28 #de7e0ab5` pre-alpha, MIT, `caps: []`, zero `unsafe`, zero FFI, zero external deps, zero ML, **`464.4 KiB` / `475,576` bytes** stripped x86_64 release binary, SHA-256 `ec4ba7763e4153e231c8a2f40343c686d35b926928241512537f7ff85d0bfce2`) across **9 accuracy corpora (`3,976` total benchmark pages, including 2 brand-new untouched `v0.3.0` blind WCXB corpora totaling `771` pages)**, **20 live modern web pages**, **paired `v0.2.0 → v0.3.0` linear scaling up to `50 MB` and `100k` nesting**, **adversarial fuzzing (`100,000` + `1,003` cases)**, and **public API / `attrs_pool` / XSS boundary checks**.

---

## 1. Environment, Baselines & Statistical Protocol

- **Pinned x86_64 VM Host:** Linux `6.12.111+deb13-amd64` (`glibc 2.41`), QEMU Virtual CPU (`16` vCPUs, `31.3 GB` RAM), every run pinned to core 0 (`taskset -c 0`), isolated per-run subprocess Peak RSS via `/usr/bin/time -v`. Throughput is computed from in-process extraction wall-clock time over raw input HTML bytes (excluding CLI startup and output JSON serialization via discard mode). All 9 accuracy corpora and `live_20` use **`N >= 5` runs** (`N = 10` on `sh_hold91`), reporting median + IQR.
- **Bare-Metal ARM64 Host:** Linux `6.17.0` `aarch64` (`glibc 2.41`, `15.1 GB` RAM), `N = 5` runs with `/usr/bin/time -v` Peak RSS and IQR on `live_20` (`5.806 MiB`), measured both in 1× streaming mode (directly comparable to `v0.2.0` and rivals) and in a 25× preloaded low-jitter loop (`> 1.1 s` runtime, relative IQR `1.6%–3.3%`).
- **Exact Baseline Versions, Stripped Binary Sizes & CLI Invocation Flags:**
  - `setaccio_html v0.3.0` (`blood 0.0.28 #de7e0ab5`, `--release`, stripped x86_64): **`464.4 KiB`** (`475,576` B)
  - `dom_smoothie 0.14.0` (Rust LTO + strip, native `article.text_content`): **`2.16 MB`**
  - `rs-trafilatura 0.2.2` (git `#2a4f56ee`, Rust LTO + strip, default `extract`): **`5.35 MB`**
  - `go-trafilatura` (`v1.12.3-0.20250515093937-ae7ea0621e7c`, Go `1.25.0`, `-s -w`): **`13.12 MB`** (`default`: `EnableFallback=true, ExcludeComments=false, metadata=on`; `matched_fast`: `EnableFallback=false, ExcludeComments=true, metadata=off`)
  - `py-trafilatura 2.4.0` (Python `3.14.8` on x86_64 VM / Python `3.13` on `aarch64`; `default`: `favor_precision=False, include_comments=True, with_metadata=True`; `matched_fast`: `fast=True, include_comments=False, with_metadata=False`)
- **Work-Scope & Evaluation Protocol:** `setaccio_plain` extracts body prose directly without metadata, JSON-LD, or full-DOM serialization (omitting `<h1>` and `<figcaption>` by default; configurable via `ExtractOptions`). All extractors are scored identically on raw emitted outputs using the official ScrapingHub `evaluate.py` 4-shingle tokenizer without post-stripping. Primary tables report ScrapingHub's corpus macro-P/R harmonic mean (`F1 = 2 * mean(P) * mean(R) / (mean(P) + mean(R))`); untouched blind corpora additionally report per-document mean F1 (`mean_doc_f1`).
- **Strict Blind vs Post-Hoc Discipline:** Formal 2-sided paired permutation (`p_perm`, `3,000–5,000` permutations), paired bootstrap `CI95` (`6,000–10,000` resamples), and Holm-Bonferroni adjusted p-values (`p_holm`, per `(corpus, mode)` family `m = 6`) are reported **only** on the two newly added untouched `v0.3.0` blind corpora (`cleanportaleval`, `cetd`), and labeled **exploratory** on previously exposed `sh_hold91`/`sh_obf91`/`readability`. All four `v0.3.0` relabeled post-hoc corpora (`cleaneval`, `gt2017`, `l3s-gn1`, `dragnet`) report **descriptive metrics only** (no post-selection `p_holm` claims).

---

## 2. New Untouched `v0.3.0` Blind WCXB Corpora (`N = 771` Pages)

Evaluated **one-shot on frozen `v0.3.0` commit `9dc64b2`** with zero prior inspection and zero subsequent `.blood` edits.

### A. Untouched Blind: `cleanportaleval` (`N = 71`; `69` Non-Empty GT, `N = 5` runs)

| Engine | Harm. F1 | `mean_doc_f1` (`N=71` / `69`) | P | R | Empty | p10 / p50 | Leaks | Throughput (IQR) | Peak RSS | `sp` `diff` [`CI95`], `p_holm` | `sm` `diff`, `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| **`setaccio_markdown`** | **`0.9485`** | **`0.9327` / `0.9597`** | `0.9462` | **`0.9507`** | `0` | **`0.857 / 0.979`** | `0` | `65.34 MiB/s` (`5.91`) | **`2.82 MB`** | — | baseline |
| **`setaccio_plain`** | **`0.9474`** | **`0.9316` / `0.9586`** | `0.9458` | `0.9490` | `0` | `0.857 / 0.978` | `0` | **`65.98 MiB/s`** (`7.69`) | `2.98 MB` | baseline | — |
| `py_matched_fast` | `0.9350` | `0.9171` / `0.9437` | **`0.9480`** | `0.9223` | `0` | `0.837 / 0.972` | `0` | `3.40 MiB/s` (`0.18`) | `45.14 MB` | **`+0.0124 [+0.0027,+0.0248]`, `0.0182`** | **`+0.0135`, `0.0074`** |
| `dom_smoothie` | `0.9345` | `0.9163` / `0.9429` | `0.9218` | `0.9476` | `0` | `0.831 / 0.972` | `0` | `16.25 MiB/s` (`1.56`) | `7.07 MB` | **`+0.0128 [+0.0051,+0.0228]`, `0.0012`** | **`+0.0139`, `0.0012`** |
| `rs-trafilatura` | `0.9287` | `0.9108` / `0.9372` | `0.9361` | `0.9214` | `0` | `0.829 / 0.960` | `0` | `2.88 MiB/s` (`0.18`) | `11.81 MB` | **`+0.0187 [+0.0086,+0.0317]`, `0.0012`** | **`+0.0198`, `0.0012`** |
| `py_default` | `0.9201` | `0.9005` / `0.9266` | `0.9012` | `0.9399` | `0` | `0.792 / 0.956` | `0` | `2.29 MiB/s` (`0.14`) | `47.30 MB` | **`+0.0273 [+0.0134,+0.0441]`, `0.0012`** | **`+0.0284`, `0.0012`** |
| `go_default` | `0.9125` | `0.8918` / `0.9177` | `0.8928` | `0.9330` | `0` | `0.771 / 0.937` | `0` | `2.43 MiB/s` (`0.17`) | `94.75 MB` | **`+0.0349 [+0.0181,+0.0547]`, `0.0012`** | **`+0.0360`, `0.0012`** |
| `go_matched_fast` | `0.9055` | `0.8824` / `0.9079` | `0.8929` | `0.9185` | `0` | `0.698 / 0.936` | `0` | `3.16 MiB/s` (`0.32`) | `87.96 MB` | **`+0.0419 [+0.0230,+0.0628]`, `0.0012`** | **`+0.0430`, `0.0012`** |

*Note:* `2` of the `71` documents (`274020ec55`, `b0dcb099a7`) have empty ground truth (`tc = 0`, `F1 = 0.0` across all 8 engines); on the `69` non-empty pages `setaccio_markdown` reaches `mean_doc_f1 = 0.9597` and its worst non-empty page scores `0.748`.

### B. Untouched Blind: `cetd` (`N = 700`, `N = 5` runs)

| Engine | Harm. F1 (Rank/7) | `mean_doc_f1` | P | R | Empty | p10 / p50 | Leaks | Throughput (IQR) | Peak RSS | `sp` `diff` [`CI95`], `p_holm` | `sm` `diff`, `p_holm` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `py_default` | **`0.9214`** (1) | **`0.9136`** | `0.9732` | `0.8748` | `0` | **`0.767 / 0.956`** | `0` | `1.77 MiB/s` (`0.07`) | `59.30 MB` | **`-0.0106 [-0.0157,-0.0056]`, `0.0020`** | **`-0.0090`, `0.0083`** |
| `dom_smoothie` | `0.9191` (2) | `0.9068` | `0.9654` | **`0.8770`** | `0` | `0.683 / 0.970` | `0` | `12.32 MiB/s` (`0.59`) | `14.05 MB` | `-0.0083 [-0.0144,-0.0019]`, `0.0506` | `-0.0067`, `0.1853` |
| `go_default` | `0.9157` (3) | `0.9046` | `0.9641` | `0.8720` | `0` | `0.725 / 0.948` | `0` | `1.62 MiB/s` (`0.08`) | `119.48 MB` | `-0.0049 [-0.0107,+0.0010]`, `0.2749` | `-0.0034`, `0.6688` |
| `py_matched_fast` | `0.9143` (4) | `0.9008` | **`0.9845`** | `0.8535` | `0` | `0.720 / 0.954` | `0` | `2.49 MiB/s` (`0.23`) | `58.84 MB` | `-0.0036 [-0.0085,+0.0016]`, `0.3659` | `-0.0020`, `0.6688` |
| **`setaccio_markdown`** | `0.9124` (**5**) | `0.9015` (4/7) | `0.9841` | `0.8503` | `0` | `0.723 / 0.947` | `0` | `51.11 MiB/s` (`3.08`) | **`5.46 MB`** | — | baseline |
| **`setaccio_plain`** | `0.9108` (**5**) | `0.8999` (5/7) | `0.9836` | `0.8480` | `0` | `0.722 / 0.944` | `0` | **`57.28 MiB/s`** (`3.13`) | `5.82 MB` | baseline | — |
| `rs-trafilatura` | `0.9072` (6) | `0.8943` | `0.9610` | `0.8591` | `0` | `0.711 / 0.956` | `0` | `2.71 MiB/s` (`0.07`) | `25.86 MB` | `+0.0036 [-0.0042,+0.0120]`, `0.3809` | `+0.0052`, `0.6688` |
| `go_matched_fast` | `0.8895` (7) | `0.8757` | `0.9461` | `0.8393` | `0` | `0.688 / 0.944` | `0` | `2.56 MiB/s` (`0.25`) | `116.25 MB` | **`+0.0213 [+0.0101,+0.0336]`, `0.0020`** | **`+0.0229`, `0.0020`** |

- **Pareto ratios on `cetd`:** `setaccio_plain` runs **`4.65×–35.36×` faster** at **`2.41×–20.53×` lower RSS** (`32.4×` faster / `10.2×` lower RSS vs `py_default`); `setaccio_markdown` runs **`4.15×–31.55×` faster** at **`2.57×–21.88×` lower RSS** (`28.9×` faster / `10.9×` lower RSS vs `py_default`).
- **Disclosed `cetd` weaknesses:**
  - `cetd.non_ascii_sub` (`N = 46`): `setaccio` finishes **last** (`sp = 0.8816`, `sm = 0.8829`) behind `ds (0.9453)`, `go (0.9223)`, `py (0.9189)`, `pf (0.9159)`, `gf (0.9130)`, and `rs (0.9006)`. (On the tiny `N = 3` CJK subset: `sp = 0.7780`, `sm = 0.7785`, `go = 0.8041`, `gf = 0.7846`, `ds = 0.7403`, `rs = 0.7365`, `pf = 0.7321`, `py = 0.7186`.)
  - `cetd` `worst5` are all recall truncations on long multi-section articles (`f8e64e21cc`: `tc=21,719, pc=4,011, sp=0.302, ds=0.306, py=0.942`; `f13ce845d4`: `tc=25,034, pc=4,642, sp=0.329, ds=0.985, py=0.120`).

---

## 3. Paired `v0.2.0 → v0.3.0` Comparison Across All 7 Prior Corpora (`N = 3,205` Pages)

All `v0.2.0` (`5249440`) and `v0.3.0` (`9dc64b2`) numbers were collected on the exact same pinned x86_64 host (`taskset -c 0`, `N >= 5` runs). Corpora inspected during `v0.3.0` bug fixing are explicitly labeled **post-hoc (descriptive only)**.

| Corpus (`N`, Status) | `sp` `v0.2.0 → v0.3.0` F1 | `sm` `v0.2.0 → v0.3.0` F1 | `sp` `emp / tiny` (`v0.3.0`) | `sp` `MiB/s` (`v0.2.0 → v0.3.0`) | `sp` RSS MB (`v0.2.0 → v0.3.0`) | `lk` (`sp / sm`) | Best Rival F1 |
|---|---:|---:|---:|---:|---:|---:|---|
| `sh_hold91` (`91`, holdout) | `0.9524 → 0.9524` | `0.9412 → 0.9412` | `0 / 0` | `130.12 → 111.14` (`-14.6%`) | `6.36 → 5.73` | `0 / 0` | `gf 0.9623` |
| `sh_obf91` (`91`, CSS-obf) | `0.9300 → 0.9307` | `0.9155 → 0.9162` | `0 / 0` | `104.70 → 125.18` (`+19.6%`) | `5.05 → 4.79` | `0 / 0` | `pf 0.9393` |
| `readability` (`115`, exploratory) | `0.9534 → 0.9526` | `0.9622 → 0.9613` | `0 / 0` | `96.19 → 112.21` (`+16.7%`) | `11.49 → 7.81` (`-32%`) | `2* / 2*` | `ds 0.9966` |
| `l3s-gn1` (`621`, post-hoc) | `0.8860 → 0.9016` (`+1.56`) | `0.8759 → 0.9031` (`+2.72`) | `0 / 0` | `53.62 → 56.07` | `4.95 → 3.41` (`-31%`) | `0 / 0` | `ds 0.9273` |
| `gt2017` (`180`, post-hoc) | `0.8417 → 0.8505` (`+0.88`) | `0.8339 → 0.8434` (`+0.95`) | `0 / 0` | `97.05 → 104.71` | `12.86 → 9.20` (`-28%`) | `0 / 1*` | `pf 0.8466` |
| `cleaneval` (`738`, post-hoc) | `0.8957 → 0.9044` (`+0.87`) | `0.8723 → 0.9069` (`+3.46`) | **`0 / 0`** (was `1 / 3`) | `44.23 → 45.13` | `4.77 → 3.98` (`-17%`) | `2* / 2*` | `ds 0.8900` |
| `dragnet` (`1,379`, post-hoc) | `0.8537 → 0.8540` | `0.8561 → 0.8569` | `1 / 0` | `49.94 → 50.07` | `13.33 → 7.82` (`-41%`) | `6* / 6*` | `py 0.8972` |

- **`sh_dev_90`:** `sp = 0.9754`, `sm = 0.9697`.
- **Domain-Disjoint Holdout (`sh_dom_disj`, `N = 68` of 91):** `sp = 0.9464` (6th/7), `sm = 0.9364` (7th/7) vs `ds 0.9386`, `go 0.9489`, `py 0.9501`, `rs 0.9557`, `pf 0.9620`, `gf 0.9630`.
- **Non-ASCII Holdout (`sh_non_ascii_8`, `N = 8` of 91):** `sp = 0.8286`, `sm = 0.8259` (last of 7 vs `0.9098–0.9243` for rivals).

### Per-Document Before/After Verification of `v0.2.0` Failure Modes (`sp`)

- **CleanEval `pc=6` collapses & empty (`4/4` recovered):**
  - `1ea9731683` (`tc = 18,049`): `v0.2.0 F1 = 0.0000` (`6 chars`) → **`v0.3.0 F1 = 0.9894`** (`P = 0.9981, R = 0.9809`, `17,681 chars`)
  - `395e729519` (`tc = 34,525`): `v0.2.0 F1 = 0.0000` (`6 chars`) → **`v0.3.0 F1 = 0.9956`** (`P = 1.0000, R = 0.9912`, `34,208 chars`)
  - `3ee20d6b2c` (`tc = 4,447`): `v0.2.0 F1 = 0.0000` (`6 chars`) → **`v0.3.0 F1 = 0.9730`** (`P = 1.0000, R = 0.9474`, `4,221 chars`)
  - `8d75938bb0` (`tc = 9,915`): `v0.2.0 F1 = 0.0000` (`0 chars`) → **`v0.3.0 F1 = 0.8851`** (`P = 0.8124, R = 0.9721`, `11,540 chars`)
- **GT2017 `22.7 KB` GDPR CMP vendor-modal hijacks (`4/4` CMP modals pruned; `2/4` substantial articles recovered):**
  - `1060054fcc` (`tc = 6,289`): `v0.2.0 F1 = 0.0000` (`22,730 chars`) → **`v0.3.0 F1 = 0.7969`** (`P = 0.9370, R = 0.6932`, `4,679 chars`)
  - `98aa28b0d5` (`tc = 2,465`): `v0.2.0 F1 = 0.0000` (`22,737 chars`) → **`v0.3.0 F1 = 0.7886`** (`P = 0.6936, R = 0.9138`, `3,245 chars`)
  - `61f3c2b35f` (`tc = 39` stub GT) & `ac99cf70dd` (`tc = 50` stub GT): CMP modal pruned (`22,730 → 567 / 842 chars`), both remain `F1 = 0.0000` against 39–50 char stub ground truths.

---

## 4. Deterministic Leak Detector Audit (All 9 Corpora)

Every output across all 8 engines and 9 corpora was scanned with 4 regexes (`danger_tag`, `struct_tag`, `css_js`, `hydration`):
- **`cleanportaleval`, `cetd`, `sh_hold91`, `sh_obf91`, `l3s-gn1`:** **`0` hits** in both `sp` and `sm`.
- **`gt2017`:** `sp = 0`, `sm = 1` (NPR visible "Embed" audio-player copy-paste widget text containing `<iframe src="https://www.npr.org/player/embed/...">`).
- **`cleaneval` (`2/738`) & `readability` (`2/115`):** identical genuine HTML/JS documentation code examples across `ds`/`py` and all 8 engines on `readability`.
- **`dragnet` (`6/1,379`):** decoded `&lt;ul&gt;` comment-form allowed-HTML boilerplate lines on 6 Schneier blog posts (`0` raw unstripped HTML tags; `ds`/`go`/`py` pruned that comment footer on 5 of 6 posts, hence `lk = 1`).

---

## 5. Live-Web 20-Page Corpus (`live_20`, `5.806 MiB`, `N = 5`)

| Engine | Bare-Metal `aarch64` `MiB/s` (IQR) | `aarch64` Peak RSS | x86_64 VM `MiB/s` (IQR) | x86_64 VM Peak RSS |
|---|---:|---:|---:|---:|
| **`setaccio_plain` `v0.3.0` (1× streaming)** | `87.05 MiB/s` (`17.84`) | **`6.88 MB`** (`-58.6%` vs `v0.2.0`) | **`56.42 MiB/s`** (`3.67`) | **`8.79 MB`** (`-49.0%`) |
| **`setaccio_markdown` `v0.3.0` (1× streaming)** | `75.61 MiB/s` (`28.09`) | **`6.88 MB`** (`-58.3%` vs `v0.2.0`) | `51.97 MiB/s` (`6.88`) | **`8.70 MB`** (`-49.9%`) |
| `setaccio_plain` `v0.3.0` (25× preloaded, `>1.1s`) | `127.11 MiB/s` (`4.16`, `3.3%` rel IQR) | `12.25 MB` (all 20 HTMLs in RAM) | — | — |
| `setaccio_markdown` `v0.3.0` (25× preloaded, `>1.2s`) | `117.94 MiB/s` (`1.83`, `1.6%` rel IQR) | `12.12 MB` (all 20 HTMLs in RAM) | — | — |
| `setaccio_plain` `v0.2.0` (1× streaming) | `91.81 MiB/s` (`13.24`) | `16.62 MB` | `48.83 MiB/s` (`8.89`) | `17.24 MB` |
| `dom_smoothie 0.14.0` (1×) | `26.37 MiB/s` (`2.00`) | `28.55 MB` | `16.60 MiB/s` (`0.91`) | `24.69 MB` |
| `rs-trafilatura 0.2.2` (1×) | — | — | `3.66 MiB/s` (`0.13`) | `35.90 MB` |
| `go-trafilatura` `matched_fast` (1×) | — | — | `3.90 MiB/s` (`0.62`) | `122.44 MB` |
| `go-trafilatura` `default` (1×) | — | — | `1.41 MiB/s` (`0.10`) | `132.32 MB` |
| `py-trafilatura` `matched_fast` (1×) | `6.84 MiB/s` (`0.60`) | `75.32 MB` | `3.32 MiB/s` (`0.35`) | `76.26 MB` |
| `py-trafilatura` `default` (1×) | `4.92 MiB/s` (`0.24`) | `93.28 MB` | `2.23 MiB/s` (`0.11`) | `94.20 MB` |

Isolated `sqlite_syntax` (`2.04 MB` HTML) Peak RSS dropped from `17.34 MB` (`v0.2.0`) to **`8.45 MB`** (`v0.3.0`, **`-51.3%`**).

---

## 6. Linear O(N) Scaling (`100 KB → 50 MB`), Fuzzing & API Security Audit

### Paired `v0.2.0 → v0.3.0` Dense-Card & Deep-Nesting Scaling (`N = 5` for `setaccio`; `N = 1` for slower rivals on `10 MB`/`50 MB`)

| Workload | `v0.2.0 sp` `MiB/s` / RSS | **`v0.3.0 sp`** `MiB/s` (IQR) / RSS | **`v0.3.0 sm`** `MiB/s` (IQR) / RSS | `dom_smoothie` `MiB/s` / RSS | `rs-traf` / `py` / `go` RSS |
|---|---:|---:|---:|---:|---:|
| `card_100kb` | `12.11` / `3.7 MB` | `12.15` (`3.70`) / **`2.69 MB`** | `8.67` (`2.31`) / `2.68 MB` | — | — |
| `card_1mb` | `10.18` / `20.87 MB` | `10.43` (`3.50`) / **`10.34 MB`** (`-50%`) | `9.37` (`1.29`) / `10.23 MB` | `2.60` / `29.3 MB` | `43.1` / `87.2` / `237.5 MB` |
| `card_10mb` | `9.60` / `192.47 MB` | `9.80` (`0.67`) / **`90.61 MB`** (`-53%`) | `7.43` (`0.21`) / `90.60 MB` | `2.32` / `260.3 MB` | `366.9` / `527.8` / `5,292.8 MB` |
| `card_25mb` | `8.51` / `473.84 MB` | `9.70` (`0.68`) / **`180.84 MB`** (`-62%`) | `8.89` (`0.84`) / `194.65 MB` | — | — |
| `card_50mb` | `8.75` / `945.62 MB` | **`9.43`** (`0.64`) / **`355.34 MB`** (`-62.4%`) | `8.73` (`0.37`) / `370.92 MB` | `1.91` / `1,298.2 MB` | — |
| `nest_100k` (`N=3`) | `19.08` / `25.50 MB` | **`25.58`** / **`11.79 MB`** (`-53.8%`) | `22.17` / `11.86 MB` | — | — |

Both `FIRST_CARD_SENTINEL` and `LAST_CARD_SENTINEL` survive on every card tier up to `50 MB`, and `DEEP_SENTINEL_PAYLOAD` survives `nest_1k`, `nest_10k`, and `nest_100k` (`kept = true`).

### Adversarial Fuzzing & `v0.3.0` Public API / Security Audit

- **`100,000` native Blood mutated HTML cases (`200,000` extractions, `108.8 MB`, `1,087 B` avg):** `2,144 ms` (`25%` faster than `v0.2.0`), `max = 11.34 ms`, `1.95 MB` Peak RSS, **`0` crashes**, **`0` leaks** across `<noscript>`, `<script>`, `<style>`, `<iframe>`, and hydration probes.
- **`1,003` pathological HTML cases (`adv_1003`):** `24.15 ms` total (`max = 6.59 ms`) plain, `26.60 ms` (`max = 5.52 ms`) markdown, **`0` crashes**, **`0` danger-tag leaks**.
- **Public API & Boundary Security Audit (`7/7 PASS` on frozen `9dc64b2` + `38/38` `--release` unit tests, `0` lint):**
  1. `ExtractOptions` (`include_h1`, `include_figures`) verified on both `extract_plain_text_with` and `extract_html_with`.
  2. `max_input_bytes` mid-`<script>`, mid-tag, and mid-UTF-8 3-byte CJK truncation verified (`truncated = true`, `truncation_reason = "max_input_bytes"`, `bytes_scanned <= cap`, `0` script/attr leaks).
  3. `max_nodes` cap verified (`truncated = true`, `truncation_reason = "max_nodes"`, bounded allocation).
  4. **`>100 KiB` benign prefix attributes (`450 × 256 B` classes) followed by GDPR CMP modal, `style="display:none"` trap, and link-dense `<nav>`:** all 3 still pruned cleanly in both plain and markdown (confirming the `16 KiB` cap is strictly **per individual attribute value**, zero document-level fail-open).
  5. `extract_html_with` & `extract_plain_text` XSS/tag-leak check on `<svg><script>`, `<math>`, `<template>`, `<textarea>`, `<noscript>`, `<!-- comment -->`, and unclosed `<!--`: `0` leaks.
