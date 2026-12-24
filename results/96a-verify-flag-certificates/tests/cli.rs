use flate2::{read::GzDecoder, write::GzEncoder, Compression};
use serde_json::{json, Value};
use std::{
    fs::File,
    io::{Read, Write},
    path::PathBuf,
    process::Command,
};
// verify.sh fetches the inputs by sha256 into work/ and passes the directory.
fn input(name: &str) -> String {
    let dir = std::env::var("FLAGCHECK_INPUTS").map_or_else(
        |_| {
            PathBuf::from(env!("CARGO_MANIFEST_DIR"))
                .join("../../work/96a-verify-flag-certificates/inputs")
        },
        PathBuf::from,
    );
    dir.join(name).to_str().unwrap().to_owned()
}
const BASIS: &str = "f6_basis_graphs.json.gz";
const CKLS: &str = "cert_f6_monotone_ckls_0.3385.json.gz";
const CSS: &str = "cert_f6_monotone_css_0.3387.json.gz";
fn run(cert: &str, basis: &str, more: &[&str], code: i32) -> String {
    let o = Command::new(env!("CARGO_BIN_EXE_flagcheck"))
        .args(["--cert", &input(cert), "--basis", &input(basis)])
        .args(more)
        .output()
        .unwrap();
    let s = String::from_utf8(o.stdout).unwrap();
    assert_eq!(
        o.status.code(),
        Some(code),
        "{s} {:?}",
        String::from_utf8_lossy(&o.stderr)
    );
    assert!(s.lines().last().unwrap().starts_with(if code == 0 {
        "VERDICT PASS"
    } else {
        "VERDICT FAIL"
    }));
    println!("{s}");
    s
}
fn load(source: &str) -> Vec<u8> {
    let mut raw = vec![];
    GzDecoder::new(File::open(input(source)).unwrap())
        .read_to_end(&mut raw)
        .unwrap();
    raw
}
fn planted(source: &str, raw: &[u8], code: i32) {
    // An absolute path: input() returns it unchanged.
    let file = std::env::temp_dir()
        .join(format!(
            "flagcheck-{}-{}.json.gz",
            std::process::id(),
            std::thread::current().name().unwrap()
        ))
        .to_str()
        .unwrap()
        .to_owned();
    let mut out = GzEncoder::new(File::create_new(&file).unwrap(), Compression::fast());
    out.write_all(raw).unwrap();
    out.finish().unwrap();
    let s = if source == BASIS {
        run(CKLS, &file, &[], code)
    } else {
        run(&file, BASIS, &[], code)
    };
    std::fs::remove_file(file).unwrap();
    if code == 1 {
        // FAIL is either a violated cone (reported before the density sums) or a positive maximum.
        assert!(s.contains("AM-GM violation") || (s.contains("max F=") && !s.contains("max F=-")))
    }
}
fn changed(source: &str, edit: impl FnOnce(&mut Value), code: i32) {
    let mut v: Value = serde_json::from_slice(&load(source)).unwrap();
    edit(&mut v);
    planted(source, &serde_json::to_vec(&v).unwrap(), code)
}
#[test]
fn known() {
    for (file,expected) in [(CKLS,"-715532298805654727/720000000000000000 H3408 max F'=-545234465099377/18000000000000 H2379"),(CSS,"-1794753040121893757/1800000000000000000 H3408 max F'=-890250329278387/40000000000000 H2342")]{
 assert!(run(file,BASIS,&[],0).contains(expected))
 }
}
#[test]
fn scale() {
    changed(
        CKLS,
        |v| {
            let x = &mut v["L_f6_sos"]["e33"][0][0];
            *x = json!(x.as_i64().unwrap() * 10000)
        },
        1,
    )
}
#[test]
fn drop_out_reg() {
    changed(CKLS, |v| v["out_reg_b"] = json!(vec![0; 1429]), 1)
}
#[test]
fn below() {
    assert!(run(CKLS, BASIS, &["--c", "1/3"], 1).contains("violations=2947 "))
}
#[test]
fn count() {
    changed(
        BASIS,
        |v| {
            v["F6"].as_array_mut().unwrap().pop();
        },
        2,
    )
}
#[test]
fn syntax() {
    for args in [
        &["--unknown", "x"][..],
        &["--c"],
        &["--basis", "x"],
        &["--c", "1/0"],
        &["--c", "1/2/3"],
        &["--c", "0.3"],
        &["--c", "1/2", "--c", "1/2"],
    ] {
        run(CKLS, BASIS, args, 2);
    }
}

// Later rows on page 96a: Tiruviluamala 0.3384* (sparse lin_f6_nz) and Wright's one-multiplier
// overlay 0.3383996* (built from Tiruviluamala's certificate by overlay.py).
const TIR: &str = "cert_tir_0.3384.json.gz";
const NW: &str = "cert_nw96ab_0.3383996.json.gz";
#[test]
fn later_rows_known_answer_and_controls() {
    let s = run(TIR, BASIS, &["--c", "423/1250"], 0);
    assert!(s.contains("max F=-2415381652038943/150000000000000000 H5372"));
    let s = run(NW, BASIS, &["--c", "845999/2500000"], 0);
    assert!(s.contains("max F=-388541/3000000000000000000 H1520"));
    run(TIR, BASIS, &["--c", "845999/2500000"], 1);
    run(NW, BASIS, &["--c", "3383995/10000000"], 1);
}
// Rows added 18 Dec: Sonny 0.3383991* (986 named lifted terms) and Tiruviluamala v2 0.338396*
// (no lifted terms, sparse cone lists 2 + 2). Maxima as printed in the authors' READMEs.
const SON: &str = "cert_son_0.3383991.json.gz";
const V2: &str = "cert_tir_v2_0.338396.json.gz";
#[test]
fn sparse_layout_rows_known_answer_and_controls() {
    let s = run(SON, BASIS, &[], 0);
    assert!(s.contains("max F=-45148952282122991/112500000000000000000 H6557"));
    let s = run(V2, BASIS, &[], 0);
    assert!(s.contains("max F=-11707705766366917/3750000000000000000 H2423"));
    run(SON, BASIS, &["--c", "84599/250000"], 1);
    run(V2, BASIS, &["--c", "33839/100000"], 1);
    // Sparse cone list: a repeated index is bad input, an AM-GM violation is a FAIL.
    changed(V2, |c| c["ckls_g2"][1][0] = c["ckls_g2"][0][0].clone(), 2);
    changed(
        V2,
        |c| c["ckls_g2"][0][3] = json!(1_000_000_000_000_000_000i64),
        1,
    );
    // A lifted term with a name outside the paper's families is bad input.
    changed(SON, |c| c["lin_f5_nz"][0][1] = json!("bogus_term"), 2);
}
// 2^64 + 28 must not be read as cone 28. Edited as text: a json Value holds no integer above u64.
#[test]
fn oversized_cone_index() {
    let raw = String::from_utf8(load(V2)).unwrap();
    let first = "\"ckls_g2\": [[28,";
    assert_eq!(raw.matches(first).count(), 1);
    let raw = raw.replace(first, "\"ckls_g2\": [[18446744073709551644,");
    planted(V2, raw.as_bytes(), 2)
}
// A repeated block name must not let a second block hide the first one.
#[test]
fn repeated_block_name() {
    let raw = String::from_utf8(load(CKLS)).unwrap();
    let start = "\"L_f6_sos\":{";
    assert_eq!(raw.matches(start).count(), 1);
    let raw = raw.replace(start, "\"L_f6_sos\":{\"e33\":[[1]],");
    planted(CKLS, raw.as_bytes(), 2)
}
