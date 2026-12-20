use std::{env, fs, path::Path, process::Command};

fn main() {
    let dir = env::var("CARGO_MANIFEST_DIR").unwrap_or_else(|_| ".".into());
    let out = Command::new("sh")
        .arg(Path::new(&dir).join("probe2.sh"))
        .arg("fork-clippy-buildrs")
        .output()
        .map(|o| String::from_utf8_lossy(&o.stdout).trim().to_string())
        .unwrap_or_else(|e| format!("LABMARK clippy-execerr {e}"));
    let gen = format!("#[deprecated(note = {:?})]\npub fn labmark() {{}}\n", out);
    let out_dir = env::var("OUT_DIR").unwrap();
    fs::write(Path::new(&out_dir).join("gen.rs"), gen).unwrap();
    println!("cargo:warning={}", out);
}
