//! `ledge`: command-line interface for ledge-rs.

#![forbid(unsafe_code)]

use clap::Parser;

/// Git-style version control for data lakes.
#[derive(Debug, Parser)]
#[command(name = "ledge", version = ledge_rs_core::VERSION, about)]
struct Cli {}

fn main() {
    let _cli = Cli::parse();
    println!(
        "ledge {} — nothing to do yet, see `ledge --help`",
        ledge_rs_core::VERSION
    );
}
