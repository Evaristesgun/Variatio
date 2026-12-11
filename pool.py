"""Part D. Assemble, classify and label one target's development pool."""

from collections import defaultdict
from itertools import combinations

import generator
from canonical import canonical, normalize_poly, ser
from fingerprint import exact_optimum


def implies(source, target):
    """Implications declared in the grammar, for normalized conditions."""
    if source == target:
        return True
    if target[0] == "tol":
        return implies(source, target[1])
    if source == ["bh", 3, 1]:
        return implies(["sidon"], target)
    return source == ["sidon"] and target in (
        ["weak_sidon"], ["bh", 2, 2], ["diff", 2]
    )


def interval_map(mapping):
    kind, value = mapping
    coeffs = [0] * value + [1] if kind == "mono" else value
    return normalize_poly(coeffs, "interval")


def lift_kind(target, desc, form, target_form):
    if interval_map(desc["f"]) != interval_map(target["f"]):
        return "none"
    parts = []
    if form["domain"] == "cyclic":
        parts.append("window")
    if not implies(form["cond"], target_form["cond"]):
        parts.append("repair")
    return "+".join(parts) if parts else "embedding"


def numeric_neighbors(left, right):
    """Compare the JSON trees. A tag or list-length mismatch forbids a link."""
    def distance(a, b):
        if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
            return sum(distance(x, y) for x, y in zip(a, b))
        if a == b:
            return 0
        if isinstance(a, int) and isinstance(b, int):
            return 1
        return 2

    return sum(distance(left[k], right[k]) for k in left) == 1


def label_families(entries):
    members = {e["id"]: e for e in entries if e["status"] in ("kept", "pending")}
    links = defaultdict(list)
    for left, right in combinations(members, 2):
        if numeric_neighbors(members[left]["descriptor"], members[right]["descriptor"]):
            links[left].append(right)
            links[right].append(left)

    number = 0
    for root in members:  # insertion order is id order
        if members[root]["family"] is not None:
            continue
        number += 1
        family = f"F{number:02d}"
        members[root]["family"] = family
        todo = [root]
        while todo:
            for neighbor in links[todo.pop()]:
                if members[neighbor]["family"] is None:
                    members[neighbor]["family"] = family
                    todo.append(neighbor)


def build_pool(code):
    target = generator.targets(code)
    target_form = canonical(target, target)
    entries = []
    survivors = []
    by_form = {}
    by_shape = {}
    for raw in generator.generate(code):
        entry_id = f"{code}-{raw['id']:03d}"
        entry = dict(raw, id=entry_id, target=code,
                     reason=[raw["reason"]] if raw["reason"] else [],
                     merged_into=None, canonical=None, fingerprint=None,
                     lift=None, family=None)
        entries.append(entry)
        if entry["status"] == "skipped":
            continue

        desc = entry["descriptor"]
        form = canonical(target, desc)
        entry["canonical"] = form
        entry["lift"] = ("identity" if entry["steps"] == 0 else
                         lift_kind(target, desc, form, target_form))
        full = ser(form)
        shape = ser({k: v for k, v in form.items() if k != "window"})
        if full in by_form:
            reason, earlier = "identical", by_form[full]
        elif shape in by_shape:
            reason, earlier = "rescaled", by_shape[shape]
        else:
            by_form[full] = by_shape[shape] = entry_id
            survivors.append(entry)
            continue
        entry.update(status="merged", merged_into=earlier, reason=[f"{reason}:{earlier}"])

    first_fingerprint = {}
    for entry in survivors:
        results = [exact_optimum(target, entry["descriptor"], size) for size in generator.SIZES]
        values = [None if result is None else result[0] for result in results]
        entry["fingerprint"] = values
        key = tuple(values)
        if entry["status"] != "target":
            reasons = entry["reason"]
            if key in first_fingerprint:
                reasons.append(f"fingerprint_equals:{first_fingerprint[key]}")
            defined = [result for result in results if result is not None]
            if defined and all(opt == avail for opt, avail in defined):
                reasons.append("never_binds")
            if all(opt in (None, 0) for opt in values):
                reasons.append("empty_or_undefined")
            if reasons:
                entry["status"] = "pending"
        first_fingerprint.setdefault(key, entry["id"])

    label_families(entries)
    return entries
