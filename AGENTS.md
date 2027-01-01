# AGENTS.md

This is a pure-Blood library package (`package.blood` + root `*.blood` files).

- Run `blood guide` for syntax/laws, `blood guide std` for stdlib signatures, and `blood map --sig` for exported API signatures.
- Keep `caps: []`, zero `unsafe`, zero FFI, zero external dependencies, and bit-exact determinism.
- Verify changes with `blood load . && blood check --all-errors && blood lint && blood test --release`.
