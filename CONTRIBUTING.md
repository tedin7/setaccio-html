# Contributing to `setaccio-html`

Thank you for contributing! `setaccio-html` is an independent MIT-licensed pure-Blood library.

## Prerequisites

- Blood `0.0.28` (`blood --version`)
- Optional: Python 3 if running scripts under `bench/`

See [JOIN.md](JOIN.md) for install commands and the 1-line coding-agent prompt.

## Development Workflow

1. Fork and create a branch from `main`.
2. Keep changes focused and minimal. Preserve `caps: []`, zero external dependencies, zero `unsafe`, and zero FFI.
3. Add or update unit tests in `setaccio_html_tests.blood` covering the behavior change or regression.
4. Run the full verification suite:
   ```sh
   blood check --all-errors
   blood lint
   BLOOD_NO_VERDICT_CACHE=1 blood test
   ```
5. Open a pull request describing the motivation, behavior change, and verification results.

## Conventions

- **Determinism:** Identical input and `ExtractOptions` must produce bit-identical output.
- **Adversarial safety:** Avoid quadratic algorithms and enforce bounds (`max_input_bytes`, `max_nodes`, table cell clamps) on untrusted HTML.
- **Extraction changes:** When changing pruning or scoring rules in `html_clean.blood`, include a concise HTML fixture demonstrating the improvement and verify no existing tests regress.

## Reporting Bugs

Please open an issue with a minimal reproducible HTML snippet (stripped of private data), the `ExtractOptions` used, actual vs expected output, and your Blood version.

## AI Assistance

AI-assisted contributions are welcome provided the author reviews the diff, confirms all checks pass locally, and notes any caveats clearly in the PR.
