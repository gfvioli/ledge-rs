//! Core of ledge-rs: Git-style version control for data lakes.
//!
//! Repositories, branches, commits, staging, diff and three-way merge over
//! object storage. Written from public documentation only; see `CLEAN_ROOM.md`
//! at the repository root.
//!
//! This crate is a scaffold: the data model lands with its design note in
//! `docs/design/`.

#![forbid(unsafe_code)]

/// Version of this crate, as published.
pub const VERSION: &str = env!("CARGO_PKG_VERSION");

#[cfg(test)]
mod tests {
    #[test]
    fn version_is_set() {
        assert!(!super::VERSION.is_empty());
    }
}
