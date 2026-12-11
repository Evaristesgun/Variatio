"""Part D and E regression tests. Run python -m unittest -v test_pool."""
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

import generator
from export_pools import export_target, file_hash, spec_hash, two_step_candidates, write_pool
from fingerprint import allowed, exact_optimum, orbit_structures, violations
from pool import build_pool

SPEC = "f4b108c4441d8b3874e38832114e249abfeb77bfd7c15ad67105f9ccba73baba"
EXPECTED = {
    "T1": ("4ab5bb086218c5e508e1ca577c3b5a3d68ebd5fa3371f83bf635e0fdce90b5b9",
           "c92ad07d719cdc5a6a64fb15d7e767e6e836c1969149c53c4c8d2ba6ce35d515", 20, 3, 9, 15),
    "T2": ("2bc898d5d2e4e97cff67e8bf829c0e19c85865434ce29075cda3890f60d6cfb5",
           "45774c727b3c4813599c2f6a19b9e696444b276ac94fd06f6ac936da1d322758", 20, 8, 4, 18),
    "T3": ("a1df9d3b2a0d6d3edc244fdf174e0ff375a18dc87645321ad9694332426a295b",
           "09c27003e649c8b8c2e8d1b83111d8cc5b6f94ac3d94ea77b75602229ba6e4ef", 14, 14, 4, 18),
    "T4": ("ed531a3ee74bed718537c0cf446242719ecec77b5bc7d32550c29b3792553d95",
           "5e110e4f71e92508ff043b7c6d645c3c41a4ea7d63a51938c49e147555493c81", 21, 2, 9, 15),
}


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


class PoolTests(unittest.TestCase):
    def test_exact_counts_and_symmetries(self):
        self.assertEqual(violations(["diff", 2], [1, 2, 3, 4]), 2)
        self.assertEqual(violations(["diff", 1], [0, 0], 5), 1)
        t = generator.targets("T1")
        half = dict(t, R=["upper_half"])
        self.assertFalse(allowed(half, 5, 10))
        self.assertTrue(allowed(dict(half, D=["cyclic"]), 5, 11))
        translate = dict(t, D=["cyclic"], S=["translate", 3])
        self.assertIsNone(orbit_structures(translate, 10))
        self.assertEqual(orbit_structures(translate, 12)[0][0], [0, 4, 8])
        self.assertEqual(exact_optimum(t, translate, 12), (0, 12))

    def test_rebuild(self):
        self.assertEqual(spec_hash(), SPEC)
        with tempfile.TemporaryDirectory() as tmp:
            for code, (pool_sha, blind_sha, kept, pending, merged, families) in EXPECTED.items():
                with self.subTest(code=code):
                    files = export_target(code, Path(tmp) / "first")
                    second = export_target(code, Path(tmp) / "second")
                    for one, two in zip(files, second):
                        self.assertEqual(one.read_bytes(), two.read_bytes())
                    pool, blind, decisions = files
                    self.assertEqual(file_hash(pool), pool_sha)
                    self.assertEqual(file_hash(blind), blind_sha)
                    rows = read_rows(pool)
                    self.assertEqual(len(rows), 40)
                    self.assertEqual(Counter(r["status"] for r in rows), dict(
                        target=1, kept=kept, pending=pending, merged=merged, skipped=7))
                    self.assertEqual(len({r["family"] for r in rows if r["family"]}), families)
                    self.assertEqual(read_rows(decisions), [
                        dict(id=r["id"], reason=r["reason"], decision=None, by=None, date=None, note=None)
                        for r in rows if r["status"] == "pending"])
                    self.assertEqual(len(two_step_candidates(code)), 205)
                    pools = read_rows(blind)
                    self.assertEqual([r["j"] for r in pools], list(range(10)))
                    self.assertTrue(all(len(r["two_step"]) == 9 for r in pools))

    def test_remove_fourth_powers(self):
        grammar = generator.grammar()
        grammar["f"].remove(["mono", 4])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "changed.jsonl"
            with patch.object(generator, "grammar", return_value=grammar):
                self.assertNotEqual(spec_hash(), SPEC)
                write_pool(build_pool("T1"), path)
                self.assertNotEqual(file_hash(path), EXPECTED["T1"][0])
            self.assertEqual(spec_hash(), SPEC)
            write_pool(build_pool("T1"), path)
            self.assertEqual(file_hash(path), EXPECTED["T1"][0])

    def test_preserve_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, _, log = export_target("T1", tmp)
            rows = read_rows(log)
            rows[0].update(decision="keep", by="test reviewer")
            write_pool(rows, log)
            export_target("T1", tmp)
            self.assertEqual(read_rows(log), rows)


if __name__ == "__main__":
    unittest.main()
