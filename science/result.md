# Why the brightness of the reference controls the budget

[Readout and success criterion](model.md)

We first bound what any batch can teach a receiver whose past probes have produced only a weak focus. We then construct probes that use the current focus as a phase reference, growing its useful intensity over the available batches.

## A posterior bound on brightness

Draw u uniformly on the complex unit sphere, identified with the real sphere in $`2d`$ dimensions. Condition on all controller randomness in advance. For a possible history h let $`f_h`$ be its posterior density relative to uniform probability measure $`\mu`$. Use the spherical gradient and define

```math
F(h)=\int_{f_h\gt0}\frac{\|\nabla f_h\|^2}{f_h}\,d\mu .
```

This quantity describes the posterior and requires no unbiasedness assumption on the estimator. The initial value is zero. For any fixed unit a, write $`p=|a^\dagger u|^2`$. After a rotation p is the sum of the squares of the first two real coordinates. Tangential projection of the Euclidean gradient and the spherical Laplacian give

```math
\|\nabla p\|^2=4p(1-p),\qquad
\Delta p=-4d(p-1/d).
```

Indeed the ambient Laplacian gives 4, and the radial part on a homogeneous quadratic gives $`4dp`$ at radius one. For $`m=\int p f_h\,d\mu`$, integration by parts and Cauchy–Schwarz give

```math
m-\frac1d=\frac1{4d}\int \nabla p\cdot\nabla f_h\,d\mu
\le \frac{\sqrt{mF(h)}}{2d},
\qquad
m\le\frac2d+\frac{F(h)}{4d^2}.
```

The second bound uses the arithmetic–geometric mean inequality. For a fixed history this holds for each planned probe and also for the final decision. Posterior densities at possible finite histories are smooth products of likelihoods up to normalization. Zeros when b vanishes are harmless because each zero set of a click likelihood has spherical measure zero and the one-shot information below is bounded.

A protocol satisfying the worst-case guarantee has final mean overlap at least 0.45 under this prior. Consequently for $`d\ge8`$,

```math
\mathbb E F_{\rm final}\ge 0.8 d^2 .
```

## What one batch can add

For one click probability $`q=b+p/2`$ the expected squared norm of the likelihood score, at a given u, is

```math
\frac{\|\nabla q\|^2}{q(1-q)}
=\frac{p(1-p)}{(b+p/2)(1-b-p/2)}
\le 8 .
```

For positive b this quantity is also at most $`4p/b`$. The two inequalities capture different sources of counting noise. Conditional on a history and u, each outcome score has mean zero. In a batch the observations are independent under this conditioning. The posterior log gradient after the batch is the old log gradient plus all new scores because the normalizing constant is independent of u. Expanding the squared norm and averaging thus kills every cross term, including those with the old gradient.

For a length $`\ell`$ chosen at h we get

```math
\mathbb E[F_{\rm next}\mid h]\le F(h)+8\ell,
\qquad
\mathbb E[d+F_{\rm next}\mid h]
\le (d+F(h))\left(1+\frac{8\ell}{bd^2}\right)
```

with the second statement for positive b. In the second inequality use the bound on m for each fixed probe. This is where the absence of feedback **within** a batch is needed. The first inequality telescopes and gives a universal order-$`d^2`$ lower bound.

## Adaptive batch sizes do not evade the bound

Let $`B`$ photons and $`s`$ batches remain at h. For positive b put $`c=8/(bd^2)`$. The conditional expectation of the final value of $`d+F`$ is at most

```math
(d+F(h))(1+cB/s)^s .
```

For one batch the preceding estimate suffices. For more batches fix the next length $`\ell`$ at this history. Every continuation has at most $`B-\ell`$ photons, so the induction hypothesis and the one-batch bound give the factor

```math
(1+c\ell)\left(1+\frac{c(B-\ell)}{s-1}\right)^{s-1}
\le (1+cB/s)^s .
```

The last step is the arithmetic–geometric mean inequality. Empty batches accommodate early stopping. This argument avoids assuming that a data-dependent length is independent of the current posterior.

At the root, for dimensions at least eight, a cap N requires $`(1+cN/R)^R\ge1+0.8d`$. Concavity of the Rth root gives $`(1+0.8d)^{1/R}-1\ge0.8(d^{1/R}-1)`$ by comparison with $`0.2+0.8d`$. Combine the two lower bounds by taking their maximum. For $`2\le d\lt8`$, no observations would leave a fixed decision with Haar success $`2^{1-d}\le1/2`$, by the beta distribution of one coordinate power. At least one photon is necessary, and the displayed cost is bounded in this range since $`R(d^{1/R}-1)\le d-1`$.

## A random basis protects every direction

Use $`L=\min(R,\lfloor\log_2 d\rfloor)`$ batches. Choose a Haar-random orthonormal basis once. Write $`u_j=e_j^\dagger u`$ and $`P_k`$ for projection to the first k basis elements. The planned sizes are

```math
k_i=\lceil d^{i/L}\rceil,\quad 0\le i\le L .
```

The first size is 1 and the last is d. Up to rounding the ratio is at least two, so $`\sum_i 1/k_i\le2`$. With probability at least 0.98 over the basis, at every listed size k,

```math
c_0 k/d\le\|P_k u\|^2\le C_0 k/d,\qquad
\sum_{j\le k}|u_j|^4\le C_0 k/d^2
```

for suitable absolute constants. To see this, the coordinate powers have the law of independent mean-one exponentials $`E_j`$ divided by their sum, by normalizing a complex Gaussian vector. For each prefix the sum of the exponentials has the gamma law. Its probability of falling below $`c k`$ is at most $`(e c)^k`$ by the exponential Markov bound, and the probability of exceeding $`C k`$ is at most $`(2 e^{-C/2})^k`$. Sum over the distinct sizes with c sufficiently small and C sufficiently large. Also $`E_j^2`$ has mean 2 and variance 20. Chebyshev bounds the probability of a sum above $`C' k`$ by $`20/[k(C'-2)^2]`$. The reciprocal-size sum bounds the joint failure. The final prefix controls the common denominator. These probabilities hold for every fixed u.

Initially let $`r=e_1`$. At size k maintain a unit reference supported in the first k modes with $`|r^\dagger u|^2\ge\|P_k u\|^2/2`$. The initial reference attains the full prefix power. The reference is a programmed illumination pattern. No extra incident field is used.

## Four phase steps per coordinate

Suppose k grows to m. Write $`w=r^\dagger u`$. For every $`j\le m`$ and $`z\in\{1,-1,i,-i\}`$ form

```math
v_{j,z}=r+z e_j,\qquad q_{j,z}=\|v_{j,z}\|^2.
```

If q is positive, launch independent photons with unit input $`v_{j,z}/\sqrt{q_{j,z}}`$. Use the same number

```math
t=\left\lceil M d(1+bd/k)\right\rceil
```

for each pair, where M is a sufficiently large absolute constant. Distinct pairs use separate observations even for identical inputs. Let $`\bar Y_{j,z}`$ be the mean click count per photon. Set

```math
\widehat I_{j,z}=2q_{j,z}(\bar Y_{j,z}-b),\qquad
\widehat x_j=\tfrac14\sum_z z\widehat I_{j,z}.
```

For q equal to zero, skip the pair and set its intensity estimate to zero. The expectation of the intensity estimate in either case is $`|w+\bar z u_j|^2`$. Multiplication by z selects exactly one of the two cross terms under the four-phase average. Thus the vector with coordinates $`\widehat x_j`$ in the first m basis directions estimates

```math
x=\bar w P_m u.
```

In two modes take $`u=(1,i)/\sqrt2`$ and $`r=e_1`$. At the second coordinate the four mean intensities in the displayed order are 1, 1, 2 and 0. They yield $`x_2=i/2`$. At the first coordinate q varies with z, even vanishing once. Multiplication by q restores the interference identity despite this overlap between the reference and the input mode.

Normalize the estimate to get the next reference, choosing a fixed unit vector in the prefix if the estimate vanishes. On the good basis event and assuming the current reference meets its guarantee,

```math
\|x\|^2=|w|^2\|P_m u\|^2\ge c_0^2 km/(2d^2).
```

A vector error of at most $`\|x\|/4`$ suffices. Indeed, the change of normalized vector is bounded by twice the relative error by the triangle inequality. A distance at most 1/2 between unit vectors forces their inner product to have real part at least $`7/8`$. The new squared overlap with u is then at least $`(7/8)^2\|P_m u\|^2`$. Each stage remeasures the entire expanded prefix against its current reference, so a constant accuracy suffices at every stage.

## Paying for reliability across many batches

Fix u, a good basis and a successful past. Below C denotes positive absolute constants that can change from line to line. Put

```math
H=b+k/d,\qquad D_j=H+|u_j|^2,\qquad
\epsilon_j=\widehat x_j-\bar w u_j.
```

Since the reference lies in the first k modes, $`|w|^2\le C_0 k/d`$. Each centered observation $`2q(Y-\mathbb E Y)`$ contributing to a phase estimate has magnitude at most 8 and variance at most

```math
4q^2 b+2q|w+\bar z u_j|^2\le C D_j .
```

Its fourth moment is therefore at most $`64 C D_j`$. In the fourth moment of an average of t centered independent real variables only the single-index terms and pairs of equal indices survive. There are at most t and $`3t^2`$ such terms respectively. Combining four phase averages by the triangle inequality gives

```math
\mathbb E|\epsilon_j|^2\le C D_j/t,\qquad
\mathbb E|\epsilon_j|^4\le C(D_j^2/t^2+D_j/t^3).
```

The good basis bounds give $`\sum_{j\le m}D_j\le C mH`$ and $`\sum_{j\le m}D_j^2\le C mH^2`$ using $`H\ge 1/d`$. Also $`t\ge Md^2H/k`$ and $`tH\ge Mk`$. By conditional independence between coordinates, for $`Z=\sum_{j\le m}|\epsilon_j|^2`$ we get

```math
\mathbb E Z\le C mk/(M d^2),\qquad
\mathrm{Var}(Z)\le C m k^2/(M^2d^4).
```

Take M large enough that the mean is at most $`\|x\|^2/32`$. Chebyshev then bounds the chance of $`Z\gt\|x\|^2/16`$ by $`C/(M^2m)`$. Sum the probabilities of a **first** failure, conditioning on the successful past at each step. The reciprocal sizes sum to at most 2, so increasing the absolute M if necessary makes this probability at most 0.06. Including the basis failure costs at most 0.08 overall. At the final prefix $`P_d u=u`$, giving the stated worst-case success guarantee.

## Counting incident photons

Each stage costs at most $`4mt`$. The total is bounded by

```math
C\left(d\sum_{i=1}^L k_i+
b d^2\sum_{i=1}^L \frac{k_i}{k_{i-1}}\right).
```

The first sum of sizes is at most a constant times d by geometric growth and rounding. Each ratio is at most $`d^{1/L}+1`$. When $`L=R`$, use $`d^{1/R}\ge2`$ to bound the ratio sum by $`3R(d^{1/R}-1)`$. When $`L\lt R`$, the ratio before rounding is at most 4, and the sum is at most a constant times $`\log d\le R(d^{1/R}-1)`$. This proves the matching upper bound with a deterministic cap.

The argument leaves implementation questions open. In particular, the sum of two input vectors can require variable amplitudes. A controller restricted to phase shifts on a uniform incident field need not realize these probes. Correlated clicks or drift of the medium across batches could also invalidate the variance calculation.

[Assumptions and claim](model.md) · [Finite tests](../verification/README.md) · [Sources](../references/README.md)
