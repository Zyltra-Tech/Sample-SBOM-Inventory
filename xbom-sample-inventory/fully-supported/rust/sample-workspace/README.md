# Rust Cargo Workspace Sample

Demonstrates:
- Cargo workspace with multiple member crates (`crates/core`, `crates/cli`)
- `Cargo.lock` v3 lockfile parsing with checksums and source registries
- Feature flags (`features = ["compression"]`) and optional dependencies
- AST reachability across Rust files
