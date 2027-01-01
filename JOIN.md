# Join `tedin7/setaccio-html`

Welcome — `setaccio-html` is a pure-Blood (`caps: []`), zero-dependency, deterministic HTML-to-Markdown, main-content, table, and metadata extractor.

## 1-Line Coding-Agent Prompt

Copy and paste this into Claude Code, Codex, Antigravity, OpenCode, or another coding agent:

```text
Clone https://github.com/tedin7/setaccio-html, read JOIN.md, docs/ROADMAP.md, and llms.txt, pick an open `good first issue` or `help wanted` issue (or ask me which one), make a minimal deterministic change preserving `caps: []` and zero external dependencies, verify with `blood check --all-errors && blood lint && BLOOD_NO_VERDICT_CACHE=1 blood test`, and prepare a PR.
```

## Local Setup (Blood 0.0.28)

```sh
curl -fsSL https://github.com/anomalyco/blood/releases/download/v0.0.28/blood-0.0.28-linux-x86_64.tar.gz -o /tmp/blood.tar.gz
echo "6722f48ec0407017595c0539682077132385607710f1657e3766884a6483365b  /tmp/blood.tar.gz" | sha256sum -c -
mkdir -p "$HOME/.blood" && tar -xzf /tmp/blood.tar.gz -C "$HOME/.blood" --strip-components=1
export PATH="$HOME/.blood/bin:$PATH"
blood --version
```

Use `blood guide` for syntax/ownership rules and `blood guide std` for standard library signatures.

## Verify Before Opening a PR

```sh
git clone https://github.com/tedin7/setaccio-html
cd setaccio-html
blood check --all-errors
blood lint
BLOOD_NO_VERDICT_CACHE=1 blood test
```

## Code Map

| File | Responsibility |
| --- | --- |
| `types.blood` | Public output types (`HtmlResult`, `PlainTextResult`, `HtmlMeta`, `HtmlTable`, `HtmlLink`), `ExtractOptions`, `TruncationReason`, ASCII helpers |
| `html_dom.blood` | Flat 48-byte LCRS arena HTML parser, entity decoding, attribute lookups, safe `<noscript>` SSR fallback |
| `html_clean.blood` | Main-content selection (`select_main_content`) and boilerplate pruning (`is_pruned_element`) |
| `html_extract.blood` | Plain-text and Markdown extraction, table/link/metadata extraction, sanitization |
| `setaccio_html_tests.blood` | Unit and regression test suite (46 tests) |
| `bench/run_benchmark.py` | Benchmark harness and corpus comparison scripts |

## PR Rules

- Keep `package.blood` at `caps: []` — no filesystem, network, process, FFI, or `unsafe`.
- Keep output bit-exact deterministic.
- Guard hot paths and document any memory/time bounds on new parsing or extraction logic.
- Add regression tests in `setaccio_html_tests.blood` for every bug fix or extraction rule change.
