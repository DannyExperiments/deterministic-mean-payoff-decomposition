# Deterministic mean-payoff safety–liveness decomposition

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/deterministic-mean-payoff-decomposition/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649897.svg)](https://doi.org/10.5281/zenodo.24649897)
<!-- /verification-workflow-badges -->

A three-state binary automaton refutes both deterministic mean-payoff decomposition claims posed by Boker, Henzinger, Mazzocchi and Saraç after Theorem 9.5. Its lower and upper mean-payoff languages each fail to be the pointwise minimum of a safe majorant and any live language computed by a finite deterministic mean-payoff automaton. [Original question](https://lmcs.episciences.org/15478/pdf#page=49)

The first letter switches to either a branch tracking the frequency of a or a branch of fixed value 2. On the first branch the safe factor has value at least 1. Periodic inputs then determine the weight of every closed walk in a reachable bottom component, forcing a prefix on which the live factor cannot exceed 1.

![Four frames showing the witness, the safe majorant, the return walk and the contradiction](figures/guide.gif)

- [Manuscript PDF](paper/main.pdf) · [Complete text proof](proof/PROOF.md)
- [Interactive illustrated guide](figures/explore.html) · [Figure replay](figures/README.md)
- [Partial Lean formalization of closed-walk identities](formalization/README.md)
- [Mathematics audit](audits/MATHEMATICS.md) · [Related-work audit](audits/PRIORITY.md)
- [Reproducibility](REPRODUCIBILITY.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Citation](CITATION.cff)

Catalog entry Q3433.

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![The first letter separates two payoff levels, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->
