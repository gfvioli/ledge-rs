# 0001: Dual license MIT OR Apache-2.0, DCO, no CLA

- **Status:** Accepted
- **Date:** 2026-12-17

## Context

ledge-rs exists because lakeFS moved from Apache-2.0 to the Business Source License in 1.87.0. The project's promise is to stay as permissive as possible, forever. rivers, the first integration target, has moved from AGPL-3.0 to Apache-2.0, according to its maintainer.

## Decision

- License everything under **`MIT OR Apache-2.0`**, at the user's option. This is the Rust ecosystem convention: MIT is the simplest choice, and Apache-2.0 adds an explicit patent grant.
- Accept contributions under the **Developer Certificate of Origin 1.1**, with **no CLA**. Contributors keep their copyright, so nobody, including the founders, can relicense alone.
- Put a **no-relicense pledge** in the README.
- Allow only permissively licensed dependencies, enforced by `cargo deny` (`deny.toml`).

## Consequences

- Compatible with Apache-2.0 and AGPL-3.0 downstream projects, rivers included.
- A future license change would need every contributor's agreement, which is the point.
- Some useful crates (MPL-2.0, LGPL, GPL) are off-limits unless a later ADR allows them.
