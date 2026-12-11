#!/usr/bin/env python
# coding: utf-8
"""Write Variatio pool entries as Lean propositions.

Every pool entry is a parent proposition with some of its conditions replaced. A target's
proposition has five condition slots, one per grammar axis (D, f, C, R, S), and a conclusion.
This module fills the slots of each entry with words defined in lean/Variatio/Grammar.lean and
writes one Lean module per pool. The meaning of every word lives in Grammar.lean; this file
only chooses words, so a new axis value needs one new case here and, if it is a new idea, one
new definition there.

Input is the P3 pool format: one JSON object per line with at least the keys id, target,
steps, descriptor and edit_key; status, reason, merged_into, lift, family and fingerprint are
printed when present. Output is deterministic: the same entries give the same bytes.

    python lean_printer.py pool_dev_T2.jsonl            # writes lean/Variatio/Pool/T2.lean
    python lean_printer.py pool_dev_T2.jsonl --check    # also lean/Variatio/Check/T2.lean
    cd lean && lake build                                # typecheck; #guard lines compare optima
"""

import argparse
import hashlib
import json
import re
from pathlib import Path

SIZES = list(range(10, 17))

# The conclusion each target's variants inherit: GrowthAtLeast a b, i.e. F(N) >= N^(a/b - o(1)).
# T2 is the open question of Erdős Problem 773. T1 and T4 are true (Singer, Bose-Chowla) and
# serve as controls. T3 carries 773's conclusion over to cubes; it is a question, not a
# published conjecture.
CONCLUSIONS = {
    "T1": (1, 2, "Sidon sets in [M]: the optimum is at least N^(1/2 - o(1)) (true: Singer)."),
    "T2": (1, 1, "Erdős Problem 773: is the optimum N^(1 - o(1))? (open)"),
    "T3": (1, 1, "Erdős Problem 773's conclusion carried over to cubes."),
    "T4": (1, 3, "B_3 sets in [M]: the optimum is at least N^(1/3 - o(1)) (true: Bose-Chowla)."),
}

AXES = ("D", "f", "C", "R", "S")


def ser(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def _check_descriptor(desc):
    if not isinstance(desc, dict) or set(desc) != set(AXES):
        raise ValueError("descriptor must be a dict with exactly the keys D, f, C, R, S")
    for axis in AXES:
        v = desc[axis]
        if not isinstance(v, list) or not v or not isinstance(v[0], str):
            raise ValueError(f"axis {axis}: value must be a non-empty list headed by a string")


# --- one function per axis: JSON form -> Lean text ------------------------------------------

def lean_domain(D):
    """Return (inputs, modulus) as Lean expressions in the size variable n."""
    head = D[0]
    if D == ["interval"]:
        return "interval n", "0"
    if D == ["cyclic"]:
        return "cyclic n", "n"
    if head == "interval_res" and len(D) == 3 and _is_int(D[1]) and D[1] >= 2 and D[2] == "nzsq":
        return f"intervalNzsq {D[1]} n", "0"
    raise ValueError(f"unknown D value {ser(D)}")


def _monomial(c, i):
    if i == 0:
        return str(c)
    power = "x" if i == 1 else f"x ^ {i}"
    return power if c == 1 else f"{c} * {power}"


def lean_map(f):
    """Return the map on inputs as a Lean lambda."""
    head = f[0]
    if head == "mono" and len(f) == 2 and _is_int(f[1]) and f[1] >= 1:
        return "fun x => x" if f[1] == 1 else f"fun x => x ^ {f[1]}"
    if head == "poly" and len(f) == 2 and isinstance(f[1], list) and f[1]:
        coeffs = f[1]
        if not all(_is_int(c) and c >= 0 for c in coeffs):
            raise ValueError("poly coefficients must be non-negative integers")
        terms = [_monomial(c, i) for i, c in enumerate(coeffs) if c != 0]
        if not any(c != 0 for c in coeffs[1:]):
            raise ValueError("poly must have degree at least 1")
        return "fun x => " + " + ".join(terms)
    raise ValueError(f"unknown f value {ser(f)}")


def lean_cond_ctor(C):
    """Return the Cond constructor for a base condition (used by tol)."""
    if C == ["sidon"]:
        return "Cond.sidon"
    if C == ["weak_sidon"]:
        return "Cond.weakSidon"
    if C[0] == "bh" and len(C) == 3 and all(_is_int(x) and x >= 1 for x in C[1:]):
        return f"(Cond.bh {C[1]} {C[2]})"
    if C[0] == "diff" and len(C) == 2 and _is_int(C[1]) and C[1] >= 1:
        return f"(Cond.diff {C[1]})"
    raise ValueError(f"{ser(C)} is not a base condition")


def lean_condition(C, target_C, fun, mod):
    """Return the C slot: a Lean proposition about A, f and the modulus."""
    f = f"({fun})"
    if C == ["sidon"]:
        return f"Sidon {f} {mod} A"
    if C == ["weak_sidon"]:
        return f"WeakSidon {f} {mod} A"
    if C[0] == "bh":
        lean_cond_ctor(C)
        return f"Bh {C[1]} {C[2]} {f} {mod} A"
    if C[0] == "diff":
        lean_cond_ctor(C)
        return f"DiffAtMost {C[1]} {f} {mod} A"
    if C[0] == "tol" and len(C) == 2 and _is_int(C[1]) and C[1] >= 1:
        return f"ViolatesAtMost {C[1]} {lean_cond_ctor(target_C)} {f} {mod} A"
    raise ValueError(f"unknown C value {ser(C)}")


def lean_restriction(R, D):
    """Return the R slot. Restrictions test the input itself."""
    cyclic = D == ["cyclic"]
    if R == ["all"]:
        return "True"
    if R[0] == "res" and len(R) == 3 and _is_int(R[1]) and _is_int(R[2]) and 0 <= R[2] < R[1]:
        return f"(∀ x ∈ A, x % {R[1]} = {R[2]})"
    if R == ["upper_half"]:
        return "(∀ x ∈ A, n / 2 ≤ x)" if cyclic else "(∀ x ∈ A, n / 2 < x)"
    if R == ["primes"]:
        return "(∀ x ∈ A, x.Prime)"
    raise ValueError(f"unknown R value {ser(R)}")


def lean_symmetry(S, D):
    """Return (S slot, where the variant is defined)."""
    cyclic = D == ["cyclic"]
    if S == ["none"]:
        return "True", "True"
    if S == ["reflect"]:
        if cyclic:
            return "(∀ x ∈ A, (n - x) % n ∈ A)", "True"
        return "(∀ x ∈ A, n + 1 - x ∈ A)", "True"
    if S[0] in ("mult", "translate"):
        if not cyclic:
            raise ValueError("S_requires_cyclic")
        if len(S) != 2 or not _is_int(S[1]) or S[1] < 2:
            raise ValueError(f"unknown S value {ser(S)}")
        k = S[1]
        if S[0] == "mult":
            unit = f"∃ u ∈ range n, UnitOfOrder n u {k}"
            return f"(∃ u ∈ range n, UnitOfOrder n u {k} ∧ ∀ x ∈ A, u * x % n ∈ A)", unit
        return f"({k} ∣ n ∧ ∀ x ∈ A, (x + n / {k}) % n ∈ A)", f"{k} ∣ n"
    raise ValueError(f"unknown S value {ser(S)}")


# --- one entry -> one Lean block -------------------------------------------------------------

def lean_name(entry_id):
    """'T2-016' -> 'T2_016'. Lean identifiers cannot contain '-'."""
    name = re.sub(r"[^A-Za-z0-9_]", "_", entry_id)
    if not name or not (name[0].isalpha() or name[0] == "_"):
        name = "v_" + name
    return name


def _slots(desc, target_desc):
    _check_descriptor(desc)
    D, f, C, R, S = (desc[a] for a in AXES)
    inputs, mod = lean_domain(D)
    fun = lean_map(f)
    cond = lean_condition(C, target_desc["C"], fun, mod)
    restrict = lean_restriction(R, D)
    sym, defined = lean_symmetry(S, D)
    rows = [
        (f"A ⊆ {inputs}", f"D {ser(D)}"),
        (cond, f"f {ser(f)} · C {ser(C)}"),
        (restrict, f"R {ser(R)}"),
        (sym, f"S {ser(S)}"),
    ]
    return inputs, rows, defined


def _meta_line(entry):
    parts = []
    steps = entry.get("steps")
    if steps is not None:
        parts.append({0: "target", 1: "one step", 2: "two steps"}.get(steps, f"{steps} steps"))
    parts.append("edit `" + ser(entry.get("edit_key", [])) + "`")
    for key in ("status", "lift", "family"):
        if entry.get(key) is not None:
            parts.append(f"{key} {entry[key]}")
    if entry.get("merged_into"):
        parts.append(f"merged into {entry['merged_into']}")
    if entry.get("reason"):
        parts.append("reason " + ", ".join(entry["reason"]))
    return " · ".join(parts)


def _applies(entry, target_desc):
    try:
        _slots(entry["descriptor"], target_desc)
    except ValueError as err:
        if str(err) == "S_requires_cyclic":
            return False
        raise
    return True


def lean_block(entry, target_desc, code):
    """Return the Lean text for one pool entry, or a comment if it cannot apply."""
    eid = entry["id"]
    desc = entry["descriptor"]
    try:
        inputs, rows, defined = _slots(desc, target_desc)
    except ValueError as err:
        if str(err) == "S_requires_cyclic":
            return f"-- {eid} skipped (S_requires_cyclic): {ser(desc)}\n"
        raise
    name = lean_name(eid)
    width = max(len(text) for text, _ in rows) + len(" ∧") + 2
    lines = []
    for i, (text, note) in enumerate(rows):
        joint = " ∧" if i < len(rows) - 1 else ""
        lines.append(f"  {(text + joint).ljust(width)}-- {note}")
    a, b, _ = CONCLUSIONS[code]
    out = [
        f"/-! **{eid}** · {_meta_line(entry)} -/",
        f"namespace {name}",
        "",
        f"/-- The conditions of {eid}, one line per grammar slot. -/",
        "def Feasible (n : ℕ) (A : Finset ℕ) : Prop :=",
        *lines,
        "",
        f"/-- The sizes at which {eid} is defined. -/",
        f"def Defined (n : ℕ) : Prop := {defined}",
        "",
        "instance (n : ℕ) : DecidablePred (Feasible n) := fun _ => by unfold Feasible; infer_instance",
        "instance : DecidablePred Defined := fun _ => by unfold Defined; infer_instance",
        "",
        "/-- The exact optimum at size `n`, or `none` where undefined. -/",
        f"def optimum (n : ℕ) : Option ℕ := optimumOf ({inputs}) (Defined n) (Feasible n)",
        "",
        f"/-- The conclusion, inherited from {code}. -/",
        f"def question : Prop := GrowthAtLeast {a} {b} optimum",
        "",
        f"end {name}",
        "",
    ]
    return "\n".join(out)


# --- a whole pool -> one Lean module ---------------------------------------------------------

def _target_of(entries):
    codes = {e["target"] for e in entries}
    if len(codes) != 1:
        raise ValueError(f"entries must share one target, got {sorted(codes)}")
    code = codes.pop()
    if code not in CONCLUSIONS:
        raise ValueError(f"no conclusion is defined for target {code}")
    heads = [e for e in entries if e.get("steps") == 0 or e.get("status") == "target"]
    if len(heads) != 1:
        raise ValueError("entries must contain exactly one target entry (steps 0)")
    names = [lean_name(e["id"]) for e in entries]
    if len(set(names)) != len(names):
        raise ValueError("two entries map to the same Lean name")
    return code, heads[0]["descriptor"]


def lean_module(entries, source="(entries)"):
    """Return the text of lean/Variatio/Pool/<code>.lean for one pool."""
    code, target_desc = _target_of(entries)
    _, _, note = CONCLUSIONS[code]
    head = [
        "import Variatio.Grammar",
        "",
        "/-!",
        f"# Pool {code}",
        "",
        "Generated by `lean_printer.py`. Do not edit by hand: change the pool or the printer and",
        "regenerate.",
        "",
        f"Source: `{source}`.",
        "",
        f"Conclusion shared by every entry: {note}",
        "-/",
        "",
        "set_option linter.unusedVariables false",
        "",
        f"namespace Variatio.Pool.{code}",
        "",
        "open Variatio Finset",
        "",
    ]
    body = [lean_block(e, target_desc, code) for e in entries]
    tail = [f"end Variatio.Pool.{code}", ""]
    return "\n".join(head) + "\n" + "\n".join(body) + "\n".join(tail)


def check_module(entries, sizes=SIZES, max_size=None):
    """Return a Lean module of #guard lines comparing Lean optima with Python fingerprints.

    Entries without a fingerprint are left out. max_size drops the larger sizes, whose
    exhaustive evaluation in Lean is slow."""
    code, target_desc = _target_of(entries)
    lines = [
        f"import Variatio.Pool.{code}",
        "",
        f"/-! Lean optima against the Python fingerprints of pool {code}. -/",
        "",
        f"open Variatio.Pool.{code}",
        "",
    ]
    for e in entries:
        fp = e.get("fingerprint")
        if not fp or e.get("status") == "skipped" or not _applies(e, target_desc):
            continue
        if len(fp) != len(sizes):
            raise ValueError(f"{e['id']}: fingerprint has {len(fp)} values for {len(sizes)} sizes")
        for size, value in zip(sizes, fp):
            if max_size is not None and size > max_size:
                continue
            want = "none" if value is None else f"some {value}"
            lines.append(f"#guard {lean_name(e['id'])}.optimum {size} = {want}")
    return "\n".join(lines) + "\n"


def read_pool(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_text(text, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pool", help="pool file, one JSON entry per line")
    ap.add_argument("--lean-root", default="lean", help="Lean project folder (default: lean)")
    ap.add_argument("--check", action="store_true", help="also write the #guard module")
    ap.add_argument("--max-size", type=int, default=12,
                    help="largest size in #guard lines (default 12; Lean enumerates every subset, "
                         "so size 16 takes minutes per entry)")
    args = ap.parse_args(argv)
    entries = read_pool(args.pool)
    code, _ = _target_of(entries)
    pool_hash = hashlib.sha256(Path(args.pool).read_bytes()).hexdigest()
    source = f"{Path(args.pool).name}, sha256 {pool_hash}"
    out = Path(args.lean_root) / "Variatio" / "Pool" / f"{code}.lean"
    print(out, write_text(lean_module(entries, source), out))
    if args.check:
        chk = Path(args.lean_root) / "Variatio" / "Check" / f"{code}.lean"
        print(chk, write_text(check_module(entries, max_size=args.max_size), chk))


if __name__ == "__main__":
    main()
