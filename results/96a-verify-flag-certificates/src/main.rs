use anyhow::{ensure, Context, Result};
use std::collections::HashMap;
fn run() -> Result<bool> {
    let mut opts = HashMap::new();
    let mut args = std::env::args().skip(1);
    while let Some(key) = args.next() {
        ensure!(
            matches!(key.as_str(), "--cert" | "--basis" | "--c"),
            "unknown option {key}"
        );
        let v = args
            .next()
            .filter(|x| !x.is_empty() && !x.starts_with("--"))
            .context("missing value")?;
        ensure!(opts.insert(key, v).is_none(), "duplicate option");
    }
    let c = opts.get("--c").map(|v| flagcheck::parse(v)).transpose()?;
    flagcheck::verify(
        opts.get("--cert").context("--cert required")?,
        opts.get("--basis").context("--basis required")?,
        c,
    )
}
fn main() {
    let code = match run() {
        Ok(true) => {
            println!("VERDICT PASS");
            0
        }
        Ok(false) => {
            println!("VERDICT FAIL");
            1
        }
        Err(e) => {
            println!("VERDICT FAIL bad input: {e:#}");
            2
        }
    };
    std::process::exit(code)
}
