"""Part E. Run python export_pools.py [output_directory] to rebuild all pools."""

import argparse
import hashlib
import json
from itertools import combinations, product
from pathlib import Path
from tempfile import NamedTemporaryFile

import generator
from canonical import ser
from pool import build_pool


def spec_object():
    return {"grammar": generator.grammar(), "sizes": generator.SIZES,
            "targets": generator.targets(), "two_step": generator.two_step_list()}


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def spec_hash():
    return digest(ser(spec_object()))


def write_pool(entries, path):
    path = Path(path)
    data = "".join(ser(entry) + "\n" for entry in entries).encode("utf-8")
    with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
    try:
        with temp.open("wb") as stream:
            stream.write(data)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def two_step_candidates(code):
    target = generator.targets(code)
    axes = {axis: [v for v in values if v != target[axis]]
            for axis, values in generator.grammar().items()}
    candidates = []
    for first, second in combinations(axes, 2):
        for x, y in product(axes[first], axes[second]):
            desc = {**target, first: x, second: y}
            if generator.applicable(desc)[0]:
                candidates.append(desc)
    return candidates


def blind_pools(code):
    candidates = two_step_candidates(code)
    k = sum(e["steps"] == 2 and e["status"] != "skipped" for e in generator.generate(code))
    return [sorted(candidates, key=lambda d: digest(f"{j}|{ser(d)}"))[:k]
            for j in range(10)]


def decision_log(entries):
    return [dict(id=e["id"], reason=e["reason"], decision=None, by=None, date=None, note=None)
            for e in entries if e["status"] == "pending"]


def export_target(code, directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    entries = build_pool(code)
    pool_path = directory / f"pool_dev_{code}.jsonl"
    blind_path = directory / f"blind_dev_{code}.jsonl"
    log_path = directory / f"decisions_dev_{code}.jsonl"
    rows = decision_log(entries)
    # A repeat build must preserve any human review already recorded.
    preserve_log = False
    if log_path.exists():
        old = [json.loads(line) for line in log_path.read_text(encoding="utf-8").splitlines()]
        if old != rows and any(row.get(k) is not None for row in old
                               for k in ("decision", "by", "date", "note")):
            if [(r["id"], r["reason"]) for r in old] != [(r["id"], r["reason"]) for r in rows]:
                raise ValueError(f"New pending entries conflict with existing review: {log_path}")
            preserve_log = True
    write_pool(entries, pool_path)
    write_pool(({"j": j, "two_step": pool} for j, pool in enumerate(blind_pools(code))), blind_path)
    if not preserve_log:
        write_pool(rows, log_path)
    return pool_path, blind_path, log_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path("."))
    args = parser.parse_args()
    print("spec", spec_hash())
    for target_code in generator.targets():
        pool_file, blind_file, _ = export_target(target_code, args.directory)
        for path in (pool_file, blind_file):
            print(path.name, file_hash(path))
