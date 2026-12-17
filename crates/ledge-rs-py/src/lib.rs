//! Python bindings for ledge-rs, built with `PyO3` and maturin.
//!
//! The compiled module is `ledge_rs._ledge_rs`; the public Python API is
//! re-exported from `python/ledge_rs/__init__.py`.

use pyo3::prelude::*;

/// Native extension module.
#[pymodule]
#[pyo3(name = "_ledge_rs")]
fn native(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add("__version__", ledge_rs_core::VERSION)?;
    Ok(())
}
