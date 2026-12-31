# `setaccio_html` v0.4.0 — Cross-Language Scientific Benchmark Report

This report documents the empirical evaluation of **`setaccio_html` v0.4.0** (frozen code commit `fd5bf57`, MIT license, Pure Blood `0.0.28 #de7e0ab5` pre-alpha, `caps: []`, zero `unsafe`, zero FFI, zero external deps, zero ML, **`485.5 KiB` / `497,104` B / `0.47 MiB`** stripped x86_64 release binary, SHA-256 `2c901d375eedddc2972c74a339784e53b688f63d8a2c3fed77b937b1c3606fa6`; **`378.5 KiB` / `387,536` B / `0.37 MiB`** stripped `aarch64` release binary, SHA-256 `6be36a94aa6556cebef3f34700de551d8d44f1dadb6dc21665c566fd323d99d5`) across:
- **9 academic corpora** (`3,895` unique academic pages / `3,986` total evaluations including `sh_obf91`, an obfuscated mirror of `sh_hold91`) paired `v0.3.0 → v0.4.0`,
- **1,000-page post-hoc live diagnostic regression suite** (`396` domains, `190.75 MiB`),
- **20 live modern web pages** (`live_20`, x86_64 VM & bare-metal `aarch64`),
- **Same-load interleaved `v0.3.0 vs v0.4.0` throughput** across real corpora and synthetic scaling up to `50 MiB`,
- **8 adversarial HTML shapes scaled up to `4–16 MiB`** and **`100,000` + `1,003` fuzzing cases**.

---

## 1. Environment, Baselines & Methodological Discipline

- **Pinned x86_64 VM Host:** Linux `6.12.111+deb13-amd64` (`glibc 2.41`), QEMU Virtual CPU (`16` vCPUs, `31.3 GB` RAM), pinned to core 0 (`taskset -c 0`), isolated Peak RSS via `/usr/bin/time -v`.
  - **Contended VM load disclosure:** Per-corpus `v0.4.0` timing runs occurred under heavy multi-tenant VM contention (`loadavg ~21` vs idle in `v0.3.0`), and same-load interleaved `v0.3.0 vs v0.4.0` checks ran at `loadavg_1m = 8.89–12.81`. On `N = 3` interleaved runs (`dragnet_1379`, `live_1000`), run-to-run ranges (`7.4–15.5 MiB/s`) exceed small percentage deltas (`+2.8%` to `-6.0%`); readers should interpret real-corpus throughput differences as roughly flat to `-6%` rather than sub-percent precision.
- **Bare-Metal ARM64 Host:** Linux `6.17.0` `aarch64` (`glibc 2.41`, `15.1 GB` RAM), `N = 5` runs with `/usr/bin/time -v` Peak RSS and IQR on `live_20` (`5.806 MiB`, relative IQR `16.2%–33.8%` on contended host).
- **Exact Reference Baseline Versions & Stripped Binary Sizes (carried forward from `v0.3.0` on the same corpora/hardware, not re-run in `v0.4.0`):**
  - `setaccio_html v0.4.0` (`blood 0.0.28 #de7e0ab5 pre-alpha`, `--release --opt 3 --lto thin`, stripped): **`485.5 KiB` (`0.47 MiB`, x86_64)** / **`378.5 KiB` (`0.37 MiB`, aarch64)**
  - `dom_smoothie 0.14.0` (Rust LTO + strip): `2.16 MB` (`2,211 KiB`)
  - `rs-trafilatura 0.2.2` (Rust LTO + strip): `5.35 MB` (`5,478 KiB`)
  - `go-trafilatura` (`v1.12.3`, Go `1.25.0`, `-s -w`): `13.12 MB` (`13,435 KiB`)
  - `py-trafilatura 2.4.0`: `CPython + lxml`
- **Strict Post-Hoc & Non-Regression Disclosure:**
  - All `v0.4.0` academic numbers are reported as **paired `v0.3.0 → v0.4.0` descriptive metrics only** (no post-selection `p_holm` claimed).
  - Only `3` legacy static corpora (`cleanportaleval 71`, `readability 115`, `cleaneval 738` = `924` pages; `1W/0L/923T`, `0.11%` moved) had zero pages inspected during `v0.4.0` development. Because these legacy corpora predate React 18/19 Fizz SSR, `hidden="until-found"`, and `aria-hidden` paywalls, they validate **non-regression on legacy static HTML** — not blind out-of-sample recall of `v0.4.0`'s modern SSR/hydration mechanisms.
  - `sh_obf91` is explicitly classified as `obfuscated_mirror_of_sh_hold91` (not an independent blind set).
  - The 1,000-page live suite (`live_1000`) is explicitly classified as a **post-hoc diagnostic regression suite against a Trafilatura proxy** (not blind human-annotated validation).

---

## 2. Paired `v0.3.0 → v0.4.0` Across All 9 Academic Corpora (`3,895` Unique Pages / `3,986` Evals)

All extractors are scored identically on raw emitted outputs with ScrapingHub's `evaluate.py` 4-shingle tokenizer (`F1 = 2*mean(P)*mean(R)/(mean(P)+mean(R))`, plus per-document `mean_doc_f1`, `p10`, `p50`, and per-page `W/L/T` at `|ΔF1| > 0.01`).

### A. Plain-Text Mode (`sp`: `extract_plain_text`)

| Corpus (`N`, Status) | `v0.3.0 → v0.4.0` F1 | `P` (`v0.3 → v0.4`) | `R` (`v0.3 → v0.4`) | `mean_f1` (`v0.3 → v0.4`) | `p10` (`v0.3 → v0.4`) | `W / L / T` (`|Δ|>1%`) | `emp / lk` (`v0.4.0`) | Top 2 Ref Rivals (`v0.3.0`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `cleanportaleval` (`71`, `zero_inspected_v040`) | `0.9474 → 0.9474` | `0.9458 → 0.9458` | `0.9490 → 0.9490` | `0.9316 → 0.9316` | `0.857 → 0.857` | `0 / 0 / 71` | `0 / 0` | `pf 0.9350`, `ds 0.9345` |
| `readability` (`115`, `zero_inspected_v040`) | `0.9526 → 0.9528` | `0.9494 → 0.9498` | `0.9558 → 0.9558` | `0.9457 → 0.9460` | `0.885 → 0.885` | `1 / 0 / 114` | `0 / 2*` | `ds 0.9966`, `go 0.9435` |
| `cleaneval` (`738`, `zero_inspected_v040`) | `0.9044 → 0.9044` | `0.8796 → 0.8795` | `0.9307 → 0.9307` | `0.8889 → 0.8889` | `0.684 → 0.684` | `0 / 0 / 738` | `0 / 2*` | `ds 0.8900`, `py 0.8799` |
| `sh_hold91` (`91`, post-hoc) | `0.9524 → 0.9627` | `0.9266 → 0.9363` | `0.9796 → 0.9906` | `0.9460 → 0.9564` | `0.888 → 0.907` | `1 / 0 / 90`† | `0 / 0` | `gf 0.9623`, `pf 0.9613` |
| `sh_obf91` (`91`, mirror of `sh_hold91`) | `0.9307 → 0.9410` | `0.8878 → 0.8976` | `0.9779 → 0.9888` | `0.9207 → 0.9311` | `0.832 → 0.835` | `1 / 0 / 90`† | `0 / 0` | `pf 0.9393`, `py 0.9345` |
| `cetd` (`700`, post-hoc) | `0.9108 → 0.9115` | `0.9836 → 0.9839` | `0.8480 → 0.8491` | `0.8999 → 0.9009` | `0.722 → 0.723` | `6 / 1 / 693` | `0 / 0` | `py 0.9214`, `ds 0.9191` |
| `l3s-gn1` (`621`, post-hoc) | `0.9016 → 0.9016` | `0.8640 → 0.8641` | `0.9426 → 0.9426` | `0.8866 → 0.8866` | `0.702 → 0.702` | `1 / 1 / 619` | `0 / 0` | `ds 0.9273`, `go 0.9056` |
| `gt2017` (`180`, post-hoc) | `0.8505 → 0.8505` | `0.8652 → 0.8652` | `0.8362 → 0.8362` | `0.8293 → 0.8293` | `0.451 → 0.451` | `0 / 0 / 180` | `0 / 0` | `pf 0.8466`, `rs 0.8420` |
| `dragnet` (`1,379`, post-hoc) | `0.8540 → 0.8582` | `0.8962 → 0.8971` | `0.8157 → 0.8225` | `0.8204 → 0.8274` | `0.450 → 0.479` | `18 / 0 / 1361` | `1 / 0` (was `lk=6`) | `py 0.8972`, `go 0.8652` |

### B. Markdown Mode (`sm`: `extract_html`)

| Corpus (`N`, Status) | `v0.3.0 → v0.4.0` F1 | `P` (`v0.3 → v0.4`) | `R` (`v0.3 → v0.4`) | `mean_f1` (`v0.3 → v0.4`) | `p10` (`v0.3 → v0.4`) | `W / L / T` (`|Δ|>1%`) | `emp / lk` (`v0.4.0`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `cleanportaleval` (`71`, `zero_inspected_v040`) | `0.9485 → 0.9485` | `0.9462 → 0.9462` | `0.9507 → 0.9507` | `0.9327 → 0.9327` | `0.857 → 0.857` | `0 / 0 / 71` | `0 / 0` |
| `readability` (`115`, `zero_inspected_v040`) | `0.9613 → 0.9615` | `0.9497 → 0.9500` | `0.9731 → 0.9731` | `0.9542 → 0.9545` | `0.915 → 0.915` | `1 / 0 / 114` | `0 / 2*` |
| `cleaneval` (`738`, `zero_inspected_v040`) | `0.9069 → 0.9069` | `0.8811 → 0.8811` | `0.9342 → 0.9342` | `0.8913 → 0.8913` | `0.685 → 0.685` | `0 / 0 / 738` | `0 / 2*` |
| `sh_hold91` (`91`, post-hoc) | `0.9412 → 0.9514` | `0.9058 → 0.9153` | `0.9795 → 0.9905` | `0.9342 → 0.9444` | `0.872 → 0.875` | `1 / 0 / 90`† | `0 / 0` |
| `sh_obf91` (`91`, mirror of `sh_hold91`) | `0.9162 → 0.9264` | `0.8621 → 0.8716` | `0.9776 → 0.9885` | `0.9058 → 0.9160` | `0.800 → 0.801` | `1 / 0 / 90`† | `0 / 0` |
| `cetd` (`700`, post-hoc) | `0.9124 → 0.9131` | `0.9841 → 0.9844` | `0.8503 → 0.8514` | `0.9015 → 0.9025` | `0.723 → 0.724` | `6 / 1 / 693` | `0 / 0` |
| `l3s-gn1` (`621`, post-hoc) | `0.9031 → 0.9032` | `0.8626 → 0.8628` | `0.9475 → 0.9475` | `0.8880 → 0.8880` | `0.716 → 0.716` | `1 / 1 / 619` | `0 / 0` |
| `gt2017` (`180`, post-hoc) | `0.8434 → 0.8434` | `0.8476 → 0.8478` | `0.8391 → 0.8391` | `0.8200 → 0.8201` | `0.410 → 0.410` | `1 / 0 / 179` | **`0 / 0`** (was `lk=1`) |
| `dragnet` (`1,379`, post-hoc) | `0.8569 → 0.8610` | `0.8952 → 0.8961` | `0.8217 → 0.8284` | `0.8223 → 0.8293` | `0.453 → 0.485` | `18 / 2 / 1359` | `1 / 0` (was `lk=6`) |

### C. Subsets, Per-Page Losses & Leak Proofs

- **Unique-page totals (`3,895` unique pages, excluding `sh_obf91` mirror):**
  - `sp`: **`27W / 2L / 3,866T`** (`cetd700 91ddbf25a83f`: `0.5467 → 0.5339`, `-0.0128`; `l3s-gn1 8863d84cf8c1`: `0.4752 → 0.4144`, **`min ΔF1 = -0.0609`**).
  - `sm`: **`28W / 4L / 3,863T`** (`cetd700 91ddbf25a83f`: `-0.0123`; `l3s-gn1 8863d84cf8c1`: **`min ΔF1 = -0.0617`**; `dragnet 922da1e29949`: `0.9857 → 0.9745`, `-0.0113`; `dragnet b8cfbca8d7aa`: `0.9786 → 0.9672`, `-0.0114`).
- † **Overlapping ScrapingHub slices (single-page attribution):** `sh_dev90` `sp = 0.9754 / sm = 0.9697`; `sh_dom_disj_68` `sp 0.9464 → 0.9603` (`sm 0.9501`); `sh_non_ascii_8` `sp 0.8286 → 0.9463` (`sm 0.9420`). Essentially 100% of the `+0.0103` `sp` gain across `sh_hold91`, `sh_obf91`, `sh_dom_disj_68`, and `sh_non_ascii_8` comes from the same single rescued non-ASCII holdout page.
- **`cetd.non_ascii_sub` (`N = 46`):** `sp 0.8816 → 0.8913`, `sm 0.8925` (still trailing `v0.3.0` reference rivals `rs 0.9006`, `gf 0.9130`, `pf 0.9159`, `py 0.9189`, `go 0.9223`, `ds 0.9453`).
- **`gt2017` `sm` leak fix proof:** Document `e4d6e138425a` contained `<iframe src="https://www.npr.org/player/embed/651167286/651221403" ...` in `v0.3.0` `sm` (`lk = 1`); in `v0.4.0` `sm` that snippet is deterministically stripped (`v040_present = false`, `lk = 0`).
- **`dragnet` (`1,379`):** All `6` Schneier comment-form `"Allowed HTML:"` leaks (`lk = 6 → 0`) cleared in both `sp` and `sm`; `emp = 1` remains unchanged; `v0.4.0` (`sp 0.8582 / sm 0.8610`) still trails `py_default` (`0.8972`) and `go_default` (`0.8652`) — independent SIGIR 2025 evaluation (`dias.users.greyc.fr/publications/sigir2025.pdf`) found 48% of original Dragnet GT character mass is user comments, which `setaccio_html` intentionally prunes by default.
- `*` `readability` (`lk = 2`) and `cleaneval` (`lk = 2`) retain unchanged genuine HTML/JS documentation code examples.

---

## 3. Post-Hoc 1,000-Page Live Diagnostic Regression Suite (`live_1000`, `396` Domains, `190.75 MiB`)

> **Role disclosure:** Inspected during `v0.4.0` development with `py-trafilatura` used as a proxy reference (`NOT` blind human-annotated validation). Collapse definition: `traf_bytes >= 400 && setaccio_plain_bytes < 100`.

| Metric | `v0.3.0` Baseline | `v0.4.0` (`fd5bf57`) | Notes |
|---|---:|---:|---|
| Determinism / Crashes | `1000/1000` / `0` | **`1000/1000` / `0`** | Byte-for-byte identical across repeat runs |
| Plain Proxy Mean F1 (Median) | `0.8721` (`0.9829`) | **`0.8830`** (`0.9831`) | `+0.0109` mean vs Trafilatura proxy |
| Markdown Proxy Mean F1 (Median) | `0.8713` (`0.9799`) | **`0.8801`** (`0.9805`) | `+0.0088` mean vs Trafilatura proxy |
| Collapses (`traf>=400B & set<100B`) | `10` | **`6`** | Remaining `6`: `5` interactive JS canvas games/apps + `1` hidden modal (`0` editorial) |
| Single-pass Plain Speed (vs `traf 1t` ref) | `118.11 MiB/s` (`1.615 s`, `33.1×`) | `110.28 MiB/s` (`1.730 s`, `30.9×`) | `py-trafilatura 1t` ref: `53.46 s` (`3.57 MiB/s`, single-pass, not interleaved) |
| Single-pass MD Speed (vs `traf 1t` ref) | `105.94 MiB/s` (`1.801 s`, `29.7×`) | `102.14 MiB/s` (`1.867 s`, `28.6×`) | Single-pass comparison |
| Same-load Interleaved Speed (`N=3`, `loadavg 8.89`) | `sp 115.20` / `sm 95.26 MiB/s` | `sp 108.33 (-6.0%)` / `sm 93.08 (-2.3%)` | Run-to-run ranges: `10.3–15.5 MiB/s` |
| `lk_md_noncode` (tags / NBSP / GDPR) | `7` (`4` iframe, `3` script) / `0` / `0` | **`0` / `0` / `0`** | `2` `raw_entity` prose tutorials remain (`devto_2fb968ab4a9a` `&nbsp;`, `devto_ae727d35b8ed` `&quot;`) |
| `lk_plain` (`raw_nbsp` / `gdpr_cmp`) | `5` / `0` | **`0` / `0`** | `7` tag hits (`4` script, `2` iframe, `1` img; down from `12`) verified `7/7` in MD fenced code blocks (`in_md_fenced_code=true, in_md_noncode=false`); `4` `raw_entity` hits (`2` fenced code, `2` non-code `dev.to`) |

**Representative domain-agnostic pattern rescues on `live_1000` (post-hoc):**
- React Streaming SSR `<div hidden id="S:2">`: `1 B → 11,163 B` (proxy F1 `1.000`)
- Discourse `<noscript>` SSR prose fallback: `0 B → 6,574 B` (proxy F1 `0.892`)
- Metered `aria-hidden="true"` prose/table article: `1,119 B → 6,337 B` (proxy F1 `0.863`)
- Photo-gallery `<figure>` plain rescue: `358 B → 23,166 B` (proxy F1 `0.992`)
- `aria-hidden="true"` tabpanel transcript: `275 B → 16,459 B` (proxy F1 `0.999`)
- SPA `<main hidden>` empty-body rescue: `0 B → 1,595 B` (proxy F1 `0.716`)

---

## 4. Same-Load Interleaved Throughput & Bare-Metal `aarch64` (`v0.3.0 vs v0.4.0`)

### A. Pinned x86_64 VM (`taskset -c 0`, Back-to-Back Interleaved)

| Workload (`N`, `loadavg_1m`) | `sp` `v0.3.0 → v0.4.0` `MiB/s` (`Δ%`) | `sm` `v0.3.0 → v0.4.0` `MiB/s` (`Δ%`) | Spread (`v0.3 / v0.4`) |
|---|---:|---:|---|
| `sh_hold91` (`N=10`, `12.81`) | `130.93 → 124.95` (`-4.6%`) | `114.34 → 108.53` (`-5.1%`) | IQR `sp 13.65 / 5.19`; `sm 8.42 / 10.37` |
| `cetd700` (`N=10`, `12.81`) | `58.39 → 58.47` (`+0.1%`) | `51.46 → 51.23` (`-0.4%`) | IQR `sp 3.53 / 4.60`; `sm 4.44 / 2.91` |
| `live_20` (`N=10`, `12.81`) | `59.94 → 55.93` (`-6.7%`) | `58.26 → 54.85` (`-5.9%`) | IQR `sp 4.17 / 7.75`; `sm 5.81 / 4.85` |
| `dragnet_1379` (`N=3`, `8.89`) | `52.23 → 53.69` (`+2.8%`) | `47.97 → 46.66` (`-2.7%`) | Range `sp 3.53 / 7.44`; `sm 3.89 / 1.47` |
| `live_1000` (`N=3`, `8.89`) | `115.20 → 108.33` (`-6.0%`) | `95.26 → 93.08` (`-2.3%`) | Range `sp 15.45 / 10.33`; `sm 3.91 / 14.03` |
| `card_50mb` (`N=3`, `8.89`, dense cards) | `9.88 → 8.93` (`-9.6%`) | `8.94 → 8.35` (`-6.6%`) | Peak RSS flat: `355.34 → 355.32 MB` (`sp`) |
| `card_10000kb` (`N=3`, `11.25`, lighter prose cards*) | `16.29 → 14.90` (`-8.5%`) | `14.37 → 13.88` (`-3.4%`) | *Different card template from `card_10mb` (`9.80 MiB/s`, `90.55 MB` RSS) |
| `card_1000kb` (`N=3`, `11.25`, lighter prose cards*) | `18.02 → 13.47` (`-25.2%`) | `13.51 → 11.81` (`-12.6%`) | *Different card template from `card_1mb` (`10.43 MiB/s`, `10.22 MB` RSS) |
| `nest_100k` (`N=3`, `11.25`, `100k` nesting) | `27.15 → 21.99` (`-19.0%`) | `28.82 → 22.53` (`-21.8%`) | Peak RSS flat: `11.79 → 11.95 MB` (`sp`) |

*Fixture reconciliation note:* `card_1000kb`/`card_10000kb` come from the `scale_10mb` lighter prose-card template (`~16–18 MiB/s` in `v0.3.0`), whereas `card_1mb`/`card_10mb`/`card_50mb` use the denser multi-tag card template (`~9.4–10.4 MiB/s` in `v0.3.0`, `7.1×` Peak RSS expansion: `90.55 MB` at `10 MiB`, `355.32 MB` at `50 MiB`).

### B. Bare-Metal Linux `aarch64` (`live_20`, `5.806 MiB`, `N = 5`)

| Engine (Mode) | Median Throughput (IQR, Rel IQR) | Peak RSS | Notes |
|---|---:|---:|---|
| **`setaccio_plain` `v0.4.0` (1× streaming)** | `91.21 MiB/s` (`14.75`, `16.2%`) | **`6.75 MB`** | vs `v0.3.0` `87.05` (`+4.8%`, within IQR noise), RSS `6.88 → 6.75 MB` |
| **`setaccio_markdown` `v0.4.0` (1× streaming)** | `68.85 MiB/s` (`14.11`, `20.5%`) | **`6.75 MB`** | vs `v0.3.0` `75.61` (`-8.9%`), RSS `6.88 → 6.75 MB` |
| `setaccio_plain` `v0.4.0` (25× preloaded) | `103.12 MiB/s` (`34.87`, `33.8%`) | `11.50 MB` | `v0.4.0` only (no `v0.3.0` baseline on same host state) |
| `setaccio_markdown` `v0.4.0` (25× preloaded) | `78.40 MiB/s` (`15.85`, `20.2%`) | `11.38 MB` | `v0.4.0` only |
| `dom_smoothie 0.14.0` (`v0.3.0` ref, 1×) | `26.37 MiB/s` (`2.00`) | `28.55 MB` | `4.23×` more RAM |
| `py-trafilatura 2.4.0` (`v0.3.0` ref, default 1×) | `4.92 MiB/s` (`0.24`) | `93.28 MB` | `13.8×` more RAM |

---

## 5. Adversarial Scaling (`4–16 MiB`) & Fuzzing (`v0.4.0`)

### A. All 8 Hostile Shapes (`64 KiB → 4 MiB`, plus `misnested_fmt` & `colspan_bomb` to `16 MiB`, `N = 3`, `loadavg 8.83`)

These measurements empirically **rule out quadratic `O(N²)` blowup** (which predicts a `16×` jump per `4×` input step, i.e., `~5.9 s` at `16 MiB` for `misnested_fmt`) and show near-linear wall-clock scaling up to `16 MiB` (`perf stat` unavailable in VM, so modest `4.5×–5.2×` steps on `colspan_bomb` / `wide_siblings` are unverified against hardware LLC-miss counters):

| Hostile Shape | `1 MiB` `sp / sm` (ms) | `4 MiB` `sp / sm` (ms) | `r_4m_1m` (`sp / sm`) | `16 MiB` `sp / sm` (ms) | `r_16m_4m` (`sp / sm`) | Top-Tier `ms/MiB` (`sp / sm`) | Top-Tier RSS (`sp`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `misnested_fmt` (`<b><i><div></b>`) | `85.12 / 82.77` | `342.93 / 368.50` | `4.03× / 4.45×` | `1,559.01 / 1,468.19` | `4.55× / 3.98×` | `97.4 / 91.8` | `313.94 MB` |
| `colspan_bomb` (`colspan=9999999`) | `21.31 / 22.03` | `96.02 / 76.56` | `4.51× / 3.48×` | `457.12 / 399.67` | `4.76× / 5.22×` | `28.6 / 25.0` | `117.95 MB` |
| `nested_ul_li` | `105.03 / 102.92` | `421.38 / 400.45` | `4.01× / 3.89×` | — | — | `105.3 / 100.1` | `102.09 MB` |
| `nested_table` | `84.20 / 94.85` | `342.89 / 373.97` | `4.07× / 3.94×` | — | — | `85.7 / 93.5` | `85.12 MB` |
| `attr_flood_16k` | `29.70 / 28.89` | `121.06 / 129.13` | `4.08× / 4.47×` | — | — | `30.3 / 32.3` | `13.77 MB` |
| `amp_lt_flood` | `10.67 / 11.74` | `42.02 / 53.25` | `3.94× / 4.54×` | — | — | `10.5 / 13.3` | `12.59 MB` |
| `deep_blockquote` | `43.24 / 38.24` | `143.68 / 134.18` | `3.32× / 3.51×` | — | — | `35.9 / 33.5` | `45.40 MB` |
| `wide_siblings` | `36.23 / 46.31` | `156.26 / 212.15` | `4.31× / 4.58×` | — | — | `39.1 / 53.0` | `40.38 MB` |

### B. Native Fuzzing & Release Hygiene

- **`100,000` native Blood mutated HTML cases (`200,000` extractions, `108.8 MB`, avg `1,087 B`):** **`0` crashes**, **`0` leaks** across `<noscript>`, `<script>`, `<style>`, `<iframe>`, and hydration probes (`1.80–1.87 MB` RSS on x86_64; `1.38 MB` RSS on bare-metal `aarch64`).
  - Raw single-pass latency spikes (`~11.1 ms` on x86_64 VM; `5.15–32.07 ms` across 3 bare-metal `aarch64` runs) reflect OS scheduling preemption: the 3 independent `aarch64` runs showed **`0 / 100,000` overlap** in case IDs `> 2 ms` (the `250 µs–2 ms` band was not checked on `aarch64`), and re-measuring any x86_64 case `> 250 µs` 4× (taking min) yielded **`245 µs`** max latency (note: min-of-5 removes OS preemption while also introducing warm-cache effects).
- **`1,003` pathological HTML cases (`adv_1003`):** `31.82 ms` plain / `36.84 ms` markdown, **`0` crashes**, **`0` danger-tag leaks**.
- **Release hygiene (frozen commit `fd5bf57`):** `blood check --all-errors` (`ok`), `blood lint` (`0` findings), `blood test --release` (`46/46` passed), `package.blood` `caps: []`, `blood-kit public-check` (`clean`).
