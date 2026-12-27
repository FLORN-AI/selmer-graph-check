# A graph formula for a restricted family of quadratic twists

**Research note for review · FLORN · 26 December 2026**

[English walkthrough](https://florn.ai/results/selmer) · [Présentation en français](https://florn.ai/fr/results/selmer) · [English PDF](note-en.pdf) · [PDF français](note-fr.pdf)

Can a graph predict a 2-Selmer dimension? The answer proposed here depends on the kernel of the **square** of a binary matrix. For the path 73 — 313 — 1753 the two nullities are 1 and 2, respectively. PARI/GP gives Selmer dimension 5. Using the first nullity would predict 4.

This is a proposed specialization of known methods. We invite independent verification of the derivation, earlier references and counterexamples. We claim no priority. An auxiliary question about six squares motivated this study. The perfect cuboid problem remains open.

## Statement under review

Take $d=6\prod_{i=1}^{n}p_i$ for distinct primes outside $\{2,3,5,7,19,31\}$. Each prime is 1 modulo 8, and the Legendre symbols of 3, 5, 7, 19, 31 modulo each prime are $+1,-1,-1,+1,-1$ in that order. The empty product is allowed. Join $i$ to $j$ when $p_j$ is a nonsquare modulo $p_i$. Let $M=I+L(G)$ over the field of two elements. For $E_d$ given by $Y^2=X(X+372d)(X+589d)$ the proposed formula is

$$\dim_{\mathbb F_2}\operatorname{Sel}_2(E_d/\mathbb Q)=2+(n\bmod 2)+\dim_{\mathbb F_2}\ker(M^2).$$

The rational 2-torsion is included. This computes a Selmer dimension. Higher dimension alone cannot establish positive Mordell–Weil rank.

## Reproduce the checks

Python 3.10+ and the standard library suffice for the first two programs. Keep assertions enabled. Use a fresh directory. The third script requires PARI/GP (tested with 2.15.4) and replaces curves.csv in the working directory. It accepts a GP executable path as an optional argument. A 256 MB PARI stack is requested.

```sh
sha256sum -c SHA256SUMS
python3 -I local.py
python3 -I graphs.py
python3 -I curves.py
sha256sum -c SHA256SUMS
```

* **local.py** enumerates the 4,096 pairs of fixed square classes per parity and tests the local relation at 2 in 256 cases. Expected survivors are 4 and 8. The earlier, discarded relation disagrees in 32 cases.
* **graphs.py** compares the specialized block system with the formula for all 33,868 labelled simple graphs with zero through six vertices. Repeated 73s model common local square classes only. These patterns are abstract and this comparison shares assumptions with the derivation.
* **curves.py** constructs one prime realization of each labelled graph through five vertices. It counts the basis elements returned by GP's ell2cover on the actual curve. All 1,100 dimensions agree, with strict kernel growth for 522 rows. These finite checks cannot prove the statement for arbitrary n.
* **curves.csv** is generated mathematical data. The fields are vertex count, edge mask, space-separated primes, twist d, the nullities of M and M squared, predicted dimension and GP dimension. For vertices $0\le i<j<n$, the bit of edge $(i,j)$ has index $j(j-1)/2+i$, starting at zero. Read d as an arbitrary-precision integer or as text. The empty prime list gives d = 6. The sample is exhaustive in labelled graphs up to the stated size, not a random sample of curves.
* **local.txt** and **graphs.txt** contain the expected terminal output of the first two programs.

## Attribution and review questions

A researcher proposed testing the invertibility of $I+L$. FLORN identified the parity obstruction and the squared kernel, developed the descent and revised the equation at 2. OpenAI Codex subsequently prepared the literature comparison, reproducibility checks and public note. The final FLORN analysis ran in about five minutes. Earlier iterations, verification and the literature audit took additional time. No guarantee of correctness or external peer review is implied.

* [Pan and Tian, Theorem 2.9](https://arxiv.org/pdf/2503.21462#page=14) gives the general matrix. Do the four diagonal bits specialize to $(1,0,1,1)$ for $e_1=-372$, $e_2=-589$, $q=6$ in the stated convention?
* [Das, De and Mondal, Lemma 2.5 and Proposition 2.6](https://arxiv.org/pdf/2604.23482#page=5) use squared matrices in a different setting. Is a closer precedent known for the parity split here?
* [Kane, Section 4](https://cseweb.ucsd.edu/~dakane/selmer.pdf#page=18) and [Brown et al.](https://www.math.clemson.edu/~kevja/PAPERS/SelmerGroupsEvenGraphs2004REU.pdf) provide background on twists and the graph approach.

Corrections are welcome at contact@florn.ai. Please include the step in question or a prime tuple and the result obtained.

## License and citation

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and adapt the notes, data and programs, including for commercial use, with attribution. Please cite: FLORN (2026). *A graph formula for a restricted family of quadratic twists.* H INNOV LLC. https://florn.ai/results/selmer
