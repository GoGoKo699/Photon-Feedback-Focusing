# Photon budgets for focusing with limited feedback

## The focusing experiment

A stationary medium has a single target direction $`u\in\mathbb C^d`$, of norm one and otherwise unknown. Take $`d\ge2`$. Each trial launches one photon in any chosen unit vector $`a`$, allowing both amplitude and phase control. The only observation is a click or a miss. Its law is

```math
p_a(u)=|a^\dagger u|^2,\qquad
\Pr(\mathrm{click}\mid u,a)=b+\tfrac12p_a(u),
\qquad 0\le b\le\tfrac14 .
```

The background b is known. The overlap $`p_a`$ measures the fraction of the maximum possible signal in this model. Trials use fresh independent detector randomness. We count incident photons, including misses and every photon used to establish a reference. No separate transmitted field, reference beam, quantum output, joint measurement or auxiliary calibration data are supplied.

There are at most R batches, where $`R\ge1`$ is an integer. Before any outcomes in a batch are seen, the controller fixes every input of that batch and its length. Later batches can use the entire earlier record. Classical computation, storage and private randomness are free. The photon budget is a cap on **every** run. The final decision is a unit vector $`\widehat a`$ and must obey

```math
\Pr\{|\widehat a^\dagger u|^2\ge1/2\}\ge0.9
\quad\text{for every unit }u .
```

The target says nothing about the overall phase of u. It asks for a successful final focus, regardless of the brightness of the preparatory trials.

## The joint cost of photons and feedback

The smallest allowed budget satisfies

```math
N_*(d,b,R)=\Theta\!\left(
d^2\left[1+b R\left(d^{1/R}-1\right)\right]\right)
```

with constants independent of d, b and R. The resulting orders for common feedback budgets are shown below.

| Feedback budget | Optimal photon order |
|---|---|
| One batch | $`d^2(1+bd)`$ |
| Two batches | $`d^2(1+b\sqrt d)`$ |
| At least $`\lceil\log_2 d\rceil`$ batches | $`d^2(1+b\log d)`$ |

The fully sequential lower bound follows by allowing arbitrarily many batches. In the absence of background a dim probe also has small counting variance. With background, early measurements are expensive because the reference is weak. The protocol uses them to build an increasingly bright reference. For example at $`b=d^{-1/2}`$ one additional opportunity for feedback reduces the order from $`d^{5/2}`$ to $`d^2`$.

The law concerns photon counts. It does not specify the latency of the controller or the optical cost of realizing arbitrary complex inputs.

[Proof and interpretation](result.md) · [Sources](../references/README.md)
