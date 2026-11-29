# Reproducibility

From the repository root:

    shasum -a 256 -c SHA256SUMS.txt
    python3 -IB verification/check.py
    (cd formalization && lake build)
    (cd formalization && lean -DwarningAsError=true ClosedWalk.lean)

The diagnostic should match [finite.txt](receipts/finite.txt), and the last command should match [lean-axioms.txt](receipts/lean-axioms.txt). The diagnostic enumerates finite transition graphs and confirms the mixed-return append operation. The proof itself handles unbounded graph sizes and arbitrary real transition weights.

See [the paper build](paper/BUILD.md) and [the figure build](figures/README.md). The checked-in PDF and GIF remain directly viewable.
