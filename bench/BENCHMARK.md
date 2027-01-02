# `setaccio_html` v0.6.0 — Apples-to-Apples Scientific Benchmark Report

This report documents the empirical evaluation of **`setaccio_html` v0.6.0** (MIT license, Pure Blood `0.0.30 (#b47e811c, store vintage #0a10e4f8)`, `caps: []`, zero `unsafe`, zero `extern`, zero FFI, zero external dependencies, zero ML) compared strictly apples-to-apples against **`setaccio_html` v0.5.0**: both binaries were built with the exact same **`blood 0.0.30`** toolchain and re-scored identically under the exact same 4-shingle micro-F1 / macro-F1 / `p10/p50/min` / `W/L/T` evaluator so every reported delta is unconfounded.

Evaluation scope across 6 sections:
1. **Binary sizes, SHA-256 hashes & `readelf -SW` section breakdown** on x86_64 (`blood 0.0.30`: `v0.5.0` **`680,504 B` (`664.6 KiB`)** vs `v0.6.0` **`703,688 B` (`687.2 KiB`)**, `+23,184 B` / `+22.6 KiB`), plus clearly labeled carried-forward cross-language rival sizes.
2. **All 9 academic corpora** (`3,895` unique pages / `3,986` evaluations including `sh_obf91`, an obfuscated mirror of `sh_hold91`) plus **`dragnet_content`** (`1,379`) across all **4 unconfounded modes** (`plain`, `markdown`, `plain_comments`, `markdown_comments`), with full `v0.5.0 → v0.6.0` deltas, `W/L/T`, `emp`, and **`40/40`** 2-run bit-exact SHA-256 determinism (`16,936` file-runs / `16,216` GT-evals per pass × 2, `100%` match).
3. **Frozen modern-web holdout (`blind68`)** (`68` pages, `20.40 MiB`, evaluated post-hoc against a `trafilatura 2.4.0` silver reference) across all 4 modes with exact SHA-256 prefixes.
4. **Strictly interleaved `N = 9` pinned single-core (`taskset -c 0`, host loadavg `31.87`, `blood 0.0.30`) throughput & Peak RSS** across `sh_181`, `cetd700`, `dragnet`, and `blind68` in `plain`, `markdown`, and `plain_comments` (all 12 rows), reporting median ms, **IQR `[p25, p75]`**, MiB/s, delta %, and Peak RSS.
5. **All 7 adversarial `16 MiB` stress patterns** (`colspan_rows_16m`, `colspan_cells_16m`, `card_attr_16m`, `deep_nest_16m`, `attr_storm_16m`, `misnested_fmt_16m`, `misnested_txt_16m`, `mode=plain`, `N = 3` interleaved, `taskset -c 0`), **linear prose scaling (`1 → 4 → 16 → 32 MiB`)**, and **`8,192`-level deep nesting + embedded `\x00` NUL safety**.
6. **`20,000`-execution 4-mode fuzzing** (`seed=20270102`, `5,000` unique docs, `3,109,808 B` / `2.97 MiB` per mode), machine-verified release gate (**`135/135`** `--release` tests, **`0`** lint findings, `caps: []`, zero `unsafe`/`extern`/FFI, CLI fail-closed exit code `2`), static matcher hygiene, and disclosed caveats.

---

## 1. Binary Sizes, `readelf -SW` Breakdown & Reference Rivals

Both `v0.5.0` and `v0.6.0` were compiled as standalone stripped x86_64 release benchmark runner executables (`sh_runner.main`) using `blood 0.0.30 (#b47e811c, store vintage #0a10e4f8)`.

### A. Stripped Binary Size Comparison

| Implementation | Target / Toolchain | Stripped Size | Delta / Ratio vs `v0.6.0` | SHA-256 |
|---|---|---:|---:|---|
| `setaccio_html v0.5.0` | x86_64 (`blood 0.0.30`) | `680,504 B` (`664.6 KiB`) | `-23,184 B` (`-22.6 KiB`) | `c6be38acc9c4a3d1302463a12a000bbc48217d5ebc956cee6c5badc6195c63d5` |
| **`setaccio_html v0.6.0`** | x86_64 (`blood 0.0.30`) | **`703,688 B` (`687.2 KiB`)** | **`1.00×`** (`+23,184 B` / `+22.6 KiB` vs `v0.5.0`) | `b9037fa7fe36f99eba46b9921f4d2b9fcdd9af688628038a15df0bd4357b8ece` |
| `dom_smoothie 0.14.0` *(ref, `v0.3.0`)* | x86_64 (Rust LTO + strip) | `2.16 MB` (`2,211 KiB`) | `3.22×` larger | *(carried forward; not re-run in `v0.6.0`)* |
| `rs-trafilatura 0.2.2` *(ref, `v0.3.0`)* | x86_64 (Rust LTO + strip) | `5.35 MB` (`5,478 KiB`) | `7.97×` larger | *(carried forward; not re-run in `v0.6.0`)* |
| `go-trafilatura v1.12.3` *(ref, `v0.3.0`)* | x86_64 (Go `1.25.0`, `-s -w`) | `13.12 MB` (`13,435 KiB`) | `19.6×` larger | *(carried forward; not re-run in `v0.6.0`)* |
| `py-trafilatura 2.4.0` *(ref)* | `CPython + lxml` | Interpreter + extensions | — | *(used as silver reference in Section 3)* |

### B. `readelf -SW` Key Section Summary (x86_64, `blood 0.0.30`)

| ELF Section | `v0.5.0` | `v0.6.0` | Delta (`v0.6.0 - v0.5.0`) |
|---|---:|---:|---:|
| `.text` | `0x8c86c` (`575,596 B`) | `0x8e5ec` (`583,148 B`) | `+7,552 B` |
| `.rodata` | `0x0de80` (`56,960 B`) | `0x12a48` (`76,360 B`) | `+19,400 B` |
| `.blood_loc` | `0x0027e` (`638 B`) | `0x0028d` (`653 B`) | `+15 B` |
| `.blood_blame` | `0x06524` (`25,892 B`) | `0x077f8` (`30,712 B`) | `+4,820 B` |
| `.eh_frame_hdr` | `0x00024` (`36 B`) | `0x00024` (`36 B`) | `0 B` |
| `.eh_frame` | `0x00078` (`120 B`) | `0x00078` (`120 B`) | `0 B` |
| `.data.rel.ro` | `0x02f90` (`12,176 B`) | `0x00e60` (`3,680 B`) | `-8,496 B` |
| `.data` | `0x00009` (`9 B`) | `0x00009` (`9 B`) | `0 B` |

The `.data.rel.ro` drop (`-8,496 B`) reflects migrating pointer-array tables into flat read-only byte pools (`PAT_POOL`, `FLAT_CMT_POOL`) and compact static lookup tables (`ENT_PHF`, `WIN1252_LUT`, `HOT_ATTR_DAAC`, `BP_ATTR_DAAC`, extended PHF `187 → 240` keys) in `.rodata` (`+19,400 B`).

---

## 2. Academic Corpora Across All 4 Unconfounded Modes (`v0.5.0` vs `v0.6.0`)

- **Apples-to-apples re-scoring:** Both `v0.5.0` (`c6be38ac...`) and `v0.6.0` (`b9037fa7...`) were compiled with the identical `blood 0.0.30` toolchain and re-scored identically using the same ScrapingHub 4-shingle evaluator: micro-averaged **`f1`**, per-document **`macro`**, quantiles **`p10/p50/min`**, empty-output count **`emp`**, and per-page **`W/L/T`** (`v0.5.0 → v0.6.0`). Earlier `v0.5.0` report numbers computed with a prior evaluator revision are superseded by the re-scored `v0.5.0` baseline below.
- **Unconfounded 4-mode protocol:** `plain` and `plain_comments` (`include_comments: true`) share identical formatting options; `markdown` (with `include_h1: true, include_figures: true`) and `markdown_comments` (`include_comments: true`) isolate `include_comments` alone.
- **2-run bit-exact determinism:** All **`40/40`** `(corpus, mode)` checks (`16,936` file-runs / `16,216` GT-evals per pass × 2) passed with **`100%` SHA-256 match** (zero diffs across all 9 academic corpora + `blind68`).

### A. Default `plain` & `markdown` (`v0.5.0 → v0.6.0`, Same `blood 0.0.30` Evaluator)

| Corpus | `N` | `v0.5.0 → v0.6.0` `plain` `f1` (`macro`, `p10/p50/min`, `emp`) | `plain` Δ (`W/L/T`) | `v0.5.0 → v0.6.0` `markdown` `f1` (`macro`, `p10/p50/min`, `emp`) | `markdown` Δ (`W/L/T`) |
|---|---:|---|---|---|---|
| `sh_hold91` | `91` | `0.9702 → 0.9702` (`0.9685`, `0.920/0.989/0.771`, `e=0`) | `+0.00 pt` (`0/0/91`) | `0.9587 → 0.9587` (`0.9559`, `0.888/0.976/0.759`, `e=0`) | `+0.00 pt` (`0/0/91`) |
| `sh_obf91` *(mirror)* | `91` | `0.9500 → 0.9500` (`0.9410`, `0.877/0.976/0.106`, `e=0`) | `+0.00 pt` (`0/0/91`) | `0.9358 → 0.9358` (`0.9260`, `0.835/0.959/0.105`, `e=0`) | `+0.00 pt` (`0/0/91`) |
| `cpe71` | `71` | `0.9435 → 0.9435` (`0.9290`, `0.857/0.973/0.000`, `e=0`) | `+0.00 pt` (`0/0/71`) | `0.9471 → 0.9471` (`0.9327`, `0.859/0.976/0.000`, `e=0`) | `+0.00 pt` (`0/0/71`) |
| `read115` | `115` | `0.9590 → 0.9590` (`0.9496`, `0.893/0.989/0.292`, `e=0`) | `+0.00 pt` (`0/0/115`) | `0.9660 → 0.9660` (`0.9577 → 0.9578`, `0.915/0.992/0.297`, `e=0`) | `+0.00 pt` (`1/0/114`) |
| `cleaneval` | `738` | `0.9095 → 0.9081` (`0.8866 → 0.8843`, `0.680→0.672/0.963/0.000`, `e=0`) | `-0.14 pt` (`4/5/729`) | `0.9104 → 0.9090` (`0.8876 → 0.8853`, `0.683→0.674/0.963/0.000`, `e=0`) | `-0.14 pt` (`4/5/729`) |
| `gt2017` | `180` | `0.8745 → 0.8753` (`0.8444 → 0.8453`, `0.577/0.933/0.000`, `e=0`) | **`+0.08 pt`** (`6/1/173`) | `0.8674 → 0.8681` (`0.8331 → 0.8341`, `0.521/0.933/0.000`, `e=0`) | **`+0.07 pt`** (`6/1/173`) |
| `l3s621` | `621` | `0.9194 → 0.9271` (`0.9045 → 0.9155`, `0.775→0.805/0.958→0.959/0.000`, `e=0`) | **`+0.77 pt`** (`33/13/575`) | `0.9205 → 0.9282` (`0.9056 → 0.9166`, `0.775→0.807/0.958→0.960/0.000`, `e=0`) | **`+0.77 pt`** (`36/12/573`) |
| `cetd700` | `700` | `0.9172 → 0.9172` (`0.9056`, `0.725/0.955/0.063`, `e=0`) | `+0.00 pt` (`3/0/697`) | `0.9183 → 0.9184` (`0.9067 → 0.9068`, `0.726/0.957/0.063`, `e=0`) | `+0.01 pt` (`3/0/697`) |
| `dragnet` | `1,379` | `0.8438 → 0.8438` (`0.7981 → 0.7984`, `0.336→0.334/0.932/0.000`, `e=2→1`) | `+0.00 pt` (`94/34/1251`) | `0.8461 → 0.8459` (`0.8007 → 0.8008`, `0.337/0.932/0.000`, `e=2→1`) | `-0.02 pt` (`99/38/1242`) |
| **`dragnet_content`** | `1,379` | `0.9092 → 0.9213` (`0.8807 → 0.9005`, `0.667→0.776/0.963→0.964/0.000`, `e=2→1`) | **`+1.21 pt`** (`114/15/1250`) | `0.9113 → 0.9235` (`0.8834 → 0.9034`, `0.681→0.787/0.964→0.965/0.000`, `e=2→1`) | **`+1.22 pt`** (`118/20/1241`) |

### B. Opt-In `include_comments=true` (`plain_comments` & `markdown_comments`, `v0.5.0 → v0.6.0`)

| Corpus | `N` | `v0.5.0 → v0.6.0` `plain_comments` `f1` (`macro`, `p10/p50/min`, `emp`) | `pc` Δ (`W/L/T`) | `v0.5.0 → v0.6.0` `markdown_comments` `f1` (`macro`, `p10/p50/min`, `emp`) | `mc` Δ (`W/L/T`) |
|---|---:|---|---|---|---|
| `sh_hold91` | `91` | `0.9583 → 0.9584` (`0.9496 → 0.9497`, `0.907/0.983/0.098`, `e=0`) | `+0.01 pt` (`4/0/87`) | `0.9467 → 0.9469` (`0.9371 → 0.9373`, `0.861/0.973/0.097`, `e=0`) | `+0.02 pt` (`4/0/87`) |
| `sh_obf91` | `91` | `0.9500 → 0.9500` (`0.9410`, `0.877/0.976/0.106`, `e=0`) | `+0.00 pt` (`0/0/91`) | `0.9358 → 0.9358` (`0.9260`, `0.835/0.959/0.105`, `e=0`) | `+0.00 pt` (`0/0/91`) |
| `cpe71` | `71` | `0.9088 → 0.9139` (`0.8902 → 0.8957`, `0.788/0.944→0.949/0.000`, `e=0`) | **`+0.51 pt`** (`6/0/65`) | `0.9127 → 0.9178` (`0.8939 → 0.8995`, `0.788/0.950→0.960/0.000`, `e=0`) | **`+0.51 pt`** (`6/0/65`) |
| `read115` | `115` | `0.9515 → 0.9517` (`0.9388 → 0.9389`, `0.873/0.988/0.232`, `e=0`) | `+0.02 pt` (`2/1/112`) | `0.9569 → 0.9571` (`0.9452 → 0.9454`, `0.873/0.989/0.297`, `e=0`) | `+0.02 pt` (`4/2/109`) |
| `cleaneval` | `738` | `0.9140 → 0.9143` (`0.8930 → 0.8934`, `0.698/0.963→0.964/0.000`, `e=0`) | `+0.03 pt` (`8/3/727`) | `0.9148 → 0.9152` (`0.8939 → 0.8943`, `0.700/0.964→0.965/0.000`, `e=0`) | `+0.04 pt` (`8/3/727`) |
| `gt2017` | `180` | `0.8652 → 0.8675` (`0.8338 → 0.8364`, `0.577/0.928/0.000`, `e=0`) | **`+0.23 pt`** (`17/0/163`) | `0.8581 → 0.8601` (`0.8229 → 0.8252`, `0.521/0.928→0.929/0.000`, `e=0`) | **`+0.20 pt`** (`17/0/163`) |
| `l3s621` | `621` | `0.9102 → 0.9162` (`0.8916 → 0.9001`, `0.735→0.766/0.956→0.957/0.000`, `e=0`) | **`+0.60 pt`** (`34/10/577`) | `0.9112 → 0.9173` (`0.8926 → 0.9011`, `0.732→0.766/0.956→0.958/0.000`, `e=0`) | **`+0.61 pt`** (`37/9/575`) |
| `cetd700` | `700` | `0.9375 → 0.9388` (`0.9330 → 0.9344`, `0.843→0.846/0.957→0.959/0.489→0.494`, `e=0`) | **`+0.13 pt`** (`114/7/579`) | `0.9389 → 0.9402` (`0.9344 → 0.9358`, `0.844→0.846/0.959→0.960/0.489→0.494`, `e=0`) | **`+0.13 pt`** (`113/8/579`) |
| `dragnet` | `1,379` | `0.9074 → 0.9131` (`0.8864 → 0.8945`, `0.725→0.746/0.953→0.956/0.000`, `e=1`) | **`+0.57 pt`** (`184/22/1173`) | `0.9093 → 0.9148` (`0.8887 → 0.8966`, `0.734→0.757/0.955→0.957/0.000`, `e=1`) | **`+0.55 pt`** (`185/27/1167`) |
| `dragnet_content` | `1,379` | `0.8361 → 0.8435` (`0.7884 → 0.7979`, `0.315→0.329/0.925→0.932/0.000`, `e=1`) | **`+0.74 pt`** (`180/18/1181`) | `0.8385 → 0.8457` (`0.7911 → 0.8004`, `0.315→0.330/0.926→0.932/0.000`, `e=1`) | **`+0.72 pt`** (`182/22/1175`) |

### C. `40/40` 2-Run Bit-Exact SHA-256 Determinism (`v0.6.0`)

All **`40/40`** `(corpus, mode)` pairs passed two independent runs with identical SHA-256 output digests (`all_ok: true`, **`16,936` file-runs** / **`16,216` GT-evals** per pass × 2, `100%` match; 16-hex prefixes shown):

| Corpus (`files_in_dir` / `gt_pages`) | `plain` | `markdown` | `plain_comments` | `markdown_comments` |
|---|---|---|---|---|
| `sh_hold91` (`181` / `91`) | `18fe47731032e558` | `272333971bb89f2f` | `829eca550d3e3b5c` | `520bdd2239954502` |
| `sh_obf91` (`181` / `91`) | `29398120844ce59b` | `6c3eee1970e2937d` | `421a216145866481` | `6c3eee1970e2937d` |
| `cpe71` (`71` / `71`) | `e54e40eb7f23a416` | `6ae3a2f8c05afeb8` | `faae9f6c175abe43` | `b4d7f71c5ce096da` |
| `read115` (`115` / `115`) | `272395de294d6b3e` | `26d396ca656434b1` | `de97d5b4b59ed6a0` | `b3a4640bf30d37a2` |
| `cleaneval` (`738` / `738`) | `c935998fc58b1f39` | `bad2495b09a40ef8` | `c0a7841a66ba94f5` | `8f476cd7c837214c` |
| `gt2017` (`180` / `180`) | `b7d2789024dafc93` | `a9bdda8c99127979` | `72b430bdb004830a` | `e4cf0abba2bb88ed` |
| `l3s621` (`621` / `621`) | `830148c913f76116` | `553b10be15967228` | `2e7beebae87031ca` | `c0ccd618101612de` |
| `cetd700` (`700` / `700`) | `f5099f4222ec89f5` | `0f0ea7336ae20b22` | `046672fbdec0d488` | `275614572723fb81` |
| `dragnet` (`1,379` / `1,379`) | `3d3a6e5d58c0818b` | `4b94f99eaa1bdb71` | `bcece6717b3c1fc0` | `0f2e590bfaf62c77` |
| `blind68` (`68` / `68`) | `aec4e7f377a23a78` | `ad05c1c4aa655b88` | `5f459a1ace5497ef` | `b6469a670511dc9b` |

### D. Transparent Error & Regression Notes

- **`cleaneval` default (`0.9095 → 0.9081`, `-0.14 pt`, `4/5/729`; `markdown` `0.9104 → 0.9090`, `-0.14 pt`, `4/5/729`):** Driven by 4 verified user-comment threads that `v0.6.0` prunes in default mode plus 1 minor `-0.3 pt` sidebar diff. Under opt-in `include_comments=true`, `cleaneval` rises slightly (`plain_comments`: `0.9140 → 0.9143`, `8/3/727`; `markdown_comments`: `0.9148 → 0.9152`, `8/3/727`).
- **`read115`:** Disclosed verbatim across all 4 modes: `plain` `0/0/115` (`0.9590 → 0.9590`, `+0.00 pt`), `markdown` `1/0/114` (`0.9660 → 0.9660`, `macro` `0.9577 → 0.9578`, `+0.00 pt`), `plain_comments` `2/1/112` (`0.9515 → 0.9517`, `+0.02 pt`), and `markdown_comments` `4/2/109` (`0.9569 → 0.9571`, `+0.02 pt`).
- **`dragnet` default & empty-output count (`emp: 2 → 1`):** `plain` holds flat at `0.8438 → 0.8438` (`+0.00 pt`, `94/34/1251`, `macro` `0.7981 → 0.7984`), while `markdown` edges from `0.8461 → 0.8459` (`-0.02 pt`, `99/38/1242`, `macro` `0.8007 → 0.8008`). Short `hentry` photo-post protection rescues the photo-post page that went empty in `v0.5.0`, bringing `emp` from `2 → 1` across both `dragnet` and `dragnet_content` while lifting `dragnet_content` by **`+1.21 pt`** (`plain`, `p10` `0.667 → 0.776`) and **`+1.22 pt`** (`markdown`, `p10` `0.681 → 0.787`).
- **`l3s621` (`+0.77 pt`, `33/13/575`; `markdown` `+0.77 pt`, `36/12/573`):** Driven primarily by HTML5 table-scope implicit close for `<td>`/`<th>`/`<tr>` rescuing unclosed-tag collapses, lifting `p10` from `0.775 → 0.805` (`plain`) and `0.775 → 0.807` (`markdown`).
- **`cpe71 +comments` (`+0.51 pt`, `6/0/65` in both `pc` and `mc`):** Driven by JS comment-widget chrome stripping inside `F_COMMENT_BOX` (zero losses on `cpe71`).
- **`sh_obf91` (`+0.00 pt`, `0/0/91` across all 4 modes):** Zero regressions and unchanged behavior under obfuscated class/id tokens.

---

## 3. Frozen Modern-Web Holdout (`blind68`, `68` Pages, `20.40 MiB` — Evaluated Post-Hoc, Silver Reference)

> **Provenance & role disclosure:** `blind68` (`68` pages, `20.40 MiB`) is a frozen modern-web holdout evaluated post-hoc against **`trafilatura 2.4.0`** as a **silver reference** (not human-annotated ground truth). As disclosed in `v0.5.0`, 12 disagreements were inspected during prior verification; it is therefore classified as a post-hoc frozen holdout rather than an untouched double-blind test.

| Mode | `v0.5.0` `f1` (`macro`, `p10/p50/min`, `emp`) | `v0.6.0` `f1` (`macro`, `p10/p50/min`, `emp`) | Δ (`W/L/T`) | 2-Run SHA-256 |
|---|---|---|---:|---|
| **`plain`** | `0.9125` (`0.8807`, `0.492/0.971/0.000`, `e=0`) | **`0.9159`** (`0.8884`, `0.604/0.971/0.000`, `e=0`) | **`+0.34 pt`** (`1/0/67`) | `aec4e7f377a23a78` (`ok`) |
| **`markdown`** | `0.9049` (`0.8732`, `0.502/0.961/0.025`, `e=0`) | **`0.9088`** (`0.8817`, `0.660/0.961/0.025`, `e=0`) | **`+0.39 pt`** (`1/0/67`) | `ad05c1c4aa655b88` (`ok`) |
| `plain_comments` | `0.9079` (`0.8748`, `0.492/0.968/0.000`, `e=0`) | `0.9079` (`0.8748`, `0.492/0.968/0.000`, `e=0`) | `+0.00 pt` (`0/0/68`) | `5f459a1ace5497ef` (`ok`) |
| `markdown_comments` | `0.9002` (`0.8673`, `0.502/0.960/0.000`, `e=0`) | `0.9002` (`0.8673`, `0.502/0.960/0.000`, `e=0`) | `+0.00 pt` (`0/0/68`) | `b6469a670511dc9b` (`ok`) |

On `blind68`, `v0.6.0` lifts `p10` from `0.492 → 0.604` (`plain`) and `0.502 → 0.660` (`markdown`) with zero losses (`1/0/67`) and `100%` 2-run bit-exact determinism across all 4 modes.

---

## 4. Interleaved Single-Core Throughput & Peak RSS (`N = 9`, `taskset -c 0`, `blood 0.0.30`)

Both `v0.5.0` and `v0.6.0` were compiled with `blood 0.0.30` and benchmarked in strictly interleaved `N = 9` trials pinned to core `0` (`taskset -c 0`, host loadavg before speed run: `31.87 27.60 24.72 23/2470 1121131`). Both median wall time and **interquartile range (`IQR [p25, p75]`)** are reported across all 12 `(corpus, mode)` rows:

| Corpus : Mode | `MiB` | `v0.5.0` Median (`IQR [p25, p75]`, `MiB/s`, `RSS`) | `v0.6.0` Median (`IQR [p25, p75]`, `MiB/s`, `RSS`) | Speed Δ | RSS Δ |
|---|---:|---|---|---:|---:|
| `sh_181:plain` | `30.00` | `307.9 ms` (`[274.9, 372.2]`, `97.45 MiB/s`, `6.05 MB`) | **`279.1 ms`** (`[273.6, 283.2]`, **`107.51 MiB/s`**, `5.96 MB`) | **`+10.3%`** | `-0.09 MB` |
| `sh_181:markdown` | `30.00` | `300.0 ms` (`[282.8, 326.8]`, `100.00 MiB/s`, `6.14 MB`) | **`295.5 ms`** (`[267.2, 329.9]`, **`101.52 MiB/s`**, `6.22 MB`) | **`+1.5%`** | `+0.08 MB` |
| `sh_181:plain_comments` | `30.00` | `498.1 ms` (`[465.1, 519.0]`, `60.23 MiB/s`, `6.14 MB`) | **`402.5 ms`** (`[399.8, 426.7]`, **`74.55 MiB/s`**, `6.13 MB`) | **`+23.8%`** | `-0.01 MB` |
| `cetd700:plain` | `57.62` | `1,126.1 ms` (`[1,082.4, 1,209.2]`, `51.17 MiB/s`, `10.87 MB`) | **`1,125.7 ms`** (`[1,065.6, 1,216.0]`, **`51.19 MiB/s`**, `10.76 MB`) | `0.0%` | `-0.11 MB` |
| `cetd700:markdown` | `57.62` | `1,310.1 ms` (`[1,170.4, 1,315.2]`, `43.98 MiB/s`, `11.09 MB`) | `1,406.2 ms` (`[1,225.9, 1,426.3]`, `40.98 MiB/s`, `11.05 MB`) | **`-6.8%`** | `-0.04 MB` |
| `cetd700:plain_comments` | `57.62` | `1,499.1 ms` (`[1,415.3, 1,706.7]`, `38.44 MiB/s`, `11.37 MB`) | `1,503.4 ms` (`[1,415.2, 1,536.7]`, `38.33 MiB/s`, `11.33 MB`) | `-0.3%` | `-0.04 MB` |
| `dragnet:plain` | `98.38` | `1,595.3 ms` (`[1,426.6, 1,837.2]`, `61.67 MiB/s`, `9.48 MB`) | `1,667.7 ms` (`[1,546.9, 1,803.5]`, `58.99 MiB/s`, `9.51 MB`) | **`-4.3%`** | `+0.03 MB` |
| `dragnet:markdown` | `98.38` | `1,802.5 ms` (`[1,779.2, 1,830.2]`, `54.58 MiB/s`, `9.42 MB`) | **`1,698.5 ms`** (`[1,637.8, 1,740.4]`, **`57.92 MiB/s`**, `9.55 MB`) | **`+6.1%`** | `+0.13 MB` |
| `dragnet:plain_comments` | `98.38` | `2,276.0 ms` (`[2,262.1, 2,694.7]`, `43.22 MiB/s`, `12.99 MB`) | `2,621.2 ms` (`[2,502.2, 2,708.0]`, `37.53 MiB/s`, `12.84 MB`) | **`-13.2%`** | `-0.15 MB` |
| `blind68:plain` | `20.40` | `410.2 ms` (`[394.0, 451.8]`, `49.72 MiB/s`, `15.11 MB`) | **`401.7 ms`** (`[388.1, 490.8]`, **`50.77 MiB/s`**, `15.13 MB`) | **`+2.1%`** | `+0.02 MB` |
| `blind68:markdown` | `20.40` | `454.9 ms` (`[425.4, 462.2]`, `44.84 MiB/s`, `15.21 MB`) | **`379.4 ms`** (`[368.1, 458.3]`, **`53.76 MiB/s`**, `15.02 MB`) | **`+19.9%`** | `-0.19 MB` |
| `blind68:plain_comments` | `20.40` | `576.2 ms` (`[519.9, 602.2]`, `35.40 MiB/s`, `15.12 MB`) | **`465.1 ms`** (`[416.6, 478.0]`, **`43.85 MiB/s`**, `14.64 MB`) | **`+23.9%`** | `-0.48 MB` |

**Transparent trade-off summary:** Throughput improves on `sh_181` (`+10.3%` plain / `+1.5%` markdown / `+23.8%` plain_comments), `blind68` (`+2.1%` plain / `+19.9%` markdown / `+23.9%` plain_comments), and `dragnet:markdown` (`+6.1%`), with `cetd700:plain` flat (`0.0%`). Regressions occur in `cetd700:markdown` (`-6.8%`), `cetd700:plain_comments` (`-0.3%`), `dragnet:plain` (`-4.3%`), and `dragnet:plain_comments` (`-13.2%`), partly reflecting host contention (`loadavg 31.87`) and the added comment-pruning and HTML5 table-scope safety work in `v0.6.0`. Peak RSS stays essentially flat or lower (`-0.48 MB` to `+0.13 MB` across all 12 rows).

---

## 5. Adversarial `16 MiB` Stress, Linear Prose Scaling & Deep-Nesting / NUL Safety

### A. Adversarial `16 MiB` Peak RSS & Speed (`v0.5.0 → v0.6.0`, `mode=plain`, `N = 3` Interleaved, `taskset -c 0`)

Packed `colspan`/`rowspan` storage in `SpanNode.other_tag_slot`, `SLOT_INLINE_BIT` for simple `<tr>`, single-text-leaf element fusion (`SPAN_INLINE_TEXT_BIT`), SIMD `std.simd.u8x32` `count_non_ws_and_punct`, lazy 64-slot `AttrMemoCache`, and slab-hoisted sweeps yield the following results across all 7 adversarial patterns:

| Hostile Pattern | Exact Bytes | `v0.5.0` `ms` | `v0.6.0` `ms` | Speed Δ | `v0.5.0` RSS | `v0.6.0` RSS | RSS Δ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `colspan_rows_16m` | `16,777,247` | `1,018.2 ms` | **`791.4 ms`** | **`+28.6%`** | `66.10 MB` | **`42.02 MB`** | **`-24.07 MB` (`-36.4%`)** |
| `colspan_cells_16m` | `16,777,250` | `1,395.5 ms` | **`1,175.9 ms`** | **`+18.7%`** | `93.28 MB` | **`62.92 MB`** | **`-30.36 MB` (`-32.5%`)** |
| `card_attr_16m` | `16,283,724` | `896.5 ms` | `1,026.1 ms` | **`-12.6%`** | `42.44 MB` | **`38.01 MB`** | **`-4.43 MB` (`-10.4%`)** |
| `deep_nest_16m` | `5,500,046` | `89.5 ms` | `91.1 ms` | `-1.8%` | `12.80 MB` | **`12.75 MB`** | `-0.04 MB` (`-0.3%`) |
| `attr_storm_16m` | `17,112,770` | `767.5 ms` | **`634.3 ms`** | **`+21.0%`** | `40.60 MB` | **`36.79 MB`** | **`-3.80 MB` (`-9.4%`)** |
| `misnested_fmt_16m` | `16,777,233` | `478.0 ms` | **`467.8 ms`** | **`+2.2%`** | `41.92 MB` | `41.96 MB` | `+0.04 MB` (`+0.1%`) |
| `misnested_txt_16m` | `16,777,214` | `331.3 ms` | **`270.1 ms`** | **`+22.7%`** | `34.28 MB` | `34.28 MB` | `0.00 MB` (`0.0%`) |

*(Differences of `0.01 MB` in `v060 - v050` reflect rounding to 2 decimals of the underlying byte measurements.)*

### B. Linear Prose Scaling (`1 → 4 → 16 → 32 MiB`, `v0.6.0`, `mode=plain`, `taskset -c 0`)

| Input Target | Exact Bytes | Wall Time (`ms`) | Throughput (`MiB/s`) | Peak RSS (`MB`) | Stepwise Time / RSS Ratio |
|---|---:|---:|---:|---:|---:|
| `1 MiB` | `1,048,588` | `102.7` | `9.7` | `6.16` | — |
| `4 MiB` | `4,194,314` | `297.1` | `13.5` | `14.05` | `2.89×` / `2.28×` *(vs `1 MiB`)* |
| `16 MiB` | `16,777,218` | `871.7` | `18.4` | `50.42` | `2.93×` / `3.59×` *(vs `4 MiB`)* |
| `32 MiB` | `33,554,376` | `1,482.1` | `21.6` | `97.02` | `1.70×` / `1.92×` *(vs `16 MiB`)* |

Both runtime and Peak RSS scale linearly `O(N)` through `32 MiB` (`102.7 → 297.1 → 871.7 → 1,482.1 ms`, `6.16 → 14.05 → 50.42 → 97.02 MB`) with no super-linear blowup.

### C. Deep Nesting & Embedded `\x00` NUL Safety

Converting `emit_plain_text_node` and `emit_markdown_node` to bounded `O(1)`-stack iterative traversals and adding SIMD `next_nul` NUL-byte stripping with C0/DEL SNEU handling were verified on **`8,192`-level deep nesting with embedded `\x00` bytes**:

| Mode | Crashes | NUL Leaks | Output Length |
|---|---:|---:|---:|
| `plain` | `0` | `0` | `15` |
| `markdown` | `0` | `0` | `15` |

---

## 6. Fuzzing, Release-Gate Verification & Static Matcher Hygiene

### A. 4-Mode Fuzzing (`20,000` Total Executions, `seed=20270102`, `blood 0.0.30`)

- **Coverage:** `5,000` unique synthetic documents (`3,109,808 B` / `2.97 MiB` input per mode) × **4 modes** = **`20,000` total executions**, incorporating embedded NULs (`\x00`), malformed UTF-8, unclosed tables, and deep nesting.

| Mode | Docs | Time (`sec`) | Crashes | `nul_leaks` | `nbsp_leaks` | `danger_leaks` | `bit_exact` | SHA-256 Prefix |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `plain` | `5,000` | `0.27` | `0` | `0` | `0` | `0` | `true` | `8f4f4ba791833ea7` |
| `plain_comments` | `5,000` | `0.29` | `0` | `0` | `0` | `0` | `true` | `bb21a10c84e5c05f` |
| `markdown` | `5,000` | `0.31` | `0` | `0` | `0` | `0` | `true` | `44cace3560e8c2b6` |
| `markdown_comments` | `5,000` | `0.32` | `0` | `0` | `0` | `0` | `true` | `e200990145bbd82a` |

### B. Machine-Verified Release Gate & Security Posture

- **Toolchain:** `blood 0.0.30 (#b47e811c, store vintage #0a10e4f8)`
- **Tests:** **`135/135`** passed under `blood test --release` (`ok listed=0 picked=135 executed=135 passed=135 failed=0 skipped=0 refused=0`).
- **Lint:** `ok: 0 lint findings`
- **Static audit:** `caps: []` (`caps_empty: true`), `unsafe_hits: 0`, `extern_hits: 0`, `ffi_hits: 0`, zero external dependencies.
- **CLI fail-closed exit code:** `2`
- **Static matcher hygiene:** `v0.6.0` extends the pilot PHF table from `187 → 240` keys and introduces `ENT_PHF`, `WIN1252_LUT`, flat `PAT_POOL`/`FLAT_CMT_POOL`, and single-pass `HOT_ATTR_DAAC`/`BP_ATTR_DAAC`. As in `v0.5.0`, static matcher tables contain **zero publisher or benchmark domain URL rules**; they retain legacy CMS, platform, and third-party CMP/ad/comment-widget CSS class/id tokens disclosed in `v0.5.0` (e.g., MediaWiki, GitHub, WordPress, Blogger, MailOnline CMP/ad class token, OneTrust/Cookiebot/Didomi/Disqus/Coral/Outbrain/Taboola).

### C. Disclosed Caveats & Scope Limitations

- **Evaluator baseline shift:** To preserve strict apples-to-apples comparisons, `v0.5.0` and `v0.6.0` were both re-scored identically under `blood 0.0.30` and the same 4-shingle evaluator; absolute scores should not be mixed with numbers from earlier report revisions.
- **Holdout status:** `blind68` was evaluated post-hoc against a `trafilatura 2.4.0` silver reference rather than human-annotated ground truth.
- **Comment-pruning & accuracy trade-offs:** Default-mode `cleaneval` dips `-0.14 pt` (`0.9095 → 0.9081`, `4/5/729`; `markdown` `0.9104 → 0.9090`, `-0.14 pt`) due to 4 verified user-comment threads pruned by default plus 1 minor `-0.3 pt` sidebar diff (preserved in `+comments`, `0.9143` / `0.9152`); `dragnet` default `markdown` dips `-0.02 pt` (`0.8461 → 0.8459`, `99/38/1242`).
- **Host load & timing trade-offs:** Interleaved `N = 9` single-core speed runs were collected under host loadavg `31.87`, contributing to IQR spread; regressions appear on `cetd700:markdown` (`-6.8%`), `cetd700:plain_comments` (`-0.3%`), `dragnet:plain` (`-4.3%`), `dragnet:plain_comments` (`-13.2%`), `card_attr_16m` (`-12.6%`), and `deep_nest_16m` (`-1.8%`).
- **Carried-forward rival references:** Cross-language rival binary sizes (`dom_smoothie 0.14.0`, `rs-trafilatura 0.2.2`, `go-trafilatura v1.12.3`) are carried forward from `v0.3.0` and were not re-measured in `v0.6.0`.
- **ARM64 not re-measured:** Unlike `v0.5.0`, `v0.6.0` numbers in this report cover x86_64 (`blood 0.0.30`) only.
