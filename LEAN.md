# Variatio Python and Lean integration

Place these files at the root of the Variatio Python repository (tested with revision `29cce3b`). Python 3.11 and Elan with Lake are required. The Lean project pins Lean 4.37.0-rc1 and Mathlib commit `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`. The first build needs these dependencies locally or access to download them. For a fresh installation, run `(cd lean && lake exe cache get)` to obtain Mathlib's compiled cache.

```bash
python3.11 export_lean.py --build
```

This runs the existing Python exporter, reads the four development pools, generates the Lean modules, then invokes Lake. The default output locations are the repository root for the JSONL files and `lean/Variatio/` for the generated modules. Use `--pool-dir path` to write fresh JSONL files in a separate directory. Running without `--build` only generates the sources. A build of the included snapshot on its own uses `cd lean && lake build`.

## Read a target and its variant

Open `lean/Variatio/Pool/T2.lean` and search for `namespace T2_000` or `namespace T2_016`. Each namespace provides the following definitions.

| Name | Meaning |
|---|---|
| `Feasible n A` | The finite set of inputs satisfies the domain, map, additive condition, restriction and symmetry for this descriptor. |
| `Defined n` | The requested structure exists at this size. |
| `optimum n` | The exact maximum cardinality of a feasible set, or `none` for an undefined size. |
| `question` | A proposition applying the target's chosen growth conclusion to this variant's optimum. |

Each generated file records its source pool's SHA-256. The printer uses the original descriptor even for a merged entry. Every eligible entry gets its own proposition, including the entries awaiting review. The 28 inapplicable edits are documented as skipped. Family, lift, and merge labels are metadata.

## Check finite computations and prove relationships

The 106 entries with Python fingerprints supply 318 comparisons at sizes 10, 11, and 12. In `lean/Variatio/Check/`, each `#guard` asks Lean to enumerate the feasible subsets through the definition of `optimum` and compare its result with the value supplied by Python, including `none`. Sizes 13 through 16 remain part of the Python fingerprints.

Read `lean/Variatio/T2Examples.lean` for two reusable theorem declarations. `oddRoots_embed` uses the same input set to transfer a feasible odd-root square Sidon construction to T2 at any size. `roots12_certificate` verifies the cardinality and feasibility of a nine-root construction returned by Python. Such a certificate supplies a lower bound. A claim of optimality also needs an upper bound. The development checks compute exact optima by exhaustive enumeration on the stated finite sizes.

For novel mathematics, a merge should specify which relation it claims: feasible sets coincide at each size, constructions correspond after reindexing, or an asymptotic statement follows in one direction. A `rescaled` entry can have a different optimum at the same size. Add theorems about these relationships in separate handwritten files so that regenerating a pool preserves the proofs. Formalizing `question : Prop` gives a statement available for proof. The equivalence of the T2 growth formulation with the external real-power statement of Erdős 773 is a separate proof obligation.
