# From the source to the experiment

[Bahareh Mastiani and Ivo M. Vellekoop, *Noise-tolerant wavefront shaping in a Hadamard basis*](https://arxiv.org/abs/2103.12637v1). Begin with the discussion of pre-optimization in Section 1. Then read Section 2, especially equations (3) and (4), for interference with a reference and extraction of a complex coefficient from intensity measurements. The authors use a variable number of phase steps and study an experimental dual-reference scheme capable of addressing multiple targets.

Follow a single output mode through the interference calculation. Ask how to estimate its complex amplitudes when each trial reports one bit and every incident vector must have unit norm. Four equally spaced phases isolate the cross term after correcting for the input norm. A partially focused wavefront can then serve as a stronger reference for the next group of modes. This model allows full complex control and treats one target.

## Work through the argument

Begin with the [model](../science/model.md) and the background part of the [map](MILESTONES.md). State the required success probability separately for every possible target. In the [derivation](../science/result.md), derive the lower bound on expected posterior Fisher information from the final overlap. Then reproduce the [small case](../verification/README.md).

**How much does a pause for feedback save when every photon returns only one bit?** With a fixed positive background and d controllable modes, a single batch costs order d³ photons. Two batches cost order d²√d. With order log d batches the cost reaches the fully adaptive order of d² log d. Without background, one batch already attains the optimal order d².
