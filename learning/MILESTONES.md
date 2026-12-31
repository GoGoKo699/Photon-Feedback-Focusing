# Photon budgets for focusing with limited feedback

The first 12 steps build the model. Before moving to the proof, answer the question in step 12. **Which performance guarantee defines the budget?** The remaining 18 steps work through the argument and its physical implications.

## Background

Start with the [source guide](BRIDGE.md) and [model](../science/model.md).

1. **Which part of a transmission matrix controls one focus?** Represent a target by a single complex vector.
2. **Why does only a direction matter?** Show that the global phase leaves every intensity unchanged.
3. **Which beam is brightest?** Use Cauchy–Schwarz to compare all unit inputs.
4. **How can a detector return intensity information in one bit?** Identify the click frequency with a Bernoulli mean.
5. **Why does background matter for a weak input?** Compare the variance of the frequency at zero and positive background.
6. **How does a reference reveal relative phase?** Expand the intensity of the sum of two fields.
7. **What can four phase steps recover?** Average the intensity against the fourth roots of unity.
8. **Why normalize the probe?** Compute the power of a superposition when its components overlap.
9. **What counts as a photon?** Include the trials spent acquiring the reference and all misses.
10. **What does the controller know within a batch?** List the available data immediately before programming its inputs.
11. **How does a photon cap differ from a mean count?** Identify a costly branch in a protocol with a variable second batch.
12. **Which performance guarantee defines the budget?** State the required success probability separately for every possible target.

## From the model to the result

Use the [proof](../science/result.md) and [finite examples](../verification/README.md).

13. **Why study a uniform prior?** Average the guarantee over the complex sphere.
14. **How steep is an overlap on the sphere?** Project its real gradient onto the tangent plane and calculate the squared norm.
15. **Why is the centered overlap a Laplacian eigenfunction?** Separate the radial and tangential parts of a quadratic polynomial.
16. **What does a concentrated focus require?** Derive the lower bound on expected posterior Fisher information from the final overlap.
17. **How much information can one click trial add?** Differentiate both outcome probabilities and average their squared scores.
18. **Why do simultaneous probes share a constraint?** Use the same posterior to bound the expected brightness of every planned input.
19. **Can favorable records justify larger batches?** Prove the conditional induction with a remaining cap at each history.
20. **How does the number of batches enter the lower bound?** Invert the product estimate and compare with the additive information limit.
21. **Why choose a random basis?** Represent the power in its first k modes by normalized exponential sums.
22. **Which powers must be controlled together?** Bound the prefix sums of both squared and fourth powers.
23. **How rapidly should the measured subspace grow?** Choose a geometric progression of dimensions and control rounding.
24. **How good must a partial focus be?** Bound its intensity below by half the available prefix power.
25. **What fixes the complex sign?** Check the two-mode example with an imaginary second amplitude.
26. **Why remeasure the old coordinates?** Identify the single reference phase shared by the whole new estimate.
27. **How does the error scale with brightness?** Track the second and fourth moments of the rescaled counts.
28. **Can each stage use constant relative accuracy?** Prove that the normalized estimate renews the reference guarantee and sum the first-failure probabilities.
29. **What is the total photon count?** Sum the prefix sizes and the ratios separately.
30. **Where does extra feedback cease to change the order?** Compare the no-background case with a fixed positive background at logarithmically many batches.

## Applying the final milestone to [finding a dark direction with limited labels](../science/pooled-feedback.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (Cambridge, 2018) for unitary averaging and the symmetric subspace. Account for the information from all ports together, then balance the first estimate against the binary interference cost. Compare your calculation with the [finite check](../verification/check_pooled_feedback.py).
