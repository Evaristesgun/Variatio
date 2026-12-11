"""Build the four Variatio development pools and their Lean modules."""

import argparse
import subprocess
from pathlib import Path

import export_pools
import generator
import lean_printer


def export_lean(pool_dir, lean_root):
    for code in generator.targets():
        pool, _, _ = export_pools.export_target(code, pool_dir)
        entries = lean_printer.read_pool(pool)
        source = f"{pool.name}, sha256 {export_pools.file_hash(pool)}"
        declarations = lean_printer.lean_module(entries, source)
        checks = lean_printer.check_module(entries, sizes=generator.SIZES, max_size=12)
        for folder, contents in (("Pool", declarations), ("Check", checks)):
            path = lean_root / "Variatio" / folder / f"{code}.lean"
            print(path, lean_printer.write_text(contents, path))


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pool-dir", type=Path, default=root)
    parser.add_argument("--lean-root", type=Path, default=root / "lean")
    parser.add_argument("--build", action="store_true", help="compile declarations, proofs and checks with Lake")
    args = parser.parse_args()
    export_lean(args.pool_dir, args.lean_root)
    if args.build:
        subprocess.run(["lake", "build"], cwd=args.lean_root, check=True)
