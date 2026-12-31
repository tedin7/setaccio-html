# `setaccio_html` v0.1.0 — Live-Web Benchmark Report

This report documents the full 20-page empirical benchmark comparing **`setaccio_html` v0.1.0** (Pure Blood `0.0.28`, `--release`, `caps: []`) against **`trafilatura 2.4.0`**, **`readability-lxml`**, and **`BeautifulSoup 4.13.4` + `lxml 6.2.1`**.

## Environment & Methodology

- **Hardware / OS:** Linux `aarch64` (`6.17.0`), CPU-only, single-threaded per page.
- **Compiler:** Blood `0.0.28` (`--release`), `setaccio_html` `v0.1.0` (`caps: []`, zero external deps).
- **Python Baselines:** Python `3.13`, `trafilatura 2.4.0`, `readability-lxml`, `beautifulsoup4 4.13.4`, `lxml 6.2.1`.
- **Corpus:** 20 real, heterogeneous live web pages (`5.79 MiB` raw HTML total, ranging from `3.0 KB` to `2.04 MB`, covering technical docs, encyclopedias, news homepages, link aggregators, pricing pages, GitHub READMEs, utility-CSS marketing sites, academic abstracts, and a multi-table Lighthouse HTML report).
- **Timing:** `setaccio_html` latency is the mean of 5 in-process runs via `std.perf.now_ns()` inside the compiled release binary; Peak RSS is measured via `/usr/bin/time -f %M` on an isolated single-page run.
- **Token F1 vs Trafilatura:** Lowercase alphanumeric token multiset F1 (`[a-z0-9]{2,}`). Note that low F1 on `kernel_org` and `rust_blog` occurs because `setaccio_html` successfully extracted tables/archives that Trafilatura dropped.
- **Reproduction:** `python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages --iters 5`

## Aggregate Summary

| Metric | `setaccio_html` v0.1.0 | `trafilatura 2.4.0` | `readability-lxml` | `BS4 + lxml` |
|---|---:|---:|---:|---:|
| Pages succeeded | **20 / 20** | 20 / 20 | 20 / 20 *(2 empty)* | 20 / 20 |
| Median latency (`p50`) | **`4.614 ms`** | `48.83 ms` (`10.6×` slower) | `29.58 ms` (`6.4×` slower) | `11.84 ms` (`2.6×` slower) |
| `p95` latency | **`8.352 ms`** | `134.36 ms` | `109.24 ms` | `75.17 ms` |
| Aggregate throughput | **`68.46 MB/s`** | `5.0 MB/s` | `6.0 MB/s` | `12.6 MB/s` |
| Max Peak RSS (on `2.04 MB` page) | **`16.38 MB`** | — | — | — |
| Median compression ratio | **`14.25×`** | `18.5×` | — | `12.1×` |

## Full 20-Page Breakdown

| Page | Raw Bytes | `setaccio` Bytes | `setaccio` ms | Peak RSS | Tables | Comp. | `trafilatura` Bytes (ms) | `readability` Bytes (ms) | `BS4` ms | F1 vs Traf |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `arxiv_abstract` | 43,071 | 3,682 | 1.905 | 1.75 MB | 1 | 11.7× | 3,096 (31.13) | 1,423 (21.03) | 9.71 | 0.865 |
| `bbc_news` | 390,006 | 7,995 | 8.005 | 2.62 MB | 0 | 48.8× | 8,049 (61.78) | 763 (30.38) | 11.05 | 0.925 |
| `github_ripgrep` | 377,423 | 17,806 | 4.903 | 3.12 MB | 6 | 21.2× | 16,420 (46.56) | 15,904 (51.28) | 22.76 | 0.979 |
| `go_dev` | 63,607 | 4,249 | 1.079 | 1.75 MB | 0 | 15.0× | 2,420 (24.31) | 3,207 (25.42) | 8.57 | 0.616 |
| `hackernews` | 32,632 | 3,868 | 3.274 | 1.25 MB | 1 | 8.4× | 3,753 (39.87) | 0 (25.92) | 5.49 | 0.971 |
| `kernel_org` | 19,375 | 1,373 | 0.594 | 1.50 MB | 3 | 14.1× | 347 (6.55) | 35 (13.46) | 6.39 | 0.135* |
| `lobsters` | 55,054 | 3,814 | 4.658 | 1.88 MB | 0 | 14.4× | 3,914 (49.20) | 65 (22.06) | 9.78 | 0.994 |
| `mdn_fetch` | 190,441 | 26,097 | 3.417 | 2.38 MB | 0 | 7.3× | 25,484 (37.88) | 22,594 (30.61) | 12.63 | 0.995 |
| `pharos_report_rust_lang` | 83,180 | 27,413 | 5.678 | 2.00 MB | 17 | 3.0× | 16,750 (48.46) | 19,809 (24.70) | 10.28 | 0.774* |
| `postgres_select` | 118,157 | 62,624 | 5.752 | 2.62 MB | 0 | 1.9× | 61,102 (79.65) | 51,442 (35.81) | 15.76 | 0.991 |
| `pypi_requests` | 3,038 | 211 | 0.038 | 1.25 MB | 0 | 14.4× | 288 (1.20) | 223 (1.75) | 0.86 | 0.853 |
| `python_docs_json` | 117,164 | 25,864 | 4.700 | 3.00 MB | 2 | 4.5× | 25,404 (58.76) | 3,809 (28.78) | 19.54 | 1.000 |
| `rust_blog` | 100,231 | 18,631 | 8.352 | 2.62 MB | 1 | 5.4× | 177 (92.11) | 0 (44.56) | 14.60 | 0.011* |
| `rust_lang` | 18,595 | 2,651 | 0.874 | 1.38 MB | 0 | 7.0× | 2,779 (17.84) | 2,500 (19.91) | 5.22 | 0.953 |
| `sqlite_syntax` | 2,038,374 | 36,669 | 10.635 | 16.38 MB | 0 | 55.6× | 35,171 (202.28) | 36,754 (55.91) | 171.09 | 0.983 |
| `stripe_pricing` | 374,585 | 4,005 | 3.796 | 3.00 MB | 0 | 93.5× | 3,891 (52.46) | 3,368 (64.17) | 30.69 | 0.925 |
| `svelte_dev` | 91,669 | 803 | 0.650 | 1.62 MB | 0 | 114.2× | 861 (11.83) | 369 (15.95) | 5.41 | 0.927 |
| `tailwindcss` | 877,943 | 5,978 | 4.569 | 4.12 MB | 0 | 146.9× | 4,335 (64.98) | 6,031 (97.49) | 26.22 | 0.853 |
| `wiki_lighthouse` | 394,601 | 37,376 | 4.696 | 3.88 MB | 0 | 10.6× | 35,383 (93.60) | 24,542 (109.24) | 43.25 | 0.970 |
| `wiki_tables_gdp` | 683,461 | 15,854 | 7.017 | 5.75 MB | 2 | 43.1× | 21,348 (134.36) | 18,292 (329.26) | 75.17 | 0.873 |

*\*On `kernel_org`, `rust_blog`, and `pharos_report_rust_lang`, `setaccio_html` recovered real release tables, blog archive rows, and 17 audit tables that `trafilatura` and/or `readability-lxml` dropped.*
