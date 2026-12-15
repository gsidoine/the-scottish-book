# P053 — Thin primitive additive bases

<!-- DOSSIER-SUMMARY -->
> **Research question:** Does there exist a divisibility antichain A of positive integers with A(x)=O(sqrt(x)) such that every sufficiently large integer is a sum of two elements of A?  
> **Formulation:** proved internally. **Novelty:** historical priority unverified; classical thin additive bases and divisibility properties of additive bases are related.  
> **Verified/known progress:** Every finite primitive set avoiding 1 and 2 extends to a primitive asymptotic basis of order two at the optimal counting scale A(x)=Theta(sqrt(x)), with arbitrarily small added reciprocal mass; deleting finitely many elements preserves eventual coverage.  
> **Finite evidence:** Deductive construction via pairwise nonrepeating prime markers, Chinese remaindering and balanced local additive grids; no finite computation required; independent review pending.  
> **Symbolic prize:** —  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

## Problem

A set $A\subseteq\mathbb N_{>0}$ is primitive if no distinct elements divide one another. Write $A(x)=|A\cap[1,x]|$.

Does there exist a primitive set $A$ with $A(x)=O(\sqrt{x})$ such that $A+A$ contains all sufficiently large integers? Repeated summands are allowed.

## Resolution

**Theorem.** Let $F$ be a finite primitive set. There exists a primitive asymptotic additive basis $A\supseteq F$ of order two with $A(x)=O(\sqrt{x})$ if and only if $F$ contains neither 1 nor 2. If this condition holds, for every $\varepsilon>0$ the extension can be chosen with

$$
\sum_{a\in A\setminus F}\frac1a<\varepsilon.
$$

Moreover $A\setminus E$ is an asymptotic basis of order two for every finite set $E$.

The [complete proof](../../theorems/P053-thin-primitive-additive-bases.md) uses a packing of prime pairs, modular additive bases and geometric-scale lifting. No finite computation is required.

The counting exponent is optimal: if $A+A$ contains every integer beyond a fixed threshold, counting unordered pairs of elements at most $n$ gives

$$
n-O(1)\le \frac{A(n)(A(n)+1)}2.
$$

Hence $A(n)\ge(\sqrt2-o(1))\sqrt n$.

## Further questions

The optimal leading constant and the extension to arbitrary additive order remain to be investigated. A thin basis without the primitivity constraint is classical. Historical priority of the combined thinness and primitive-extension statement is unverified.

## References

- M. B. Nathanson, [Thin bases in additive number theory](https://doi.org/10.1016/j.disc.2012.03.026), 2012.
- M. B. Nathanson, [Divisibility properties of additive bases](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1986-52.pdf), 1986.
