# Beyond Ising — O(N) Models and Other Three-Dimensional CFTs

We aim to prove that the critical three-dimensional $O(N)$ lattice model gives rise to a conformal field theory. We begin with the nearest-neighbor $O(2)$ model on $\mathbb Z^3$ and ask three questions.

* Does the critical spin field have a non-Gaussian scaling limit that defines a quantum field theory?
* Is the limit unique up to normalization, and is it conformally invariant?
* Can one construct the stress tensor from lattice spins, establish its Ward identities and extract CFT data from spin correlations?

As we work on these proofs, we test which arguments from the Ising model survive the passage from two spin values to a continuous circle of directions. Where they fail, we seek new methods and ask what those methods reveal about Ising in turn. Through this comparison we aim to develop a theory of critical phenomena that applies across models.

## Phase diagram

The [zero-field phase diagram](research/phase-diagram/ENTRY.md) asks whether spontaneous magnetization is positive at every inverse temperature above the first divergence of susceptibility. It also asks whether the Gibbs state at the onset of spontaneous magnetization is unique under arbitrary boundary conditions. The [research guide](research/phase-diagram/input/README.md) separates these questions from the [critical spin field](research/ising-to-o-n/ENTRY.md).

## Particle–vortex duality

The [particle–vortex project](research/particle-vortex-duality/ENTRY.md) asks how to identify the conserved current of the three-dimensional XY model with magnetic flux in scalar QED₃. It starts with the critical current and follows its mass deformation into the disordered phase, where the proposed dual description is a Higgs phase. The [research guide](research/particle-vortex-duality/input/README.md) links the lattice arguments, deformation methods and Lean results on both sides.
