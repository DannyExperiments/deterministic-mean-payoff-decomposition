# Q3433: deterministic mean-payoff safety–liveness decomposition fails

## Source and exact question

Udi Boker, Thomas A. Henzinger, Nicolas Mazzocchi and N. Ege Saraç, *Safety and Liveness of Quantitative Properties and Automata*, [published LMCS 21(2), p. 2:49, after Theorem 9.5](https://lmcs.episciences.org/15478/pdf#page=49): “Whether deterministic LimInfAvg- and LimSupAvg-automata can be decomposed into deterministic automata remains open.” See also [arXiv v6 (latest located author revision)](https://arxiv.org/html/2307.06016v6#S9). The decomposition is the pointwise minimum of an automaton defining a safe property and one defining a live property, in the indicated value class.

Both answers are **no**. The same three-state binary input automaton is a counterexample for both choices. In fact the safe factor need not be finite-state at all, and the obstruction works with either choice of mean-payoff semantics for the proposed deterministic live factor.

## Setup and counterexample

For a function F on infinite words write F*(u)=sup over extensions w of u of F(w). A safe function obeys F(w)=inf over finite prefixes u of w of F*(u). A live function obeys: if F(w)<sup F, there is t>F(w) with F*(u)≥t for every finite prefix u of w. These are the real-valued specializations of the paper's definitions.

Use alphabet {a,b} and states I,L,H, with I initial. The first symbol a switches to L, the first symbol b to H, and both switching edges have weight 0. At L, both symbols loop, with weight 1 on a and 0 on b. At H, both symbols loop with weight 2. Let A be its lower or upper mean-payoff value. Then A(bv)=2, while A(av) is the lower or upper asymptotic frequency of a in v. On ultimately periodic words these two semantics coincide.

## Proof

Suppose A=min(B,C), B safe and C live, with C realized by a total deterministic weighted mean-payoff automaton with finitely many states. In particular B≥A and C≥A on every word.

**The safe majorant is at least 1 on the a-cylinder.** For any infinite word w beginning with a, every nonempty prefix u of w has an extension u a^ω with A-value 1. The empty prefix has that extension as well (or any word beginning with b, of value 2). Therefore B*(u)≥1 for each prefix, and safety gives B(w)≥1. It follows that

    C(w) = A(w) for every w beginning with a for which A(w)<1.

**Remove the transient states of C after the initial a.** In the directed labeled transition graph of C choose a bottom strongly connected component K of the states reachable after that initial a. The set of reachable states is transition-closed, so both labels keep every state of K in K. Choose a prefix p beginning with a that lands in some state s in K. Any state q of K can be reached from s by a finite word.

For any nonempty closed walk D in K based at q, let l(D) be its length, m(D) the number of letters a, and W(D) its total C-weight. If D contains b, reach q from p and then repeat D forever. The resulting A-value is m(D)/l(D)<1. Determinism makes the C-run repeat exactly D after the finite prefix, so the same value is W(D)/l(D). Thus W(D)=m(D) for all such walks. For a closed walk D not containing b, take the b-edge from q and use strong connectivity to return to q, forming a nonempty closed walk T containing b. The preceding argument applies both to T and to DT. Subtraction yields W(D)=W(DT)−W(T)=m(DT)−m(T)=m(D). This includes self-loops and parallel edges with distinct labels.

**Every continuation of p has C-value at most 1, with equality achieved.** On each edge of K subtract 1 from its C-weight if labeled a and subtract 0 otherwise. Every nonempty closed walk now has zero sum. The modified total on a finite path in K is uniformly bounded: whenever a vertex repeats, remove the closed segment between repeats, which does not change the total. A remaining simple path has length at most |K|−1; its modified edge weights are bounded. Along every infinite run inside K, the difference between the C-weights' prefix averages and the a-frequency prefix averages therefore tends to zero. A preceding finite prefix does not affect mean payoff. Consequently C(pv) is the lower or upper a-frequency in v, according to C's semantics, and in particular C*(p)=1 and C(p a^ω)=1.

But C≥A gives sup C≥2, by considering a word that begins with b. Applied to p a^ω of value 1, liveness demands a threshold strictly greater than 1 that survives every finite prefix. Its prefix p refutes this. This proves the counterexample for both lower and upper mean payoff and for every safe majorant B, not just the canonical safety closure.

## Source and related-results check (2026-11-29)

The publisher version explicitly leaves deterministic mean-payoff decomposition open. The author revision v6 retains the question after its renumbered decomposition theorem. The proceedings precursor [CONCUR 2023](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2023.17) has positive deterministic constructions for other value functions, not these two. The [2025 QuAK paper](https://doi.org/10.1007/978-3-031-90643-5_16) implements the result for nondeterministic prefix-independent automata; that implementation does not decide whether alternative deterministic components exist. Exact wording, author-and-keyword, “deterministic mean-payoff” and “counterexample,” and decomposition-impossibility searches located no explicit earlier negative result. The classical cycle-mean observation alone only addresses a fixed automaton, and nondeterminism in an existing construction does not imply impossibility. The proof here forces a contradiction for *all* safe majorants and all deterministic live candidates via the values on mixed-label closed walks. This limited audit is not a priority or peer-review certification.
