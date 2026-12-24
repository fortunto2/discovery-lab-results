use super::*;
use std::collections::HashSet;
pub type G = u64;
pub type Index = HashMap<G, usize>;
pub fn bit(i: usize, j: usize) -> G {
    1 << (6 * i + j)
}
pub fn arc(g: G, i: usize, j: usize) -> bool {
    g & bit(i, j) != 0
}
pub fn sub(g: G, v: &[usize]) -> G {
    let mut h = 0;
    for (i, &x) in v.iter().enumerate() {
        for (j, &y) in v.iter().enumerate() {
            if arc(g, x, y) {
                h |= bit(i, j)
            }
        }
    }
    h
}
pub fn perms(n: usize, k: usize) -> Vec<Vec<usize>> {
    fn visit(v: &mut [usize], i: usize, out: &mut Vec<Vec<usize>>) {
        if i == v.len() {
            out.push(v.to_vec())
        }
        for j in i..v.len() {
            v.swap(i, j);
            visit(v, i + 1, out);
            v.swap(i, j)
        }
    }
    let mut out = vec![];
    visit(&mut (0..n).collect::<Vec<_>>(), k, &mut out);
    out
}
pub fn read(v: &Value, n: usize) -> Result<G> {
    let mut g = 0;
    for [i, j] in serde_json::from_value::<Vec<[usize; 2]>>(v.clone())? {
        ensure!(
            i < n && j < n && i != j && !arc(g, i, j) && !arc(g, j, i),
            "invalid arc"
        );
        g |= bit(i, j)
    }
    Ok(g)
}
// Extend one orbit representative by every possible incident ternary word.
// Only triangles meeting the new vertex can be new.
fn enumerate(n: usize, k: usize, s: G) -> HashSet<G> {
    let mut reps = HashSet::from([s]);
    for x in k..n {
        let p = perms(x + 1, k);
        let mut seen = HashSet::new();
        let mut next = HashSet::new();
        for g in reps {
            for mut word in 0..3usize.pow(x as u32) {
                let mut h = g;
                for i in 0..x {
                    h |= match word % 3 {
                        1 => bit(i, x),
                        2 => bit(x, i),
                        _ => 0,
                    };
                    word /= 3
                }
                if seen.contains(&h)
                    || (0..x).any(|i| arc(h, x, i) && (0..x).any(|j| arc(h, i, j) && arc(h, j, x)))
                {
                    continue;
                }
                let mut least = h;
                for order in &p {
                    let t = sub(h, order);
                    least = least.min(t);
                    seen.insert(t);
                }
                next.insert(least);
            }
        }
        reps = next;
    }
    reps
}
pub fn basis(v: &Value, n: usize, k: usize, s: G, count: usize) -> Result<(Vec<G>, Index)> {
    let mut classes = enumerate(n, k, s);
    ensure!(
        count == 0 || classes.len() == count,
        "enumeration {n}/{k}: {}",
        classes.len()
    );
    let a = v.as_array().context("missing basis")?;
    ensure!(
        classes.len() == a.len(),
        "basis count {n}/{k}: expected {}, got {}",
        classes.len(),
        a.len()
    );
    let p = perms(n, k);
    let mut idx = Index::new();
    let mut graphs = vec![];
    for (i, row) in a.iter().enumerate() {
        let g = read(row, n)?;
        let mut least = g;
        for order in &p {
            let h = sub(g, order);
            least = least.min(h);
            if n < 6 {
                idx.insert(h, i);
            }
        }
        ensure!(
            classes.remove(&least),
            "invalid or repeated class {n}/{k} row {i}"
        );
        graphs.push(g)
    }
    Ok((graphs, idx))
}
