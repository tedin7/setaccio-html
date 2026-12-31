#!/usr/bin/env python3
"""Reproducible live-web HTML extraction benchmark for setaccio_html.

Compiles a tiny temporary benchmark runner against the local setaccio_html
Pure-Blood library and benchmarks it head-to-head against Python extractors
(trafilatura, readability-lxml, BeautifulSoup + lxml) on real web pages.

Usage:
    python3 bench/run_benchmark.py --html-dir /tmp/setaccio_live_html
    python3 bench/run_benchmark.py --fetch --html-dir /tmp/setaccio_bench_pages
"""
from __future__ import annotations

import argparse
import json
import os
import re
import resource
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

PUBLIC_URLS = [
    ("rust_lang", "https://www.rust-lang.org/"),
    ("kernel_org", "https://www.kernel.org/"),
    ("hackernews", "https://news.ycombinator.com/"),
    ("lobsters", "https://lobste.rs/"),
    ("go_dev", "https://go.dev/"),
    ("mdn_fetch", "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch"),
    ("python_docs_json", "https://docs.python.org/3/library/json.html"),
    ("postgres_select", "https://www.postgresql.org/docs/current/sql-select.html"),
    ("sqlite_syntax", "https://www.sqlite.org/lang_select.html"),
    ("wiki_lighthouse", "https://en.wikipedia.org/wiki/Lighthouse"),
    ("wiki_tables_gdp", "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"),
    ("github_ripgrep", "https://github.com/BurntSushi/ripgrep"),
    ("rust_blog", "https://blog.rust-lang.org/"),
    ("bbc_news", "https://www.bbc.com/news"),
    ("stripe_pricing", "https://stripe.com/pricing"),
    ("svelte_dev", "https://svelte.dev/"),
    ("tailwindcss", "https://tailwindcss.com/"),
    ("arxiv_abstract", "https://arxiv.org/abs/1706.03762"),
    ("docs_rs_serde", "https://docs.rs/serde/latest/serde/"),
]

BENCH_WORKSPACE = """Workspace {
    members: ["lib", "runner"]
}
"""

BENCH_RUNNER_PACKAGE = """Package {
    name: "setaccio_html_bench"
    version: "0.1.0"
    caps: [.Clock, .Env, .Fs, .Stdio]
    deps: [
        Dep { name: "setaccio_html", source: .Path { path: "../lib" }, caps: [] }
    ]
}
"""

BENCH_RUNNER_MAIN = r"""namespace setaccio_html_bench

pub fn main() -> u8 {
    provide { std.sys.Host } {
        let args = std.os.args()
        if args.len() == 0 {
            std.sys.Stdio.eprintln("usage: setaccio_html_bench <file.html> [iterations]")
            return 2
        }
        let path: str = args[0].clone()
        let iters: u64 = if args.len() >= 2 {
            std.num.parse_u64(args[1]) catch {
                std.Malformed { .. } => 1,
                std.Overflow { .. } => 1
            }
        } else {
            1
        }
        let raw_html: str = std.sys.Fs.read_text(path) catch {
            std.sys.IoError { .. } => {
                std.sys.Stdio.eprintln("error: failed to read file")
                return 1
            },
            std.Malformed { .. } => {
                let raw_bytes: Vec<u8> = std.sys.Fs.read(path) catch {
                    std.sys.IoError { .. } => return 1
                }
                let clean = std.bytes.Bytes.with_capacity(raw_bytes.len())
                let i: u64 = 0
                while i < raw_bytes.len() {
                    let b: u8 = raw_bytes[i]
                    if b < 128u8 { clean.push_byte(b) } else { clean.push_byte(' ') }
                    i += 1
                }
                clean.to_str() catch { std.Malformed { .. } => "" }
            }
        }
        let t0: u64 = std.perf.now_ns()
        let last = setaccio_html.extract_html(raw_html)
        let k: u64 = 1
        while k < iters {
            last = setaccio_html.extract_html(raw_html)
            k += 1
        }
        let dt_ns: u64 = std.perf.now_ns() - t0
        let avg_us: u64 = if iters > 0 { dt_ns / (iters * 1000) } else { 0 }
        let out = setaccio_html.HtmlResult {
            mode: last.mode
            title: last.title
            markdown: last.markdown
            raw_bytes: last.raw_bytes
            clean_bytes: last.clean_bytes
            elapsed_us: avg_us
            headings: last.headings
            links: last.links
            tables: last.tables
            meta: last.meta
        }
        let encoded: str = std.json.encode(out)
        let _ = std.sys.Stdio.write_out("${encoded}\n") catch { std.sys.IoError { .. } => return 1 }
        0
    }
}
"""


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]{2,}", text.lower())


def token_f1(pred: str, ref: str) -> float:
    p = tokenize(pred)
    r = tokenize(ref)
    if not p and not r:
        return 1.0
    if not p or not r:
        return 0.0
    from collections import Counter

    cp, cr = Counter(p), Counter(r)
    overlap = sum((cp & cr).values())
    if overlap == 0:
        return 0.0
    prec = overlap / len(p)
    rec = overlap / len(r)
    return 2.0 * prec * rec / (prec + rec)


def fetch_pages(html_dir: Path) -> None:
    html_dir.mkdir(parents=True, exist_ok=True)
    for name, url in PUBLIC_URLS:
        out = html_dir / f"{name}.html"
        if out.exists() and out.stat().st_size > 0:
            continue
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "setaccio-html-bench/0.2 (+https://github.com/tedin7/setaccio-html)"},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                out.write_bytes(resp.read())
            print(f"fetched {name}: {out.stat().st_size} bytes")
        except Exception as exc:
            print(f"warn: skipped {name} ({url}): {exc}", file=sys.stderr)


def build_bench_binary(repo_root: Path, tmp_dir: Path) -> Path:
    lib_dir = tmp_dir / "lib"
    proj = tmp_dir / "runner"
    lib_dir.mkdir(parents=True, exist_ok=True)
    proj.mkdir(parents=True, exist_ok=True)
    (tmp_dir / "workspace.blood").write_text(BENCH_WORKSPACE, encoding="utf-8")
    shutil.copy2(repo_root / "package.blood", lib_dir / "package.blood")
    for src in repo_root.glob("*.blood"):
        if src.name == "package.blood" or src.name.endswith("_tests.blood"):
            continue
        shutil.copy2(src, lib_dir / src.name)
    (proj / "package.blood").write_text(BENCH_RUNNER_PACKAGE, encoding="utf-8")
    (proj / "main.blood").write_text(BENCH_RUNNER_MAIN, encoding="utf-8")
    out_bin = tmp_dir / "setaccio_html_bench"
    env = os.environ.copy()
    subprocess.run(["blood", "load", "."], cwd=tmp_dir, env=env, check=True)
    subprocess.run(
        ["blood", "build", "--release", "setaccio_html_bench.main", "-o", str(out_bin)],
        cwd=tmp_dir,
        env=env,
        check=True,
    )
    return out_bin


def run_setaccio(bin_path: Path, html_file: Path, iters: int) -> dict:
    proc = subprocess.run(
        [str(bin_path), str(html_file), str(iters)],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(proc.stdout)
    # Measure peak RSS in a single isolated invocation via /usr/bin/time -v or ru_maxrss
    rss_kb = 0
    if shutil.which("/usr/bin/time"):
        tp = subprocess.run(
            ["/usr/bin/time", "-f", "%M", str(bin_path), str(html_file), "1"],
            capture_output=True,
            text=True,
        )
        for line in reversed(tp.stderr.splitlines()):
            if line.strip().isdigit():
                rss_kb = int(line.strip())
                break
    data["rss_mb"] = round(rss_kb / 1024.0, 2) if rss_kb else None
    return data


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html-dir", type=Path, required=True)
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--iters", type=int, default=5)
    ap.add_argument("--json-out", type=Path, default=None)
    args = ap.parse_args()

    if args.fetch:
        fetch_pages(args.html_dir)

    files = sorted(p for p in args.html_dir.glob("*.html") if p.stat().st_size > 0)
    if not files:
        print(f"No .html files found in {args.html_dir}", file=sys.stderr)
        return 1

    has_trafilatura = has_readability = has_bs4 = False
    try:
        import trafilatura  # type: ignore

        has_trafilatura = True
    except ImportError:
        trafilatura = None
    try:
        from readability import Document  # type: ignore
        from bs4 import BeautifulSoup  # type: ignore

        has_readability = True
        has_bs4 = True
    except ImportError:
        Document = None
        try:
            from bs4 import BeautifulSoup  # type: ignore

            has_bs4 = True
        except ImportError:
            BeautifulSoup = None

    repo_root = Path(__file__).resolve().parent.parent
    with tempfile.TemporaryDirectory(prefix="setaccio_html_bench_") as td:
        bin_path = build_bench_binary(repo_root, Path(td))
        rows = []
        for f in files:
            raw_bytes = f.stat().st_size
            raw_text = f.read_text(encoding="utf-8", errors="replace")
            sres = run_setaccio(bin_path, f, args.iters)
            row = {
                "page": f.stem,
                "raw_bytes": raw_bytes,
                "setaccio_bytes": len(sres["markdown"].encode("utf-8")),
                "setaccio_ms": round(sres["elapsed_us"] / 1000.0, 3),
                "setaccio_rss_mb": sres["rss_mb"],
                "setaccio_tables": len(sres["tables"]),
                "compression": round(raw_bytes / max(1, len(sres["markdown"].encode("utf-8"))), 2),
            }
            if has_trafilatura:
                t0 = time.perf_counter()
                tout = trafilatura.extract(raw_text, include_tables=True) or ""
                row["trafilatura_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
                row["trafilatura_bytes"] = len(tout.encode("utf-8"))
                row["f1_vs_trafilatura"] = round(token_f1(sres["markdown"], tout), 3)
            if has_readability:
                t0 = time.perf_counter()
                doc = Document(raw_text)
                rout = BeautifulSoup(doc.summary(), "lxml").get_text(" ", strip=True)
                row["readability_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
                row["readability_bytes"] = len(rout.encode("utf-8"))
            if has_bs4:
                t0 = time.perf_counter()
                soup = BeautifulSoup(raw_text, "lxml")
                for tag in soup(["script", "style", "noscript", "nav", "footer"]):
                    tag.decompose()
                bout = soup.get_text(" ", strip=True)
                row["bs4_ms"] = round((time.perf_counter() - t0) * 1000.0, 2)
                row["bs4_bytes"] = len(bout.encode("utf-8"))
            rows.append(row)

    total_raw_mb = sum(r["raw_bytes"] for r in rows) / (1024 * 1024)
    total_set_s = sum(r["setaccio_ms"] for r in rows) / 1000.0
    summary = {
        "pages": len(rows),
        "total_raw_mb": round(total_raw_mb, 2),
        "setaccio_p50_ms": round(statistics.median(r["setaccio_ms"] for r in rows), 3),
        "setaccio_p95_ms": round(sorted(r["setaccio_ms"] for r in rows)[int(0.95 * (len(rows) - 1))], 3),
        "setaccio_throughput_mb_s": round(total_raw_mb / max(1e-6, total_set_s), 2),
        "setaccio_max_rss_mb": max((r["setaccio_rss_mb"] or 0.0) for r in rows),
        "median_compression": round(statistics.median(r["compression"] for r in rows), 2),
    }
    if has_trafilatura:
        summary["trafilatura_p50_ms"] = round(statistics.median(r["trafilatura_ms"] for r in rows), 2)
        summary["speedup_vs_trafilatura"] = round(summary["trafilatura_p50_ms"] / max(1e-6, summary["setaccio_p50_ms"]), 1)
    if has_readability:
        summary["readability_p50_ms"] = round(statistics.median(r["readability_ms"] for r in rows), 2)
        summary["speedup_vs_readability"] = round(summary["readability_p50_ms"] / max(1e-6, summary["setaccio_p50_ms"]), 1)
    if has_bs4:
        summary["bs4_p50_ms"] = round(statistics.median(r["bs4_ms"] for r in rows), 2)
        summary["speedup_vs_bs4"] = round(summary["bs4_p50_ms"] / max(1e-6, summary["setaccio_p50_ms"]), 1)

    report = {"summary": summary, "rows": rows}
    print(json.dumps(report, indent=2))
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
