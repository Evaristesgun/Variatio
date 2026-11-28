# Variatio

**Which mathematical variants are worth exploring first?**

Suppose a language model has an afternoon to look for a large Sidon set of squares. It could spend the whole time on the target problem, or it could work through simpler variants and leave notes for a second attempt. Variatio asks which choice helps most. The test is what a fresh session of the same model can construct on an unseen instance using those notes.

The [verifier and exact search](verifier.py) are implemented for the first case study, Erdős Problem 773. The next milestone is to pilot four exploration strategies on development instances.

## The first case study

Choose roots from $1,\ldots,N$ and square them. The resulting set is *Sidon* if every unordered pair of its elements has a different sum. An element may be paired with itself. If $F(N)$ is the largest possible size of such a set, Erdős Problem 773 asks whether

$$
F(N)=N^{1-o(1)}.
$$

The experiment studies finite instances. Every valid construction gives a lower bound that a short program can check. Published values for small instances provide independent checks on that program. [Erdős Problem 773](https://www.erdosproblems.com/773) · [OEIS A390813](https://oeis.org/A390813)

Consider a variant that checks only pairs of *distinct* roots. The roots $\{1,5,7\}$ pass that test. Restoring the original condition exposes a collision at 50.

$$
1^2+7^2=5^2+5^2=50.
$$

That example gives a future solver a specific check. When adding a root $r$, compare $2r^2$ against the sums already present. A different collision, $1^2+8^2=4^2+7^2$, involves four distinct roots. Is a note about each kind of failure more useful than two more worked examples of the same kind? That is a question the experiment can answer.

NOTE: Variatio is not a project about Sidon sets: its protocol (a language model chooses variants, a fresh session inherits the notes, and selection strategies are compared under a fixed budget) is meant for any mathematical problem whose attempts can be checked independently, and Erdős Problem 773 is only the first case study.

## The experiment

Each strategy gets the same exploration budget and the same space for notes. The three variant-selection strategies choose the same number of problems from a common pool.

| Strategy | How it spends the exploration budget |
| --- | --- |
| Direct search | Work on small instances of the original problem and record what helps. |
| Random selection | Draw variants uniformly at random and explore them. |
| Easiest first | Choose the variants rated most tractable before exploration. |
| Complementary variants | Prefer tractable variants with an explicit connection to the target, giving priority to obstacles that earlier selections have yet to cover. |

Each note records what changed in the problem, what was tried, what evidence can be independently checked, and when the observation applies. A failed construction can earn its place by identifying an exact collision.

## What counts as success?

Before the main runs, we will fix the test instances, prompts, model version, token limits and search runtime. Each evaluation starts in a fresh session with the notes from one strategy. Two test sets measure different kinds of transfer. One increases $N$. The other changes which roots may be used.

The primary comparison is **complementary variants versus random selection**. On each instance, the score is the size of the largest verified set submitted within budget, or zero if every submission fails. We will average repeated runs within each instance and report paired differences separately for the two test sets. The direct-search comparison asks whether exploring variants was worth the time at all.

We will also rerun the evaluation after removing counterexamples from the notes. Tracking both validity and set size lets us see whether a warning prevents an invalid submission while leaving the size of valid constructions unchanged.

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

For distinct positive integer roots, `verify` scans unordered pairs in sorted order, including self-pairs. It returns the first two pairs with the same sum, or `None` if all sums are distinct. The example finds `((1, 7), (5, 5))` at 50 and `((1, 8), (4, 7))` at 65.

## Exact search results

`largest_sidon(N)` returns the optimum size and one set of roots attaining it. It tries including and excluding each root in increasing order, stores the square sums for the current branch, and prunes a branch when the remaining roots cannot improve the best size.

| Root bound $N$ | 6 | 7 | 8 | 20 | 30 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Optimum $F(N)$ | 6 | 6 | 7 | 13 | 18 |

At $N=7$, all seven roots contain the collision at 50, while the first six roots pass. At $N=8$, replacing 7 with 8 lets the set grow to seven roots. These exact optima provide benchmarks for the planned strategy pilot.
