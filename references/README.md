# Sources and scope

## Starting point

[Bahareh Mastiani and Ivo M. Vellekoop, *Noise-tolerant wavefront shaping in a Hadamard basis*](https://arxiv.org/abs/2103.12637v1). Begin with the discussion of pre-optimization in Section 1. Then read Section 2, especially equations (3) and (4), for interference with a reference and extraction of a complex coefficient from intensity measurements. The authors use a variable number of phase steps and study an experimental dual-reference scheme capable of addressing multiple targets.

## Related results

[Tor Lattimore and Botao Hao, *Bandit Phase Retrieval*](https://arxiv.org/abs/2106.01660v2), Section 1, Theorems 3 and 4 and Algorithm 1. The real-vector experiment returns a squared inner product with additive Gaussian noise. Their adaptive exploration uses information already acquired to improve subsequent measurements, and they study the difference between adaptive and nonadaptive simple regret. Here the aim is a fixed probability of achieving half the maximum signal. Bernoulli counting variance changes with the brightness and the background.

[Praneeth Kacham and David P. Woodruff, *Lower Bounds on Adaptive Sensing for Matrix Recovery*](https://arxiv.org/abs/2311.17281v2), abstract and introduction. This work asks how measurement rounds affect low-rank recovery under general linear matrix measurements with Gaussian noise. In the focusing experiment the unknown projector is measured only through rank-one unit probes, and the data are binary.

The contribution developed here is the matching dependence on mode count, background and number of feedback batches under this photon model. The converse controls the posterior brightness of all probes in a batch, including when its length was chosen using previous clicks. The construction estimates successively larger parts of one complex direction and controls failure over the entire sequence.

The [derivation](../science/result.md) identifies the assumptions needed to apply these results. This comparison is selective.
