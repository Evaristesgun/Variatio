# Variatio

**Which variants of a hard problem are worth exploring, and can a model learn to tell?**

When a mathematical problem has few known examples, changing one condition can make new constructions easier to find. How much of a construction survives when we restore the original condition? Variatio will compare direct search with search through variants at the same budget, scoring both on the original problem. 

The main case study was Erdős Problem 773, on Sidon sets of squares. Tyler Holland directed an AI-assisted proof that rules out the proposed growth rate $N^{1-o(1)}$. His account credited OpenAI Codex and other AI agents with developing the proof and formalization. The [manuscript](https://github.com/GitDrippin/Erdos773/blob/main/Manuscript.md) is dated 12 December 2026. Palomar records machine verification on 15 December. The repository reports that independent human peer review is pending. We now study further conjectures arising from this problem in [Beyond Erdős 773](Beyond_Erdos_773.pdf).

[Worked example](#two-optimal-solutions-with-different-target-scores) · [Reproduce the pools](#reproduce-the-development-pools) · [Review guide](REVIEW.md) · [Layer 1 pilot](#first-layer-1-pilot) · [Milestones](#milestones)

| Stage | Research question | Evidence to collect |
| --- | --- | --- |
| 1 · Search reach | Which variants help search find larger valid sets on the target? | Verified target scores at equal budgets, rankings across problems and a side study on residue restrictions |
| 2 · Model transfer | Does training on constructions from those variants improve a solver? | Changes in held-out scores for small Transformers trained from scratch at equal token budgets |
| 3 · Variant selection | Can a model predict which variants to try on an unseen problem? | Leave-one-problem-out rankings and a comparison with random and easiest-first selection |

The first version focuses on extremal construction problems, where every candidate can be checked exactly. The longer-term goal is to help mathematicians choose which related problems to study, including when seeking counterexamples or proving a statement under modified assumptions.

## The target: Further Conjectures for Erdős Problem 773
 
Choose roots from $1,\cdots,N$ and square them. The resulting set is *Sidon* if every unordered pair of its elements has a different sum, an element being allowed to pair with itself. If $F(N)$ is the largest possible size of such a set, one question in Erdős Problem 773 was whether
 
$$ 
F(N)=N^{1-o(1)}.
$$
 
Tyler Holland directed the proof of **[RootClaim](https://github.com/GitDrippin/Erdos773/blob/37b898e0a3dbe7a980238dcd5eaa862a5f6989eb/Solution.lean)**. For all sufficiently large $N$, every set of at least $N^{1-10^{-120}}$ roots in $\lbrace 1,\ldots,N\rbrace$ contains four distinct roots $x,y,u,v$ with $x^2+y^2=u^2+v^2$. This rules out the proposed growth rate and leaves the optimal exponent open. His account credits OpenAI Codex and other AI agents with developing the proof and formalization. The manuscript is dated 12 December 2026. [Palomar](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000029&version=1) records machine verification on 15 December. The [repository](https://github.com/GitDrippin/Erdos773#formal-statements-and-verification) reports that independent human peer review is pending.

From the arguments of **RootClaim**, there are insightful extended conjectures. 

Write $[N]=\lbrace 1,\dots,N\rbrace$. For a set of roots $A\subseteq[N]$, let $m=|A|$ and, for each integer $s$, put

$$
R_A(s)=|\lbrace (x,y)\in A^2:x\leqslant y,\ x^2+y^2=s\rbrace|,\quad r_A(s)=|\lbrace (x,y)\in A^2:x\lt y,\ x^2+y^2=s\rbrace|.
$$

For a fixed integer $g\geqslant 1$, let $F_g(N)$ be the largest $|A|$ with $A\subseteq[N]$ and $R_A(s)\leqslant g$ for every $s$. Write $F=F_1$.

### New conjectures

In this section, we offer some inspiring conjectures regarding the growth of maximum Sidon sets and some normal cases.

Starting with new definitions, different unordered pairs representing one sum cannot share a root. Count each choice of $g+1$ off-diagonal pairs with that sum once, even if other pairs represent it as well.

> **Definition.**
>
> $$
> T_g(A)=\sum_{s\in\mathbb{Z}}\binom{r_A(s)}{g+1},\qquad \mathrm{Coll}^{\ast}(A)=8T_1(A).
> $$

Here $\mathrm{Coll}^{\ast}(A)$ counts ordered solutions of $x^2+y^2=u^2+v^2$ with four distinct roots. Each choice of two pairs gives two orders of the pairs and two orders within each pair. We give the definition of the least collision number.

> **Definition.** For integers $0\leqslant m\leqslant N$, put
>
> $$
> M_g(N,m):=\min_{A\subseteq [N],\ |A|=m}T_g(A)
> $$

All conjectures below concern sufficiently large $N$ for each fixed choice of the parameters. No priority claim is intended. [Croot](https://www.erdosproblems.com/forum/thread/773#post-5603) discussed the exponent in C1 and [Bloom](https://www.erdosproblems.com/forum/thread/773#post-5615) raised a caveat. For a related counting target allowing three-root collisions and a subtractive error, see [Holland, Section 7](https://github.com/GitDrippin/Erdos773/blob/main/ResearchHistory.md#7-supersaturation-and-additive-energy). For C3 see [Nathanson](https://arxiv.org/abs/2101.01034) and [Croot et al., Theorem 1.11](https://arxiv.org/abs/2606.17487v2).

> **Conjecture C1** (Precise exponent). $F(N)=N^{2/3+o(1)}$. Equivalently, for every $\varepsilon>0$, every $A\subseteq[N]$ with $m\geqslant N^{2/3+\varepsilon}$ satisfies $\mathrm{Coll}^{\ast}(A)>0$.

The equivalence uses $F(N)\gg N^{2/3}$ and $F(N)\leqslant F^{\ast}(N)\leqslant 2F(N)$, where $F^{\ast}(N)$ is the largest size of $A\subseteq[N]$ with $r_A(s)\leqslant 1$ for every $s$. See [Bosio–Riblet–Tarr, Theorem 1.1 and Lemma 2.1](https://arxiv.org/pdf/2607.02728v2).

> **Conjecture C2** (Lower bound of collision). $\forall\varepsilon>0, \exists c_\varepsilon>0$ such that
>
> $$
> m\geqslant N^{2/3+\varepsilon}\Longrightarrow\mathrm{Coll}^{\ast}(A)\geqslant c_\varepsilon\frac{m^4}{N^2}.
> $$

> **Conjecture C3** (Quadratic form of C1). For fixed positive integers $a,b$, if $f:(x,y)\mapsto ax^2+by^2$ is injective on $A^2$ for $a\neq b$, or $\lbrace (x,y)\in A^2:x\leqslant y\rbrace$ for $a=b$, then for every $\varepsilon>0$,
>
> $$
> m\ll_{a,b,\varepsilon}N^{2/3+\varepsilon}.
> $$

For the lower bound underlying C5 see [Bosio–Riblet–Tarr, Theorem 1.1](https://arxiv.org/abs/2607.02728v2). For each fixed integer $g\geqslant 1$, put

$$
\alpha_g:=\frac{2g}{2g+1},\quad b_g:=\frac{2^g-2}{2g+1}.
$$

For $g\in\lbrace 1,2\rbrace$, write $\mathrm{C4}(g)$ and $\mathrm{C5}(g)$ for the corresponding instances of the following conjectures.

> **Conjecture C4** (Collision counts for $g=1,2$). For each $g\in\lbrace 1,2\rbrace$ and every $\varepsilon>0$, uniformly for $N^{\alpha_g+\varepsilon}\leqslant m\leqslant N$,
>
> $$
> M_g(N,m)\asymp_{g,\varepsilon}\frac{m^{2g+2}}{N^{2g}}(\log N)^{2^g-1}.
> $$

> **Conjecture C5** (Extremal sizes for $g=1,2$). For each $g\in\lbrace 1,2\rbrace$, $F_g(N)\asymp_g N^{\alpha_g}(\log N)^{-b_g}$. Explicitly,
>
> $$
> F(N)\asymp N^{2/3},\quad F_2(N)\asymp N^{4/5}(\log N)^{-2/5}.
> $$

We will study variations of the representation counts $R_A(s)$ and $r_A(s)$ using the five slots in the [grammar table](#the-variant-grammar). In C4 we fix $m$ and minimize $T_g(A)$ over all $m$-element subsets. In C5 we maximize the cardinality subject to $R_A(s)\leqslant g$ for every $s$.

### The problem suite
 
| Problem | Object checked by the verifier | Known answer or best construction | Algebraic family |
| --- | --- | --- | --- |
| Sidon sets in $[M]$ (positive control) | sets with distinct pairwise differences | Singer and Bose constructions, size about $\sqrt M$; Erdős–Turán upper bound $\sqrt M+O(M^{1/4})$ | cyclic difference sets, finite fields |
| Costas arrays | permutations with distinct displacement vectors | Welch and Lempel–Golomb constructions | finite fields |
| $B_3$ sets in $[M]$ | sets with distinct sums of three elements | Bose–Chowla construction | finite fields |
| Cap sets in $\mathbb F_3^n$ | sets with no three points on a line | best-known constructions for small $n$ (FunSearch and later work) | other |
| No-isosceles subsets of $[n]^2$ | point sets with no isosceles triangle | exact optima for small $n$, best-known values from PatternBoost and AlphaEvolve | other |
| Sidon sets among cubes | sets of cubes with distinct pairwise sums | exact values for small $N$ by search | other |
| Erdős Problem 773 | sets of squares with distinct pairwise sums | Tyler Holland and Epoch results | other |
| Conjecture C1 | TBD | [Croot](https://www.erdosproblems.com/forum/thread/773#post-5603) hypothesized the same exponent in April 2026 | open |
| Conjecture C2 | TBD | [Holland](https://github.com/GitDrippin/Erdos773/blob/main/ResearchHistory.md#7-supersaturation-and-additive-energy) considered a related estimate allowing three-root collisions and a subtractive error. His argument left the case of arbitrary subsets open. | open |
| Conjecture C3 | TBD | Some weak upper bound developed by [Croot et al.](https://arxiv.org/pdf/2606.17487#page=7) | open |

The suite lets Experiment 2 compare pairs of problems that share a construction family with pairs from different families. Stronger agreement within a family would suggest that the usefulness of an edit depends on shared mathematical structure.

### Why one problem is not enough
 
A single target problem yields a single ranking of its variants. Any statement of the form "variants that add a symmetry condition tend to help" is then a statement about one sample. The screener needs many (problem, variant) pairs with measured values, and it has to be tested on problems that were left out of its training.
 
A single problem can also leave every measurement at the floor. If the corpus from every variant produces the same score, every marginal gain is zero and there is nothing to rank. The suite is therefore chosen so that each problem has room between what plain search finds and what is known to be possible, at sizes a small model can generate.

## Development library

The [generator](generator.py) records 40 rows per target. Each pool contains the original problem, 30 single edits and nine chosen pairs of edits. Seven single edits require a cyclic domain and are skipped. Follow a target name to see its JSONL records or a number in the last column to see the corresponding Lean definitions.

| Target | Original | Kept | Pending | Merged | Skipped | Lean statements |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [T1 · Sidon sets in an interval](pool_dev_T1.jsonl) | 1 | 20 | 3 | 9 | 7 | [33](lean/Variatio/Pool/T1.lean) |
| [T2 · Sidon sets among squares, Erdős 773](pool_dev_T2.jsonl) | 1 | 20 | 8 | 4 | 7 | [33](lean/Variatio/Pool/T2.lean) |
| [T3 · Sidon sets among cubes](pool_dev_T3.jsonl) | 1 | 14 | 14 | 4 | 7 | [33](lean/Variatio/Pool/T3.lean) |
| [T4 · $B_3$ sets in an interval](pool_dev_T4.jsonl) | 1 | 21 | 2 | 9 | 7 | [33](lean/Variatio/Pool/T4.lean) |
| **Total** | **4** | **75** | **27** | **26** | **28** | **132** |

For C3 we plan to develop T5 · Sidon sets in quadratic forms. When $a\neq b$, we need to distinguish the ordered pairs $(x,y)$ and $(y,x)$ for $x\neq y$. The current sum $f(x)+f(y)$ is unchanged when we exchange the two roots.

**How to read the counts.** Of 160 rows, 28 are inapplicable. Lean declares a question for each of the other 132, including the four originals and 26 proposed merges. The 75 kept and 27 pending variants, together with the four originals, give 106 [fingerprints](fingerprint.py). Each fingerprint records the exact optimum at sizes 10–16, with a marker for undefined sizes. The variant selector will learn from measured [search reach or model transfer](#two-layers-of-measurement) for each problem–variant pair.

### Two optimal solutions with different target scores

In [T2-000](lean/Variatio/Pool/T2.lean#L21), the sums of squares of unordered pairs of roots must all be distinct. A root may pair with itself. [T2-009](lean/Variatio/Pool/T2.lean#L237) checks only pairs of distinct roots. At $N=14$, the [weak variant has optimum 11 and the target has optimum 10](pool_dev_T2.jsonl).

Take the same ten roots in both constructions and add one more.

$$
C=\{2,3,4,5,7,9,10,12,13,14\},\qquad A=C\cup\{1\},\qquad B=C\cup\{8\}.
$$

Both attain 11 in the weak variant. Restoring self-pairs exposes a collision in both sets, $2^2+14^2=10^2+10^2$. Only $A$ has a second collision, $1^2+7^2=5^2+5^2$. The two collisions in $A$ involve disjoint roots, so a repair that only deletes elements must remove at least two.

| Construction | Weak score | Roots to delete | Target score |
| --- | ---: | --- | ---: |
| $A$ | 11 | Remove 1 and 14 | 9 |
| $B$ | 11 | Remove 14 | 10 |

A search that reports only the variant optimum loses this distinction. **Layer 1 scores the actual construction after transfer and verification on the target.** This example uses exhaustive checks. The fixed-budget experiment will measure the best target score each search reaches.

<details>
<summary>Check the example in Lean</summary>

After the [Lean build](#reproduce-the-development-pools), run this from the repository root. The first two checks compute the optima at size 14. The last check rules out every single deletion from $A$. These checks are separate from the 318 comparisons in the generated modules.

```bash
(cd lean && lake env lean --stdin <<'LEAN'
import Variatio.Pool.T2
open Variatio.Pool.T2

#guard T2_009.optimum 14 = some 11
#guard T2_000.optimum 14 = some 10

def common : Finset ℕ := {2, 3, 4, 5, 7, 9, 10, 12, 13, 14}
def A := insert 1 common
def B := insert 8 common

#guard T2_009.Feasible 14 A
#guard T2_009.Feasible 14 B
#guard ¬ T2_000.Feasible 14 A
#guard ¬ T2_000.Feasible 14 B
#guard T2_000.Feasible 14 ((A.erase 1).erase 14)
#guard T2_000.Feasible 14 (B.erase 14)
#guard ∀ x ∈ A, ¬ T2_000.Feasible 14 (A.erase x)
LEAN
)
```

</details>

### New Fingerprint Method

Some variants have the same fingerprint as the original problem throughout $[10,16]$. For example, [T3-009 and T3-000](pool_dev_T3.jsonl) agree at all seven sizes, while T3-002 already differs at size 10. For T3 we propose to sample integer sizes at random from each of the ten intervals

$$
I_i=(30i,30(i+1)],\qquad i=0,1,\ldots,9.
$$

This extends the sampling range to 300. We have yet to measure the time required or how many variants the sample distinguishes.

**Falsifiable check.**
Of the 14 pending T3 variants, 12 carry the flag `never_binds` at sizes 10–16. We require the sample to detect a binding constraint in at least eight of these twelve variants. A sample that detects fewer than eight fails this check.

### Reviewing a pool

The generated pool flagged 27 rows and proposed 26 merges. The [T1 review](REVIEW.md#t1-review-for-2026-12-14) records [three keep decisions](decisions_dev_T1.jsonl) and checks all nine T1 proposals. The [T2 review](REVIEW.md#t2-core-review-for-2026-12-25) establishes pairwise collision equivalence for 007 and 000. There are 24 open decision rows. For each pending entry, record `keep`, `drop` or `merge:<id>` with a reviewer, date and mathematical reason in the corresponding decision log. The exporter preserves these decisions. Applying them and freezing the experimental pool are separate steps.

In the 14 December review, T1-022 and T1-002 are discovered to have identical fingerprints for $N = 10, 11, \cdots, 16.$ At $N = 17,$ their optima are 5 and 4 respectively. The result has called a new paradigm to match the fingerprints of variations.

The variations with an alternative mapping $f(x)$ can be converted to the regular mapping id through transformation 
$$\Phi_f(S) := \set{f(a): a \in S}.$$ If $S \subset [n]$ is a valid set in variations with mapping $f,$ $\Phi_f(S)$ is a valid set in the rescaled variation with size $[f(n)].$ The $\Phi$ is a lift. 

The score should be based on the MSE of variations and original problem using the $\Phi(S),$ which is related to the refined fingerprint, as well as the difference between the variation and the original problem. 
$$MSE_W(V, T) = \frac{1}{|W|} \sum_{N \in W} (F_{V}(N) - F_T(N))^2.$$
For example, if a variation achieved similar fingerprints with original problem with whether a few differences or many differences, it is reasonable for us to assume the varaition is close related to its origin.

Thus, we hypothesized that lower MSE between a variation and its original problem implies greater value for target searching in limited budgets.

### Control Group
At both $N=2$ and $N=4$, [T1-023](lean/Variatio/Pool/T1.lean#L573-L594) has optimum 2 and [T1-036](lean/Variatio/Pool/T1.lean#L731-L752) has optimum 1. At $N=3,5,6$ both optima are 2. We conjecture that both are 2 for all $N>4$.

In T1-023, each root and its reflection sum to $N+1$. In T1-036, each root and its negative sum to 0 modulo $N$. A fixed point pairs with itself. Two distinct orbits would therefore give two different unordered pairs with the same sum. This gives an upper bound of 2. To attain it we still need a feasible pair. The corresponding $B_3$ variants [T4-023](lean/Variatio/Pool/T4.lean#L573-L594) and [T4-036](lean/Variatio/Pool/T4.lean#L731-L752) test three-term sums and have optima 2 and 1 respectively at $N=6$.

If the symmetry condition $S$ forces the maximum feasible cardinality to remain $O(1)$ as $N$ grows, we propose to keep the variant in the control group. We plan to train the model on these examples and test on unseen sizes whether it recognizes when symmetry restricts the growth of the optimum.
 
## Design principles
 
These rules hold for every problem and every run.
 
1. **Knowledge cutoff, not historical text.** The solver is a small decoder-only Transformer trained from scratch, so its knowledge is exactly its corpus. The cutoff comes from training from scratch, not from who wrote the code: the first runs use nanoGPT, and Textor Minor replaces it after passing the equivalence test described under Milestones. A corpus contains only objects that the verifier has checked (constructions, rejected sets with their exact collisions, computed values), written as token sequences. It never contains algebraic constructions taken from the literature, certificates of upper bounds, or test instances. An object that search finds inside a variant is allowed even when it coincides with a known construction.
2. **Known answers score; they never train.** Where the best answer is known, it is used to score submissions and, after the runs, to label which variants lay on the path to it. It is never placed in a solver's corpus. Labels learned on one problem are always tested on another.
3. **Variants come from rules.** Python enumerates candidate descriptors deterministically from the grammar below and a short problem specification. Lean 4 checks the corresponding statements against the shared definitions. Together they generate the variant library. The specification and the pool file are hashed and timestamped before any result is seen, and a regression test checks that the same specification and the same commit regenerate the same pool.
4. **Designer leakage is audited.** The author of the grammar has read the literature, so leakage can be controlled but not removed. The same axis tables apply to all four development pools. To audit the choice of two-step edits, the exporter enumerates 205 applicable pairs of changes per target. For each of ten seeds it ranks those candidates by SHA-256 and takes the first nine. The audit will compare the share of "on-path" variants in the chosen pool with those in the blind pools.
5. **Training and test sizes overlap.** Small Transformers extrapolate poorly to longer sequences, so every test range shares sizes with its training range. Generalization is tested on unseen instances of comparable size before anything larger.
6. **The unit of replication is a corpus.** Exploration is random, so one strategy produces different corpora with different seeds. Each strategy builds at least five independent corpora, and analyses treat the corpus, not the test instance, as the unit.
7. **Language models stay in their assigned roles.** A language model appears only where the protocol names it: as a reference strategy that selects variants, or in the harness, where it carries out fixed steps and makes no choice that affects a score. Model versions are pinned, every call is logged with its prompt, output and token count, and a reproduction replays the logged outputs. A language model may compare results with the literature after the runs, but nothing it writes enters a corpus, a pool or a label.
8. **Nobody steers a measured run.** An intervention that cannot be avoided, such as a restart after a crash, is logged with its time, content and reason, and the affected run is rerun or voided by a rule fixed in advance.
 
## The variant grammar
 
A variant is a tuple $(D, f, C, R, S)$ that changes one or more parts of the target problem. The table describes the planned grammar for the full suite. [generator.py](generator.py) lists the values currently implemented for T1–T4.
 
| Axis | Values |
| --- | --- |
| $D$, domain | interval $[M]$; cyclic group $\mathbb Z/m\mathbb Z$; grid $[n]^2$; $\mathbb F_3^n$; interval restricted to given residue classes modulo a fixed list of moduli |
| $f$, ground-set map | identity; $x^k$ for $k=2,3,4$; another polynomial from a fixed list |
| $C$, condition | Sidon; weak Sidon (distinct pairs only); $B_h[g]$; difference multiplicity at most $g$; the problem's own condition, or at most $t$ violations of it |
| $R$, range | the full range; subintervals; parity or residue restrictions on roots; a given root set; an instance-size interval |
| $S$, symmetry | none; invariance under one map from a fixed list (translations, $x\mapsto -x$, $x\mapsto ux$ for every unit $u$ of order at most 6) |
 
Two of the moves that PatternMiner's agents made most often (see [Related work](#related-work)) are built into the axes: restriction to a smaller class of objects ($D$, $R$, $S$), and question shifting in its threshold form, where "no violation" becomes "at most $t$ violations" ($C$). Its comparison form, which asks how the optima of two restricted versions compare, is left out of the first pools until a reach label is defined for it.
 
[Python](pool.py) assigns each applicable edit a canonical form. The 26 proposed merges split into eight `identical` and 18 `rescaled` cases. A rescaled merge changes the size window and can change the optimum at the same input size. Each merge needs a precise statement of the relation it preserves. The aim is to link the rule to a proof in Lean.

The review flags matching fingerprints, conditions that never bind, and cases where every size is empty or undefined. Among kept and pending entries, a *family* is a connected component under edits that change one numerical parameter while preserving the descriptor's structure.

## Variants as Lean propositions

[Grammar.lean](lean/Variatio/Grammar.lean) defines the five slots and the growth condition. [The printer](lean_printer.py) reads the original descriptor for each applicable entry, including merged entries, and instantiates these definitions. It rejects unknown values. For example, the JSONL identifier `T2-016` becomes the Lean namespace [`T2_016`](lean/Variatio/Pool/T2.lean#L405).

| Lean declaration | What it means for T2-016 |
| --- | --- |
| `Feasible n A` | The roots in $A$ lie in $\{1,\ldots,n\}$, are all odd and have distinct unordered pair sums of squares, including self-pairs. |
| `Defined n` | The problem makes sense at this size. For this variant it holds at every size. |
| `optimum n` | The largest feasible cardinality. At size 12 it is 5, compared with 9 for the original problem. |
| `question : Prop` | Does this optimum satisfy the growth condition inherited from Erdős 773? This declaration states the question. It supplies no proof. |

**Finite checks.** The [check modules](lean/Variatio/Check) enumerate subsets independently of Python at sizes 10, 11 and 12. Across 106 entries, all 318 comparisons agree. They cover 278 numerical optima and 40 undefined sizes. For example, at size 12, [T1-032](lean/Variatio/Pool/T1.lean#L635) has no unit of order three, so the result is `none`. In [T1-039](lean/Variatio/Pool/T1.lean#L803) reflection sends every odd input to an even one. Only the empty set qualifies, so the result is `some 0`. Python also computes sizes 13–16. An earlier development test compared Lean with independent brute force on 1,056 entry–size pairs at sizes 1–8.

**Checked theorems.** [T2Examples.lean](lean/Variatio/T2Examples.lean) proves two claims. `oddRoots_embed` shows that every feasible odd-root construction remains feasible for T2 at every size. `roots12_certificate` verifies a particular set of nine roots at size 12. That certificate gives a lower bound. The separate enumeration establishes optimality at that size.

**Next proof.** [T2-007](lean/Variatio/Pool/T2.lean#L189) replaces $x^2$ with $x^2+1$, adding two to every pair sum. The goal is to prove in Lean that T2-007 and T2-000 have the same feasible root sets and hence the same optimum at every size.

In the published [T2 pool](lean/Variatio/Pool/T2.lean#L39-L40), the original growth condition over $\mathbb N$ requires $N^{k-1}\le F(N)^k$ eventually for each $k\ge1$. The project has yet to prove in Lean that this agrees with the real-power formulation of `erdos_773` in [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures). Extending the suite will require vocabulary for permutations, $\mathbb F_3^n$ and grids. The long-term goal is to express the conditions of a general Lean proposition as editable slots while retaining its conclusion.

## Two layers of measurement

**Layer 1 · Search reach.** A *lift* turns a variant construction into a target candidate. At a fixed budget of verifier calls, reach is the largest score achieved by a lifted candidate that passes the target verifier. The [preliminary measurements](#preliminary-measurements) motivate comparing this score with direct search at the same budget.

Of the 75 kept variants, 17 carry the label `embedding`, 25 `window`, 16 `repair` and four `window+repair`. The remaining 13 change the normalized map and have no specified lift. These labels describe intended operations. Each scored variant still needs an executable lift and a target check.

**Layer 2 · Model transfer.** A small Transformer trained from scratch samples candidates for held-out target instances beyond the reach of the corpus itself. Each strategy, seed and problem needs a separate training run, so the planned models have about 1–5 million parameters. Scores are reported before and after a fixed repair step that deletes elements involved in collisions.

For a variant $v$, replace part of a base corpus from direct target search with verified examples from $v$. Hold the token budget fixed and average over independent corpora. The transfer label is

### Reproduce the development pools

Run these commands from the repository root with Python 3.11. The pool tests rebuild all four targets twice, compare file bytes and check that removing fourth powers changes both the specification hash and the T1 pool hash.

```bash
python3.11 -m unittest -v test_pool
python3.11 export_pools.py
```

For each target, the exporter writes a pool, ten blind selections in one file and a decision log. For instance, T2 produces [the pool](pool_dev_T2.jsonl), [the blind selections](blind_dev_T2.jsonl) and [the review log](decisions_dev_T2.jsonl). The command prints the SHA-256 hashes of the specification and the pool and blind files.

To regenerate and check the Lean modules, install Elan and follow the [Lean setup](LEAN.md). The first command downloads the Mathlib build cache.

```bash
(cd lean && lake exe cache get)
python3.11 export_lean.py --build
```

The [standalone verifier](#run-the-verifier) for Erdős 773 also requires NumPy.

$$
\Delta_{\mathrm{transfer}}(v)
=\mathbb E[\text{score with replacement from }v]
-\mathbb E[\text{score with the base corpus}].
$$

Layer 2 focuses on variants where there is room to improve on search reach.

### First Layer 1 pilot

The proposed pilot uses the [T1 development pool](pool_dev_T1.jsonl) to test the search and scoring code. An embedding lets the target verifier check the same set directly. This keeps the first comparison independent of repair choices.

1. Compare direct search on T1-000 with the five kept variants labeled `embedding`. T1-002 and T1-003 restrict inputs to nonzero square residues modulo 5 and 7 respectively. T1-011 enforces the $B_3$ condition. T1-023 and T1-039 impose reflection, with T1-039 also requiring odd inputs.
2. Recheck each construction on T1-000. Record the variant ID, size, seed, verifier calls and best verified target score so far. Use the exact small optima to catch impossible scores.
3. After review and freeze, run the [budget stability check](#technique-integration-log) on the full frozen T1 pool. Read $B/3$, $B$ and $3B$ from the same trace for each seed and compare rankings before expanding to other problems.

## Experiment 1: selection strategies
 
Each strategy gets the same exploration budget and produces corpora of the same size from the same frozen pool.
 
| Strategy | How it spends the exploration budget |
| --- | --- |
| Direct search | Work on small instances of the target only. |
| Random selection | Draw variants uniformly at random. |
| Easiest first | Choose the variants with the smallest verification and search cost. |
| Complementary variants | Greedily cover the obstacle types not yet covered, where obstacle types are read from the verifier's logs (for 773, a collision involving a self-pair versus four distinct roots). |
| Language-model choice (reference) | A pinned frontier model, such as Claude Opus or gpt-6.2-astra, reads the problem and the frozen pool and picks the variants. |
 
The primary comparison is complementary variants against random selection. Direct search tells whether exploring variants was worth the budget at all. The language-model strategy may know literature that the solver never sees, so it is reported as a knowledge-informed reference, not as a competitor on equal terms. Exploration budgets are counted in variants explored and verifier calls, never in language-model tokens or wall-clock time, which differ between models; language-model tokens and cost are reported alongside. No strategy may spend more than a fixed share of its budget on one family of variants, so that it cannot use up the budget climbing a single parameter ladder. Results are reported per problem and pooled with a mixed-effects model, with problem as a random effect and corpus as the unit.
 
The baselines in every comparison are an empty corpus, a placebo corpus of the same size made of verified objects from an unrelated problem, and a non-neural search (random-order greedy with local search) given the same number of verifier calls.
 
## Experiment 2: does the value of a variant transfer?
 
For each pair of problems, the values of variants with the same grammar description are correlated. The question is whether these correlations are higher within a construction family than across families. A positive answer is the reason a screener can work at all.
 
The first report will use Layer 1 reach labels. Layer 2 will add transfer labels later. The development pools match variants by `edit_key`, the ordered list of changed axes and their new values. The matching rule will be fixed with the pools. In the current suite only the three finite-field problems share a construction family, so the within-family comparison rests on three pairs of problems. Until a second family with at least three problems is added, Experiment 2 is reported as exploratory.
 
## The Variatio model
 
The screener reads a problem and a candidate variant as a short sequence of grammar tokens, together with cheap statistics that are available before exploration (ground-set size, verifier cost, and the score of a tiny search probe). It outputs a predicted value.
 
- **Architecture.** A small Transformer encoder over the descriptor tokens. A linear model on one-hot grammar features is the baseline, and so are the two heuristics used as strategies: easiest first, and nearest to the target in grammar distance.
- **Training.** Leave-one-problem-out: the screener for a problem never sees that problem's labels.
- **Ranking test.** Rank correlation between predicted and measured values on the held-out problem.
- **Closed-loop test.** On the held-out problem, a corpus is built from the screener's top $k$ variants and compared with random and easiest-first corpora under the same budget. This is the test that matters.
- **What counts as usable.** The screener has to beat random selection in the closed-loop test. If the Transformer does not beat the linear baseline, the linear model is reported as the usable Variatio model.
 
With seven problems and roughly thirty variants per problem, the planning estimate is about 180 labeled examples per training fold. The actual count will depend on review, available lifts and measured labels. Once validated, the screener ranks the variants of Erdős Problem 773, a corpus is built from its choices, and the result is reported. No progress on 773 itself is claimed.
 
## Preliminary measurements
 
These exploratory runs use Sidon sets in $[M]=\{0,\ldots,M-1\}$ and involve no model. The symmetry comparison below used different time limits. The planned Layer 1 runs will match verifier-call budgets.
 
**The gap that the control has to close.** The table compares greedy in increasing order, random-order greedy with local search (four restarts), algebraic sets obtained from Singer and Bose sets by an automorphism, a rotation and a window of length $M$, and the known optimum from optimal Golomb rulers ([OEIS A003022](https://oeis.org/A003022)).
 
| $M$ | 100 | 200 | 300 | 450 | 1000 | 3000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Greedy | 11 | 14 | 17 | 19 | 27 | 41 |
| Random greedy and local search | 11 | 15 | 17 | 20–21 | — | — |
| Algebraic, windowed | 12 | 17 | 20 | 24 | 35 | 59 |
| Known optimum | 12 | 17 | 20 | 24 | — | — |
 
The contrast between $M^{1/3}$ and $M^{1/2}$ is asymptotic. For $M$ up to a few hundred, greedy is within a few elements of $\sqrt M$. The algebraic sets beat search by 2 to 4 elements for $M$ between 200 and 450, and beat greedy by 8 at $M=1000$. Scores are therefore reported as elements gained over search at a matched budget, not as fitted exponents. Note also that a Singer set is not dense in its own interval at small sizes: the Singer set modulo 57 has 8 elements, while the best Sidon set in $[57]$ has 10. The advantage only appears after taking an automorphism and a window from a larger modulus.
 
**Variant choice already changes what search can reach.** Plain search found Singer sets (perfect difference sets) modulo 7, 13, 21, 31, 57, 73 and 91 within 4 seconds each. Larger moduli are where windowed Singer sets beat search in $[M]$. The table compares plain search for 30 seconds with search in the symmetry variant, where the set must be invariant under $x\mapsto ux$ for a unit $u$ of order at most 6 (20 seconds over all such $u$).
 
| $m$ ($q$) | Singer size $q+1$ | Plain search | Symmetry variant |
| --- | ---: | ---: | ---: |
| 133 (11) | 12 | 12 | 12 |
| 183 (13) | 14 | 12 | 14 |
| 273 (16) | 17 | 14 | 17 |
| 307 (17) | 18 | 15 | 16 (search not finished) |
 
At $m=183$ and $m=273$ only the symmetry variant reaches the extremal structure, before any model is trained. This is the kind of difference that Layer 1 is designed to record. It also shows why the leakage audit is needed. By Hall's multiplier theorem, multiplying a cyclic difference set by a suitable prime gives a translate of the set, so some translate is invariant. The symmetry axis must therefore stay generic, covering every unit of small order rather than the one known to work.
 
## Milestones
 
**Stage 1 · First report without a model**
 
- [x] Implement square-sum collision detection, greedy search and exact backtracking for small instances of Erdős 773.
- [x] Generate the T1–T4 development pools, blind selections and review logs. Verify reproducible builds and SHA-256 hashes.
- [x] Generate 132 Lean questions and cross-check the 106 fingerprints at sizes 10, 11 and 12.
- [x] Prove the T2 odd-root embedding and verify a nine-root construction at size 12.
- [x] Carry out a first review of T1-006, T1-022 and T1-036 outside the development window.
- [ ] Complete the review of the pending entries and proposed merges. Record the rationale for each decision.
- [x] Handle empty and singleton inputs, reject mixed Boolean inputs and use exact integer arithmetic in `verify` and `greedy`.
- [ ] Build a shared verifier that returns violation counts.
- [ ] Implement fixed-budget search, lifts and target verification. Run the [T1 pilot](#first-layer-1-pilot) and resolve how to handle variants without a lift.
- [ ] Prove the square-translation rule for T2-007 and T2-000 in Lean and link it to the merge.
- [ ] Extend the grammar, verifier and Lean definitions to Costas arrays, cap sets and no-isosceles subsets of the grid.
- [ ] Apply review decisions, freeze the grammar and pools, and record their hashes. Check T1 ranking stability across budgets before the full runs.
- [ ] Measure Layer 1 reach for each variant in the frozen experimental pools.
- [ ] Compare reach rankings across problems in Experiment 2.
- [ ] Compare Sidon sets restricted to quadratic residues with those restricted to random residue sets of the same size.
- [ ] Write the first report (about four pages)
 
**Stage 2 · Model transfer with nanoGPT**
 
- [ ] Positive control: nanoGPT on Sidon sets in $[M]$ beats search at a matched budget for $M$ between 200 and 600, or the failure is diagnosed before going further
- [ ] Layer 2, Experiment 1, and Experiment 2 on transfer labels
 
**Stage 3 · The Variatio model**
 
- [ ] Train the screener and run the leave-one-problem-out and closed-loop tests
- [ ] Apply the screener to Erdős Problem 773
 
**In parallel**
 
- [ ] Textor Minor passes the equivalence test against nanoGPT, then replaces it in later runs
 
Layer 1, Experiment 2 on reach labels and the side study need no model. Layer 2 starts with nanoGPT trained from scratch. [Textor Minor](https://github.com/Evaristesgun/Textor_Minor), a decoder-only Transformer written from scratch for this project, is developed in parallel and is not on the critical path. It replaces nanoGPT once it passes an equivalence test: trained on the same data in the same order as nanoGPT, starting from the same initial weights, its training and validation loss curves must agree within a tolerance fixed in advance. This keeps corpus effects from being mixed up with bugs in a model written from scratch.
 
## Fixed before the main runs
 
The problems, their specifications, the grammar and the hashes of the pools; the exploration budget per strategy and the cap per family; the language-model versions and prompts; the corpus size and token format; the model configuration, number of seeds and training budget; the test instances; the metrics; the rule for handling interventions; and the analysis, including the mixed-effects models and the screener's acceptance criteria.
 
## Related work
 
PatternBoost (Charton, Ellenberg, Wagner and Williamson, 2024, [arXiv:2411.00566](https://arxiv.org/abs/2411.00566)) alternates local search with Transformer training on good constructions. Variatio's solver resembles its training step, but asks which variants should supply the data. FunSearch (Romera-Paredes et al., 2024) and AlphaEvolve (Novikov et al., 2025) evolve programs against a score on the target problem itself. LADDER (Simonds and Yoshiyama, 2025, [arXiv:2503.00735](https://arxiv.org/abs/2503.00735)) generates simpler variants recursively and trains on all of them, and STP (Dong and Ma, 2025, [arXiv:2502.00212](https://arxiv.org/abs/2502.00212)) trains a conjecturer to propose statements that are barely provable. Neither treats the choice of variant as the variable under study. PatternMiner (Zeng et al., 2026, [arXiv:2611.33966](https://arxiv.org/abs/2611.33966)) has a language-model agent build datasets, train and interpret small models, and turn the patterns into conjectures, with the agent deciding what to study. In its agents' records, shifting the question is the most frequent discovery pattern and restriction to a smaller class of objects one of the next; the paper counts these patterns, with a language model labeling the records, but does not test which of them help. Variatio writes such moves as grammar rules, makes the choice among them the controlled variable, and measures what it is worth. The pool generator follows the method of work that reverse-engineers small models trained on mathematical tasks, surveyed in the same paper: a task family is fixed by a few parameters and enumerated exhaustively, and exact answers on small cases serve as ground truth.
 
## Run the verifier
 
From the repository root, install NumPy with `python3 -m pip install numpy`, then try the two collision types and an exact search.
 
```python
from verifier import collision_type, largest_sidon, verify
 
for roots in ([1, 5, 7], [1, 4, 7, 8]):
    pairs = verify(roots)
    print(pairs, collision_type(*pairs))
 
size, roots = largest_sidon(8)
print(size, roots)  # 7 [1, 2, 3, 4, 5, 6, 8]
assert verify(roots) is None
```
 
`verify` scans the sorted roots in unordered pairs, including self-pairs. It returns the first two pairs with the same sum, or `None` if all sums are distinct. The example finds `((1, 7), (5, 5))` at 50 and `((1, 8), (4, 7))` at 65. Both `verify` and `greedy` accept empty and singleton inputs. They check that the roots are distinct positive integers, reject Boolean values and convert NumPy integers to Python integers before squaring.
 
`largest_sidon(N)` returns the optimum size and one set of roots attaining it. It tries including and excluding each root in increasing order, stores the square sums for the current branch, and prunes a branch when the remaining roots cannot improve the best size. Its results agree with a brute-force check for $N\le 15$.
 
| Root bound $N$ | 6 | 7 | 8 | 20 | 30 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Optimum $F(N)$ | 6 | 6 | 7 | 13 | 18 |
| Greedy | 6 | 6 | 7 | 12 | 17 |
 
## Technique integration log
 
### TI-VA-20261206-1 · Budget-robustness check for Layer 1 reach labels
 
- Status: adopted 2026-12-06  
- Source: reporting search results as a function of budget and cost unit. Tuyen Tran and Raffay Hamid, *The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve*, [arXiv:2612.04951](https://arxiv.org/abs/2612.04951) (submitted 3 Dec 2026).  
- Change: Every Layer 1 search run stores its best-so-far trace (verifier calls used against the best verified, lifted target score so far), not only the score at the end of the budget; before the main Layer 1 runs, the positive control is used to check whether the ranking of variants by reach depends on the budget chosen. Why it matters (as reported): across 20 search tasks, 7 of them mathematical constructions, the paper finds that the cost unit decides which search method leads. On 15 tasks with one model, the method that did best against independent sampling was CodeEvolve when cost was counted in attempts and Parallel Greedy when it was counted in net tokens or price-weighted tokens. In its budget test (one model, three tasks, five seeds), going from 1,000 to 3,000 attempts tripled the cost, and most changes in the best score were small relative to their spread across seeds, with signs that differed between tasks and methods. A reach label measured at a single budget can therefore reflect the budget as much as the variant. Variatio already counts budget in verifier calls; this entry checks that the reach ranking is stable around the budget that will be fixed. Cost: one stored trace per run and one extra analysis. On the positive control each run goes to $3B$ verifier calls instead of $B$, where $B$ is the per-variant exploration budget the protocol will fix; the budgets $B/3$ and $B$ are read from the same trace, so no other search is needed.  
- Work:  
  - `best_so_far_trace(run_log)`: input the ordered log of one search run (each verifier call, with the lifted target score of any object it accepted); output an array of pairs (verifier calls used, best verified target score so far), non-decreasing in both coordinates.  
  - `reach_at(trace, budget)`: input a trace and a budget in verifier calls; output the best target score reached within that budget.  
  - `rank_agreement(reach_table, b1, b2, n_boot)`: input reach per (variant, seed) at budgets `b1` and `b2`; output Kendall's ${\tau }_{b}$ between the seed-averaged rankings of variants at the two budgets, and a bootstrap 95% CI using the trajectory resampling rule below.  
  - Checks, kept with the existing verifier checks: traces are monotone; `reach_at` at the last call equals the run's final best score. Identical nonconstant rankings give $\tau_b=1$ and their exact reversals give $\tau_b=-1$. If either ranking is constant, $\tau_b$ is undefined.  
- Preregistration:  
  - Scope: the positive control (Sidon sets in $[M]$) only, with its frozen pool used unchanged, before Layer 1 runs on any other problem.  
  - H1: the ranking of variants by mean reach at budget $B$ agrees with the ranking at $3B$: ${\tau }_{b}(B,3B)\geq 0.7$, with the lower end of the bootstrap 95% CI at least 0.5. The pair $(B/3,B)$ is reported as a secondary comparison.  
  - Control: fix a positive integer $B$ divisible by 3 before running the search. Read $B/3$, $B$ and $3B$ from the same best-so-far trace for each variant and seed.  
  - Seeds: use 5 independent runs per variant. Resample whole trajectories within each variant. If variants share random draws through common seeds, resample the same seed blocks across those variants. Recompute mean reach and rankings in each bootstrap replicate. Report leave-one-seed-out sensitivity, respecting the same blocks.  
  - Before running the search, specify how to handle ties, undefined correlations and degenerate bootstrap replicates. An undefined $\tau_b$ or an unavailable lower confidence bound cannot establish H1.  
  - Secondary summaries (revised 2026-12-13, AI-20261213): these replace the signed-rank test for future runs. For each variant, average the paired differences $\text{reach}(3B)-\text{reach}(B)$ over its five seeds. Across variants, report the share gaining at least one element on average, the median of the per-variant gains and the share with zero mean gain. Best-so-far reach cannot decrease, so these summaries measure how often the extra budget helps and by how much.  
  - Decision rule, fixed now: if H1 fails, reach labels are reported at both $B$ and $3B$ and the main analysis uses $3B$. The budget is not tuned again after any Experiment 2 result is seen.  
- Estimate: about 45 minutes for the functions and checks, plus unattended search time, then about 20 minutes for the analysis.  
- Checkpoint: the unified verifier and search interface for fixed-budget Layer 1 search is built and its checks pass (planned for the week of Dec 28), and Layer 1 runs on every variant of every problem have not yet started.  
- Worksheet scheduling: Problem 3 (Variatio) for the functions and checks; the rank-correlation and bootstrap analysis can be set as Problem 2 (statistics), as Variatio Phase 1 work already is. The main sequence comes first; if the edition is full, defer to the next edition. Do not schedule it before the checkpoint. The checkpoint is verified with the repository's test command (`python test.py` or the existing verifier checks).
 
 
