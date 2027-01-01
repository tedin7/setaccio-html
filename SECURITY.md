# Security Policy

## Reporting a Vulnerability

Please report vulnerabilities (e.g., quadratic parsing blowup, danger-tag leaks outside `<pre>`, excessive memory amplification) privately via GitHub Security Advisories (`https://github.com/tedin7/setaccio-html/security/advisories/new`).

## Security & DoS Boundaries

- **`caps: []`** — zero filesystem, network, clock, environment, or process access; zero `unsafe`; zero FFI.
- Multi-tenant callers parsing untrusted multi-MiB HTML should always set explicit `ExtractOptions { max_input_bytes, max_nodes, .. }` via `extract_plain_text_detailed` or `extract_html_with` (`default_extract_options()` leaves caps unbounded for compatibility).
- Built-in `65,536`-cell table grid clamp prevents colspan/rowspan expansion bombs.
