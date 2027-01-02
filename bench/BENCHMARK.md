# `setaccio_html` v0.5.0 — Cross-Language Scientific Benchmark Report

This report documents the empirical evaluation of **`setaccio_html` v0.5.0** (release commit `97f8dad681696f77f6113b1c3fdcb2933ce6ef8a`, `2027-01-02T15:09:30Z`, MIT license, Pure Blood `0.0.30 (#b47e811c, store vintage #0a10e4f8)`, `caps: []`, zero `unsafe`, zero `extern`/`@ptr`/`@ffi`, zero external dependencies, zero ML) across:
- **Single-compiler binary accounting & `readelf -SW` section breakdown** on x86_64 (`blood 0.0.30`, **`680,504 B` / `664.6 KiB` / `0.65 MiB`** stripped release binary) and ARM64 `PRoot-Distro` userspace Linux (`blood 0.0.28 #cfa97bf2`, **`678,408 B` / `662.5 KiB` / `0.65 MiB`** stripped release binary), compared against `v0.4.0` and reference cross-language rivals;
- **All 9 academic corpora** (`3,895` unique pages / `3,986` evaluations including `sh_obf91`, an obfuscated mirror of `sh_hold91`) plus **`dragnet_content`** (`1,379`) and **`cetd700_na50c`** (`132`) across all **4 unconfounded extraction modes** (`plain`, `markdown`, `plain_comments`, `markdown_comments`), with full `v0.4.0` baseline parity and symmetric error audits;
- **A frozen 68-page modern-web holdout** (`20.40 MiB`, evaluated post-hoc against a `trafilatura==2.4.0` silver reference);
- **Strictly interleaved `N = 7` pinned single-core (`taskset -c 0`) throughput and Peak RSS** on x86_64 (`blood 0.0.30`) plus **interleaved `N = 5` ARM64 userspace Linux (`live_20`) throughput and Peak RSS**;
- **Adversarial scaling** (`1..32 MiB` plain and `1..16 MiB` materialized Markdown / `markdown_comments` on `blood 0.0.30`);
- **Multi-size 4-mode fuzzing** (`20,000` disjoint `1–256 KiB` cases, `300.93 MB`) and **full release-gate & dictionary hygiene**.

---

## 1. Binary Sizes, `readelf -SW` Breakdown & Reference Rivals

Both `v0.4.0` and `v0.5.0` were compiled as standalone stripped release benchmark runner executables wrapping the `setaccio_html` library. Between library source commit `a0afaa61896e85bac9ef81ea74dba6e37de34ff4` (`2027-01-02T14:39:36Z`) and release commit `97f8dad681696f77f6113b1c3fdcb2933ce6ef8a` (`2027-01-02T15:09:30Z`), only `package.blood` changed (`version: "0.4.0"` → `"0.5.0"`, 1 insertion / 1 deletion); all four library source files (`types.blood`, `html_dom.blood`, `html_clean.blood`, `html_extract.blood`) are byte-identical.

### A. Stripped Binary Size Comparison

| Implementation | Target / Toolchain | Stripped Size | Delta / Ratio vs `v0.5.0` x86_64 | SHA-256 |
|---|---|---:|---:|---|
| `setaccio_html v0.4.0` | x86_64 (`blood 0.0.30 #b47e811c`) | `454,824 B` (`444.2 KiB`) | `-225,680 B` (`-220.4 KiB`) | `ab4e42993d29be82bff160e5ec4a4830552390d04f301c747f59b6d5a2f67c47` |
| **`setaccio_html v0.5.0`** (`97f8dad`) | x86_64 (`blood 0.0.30 #b47e811c`) | **`680,504 B` (`664.6 KiB`)** | **`1.00×`** (`+225,680 B` vs `v0.4.0`) | `c6be38acc9c4a3d1302463a12a000bbc48217d5ebc956cee6c5badc6195c63d5` |
| `setaccio_html v0.4.0` | `aarch64` `PRoot-Distro` (`blood 0.0.28 #cfa97bf2`) | `472,776 B` (`461.7 KiB`) | `-205,632 B` vs `v0.5.0` aarch64 | `d8c46002cb54ca94bf344d3cdf3c16054fe97277d6dc9b225c5dbaa0b0a083af` |
| **`setaccio_html v0.5.0`** (`a0afaa6`) | `aarch64` `PRoot-Distro` (`blood 0.0.28 #cfa97bf2`) | **`678,408 B` (`662.5 KiB`)** | `+205,632 B` vs `v0.4.0` aarch64 | `09195f20beab1e32a3cf7904736d0d663e7b92c97e60e4c50ad5765254781d99` |
| `dom_smoothie 0.14.0` *(ref, `v0.3.0`)* | x86_64 (Rust LTO + strip) | `2.16 MB` (`2,211 KiB`) | `3.33×` larger | *(carried forward; not re-run in `v0.5.0`)* |
| `rs-trafilatura 0.2.2` *(ref, `v0.3.0`)* | x86_64 (Rust LTO + strip) | `5.35 MB` (`5,478 KiB`) | `8.24×` larger | *(carried forward; not re-run in `v0.5.0`)* |
| `go-trafilatura v1.12.3` *(ref, `v0.3.0`)* | x86_64 (Go `1.25.0`, `-s -w`) | `13.12 MB` (`13,435 KiB`) | `20.2×` larger | *(carried forward; not re-run in `v0.5.0`)* |
| `py-trafilatura 2.4.0` *(ref)* | `CPython + lxml` | Interpreter + extensions | — | *(used as silver reference in Section 3)* |

### B. `readelf -SW` Key Section Summary

| ELF Section | x86_64 `v0.4.0` (`blood 0.0.30`) | x86_64 `v0.5.0` (`blood 0.0.30`) | `aarch64` `v0.4.0` (`blood 0.0.28`) | `aarch64` `v0.5.0` (`blood 0.0.28`) |
|---|---:|---:|---:|---:|
| `.text` | `0x623ec` (`402,412 B`) | `0x8c86c` (`575,596 B`) | `0x66cd0` (`421,072 B`) | `0x8d550` (`578,896 B`) |
| `.rodata` | `0x0449c` (`17,564 B`) | `0x0de80` (`56,960 B`) | `0x02abe` (`10,942 B`) | `0x0939e` (`37,790 B`) |
| `.blood_loc` | `0x00281` (`641 B`) | `0x0027e` (`638 B`) | `0x03e7f` (`15,999 B`) | `0x068f9` (`26,873 B`) |
| `.blood_blame` | `0x03de8` (`15,848 B`) | `0x06524` (`25,892 B`) | `0x03bd6` (`15,318 B`) | `0x06322` (`25,378 B`) |
| `.eh_frame_hdr` | `0x00024` (`36 B`) | `0x00024` (`36 B`) | `0x00044` (`68 B`) | `0x00044` (`68 B`) |
| `.eh_frame` | `0x00078` (`120 B`) | `0x00078` (`120 B`) | `0x000b8` (`184 B`) | `0x000b8` (`184 B`) |
| `.data.rel.ro` | `0x023c0` (`9,152 B`) | `0x02f90` (`12,176 B`) | `0x00080` (`128 B`) | `0x00080` (`128 B`) |
| `.data` | `0x00009` (`9 B`) | `0x00009` (`9 B`) | `0x00008` (`8 B`) | `0x00008` (`8 B`) |

---

## 2. Academic Corpora Across All 4 Unconfounded Modes (`v0.4.0` vs `v0.5.0`)

- **100% `blood 0.0.30` bit-exact verification (`0 / 16,216` diffs):** Direct cross-compilation parity checks across all `3,986` academic evaluations (`9` corpora, where `sh_obf91` is an obfuscated mirror of `sh_hold91`) plus `68` modern-web holdout pages × `4` extraction modes (`16,216` total extractions) produced **`0 / 16,216` diffs** (`sh_hold91:0/0/0/0`, `sh_obf91:0/0/0/0`, `cpe71:0/0/0/0`, `read115:0/0/0/0`, `cleaneval:0/0/0/0`, `gt2017:0/0/0/0`, `l3s621:0/0/0/0`, `cetd700:0/0/0/0`, `dragnet:0/0/0/0`, `blind68:0/0/0/0`). Every score in Sections 2 and 3 holds identically for the `blood 0.0.30` release binary (`97f8dad`).
- **Unconfounded 4-mode protocol:** `plain` (`extract_plain_text`) and `plain_comments` (`include_comments: true`) share identical formatting options; `markdown` (`extract_html`, `include_h1: true, include_figures: true`) and `markdown_comments` (`include_comments: true, include_h1: true, include_figures: true`) isolate `include_comments` alone.
- **Scoring metrics:** ScrapingHub 4-shingle micro-averaged `sh_f1` (`2*mean(P)*mean(R)/(mean(P)+mean(R))`), per-document `macro_f1`, quantiles `p10/p50/min`, empty-output count `emp`, per-page `W/L/T` (`v0.4.0 → v0.5.0`), and 2-run determinism diffs `det(p/m/pc/mc)`.
- **Formal danger definitions:**
  - `raw_danger`: count of outputs containing case-insensitive `<script`, `</script`, `<iframe`, `<object`, or `<embed` anywhere.
  - `md_noncode_danger`: count after stripping fenced ` ```...``` ` and inline `` `...` `` Markdown code spans.
  - `plain_outside_md_code`: proxy cross-check of `plain` `raw_danger` hits against paired Markdown code spans.

### A. Default Plain & Markdown (`v0.4.0` vs `v0.5.0` Full Parity)

| Corpus | `N` | `v0.4.0` `sp` (`macro`, `p10/p50/min`, `emp`) | `v0.5.0` `sp` (`macro`, `p10/p50/min`, `emp`) | `sp` Delta (`W/L/T`) | `v0.4.0 → v0.5.0` `md` | `raw_d / noncode` (default) | `det (p/m/pc/mc)` |
|---|---:|---|---|---|---:|---:|---:|
| `sh_hold91` | `91` | `0.9627` (`0.9564`, `0.907/0.989/0.106`, `e=0`) | **`0.9702`** (`0.9685`, `0.920/0.989/0.771`, `e=0`) | `+0.75pt` (`12/1/78`) | `0.9514 → 0.9585` | `0/0` (md `0/0`) | `0/0/0/0` |
| `sh_obf91` *(mirror)* | `91` | `0.9410` (`0.9311`, `0.835/0.970/0.106`, `e=0`) | **`0.9499`** (`0.9410`, `0.876/0.976/0.106`, `e=0`) | `+0.89pt` (`24/3/64`) | `0.9264 → 0.9356` | `0/0` (md `0/0`) | `0/0/0/0` |
| `cpe71` | `71` | `0.9474` (`0.9316`, `0.857/0.978/0.000`, `e=0`) | **`0.9447`** (`0.9290`, `0.857/0.974/0.000`, `e=0`) | `-0.27pt` (`4/5/62`) | `0.9485 → 0.9481` | `0/0` (md `0/0`) | `0/0/0/0` |
| `read115` | `115` | `0.9528` (`0.9460`, `0.885/0.988/0.292`, `e=0`) | **`0.9550`** (`0.9496`, `0.893/0.989/0.292`, `e=0`) | `+0.22pt` (`7/7/101`) | `0.9615 → 0.9634` | `1/0` (md `1/0`) | `0/0/0/0` |
| `cleaneval` | `738` | `0.9044` (`0.8889`, `0.683/0.961/0.000`, `e=0`) | **`0.9037`** (`0.8866`, `0.680/0.963/0.000`, `e=0`) | `-0.07pt` (`237/117/384`) | `0.9069 → 0.9047` | `0/0` (md `0/0`) | `0/0/0/0` |
| `gt2017` | `180` | `0.8505` (`0.8293`, `0.451/0.928/0.000`, `e=0`) | **`0.8685`** (`0.8444`, `0.577/0.933/0.000`, `e=0`) | `+1.80pt` (`21/13/146`) | `0.8434 → 0.8600` | `0/0` (md `0/0`) | `0/0/0/0` |
| `l3s621` | `621` | `0.9016` (`0.8866`, `0.702/0.951/0.000`, `e=0`) | **`0.9170`** (`0.9045`, `0.775/0.958/0.000`, `e=0`) | `+1.54pt` (`184/53/384`) | `0.9032 → 0.9182` | `0/0` (md `0/0`) | `0/0/0/0` |
| `cetd700` | `700` | `0.9115` (`0.9009`, `0.723/0.945/0.302`, `e=0`) | **`0.9175`** (`0.9056`, `0.725/0.955/0.063`, `e=0`) | `+0.60pt` (`126/61/513`) | `0.9131 → 0.9187` | `0/0` (md `0/0`) | `0/0/0/0` |
| `dragnet` | `1,379` | `0.8582` (`0.8274`, `0.479/0.932/0.000`, `e=1`) | **`0.8404`** (`0.7981`, `0.336/0.932/0.000`, `e=2`) | `-1.78pt` (`163/158/1058`) | `0.8610 → 0.8433` | `0/0` (md `0/0`) | `0/0/0/0` |
| **`dragnet_content`** | `1,379` | `0.8760` (`0.8487`, `0.490/0.957/0.000`, `e=1`) | **`0.8973`** (`0.8807`, `0.667/0.963/0.000`, `e=2`) | **`+2.13pt`** (`222/96/1061`) | `0.8786 → 0.9000` | `0/0` | `0/0/0/0` |
| **`cetd700_na50c`** | `132` | `0.8919` (`0.8837`) | **`0.9165`** (`0.9089`) | **`+2.46pt`** | — | `0/0` | `0/0/0/0` |

### B. Opt-In `include_comments=true` Across All 9 Corpora + `dragnet_content`

| Corpus | Role | `v0.5.0` `+cmt sp` (`macro`, `p10/p50/min`, `emp`) | `v0.5.0` `+cmt md` | Delta vs default `sp` | `raw_d / noncode` (`+cmt`) | `nbsp` |
|---|---|---|---:|---:|---:|---:|
| `sh_hold91` | `neg-ctrl` | `0.9584` (`0.9496`, `0.907/0.983/0.098`, `e=0`) | `0.9466` | `-1.18pt` | `0/0` (md `0/0`) | `0` |
| `sh_obf91` | `neg-ctrl` | `0.9499` (`0.9410`, `0.876/0.976/0.106`, `e=0`) | `0.9356` | `+0.00pt` | `0/0` (md `0/0`) | `0` |
| `cpe71` | `neg-ctrl` | `0.9122` (`0.8902`, `0.788/0.944/0.000`, `e=0`) | `0.9156` | `-3.25pt` | `0/0` (md `0/0`) | `0` |
| `read115` | `neg-ctrl` | `0.9475` (`0.9388`, `0.873/0.988/0.232`, `e=0`) | `0.9545` | `-0.75pt` | `1/0` (md `1/0`) | `0` |
| `cleaneval` | `mixed-blog-cmt` | `0.9076` (`0.8930`, `0.698/0.963/0.000`, `e=0`) | `0.9086` | `+0.39pt` | `0/0` (md `0/0`) | `0` |
| `gt2017` | `neg-ctrl` | `0.8569` (`0.8338`, `0.577/0.928/0.000`, `e=0`) | `0.8486` | `-1.16pt` | `0/0` (md `0/0`) | `0` |
| `l3s621` | `neg-ctrl` | `0.9082` (`0.8916`, `0.735/0.956/0.000`, `e=0`) | `0.9092` | `-0.88pt` | `0/0` (md `0/0`) | `0` |
| `cetd700` | `cmt-in-GT` | `0.9368` (`0.9330`, `0.843/0.957/0.489`, `e=0`) | `0.9382` | `+1.93pt` | `0/0` (md `0/0`) | `0` |
| `dragnet` | `cmt-in-GT` | `0.8997` (`0.8864`, `0.725/0.954/0.000`, `e=1`) | `0.9018` | `+5.93pt` | `0/0` (md `0/0`) | `0` |
| `dragnet_content` | `content-only-GT` | `0.8327` (`0.7884`, `0.315/0.925/0.000`, `e=1`) | `0.8353` | `-6.46pt` | `0/0` (md `0/0`) | `0` |

### C. Symmetric Error Audits

- **`cpe71 +comments` top-10 drops (`-3.25 pt` overall):** **7 real reader comment threads** plus **3 Washington Post comment-widget chrome shells** (`+697 B` `"Loading... Comments Add your comment About Badges"` leaked inside `#comments` under `include_comments=true` — disclosed caveat).
- **`cleaneval` default mode top-10 drops (`#1`–`#10`, explaining `-0.07 pt` despite `237W / 117L`):**
  1. `fb522922ae56` (`-94.28pt`, `26 KB` comments, recovered by `+cmt`)
  2. `edffb85cd17c` (`-92.26pt`, `37 KB` comments, recovered by `+cmt`)
  3. `3a09bed48696` (`-76.09pt`, HTTP 404 page)
  4. `499db66d8e7c` (`-75.91pt`, MENC resource directory)
  5. `09b108a19c8c` (`-64.23pt`, `8 KB` comments, recovered by `+cmt`)
  6. `0e87732a2105` (`-37.40pt`, shopping/activity listing)
  7. `0d6719f5f680` (`-36.15pt`, astrology link portal)
  8. `b5727ce0d4d8` (`-31.68pt`, FAQ + 3 comments, recovered by `+cmt`)
  9. `4bfd3df17846` (`-17.83pt`, layout-table cell diff)
  10. `3903b53df6f5` (`-6.24pt`, blog index card listing)
- **`dragnet` `emp = 2` (vs `v0.4.0` `emp = 1`):** `c01b7fb0` is empty in both `v0.4.0` and `v0.5.0`; the second empty page is a `15 B` photo post whose entire text sits in comments (recovered by `include_comments=true`, bringing `emp` back to `1`). Default-mode `dragnet` drops `-1.78 pt` while `dragnet_content` rises `+2.13 pt` because `v0.5.0` prunes comments more cleanly by default and restores them under opt-in `include_comments=true` (`0.8997` plain / `0.9018` Markdown).
- **`cetd700` default `min` & `sh_obf91` `+cmt`:** `cetd700` default `min` shifts `0.302 → 0.063` and recovers to `0.489` under `include_comments=true`; `sh_obf91` shows `+0.00 pt` change under `include_comments=true`, demonstrating that opt-in comment recovery relies primarily on unobfuscated DOM comment class/id tokens.

---

## 3. Frozen Modern-Web Holdout (`68` Pages, `20.40 MiB` — Evaluated Post-Hoc, Silver Reference)

> **Provenance & role disclosure:** The holdout manifest (`manifest.json`, SHA-256 `0ac5bf67e5546da399f4ca9c43ac2dfc7d3a5ccf53f834e783791b7e69cff872`) was frozen at `2027-01-02T02:29:41Z`, ~12 hours before library source commit `a0afaa6` (`2027-01-02T14:39:36Z`). Because 12 disagreements were inspected during verification, this dataset is transparently classified as a **frozen modern-web holdout evaluated post-hoc**, NOT an untouched double-blind test. Outputs are scored against **`trafilatura==2.4.0` (`include_comments=False, include_tables=True, fast=False`)** as a **silver reference** (not human-annotated ground truth).

- **2-run determinism across all 4 modes:** `plain: 0/68`, `md: 0/68`, `plain_comments: 0/68`, `md_comments: 0/68` (**`0 / 272` diffs**); **`0 / 272` diffs** between `blood 0.0.30` and `blood 0.0.28`.
- **Raw vs non-code danger:** Both default and `+comments` yield `plain_raw = 4`, `plain_outside_md_code = 0`, `md_raw = 4`, `md_noncode = 0` (all `4` raw hits are HTML/JS documentation examples inside fenced Markdown code blocks).

| Mode | `sh_f1` | `macro_f1` | `p10` | `p25` | `p50` | `min` | `emp` | `nbsp` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `v0.4.0` `plain` | `0.8895` | `0.8690` | `0.3992` | `0.9115` | `0.9729` | `0.0000` | `0` | `0` |
| `v0.4.0` `md` | `0.8835` | `0.8619` | `0.5004` | `0.8769` | `0.9702` | `0.0000` | `0` | `0` |
| **`v0.5.0` `plain`** | **`0.8992`** | **`0.8807`** | `0.4923` | `0.9115` | `0.9708` | `0.0000` | `0` | `0` |
| **`v0.5.0` `md`** | **`0.8926`** | **`0.8732`** | `0.5022` | `0.8900` | `0.9610` | `0.0251` | `0` | `0` |
| `v0.5.0` `+cmt plain` | `0.8933` | `0.8748` | `0.4923` | `0.8998` | `0.9676` | `0.0000` | `0` | `0` |
| `v0.5.0` `+cmt md` | `0.8867` | `0.8673` | `0.5022` | `0.8827` | `0.9596` | `0.0000` | `0` | `0` |

- **Paired bootstrap 95% CI (`10,000` resamples) for `v0.5.0 - v0.4.0` plain `macro_f1`:** mean `+0.0117`, 95% CI **`[-0.0039, +0.0336]`** (spans `0`; no statistical superiority claimed on the silver reference).
- **Markdown median shift diagnosis (`p50: 0.9702 → 0.9610`, `-0.92 pt`, while Markdown `macro_f1` rose `+1.13 pt` from `0.8619 → 0.8732`):** Only `2` editorial pages dropped `>5 pt` (`kalzumeus.com`: `1.0000 → 0.8972`; `nature.com`: `0.9919 → 0.8928`), while `3` large Markdown wins lifted the mean (`bbc.com/news/technology +53.44 pt`, `aphyr.com +32.05 pt`, `ja.wikipedia.org +8.64 pt`).

### Exact Per-Mode Breakdown of the 3 Lowest-F1 Pages

| URL | `plain` F1 (bytes) | `md` F1 (bytes) | `plain+cmt` F1 (bytes) | `md+cmt` F1 (bytes) | Exact Root Cause |
|---|---:|---:|---:|---:|---|
| `https://lwn.net/Articles/950000/` | `0.0000` (`138 B`) | `0.0580` (`152 B`) | `0.0000` (`138 B`) | `0.0580` (`152 B`) | **Genuine miss** (inherited from `v0.4.0` `F1 = 0.0`): selects LWN sidebar in all 4 modes; `p == pc` and `m == mc` identically. |
| `https://www.rfc-editor.org/rfc/rfc9110.html` | `0.0252` (`424 KB`) | `0.0251` (`428 KB`) | `0.0251` (`425 KB`) | `0.0251` (`428 KB`) | **Trafilatura truncation** (`5.2 KB` vs full `425 KB` RFC, `R = 1.000`). Worst page in `v0.5.0` `md` (`0.0251`). |
| `https://news.ycombinator.com/item?id=38600000` | `0.0826` (`1,854 B`) | `0.0826` (`1,854 B`) | `0.0000` (`1,620 B`) | `0.0000` (`1,621 B`) | **Expected `+cmt` shift:** default keeps parent header; `+cmt` selects `<table class="comment-tree">` replies (`0` overlap with Trafilatura's `include_comments=False` `428 B` header; identical `0.0000` F1 across `pc` `1,620 B` and `mc` `1,621 B`). |

---

## 4. Throughput & Peak RSS (`blood 0.0.30` x86_64 & ARM64 Userspace Linux)

### A. Strictly Interleaved (`N = 7` Paired Trials) x86_64 Single-Core (`taskset -c 0`, `blood 0.0.30`)

Summary ranges computed directly from the paired per-trial ratios below (`v0.5.0` commit `97f8dad` vs `v0.4.0`, both compiled with `blood 0.0.30 #b47e811c`):
- **`plain_discard`:** **`+24.9%` to `+52.3%`** faster than `v0.4.0` (median paired per-trial ratio).
- **Materialized `markdown`:** **`+44.4%` to `+61.6%`** faster than `v0.4.0` (median paired per-trial ratio).
- **Materialized `md+cmt` trade-off vs default `markdown`:** throughput overhead **`-13.4%` to `-33.9%`** (`-33.9%` to `-13.4%` delta); Peak RSS delta **`-1.6%` to `+36.8%`** (max `+36.8%` on `dragnet`).

| Corpus | `MiB` | `plain_discard` `v0.4.0 → v0.5.0` `MiB/s` (`IQR`, `RSS`, paired `Δ%`) | Materialized `markdown` `v0.4.0 → v0.5.0` `MiB/s` (`IQR`, `RSS`, paired `Δ%`) | Materialized `md+cmt` `v0.5.0` `MiB/s` (`IQR`, `RSS`, paired vs `md`) |
|---|---:|---|---|---|
| `sh_hold91` | `30.0` | `78.52 (13.8, 5.5 MB) → 105.91 (12.61, 5.2 MB)` (**`+40.9%`**) | `63.16 (6.72, 6.5 MB) → 100.15 (26.2, 6.1 MB)` (**`+61.6%`**) | `75.99 (9.69, 6.0 MB, -1.6% RSS)` (**`-33.9%`**) |
| `dragnet` | `98.38` | `37.73 (8.05, 7.8 MB) → 55.86 (9.71, 4.5 MB)` (**`+52.3%`**) | `33.62 (3.6, 19.1 MB) → 52.44 (6.71, 9.5 MB)` (**`+58.5%`**) | `44.37 (6.8, 13.0 MB, +36.8% RSS)` (**`-23.1%`**) |
| `cetd700` | `57.62` | `48.29 (5.98, 5.7 MB) → 60.78 (4.35, 3.6 MB)` (**`+24.9%`**) | `41.56 (2.91, 17.2 MB) → 60.3 (7.14, 11.1 MB)` (**`+44.9%`**) | `49.47 (3.99, 11.6 MB, +4.5% RSS)` (**`-18.6%`**) |
| `blind68` | `20.4` | `42.7 (9.09, 32.5 MB) → 56.73 (7.76, 10.7 MB)` (**`+39.7%`**) | `35.65 (4.7, 32.1 MB) → 56.26 (10.28, 15.2 MB)` (**`+44.4%`**) | `46.37 (5.12, 15.0 MB, -1.3% RSS)` (**`-13.4%`**) |

### B. ARM64 `PRoot-Distro` Userspace Linux (`live_20`, `5.806 MiB`, `N = 5` Interleaved)

- **Environment disclosure:** `Linux localhost 6.17.0-PRoot-Distro #1 SMP PREEMPT_DYNAMIC Fri, 10 Oct 2025 00:00:00 +0000 aarch64 GNU/Linux` (`PRoot-Distro` userspace Linux, NOT bare-metal kernel), CPU `ARM64 Oryon 8-core (aarch64)`, compiler `blood 0.0.28 (#cfa97bf2, store vintage #b6a0044a)`, library commit `a0afaa6` (byte-identical `.blood` library files to `97f8dad`).
- **Quality & determinism (`live_20`):** `v0.4.0` empty `0/20`, `v0.5.0` empty `0/20`, `v0.5.0` determinism diffs `0/20`, total output bytes `v0.4.0 = 302,185 B` vs `v0.5.0 = 300,152 B`.

| Mode | `v0.4.0` Median (`IQR`, Peak RSS) | `v0.5.0` Median (`IQR`, Peak RSS) | Throughput Delta | Peak RSS Delta |
|---|---:|---:|---:|---:|
| `plain_discard` | `59.64 MiB/s` (`6.04`, `8.0 MB`) | **`90.96 MiB/s`** (`3.94`, **`5.5 MB`**) | **`+52.5%`** | **`-31.3%`** |
| `markdown` | `52.0 MiB/s` (`0.3`, `8.4 MB`) | **`79.08 MiB/s`** (`3.28`, **`5.9 MB`**) | **`+52.1%`** | **`-29.8%`** |

---

## 5. Adversarial Scaling (`1..32 MiB` Plain & `1..16 MiB` Materialized Markdown / `markdown_comments`, `blood 0.0.30`, `taskset -c 0`)

All scaling curves below were measured on the `blood 0.0.30` release binary pinned to core 0 (`taskset -c 0`), verifying near-linear scaling (`α ≈ 0.83–1.06`) and ruling out quadratic `O(N²)` blowup across both plain and materialized Markdown/comment modes.

### A. Plain-Mode Tail Scaling (`1..32 MiB`, `N = 5` Median)

| Hostile Shape | Mode | Global `α` | Stepwise Ratios (`1→2→4→8→16→32M`) | `32 MiB` Median (`IQR`) | `32 MiB` Peak RSS | vs `v0.4.0` `16 MiB` Plain RSS |
|---|---|---:|---|---:|---:|---:|
| `colspan_bomb` (`colspan="9999999"`) | `plain_discard` | `0.938` | `[2.62, 2.12, 1.23, 2.35, 1.91]` (`16M→32M = 1.91×`) | `1,478.5 ms` (`148.8 ms`) | `132.1 MB` | `117.95 MB` *(at half input size)* |
| `misnested_fmt` (`<b><i><div></b>`) | `plain_discard` | `0.906` | `16M→32M = 1.47×` | `924.0 ms` | **`66.3 MB`** | `313.94 MB` *(`4.73×` less RSS at `2×` size)* |
| `comments_storm` (`#comments` storm) | `plain_comments_discard` | `1.057` | — | `1,767.5 ms` | **`88.1 MB`** | *(new mode in `v0.5.0`)* |

### B. Materialized Markdown & `markdown_comments` Scaling (`1..16 MiB`, `N = 3` Median)

| Shape + Mode (`1..16 MiB`) | Global `α` | Stepwise Ratios (`1→2→4→8→16M`) | `1 MiB` `ms / RSS` | `4 MiB` `ms / RSS` | `16 MiB` `ms / RSS` |
|---|---:|---|---|---|---|
| `colspan_bomb_markdown` | `1.048` | `[2.33, 2.41, 1.58, 2.19]` | `51.6 ms / 7.7 MB` | `289.9 ms / 19.5 MB` | `1,000.2 ms /` **`68.5 MB`** |
| `misnested_fmt_markdown` | `0.857` | `[0.96, 3.14, 1.31, 2.43]` | `68.8 ms / 4.2 MB` | `207.6 ms / 10.2 MB` | `660.7 ms /` **`34.2 MB`** |
| `comments_storm_markdown_comments` | `0.830` | `[1.66, 1.33, 2.62, 1.63]` | `85.3 ms / 5.6 MB` | `188.8 ms / 13.1 MB` | `809.4 ms /` **`45.2 MB`** |

*(Scope note: The `blood 0.0.30` scaling suite focuses on the three primary pathological stress shapes above across `1..32 MiB` plain and `1..16 MiB` materialized Markdown/comments modes; the earlier `v0.4.0` `4 MiB` 8-shape matrix was not re-run under `blood 0.0.30`.)*

---

## 6. Multi-Size 4-Mode Fuzzing & Release-Gate Hygiene (`blood 0.0.30`)

### A. Disjoint 4-Mode Multi-Size Fuzzing (`20,000` Cases, `300.93 MB`, `blood 0.0.30`)

- **Corpus & volume:** Structured 26-fragment grammar across `20,000` disjoint `1–256 KiB` cases (`5,000` per mode: `plain`, `markdown`, `plain_comments`, `markdown_comments`), totaling **`300,934,942 B` (`300.93 MB` / `286.99 MiB`)**, mean document size `15,046 B`, wall time `11.152 s` (`taskset -c 0`).
- **Safety & determinism results:**
  - Crashes: **`0 / 20,000`**
  - 2-run determinism diffs: **`0 / 4,000`** (`plain: 0`, `markdown: 0`, `plain_comments: 0`, `markdown_comments: 0`)
  - Danger-tag leaks: **`0`** across all 4 modes (`plain: 0`, `markdown: 0`, `plain_comments: 0`, `markdown_comments: 0`)
  - Raw NBSP leaks: **`0`** across all 4 modes (`plain: 0`, `markdown: 0`, `plain_comments: 0`, `markdown_comments: 0`)
- **Transparent grammar caveats:** The fuzzer is template-combinatorial over valid UTF-8 (not coverage-guided byte-level or invalid-UTF-8 mutation), omits the `4–8 KiB` size band, and runs 2-run determinism verification on `4,000 / 20,000` (`20%`) of cases.
- **Top-5 slowest seeds ranked by normalized scan `ns/B` with `9×` warm replay (`median` & `p95`):**

| Seed | Mode | Input Bytes | Scan `ns/B` | Warm Median `µs` (`MiB/s`) | Warm `p95` `µs` (`MiB/s`) |
|---:|---|---:|---:|---:|---:|
| `9238092803952507347` | `markdown` | `1,528` | `162` | `49` (**`29.7`**) | `67` (**`21.7`**) |
| `8795369812281365034` | `markdown_comments` | `2,891` | `148` | `115` (**`23.9`**) | `234` (**`11.7`**) |
| `16677497606372466199` | `plain_comments` | `171,661` | `137` | `2,495` (**`65.6`**) | `2,676` (**`61.1`**) |
| `7475035665175503797` | `plain_comments` | `58,606` | `123` | `726` (**`76.9`**) | `948` (**`58.9`**) |
| `13005638916058177669` | `markdown_comments` | `1,309` | `112` | `46` (**`27.1`**) | `103` (**`12.1`**) |

### B. Release-Gate Verification, Security Scan & Dictionary Transparency (`97f8dad`)

- **Toolchain & release gate (`blood 0.0.30 (#b47e811c, store vintage #0a10e4f8)`, clean checkout `97f8dad681696f77f6113b1c3fdcb2933ce6ef8a`, `0` dirty files):**
  - `package.blood`: `name: "setaccio_html"`, `version: "0.5.0"`, `toolchain: "0.0.30"`, `caps: []`
  - `blood load .`: `ok: load`
  - `blood check --all-errors`: `ok: check`
  - `blood lint`: `ok: 0 lint findings`
  - `blood test --release`: `ok listed=0 picked=104 executed=104 passed=104 failed=0 skipped=0 refused=0` (**`104 / 104` passed**)
- **Security scan (`\b(unsafe|extern)\b|@(ptr|ffi)\b`):** **`0` matches** across all 4 library files (`types.blood`, `html_dom.blood`, `html_clean.blood`, `html_extract.blood`). The sole match across all `*.blood` files is the English string literal `"zero unsafe code"` inside a synthetic HTML test fixture (`setaccio_html_tests.blood:1156`). Compile-time `caps: []` enforces zero FFI, bridge, or host capabilities.
- **Exhaustive dictionary & inline-literal disclosure (`97f8dad`):**
  - Decoded directly from `html_clean.blood`: **`187`** PHF tokens (2B), **`158`** text DAAC terminal strings plus `5` inline `<6 B` tokens (`©`, `gdpr`, `p.iva`, `login`, `trial`) (2A), and **`145`** `cmp_heavy` DAAC terminal strings (2C) — **`0` URL or domain-name rules in all 3 tables**.
  - Inline domain-like string literals across all 4 library files outside tables 2A/2B/2C: `0` in `types.blood`, `0` in `html_dom.blood`, `0` in `html_extract.blood`, and `13` generic social/author-profile URL patterns in `html_clean.blood` (`bsky.app/profile/`, `disqus.com`, `facebook.com/sharer`, `github.com`, `linkedin.com/in/`, `linkedin.com/share`, `reddit.com/submit`, `substack.com`, `threads.net/@`, `twitter.com/`, `twitter.com/intent`, `x.com/`, `x.com/intent`) — zero publisher or benchmark domain rules.
  - **Complete disclosure of legacy CMS, platform, and third-party ad/CMP/comment-widget CSS tokens in tables 2A/2B/2C:**
    - **MediaWiki** (since `v0.4.0`): `ambox`, `cmbox`, `mbox`, `ombox`, `tmbox`, `navbox`, `editsection`, `mw-editsection`
    - **GitHub** (since `v0.4.0`): `gh-header-actions`, `timeline-comment-actions`, `edit on github`
    - **WordPress:** `screen-reader-text` (since `v0.4.0`), `textwidget` (added in `v0.5.0`)
    - **Blogger** (added in `v0.5.0`): `blogger`, `blogcomments`
    - **MailOnline** (single-publisher CMP/ad CSS class token): `mol ads cmp` (`mol-ads-cmp` since `v0.4.0`), `mol ads` prefix (added in `v0.5.0`)
    - **Third-party CMP / ad / comment widgets:** `onetrust`, `cookiebot`, `didomi`, `trustarc`, `qc cmp`, `adsense`, `disqus`, `livefyre`, `spotim`, `viafoura`, `coral` (added in `v0.5.0`), `coral talk`, `outbrain`, `taboola`, `mgid`, `revcontent`, `zergnet`
