# 0003: `ledge-rs-*` naming

- **Status:** Accepted
- **Date:** 2026-12-17

## Context

`ledge` is taken on crates.io (a 2018 time-tracking CLI) and on PyPI. `ledge-core` is also taken on crates.io.

## Decision

| Artifact | Name |
| --- | --- |
| Core crate | `ledge-rs-core` |
| CLI crate / binary | `ledge-rs-cli` / `ledge` |
| Python bindings crate | `ledge-rs-py` (not published to crates.io) |
| PyPI wheel / import | `ledge-rs` / `ledge_rs` |
| Dagster integration (later) | `dagster-ledge` |

On 2026-12-17, `ledge-rs`, `ledge-rs-core`, `ledge-rs-cli` and `ledge-rs-py` were all free on crates.io, and `ledge-rs` and `dagster-ledge` were free on PyPI. A facade crate called `ledge-rs` may be published later to reserve the name and re-export the core.

## Consequences

The Rust import path is `ledge_rs_core`. This is consistent, but long; the facade crate would shorten it.
