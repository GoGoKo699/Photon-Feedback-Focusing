# Photon budgets for focusing with limited feedback

**How much does a pause for feedback save when every photon returns only one bit?** With a fixed positive background and d controllable modes, a single batch costs order d³ photons. Two batches cost order d²√d. With order log d batches the cost reaches the fully adaptive order of d² log d. Without background, one batch already attains the optimal order d².

[Physical setting and result](science/model.md) · [Derivation](science/result.md) · [Related work](references/README.md)

## [Finding a dark direction with limited labels](science/pooled-feedback.md)

At ⌈√d⌉ labels per copy, one feedback pause reduces the copy exponent from 7/2 to 13/4 for squared overlap at least one half and success probability 0.9. The [joint analysis](science/pooled-feedback.md) connects this model with [Quantum-Dark-Direction-Receiver](https://github.com/GoGoKo699/Quantum-Dark-Direction-Receiver).

## How to study the result

Follow a single output mode through the interference calculation. Ask how to estimate its complex amplitudes when each trial reports one bit and every incident vector must have unit norm. Four equally spaced phases isolate the cross term after correcting for the input norm. A partially focused wavefront can then serve as a stronger reference for the next group of modes. This model allows full complex control and treats one target.

Follow the [source guide](learning/BRIDGE.md) and the [thirty milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) identifies the authoritative pages.

## Check a finite case

Run `python3 verification/verify.py` from the repository root with NumPy installed. The script checks the complex phase convention and probe powers, integrates a two-mode posterior update, and checks the rounded batch sizes against the cost bound. See the [verification notes](verification/README.md) for the scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
