# Partial Lean formalization of closed-walk identities

[ClosedWalk.lean](ClosedWalk.lean) formalizes the two finite algebraic steps from the manuscript.

- The recover_pure_walk theorem subtracts the identity on a mixed return walk from the identity on its concatenation with the closed walk.
- The erase_balanced_segment theorem preserves adjusted total weight under deletion of one balanced segment.

The formalization uses integers for weights and abstracts the common-basepoint closed-walk condition as a predicate admitting concatenation. Bottom-component reachability, asymptotic mean-payoff values, and liveness are established in the full handwritten proof.

With the pinned Lean 4.30.0 toolchain available, run from this directory:

    lake build
    lean -DwarningAsError=true ClosedWalk.lean

[Compiler axioms](../receipts/lean-axioms.txt) · [Fresh-build receipt](../receipts/lean-fresh.txt)
