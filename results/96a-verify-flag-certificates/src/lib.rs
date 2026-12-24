use anyhow::{ensure, Context, Result};
use num_bigint::BigInt;
use num_rational::BigRational as Rat;
use serde_json::Value;
use std::{collections::HashMap, time::Instant};
mod graph;
use graph::*;
type I = i128;
type Matrix = Vec<Vec<I>>;
#[derive(serde::Deserialize)]
#[allow(non_snake_case)]
#[serde(deny_unknown_fields)]
struct Cert {
    format: String,
    c: [i64; 2],
    beta: [i64; 2],
    D_L: I,
    D: I,
    monotone_affine_all_c_ge_cstar: bool,
    #[serde(deserialize_with = "blocks")]
    L_f6_sos: HashMap<String, Matrix>,
    L_f5_lam: Matrix,
    #[serde(deserialize_with = "blocks")]
    L_f6_wsos: HashMap<String, Matrix>,
    out_reg_b: Vec<I>,
    lin_f6_nz: Vec<(usize, I)>,
    lin_f5_nz: Vec<(usize, String, I)>,
    ckls_g2: Vec<[I; 4]>,
    ckls_g3: Vec<[I; 4]>,
}
// Plain serde keeps the last of two equal keys; here a repeated name is bad input.
fn blocks<'de, D: serde::Deserializer<'de>>(d: D) -> Result<HashMap<String, Matrix>, D::Error> {
    struct Blocks;
    impl<'de> serde::de::Visitor<'de> for Blocks {
        type Value = HashMap<String, Matrix>;
        fn expecting(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
            f.write_str("a map of blocks")
        }
        fn visit_map<A: serde::de::MapAccess<'de>>(
            self,
            mut a: A,
        ) -> Result<Self::Value, A::Error> {
            let mut out = HashMap::new();
            while let Some((name, block)) = a.next_entry::<String, Matrix>()? {
                if out.contains_key(&name) {
                    return Err(serde::de::Error::custom(format!("repeated block {name}")));
                }
                out.insert(name, block);
            }
            Ok(out)
        }
    }
    d.deserialize_map(Blocks)
}
pub fn parse(s: &str) -> Result<Rat> {
    let (a, b) = s.split_once('/').context("expected P/Q")?;
    ensure!(
        [a.strip_prefix('-').unwrap_or(a), b]
            .iter()
            .all(|s| !s.is_empty() && s.bytes().all(|x| x.is_ascii_digit())),
        "invalid rational"
    );
    let d: BigInt = b.parse()?;
    ensure!(d > 0.into(), "zero denominator");
    Ok(Rat::new(a.parse()?, d))
}
fn load<T: serde::de::DeserializeOwned>(file: &str) -> Result<T> {
    Ok(serde_json::from_reader(flate2::read::MultiGzDecoder::new(
        std::fs::File::open(file)?,
    ))?)
}
fn gram(l: &Matrix, n: usize) -> Result<Matrix> {
    ensure!(l.len() == n, "matrix dimension");
    for (i, r) in l.iter().enumerate() {
        ensure!(
            r.len() == i + 1 && r[i] > 0 && r.iter().all(|x| x.unsigned_abs() <= 10u128.pow(12)),
            "invalid Cholesky row {i}"
        )
    }
    Ok(l.iter()
        .map(|r| {
            l.iter()
                .map(|s| r.iter().zip(s).map(|(x, y)| x * y).sum())
                .collect()
        })
        .collect())
}
#[derive(Default, Clone, Copy, Debug)]
struct Aff {
    a: I,
    b: I,
}
impl Aff {
    fn induction(&mut self, y: I, common: bool, safe: bool) {
        if !common {
            self.b -= y;
            if safe {
                self.a += y
            }
        }
    }
    fn sink(&mut self, y: I, g: G, roots: &[usize], v: usize) {
        self.induction(
            y,
            roots.iter().all(|&r| arc(g, r, v)),
            roots.iter().all(|&r| !arc(g, v, r)),
        )
    }
    fn cone(&mut self, [_, _, w, m]: [I; 4], g: G, k: usize) {
        let common = |v| (0..k).all(|r| arc(g, r, v));
        self.b -= m;
        if !common(4) && (0..k).all(|r| !arc(g, 4, r)) {
            self.a += m
        }
        if common(4) && common(5) && !arc(g, 4, 5) && !arc(g, 5, 4) {
            self.a += w
        }
    }
}
const SINKS: [usize; 6] = [6, 12, 22, 24, 27, 31];
fn prefix(n: usize) -> G {
    let mut g = 0;
    for i in 0..n {
        for j in 0..n {
            g |= bit(i, j)
        }
    }
    g
}
fn sink_type(g: G, n: usize) -> G {
    let mut h = g << 7;
    for i in 1..=n {
        h |= bit(i, 0)
    }
    h
}
fn relation(g: G, inward: bool) -> usize {
    (0..3)
        .filter(|&i| if inward { arc(g, i, 3) } else { arc(g, 3, i) })
        .map(|i| 1 << i)
        .sum()
}
// A vertex in T can send to x unless some root closes a triangle.
fn conditional(name: &str, flags: &[Vec<G>], tables: &mut [Vec<Vec<Aff>>], y: I) -> Result<()> {
    let fields = name.split('_').collect::<Vec<_>>();
    ensure!(fields.len() == 5 && fields[0] == "cond3", "bad conditional");
    let num = |i: usize, ch: char| -> Result<usize> {
        Ok(fields[i].strip_prefix(ch).context("bad tag")?.parse()?)
    };
    let (t, size, h, m) = (num(1, 't')?, num(2, 'T')?, num(3, 'h')?, num(4, 'm')?);
    let f = flags.get(t).context("bad type")?;
    let inside = |x: G| (1..8).all(|j| m & (1 << (j - 1)) == 0 || relation(x, true) & j != 0);
    let set = f.iter().copied().filter(|&x| inside(x)).collect::<Vec<_>>();
    ensure!(
        (1..128).contains(&m) && set.len() == size && h < f.len() && inside(f[h]),
        "invalid T or h {name}, got {}",
        set.len()
    );
    for (i, &x) in f.iter().enumerate() {
        let safe = set
            .iter()
            .any(|&u| relation(u, true) & relation(x, false) == 0);
        tables[t][h][i].induction(y, inside(x), safe)
    }
    Ok(())
}
pub fn verify(cert: &str, basis_file: &str, c_override: Option<Rat>) -> Result<bool> {
    let start = Instant::now();
    let d: Cert = load(cert)?;
    let b: Value = load(basis_file)?;
    ensure!(
        d.format == "caccetta-haggkvist-f6-exact-cholesky-v1"
            && d.monotone_affine_all_c_ge_cstar
            && d.D_L == 1000000
            && d.D == d.D_L * d.D_L,
        "format or scale"
    );
    ensure!(
        matches!(d.beta, [1077, 1250] | [1, 1])
            && d.c[1] > 0
            && 0 < d.c[0]
            && 2 * i128::from(d.c[0]) < i128::from(d.c[1]),
        "unknown feedback-arc premise or c outside (0, 1/2)"
    );
    // Rat::new reduces and makes the denominator positive, also for a caller's new_raw value.
    let c = match c_override {
        Some(r) => {
            ensure!(*r.denom() != BigInt::from(0), "override denominator");
            Rat::new(r.numer().clone(), r.denom().clone())
        }
        None => Rat::new(d.c[0].into(), d.c[1].into()),
    };
    println!(
        "load {:?} c={c} beta={}/{}",
        start.elapsed(),
        d.beta[0],
        d.beta[1]
    );
    let clock = Instant::now();
    let (h6, _) = basis(&b["F6"], 6, 0, 0, 6583)?;
    let (_, f5) = basis(&b["F5"], 5, 0, 0, 317)?;
    let (g4, f4) = basis(&b["F4"], 4, 0, 0, 32)?;
    let (g3, f3) = basis(&b["F3"], 3, 0, 0, 6)?;
    let idx =
        |key: &str, n, k, s, count| -> Result<Index> { Ok(basis(&b[key], n, k, s, count)?.1) };
    let _l2 = idx("F2_lam", 2, 1, 0, 3)?;
    let l3 = idx("F3_lam", 3, 1, 0, 14)?;
    let l4 = idx("F4_lam", 4, 1, 0, 105)?;
    let l5 = idx("F5_lam", 5, 1, 0, 1429)?;
    let edge = bit(1, 0);
    let _e3 = idx("F3_beta", 3, 2, edge, 8)?;
    let e4 = idx("F4_beta", 4, 2, edge, 89)?;
    let e5 = idx("F5_beta", 5, 2, edge, 1621)?;
    let ne = idx("F4_ne", 4, 2, 0, 109)?;
    let mut types3 = Index::new();
    let mut types4 = Index::new();
    let mut flags = vec![];
    let mut single = vec![];
    let mut double = HashMap::new();
    let mut ext = vec![];
    let mut offsets = HashMap::new();
    let mut next = 4197;
    for (k, size) in [(3, 6), (4, 32)] {
        let types = b[format!("t{k}")].as_array().context("types")?;
        ensure!(types.len() == size, "type count");
        let mut seen = std::collections::HashSet::new();
        for (i, t) in types.iter().enumerate() {
            let s = read(&t["sigma"], k)?;
            ensure!(
                seen.insert(
                    (if k == 3 { &f3 } else { &f4 })
                        .get(&s)
                        .context("invalid type")?
                ),
                "duplicate type"
            );
            let sink = (0..k).any(|v| (0..k).all(|u| u == v || arc(s, u, v)));
            if k == 3 {
                ensure!(s == g3[i] && sink == matches!(i, 2 | 5), "type labels");
                types3.insert(s, i);
                let (a, map) = basis(&t["F4"], 4, 3, s, [27, 24, 22, 21, 22, 20][i])?;
                flags.push(a);
                single.push(map);
                if sink {
                    double.insert(
                        i,
                        basis(&t["F5"], 5, 3, s, if i == 2 { 622 } else { 525 })?.1,
                    );
                }
            } else {
                ensure!(sink == SINKS.contains(&i), "sink type");
                types4.insert(s, i);
                let (a, map) = basis(&t["F5"], 5, 4, s, 0)?;
                if sink {
                    offsets.insert(i, next);
                    next += a.len()
                }
                ext.push(map)
            }
        }
    }
    ensure!(
        ext.iter().map(Index::len).sum::<usize>() == 1826 && next == 4517,
        "sink count"
    );
    println!("enumeration + bijections {:?} F3..6=6,32,317,6583 lambda=3,14,105,1429 beta=8,89,1621 ne=109 t3=6 t4=32",clock.elapsed());
    let clock = Instant::now();
    let q = |key: &str, n| gram(d.L_f6_sos.get(key).context("missing SOS")?, n);
    ensure!(
        d.L_f6_sos.len() == 35 && d.L_f6_wsos.len() == 7,
        "block count"
    );
    let (qe, qb, qn, ql) = (
        q("e33", 6)?,
        q("beta44", 89)?,
        q("ne44", 109)?,
        gram(&d.L_f5_lam, 14)?,
    );
    let qt = ext
        .iter()
        .enumerate()
        .map(|(i, m)| q(&format!("t4_{i}"), m.len()))
        .collect::<Result<Vec<_>>>()?;
    let mut weights = vec![vec![]; 6];
    for (t, key, roots) in [
        (2, "fsig", vec![0, 1, 2]),
        (5, "fsig", vec![0, 1, 2]),
        (2, "fbeta_0to2", vec![0, 2]),
        (3, "fbeta_0to2", vec![0, 2]),
        (3, "fbeta_2to1", vec![2, 1]),
        (4, "fbeta_2to0", vec![2, 0]),
        (5, "fbeta_0to2", vec![0, 2]),
    ] {
        ensure!(arc(g3[t], roots[0], *roots.last().unwrap()), "wrong edge");
        weights[t].push((
            roots,
            gram(
                d.L_f6_wsos
                    .get(&format!("t3_{t}_{key}"))
                    .context("missing weight")?,
                single[t].len(),
            )?,
        ))
    }
    let mut cond = flags
        .iter()
        .map(|f| vec![vec![Aff::default(); f.len()]; f.len()])
        .collect::<Vec<_>>();
    let mut lin = HashMap::new();
    let bounded = |x: I| x.unsigned_abs() <= 10u128.pow(22);
    ensure!(
        d.out_reg_b.len() == 1429
            && d.out_reg_b.iter().copied().all(bounded)
            && d.lin_f6_nz.len() <= 4549
            && d.lin_f5_nz.len() <= 4096,
        "multiplier dimensions"
    );
    // Sparse [index, weight] list (Xiang: all 4549 listed; Tiruviluamala: 482 nonzero).
    let mut lin6: Vec<I> = vec![0; 4549];
    let mut prev: Option<usize> = None;
    for &(j, y) in d.lin_f6_nz.iter() {
        ensure!(
            j < 4549 && prev.is_none_or(|p| p < j) && y >= 0 && bounded(y),
            "lin6"
        );
        lin6[j] = y;
        prev = Some(j);
    }
    let mut ncond = 0usize;
    for (i, (j, name, y)) in d.lin_f5_nz.iter().enumerate() {
        ensure!(
            i == *j && *y >= 0 && bounded(*y) && lin.insert(name.clone(), *y).is_none(),
            "lin5"
        );
        // Named lifted terms: any subset (Xiang lists 699, Sonny 986, Tiruviluamala v2 none).
        if name.starts_with("cond3_") {
            conditional(name, &flags, &mut cond, *y)?;
            ncond += 1
        }
    }
    let mut get = |key: String| lin.remove(&key).unwrap_or(0);
    let yl = (0..105)
        .map(|i| get(format!("ind1_g{i}")))
        .collect::<Vec<_>>();
    let yb = (0..89)
        .map(|i| get(format!("ind2_beta_g{i}")))
        .collect::<Vec<_>>();
    let mut yt = HashMap::new();
    for t in [2, 5] {
        let base = get(format!("ind3_t{t}"));
        for i in 0..flags[t].len() {
            yt.insert((t, i), base + get(format!("ind3_t{t}_g{i}")));
        }
    }
    let y4 = (0..6)
        .map(|i| (sink_type(g3[i], 3), get(format!("ind4_q{i}"))))
        .collect::<HashMap<_, _>>();
    // Every name left after the ind* lookups must be a conditional term already applied.
    ensure!(lin.len() == ncond, "unknown induction");
    let y5 = g4
        .iter()
        .enumerate()
        .map(|(i, &g)| (sink_type(g, 4), lin6[4517 + i]))
        .collect::<HashMap<_, _>>();
    // Sparse [index, p, w, mu] lists (Xiang: all 236 + 6; Tiruviluamala v2: 2 + 2). A cone
    // that is not listed is the zero cone (p = w = mu = 0), which contributes nothing.
    let mut dense = [vec![[0 as I; 4]; 236], vec![[0 as I; 4]; 6]];
    for (group, out) in [&d.ckls_g2, &d.ckls_g3].into_iter().zip(dense.iter_mut()) {
        let mut prev: Option<usize> = None;
        for &[j, p, w, m] in group.iter() {
            let j = usize::try_from(j).context("cone index")?;
            ensure!(
                j < out.len()
                    && prev.is_none_or(|q| q < j)
                    && [p, w, m].iter().all(|&x| x >= 0 && bounded(x)),
                "cone input"
            );
            if BigInt::from(p) * w * 4 < BigInt::from(m) * m {
                println!("AM-GM violation {j}");
                return Ok(false);
            }
            out[j] = [j as I, p, w, m];
            prev = Some(j);
        }
    }
    let [ckls_g2, ckls_g3] = dense;
    println!(
        "blocks {:?} 43 PSD by LL^T/D; listed: {} cones, {} linear, {} signed terms",
        clock.elapsed(),
        d.ckls_g2.len() + d.ckls_g3.len(),
        d.lin_f6_nz.len() + d.lin_f5_nz.len(),
        d.out_reg_b.len()
    );
    println!("reading: ordered roots, +b(alpha-c), lin6 lambda,beta,V,T,t4,p5; ind4 sink first over F3; ind3 bare=unit, g=F4; p5 F4 order; g2 V,T,lambda,beta; g3 t4 ascending; m=AND of ORs (bit j-1 selects root mask j), existential R; h=F4, T=size; cones [index,p,w,mu]");
    let clock = Instant::now();
    let orders = perms(6, 0);
    let (m3, m4, m5) = (prefix(3), prefix(4), prefix(5));
    let beta = I::from(d.beta[0]) * 1250 / I::from(d.beta[1]);
    let mut rows = vec![];
    // Prefix counts are induced densities with denominator 720. Each k-subset
    // occurs k! (6-k)! times, including the six equally weighted F5 lifts.
    let mut histograms = [vec![0usize; 6], vec![0; 32], vec![0; 317]];
    for &h in &h6 {
        let mut z = Aff::default();
        let mut cones = Aff::default();
        let mut psum = 0;
        for order in &orders {
            let g = sub(h, order);
            let (a, b, e) = (g & m3, g & m4, g & m5);
            histograms[0][f3[&a]] += 1;
            histograms[1][f4[&b]] += 1;
            histograms[2][f5[&e]] += 1;
            z.a += qe[f3[&a]][f3[&sub(g, &[3, 4, 5])]] + ql[l3[&a]][l3[&sub(g, &[0, 3, 4])]];
            let j = l5[&e];
            let r = d.out_reg_b[j];
            z.b -= r;
            if arc(g, 0, 5) {
                z.a += r
            }
            z.sink(lin6[j], g, &[0], 5);
            let i = l4[&b];
            z.sink(yl[i], g, &[0], 4);
            let mut add = |tr: [I; 4], k| {
                psum += tr[1];
                cones.cone(tr, g, k)
            };
            add(ckls_g2[42 + i], 1);
            if arc(g, 1, 0) {
                let i = e4[&b];
                z.a += qb[i][e4[&sub(g, &[0, 1, 4, 5])]];
                z.sink(lin6[1429 + e5[&e]], g, &[0, 1], 5);
                z.sink(yb[i], g, &[0, 1], 4);
                add(ckls_g2[147 + i], 2)
            } else if !arc(g, 0, 1) {
                z.a += qn[ne[&b]][ne[&sub(g, &[0, 1, 4, 5])]]
            }
            if let Some(&t) = types3.get(&a) {
                let idx = &single[t];
                let i = idx[&b];
                let j = idx[&sub(g, &[0, 1, 2, 4])];
                let term = cond[t][i][j];
                z.a += term.a;
                z.b += term.b;
                for (roots, q) in &weights[t] {
                    z.sink(q[i][j], g, roots, 5)
                }
                if let Some(map) = double.get(&t) {
                    z.sink(
                        lin6[if t == 2 { 3050 } else { 3672 } + map[&e]],
                        g,
                        &[0, 1, 2],
                        5,
                    );
                    z.sink(yt[&(t, i)], g, &[0, 1, 2], 4);
                    add(ckls_g2[if t == 2 { 0 } else { 22 } + i], 3);
                }
            }
            if let Some(&t) = types4.get(&b) {
                let i = ext[t][&e];
                z.a += qt[t][i][ext[t][&sub(g, &[0, 1, 2, 3, 5])]];
                if let Some(&off) = offsets.get(&t) {
                    z.sink(lin6[off + i], g, &[0, 1, 2, 3], 5);
                    add(ckls_g3[SINKS.iter().position(|&x| x == t).unwrap()], 4)
                }
            }
            if let Some(&y) = y4.get(&b) {
                z.sink(y, g, &[0, 1, 2, 3], 4)
            }
            if let Some(&y) = y5.get(&e) {
                z.sink(y, g, &[0, 1, 2, 3, 4], 5)
            }
        }
        for (counts, multiple) in histograms.iter_mut().zip([36, 48, 120]) {
            ensure!(
                counts.iter().sum::<usize>() == 720 && counts.iter().all(|x| x % multiple == 0),
                "induced counts"
            );
            counts.fill(0);
        }
        // p beta has a separate denominator. Clear it only after averaging.
        rows.push(((z.a + cones.a) * 1250 + psum * beta, (z.b + cones.b) * 1250));
    }

    println!("density sums {:?}", clock.elapsed());
    let clock = Instant::now();
    let den = BigInt::from(720 * 1250 * d.D);
    let vals = rows
        .iter()
        .map(|&(a, b)| c.denom() * a + c.numer() * b)
        .collect::<Vec<_>>();
    let (i, v) = vals.iter().enumerate().max_by_key(|x| x.1).unwrap();
    let (j, &(_, s)) = rows.iter().enumerate().max_by_key(|x| x.1 .1).unwrap();
    println!(
        "max F={} H{i} max F'={} H{j} F''=0 (affine)",
        Rat::new(v.clone(), &den * c.denom()),
        Rat::new(s.into(), den)
    );
    println!(
        "violations={} extrema {:?} total {:?}",
        vals.iter()
            .zip(&rows)
            .filter(|(x, r)| **x >= BigInt::ZERO || r.1 >= 0)
            .count(),
        clock.elapsed(),
        start.elapsed()
    );
    Ok(v < &BigInt::ZERO && s < 0)
}
