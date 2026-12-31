# Finding a dark direction with limited labels

At ⌈√d⌉ labels per copy, one feedback pause reduces the copy exponent from 7/2 to 13/4 for squared overlap at least one half and success probability 0.9.

## A dim reference from a missing signal

A fresh complementary-state specimen clicks at a unit port with probability equal to one minus the squared overlap, divided by d − 1. The darkest port now gives the best direction. A receiver may distinguish m outcomes on each copy, including any pooled outcome. No quantum system survives to the next specimen. All settings within one batch are chosen before its outcomes arrive.

For binary focusing, a posterior bound controls the information available from a probe aligned with a partly learned direction. Applying that bound separately to every port here would overcount the value of one reference. Instead, for each nonzero effect E form E² divided by its trace. The sum of these matrices is bounded above by the identity, because each summand is bounded by E. Its trace is at most m. The posterior estimate applied once to this sum gives an expected information gain per specimen bounded by a constant times m/d² + F/d³, with F the starting posterior Fisher information. Achieving the requested overlap with probability 0.9 needs final mean information of order at least d².

To see where the improvement comes from, choose a random k-dimensional subspace. In fresh random bases of that subspace, report m − 1 named ports and pool the rest. The bottom eigenvector of the empirical average of reported projectors, counting the pool as zero, estimates the projected direction. Order d³k/m copies give a reference of squared overlap at least a constant times k/d.

After the pause, interfere this reference with each complementary basis vector at four phases. Binary readout alone estimates the target vector times its complex overlap with the reference. The noise budget costs order d⁴/k copies. Choosing k near √(dm) balances both stages. With one batch the receiver instead uses k = d directly. The estimates count every pooled outcome and every failed click, and assume ideal ports in a known frame.

## Proof and checks

The [full derivation in Quantum-Dark-Direction-Receiver](https://github.com/GoGoKo699/Quantum-Dark-Direction-Receiver/blob/0ce70a3756d52df3799287c4642ef2891b0711d5/science/pooled-feedback.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Photon-Feedback-Focusing/tree/892b068ac1b02577764d591c2397e6025abe4679/science) supplies the starting model here.

Run `python3 verification/check_pooled_feedback.py` from the repository root to [check the finite example](../verification/check_pooled_feedback.py). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
