# 11. Interior-Point Methods

*Mon 23 Nov (wk 48)*

[&larr; Back to course homepage](https://bpgvp.github.io/mm-continuous-optimization/)

## Contents

- Reflections on the black-box model: convexity is proven from structure, which black-box methods then ignore
- Barrier formulations: replacing the constraint x &isin; Q by a barrier &mu;F<sub>Q</sub>; the central path and convergence f(x(&mu;)) &rarr; f(x<sup>&#8902;</sup>) as &mu; &darr; 0
- &nu;-self-concordant barriers: following the central path while staying in Newton's quadratic convergence zone; examples and calculus of barriers; the universal barrier
- Why &nu;-self-concordant barriers work: the half-space &lang;F'(x), y &minus; x&rang; &lt; &nu; and the bound &mu;&nu; on the suboptimality of the central path
- Centered points are good enough, and one Newton step per update &mu; &rarr; &mu;/(1+&delta;) keeps the iterates centered
- The self-concordant barrier method and its complexity; a linear optimization example; how practical primal-dual interior-point methods differ

## Materials

- [Lecture slides (PDF)](https://bpgvp.github.io/mm-continuous-optimization/L11-Interior-Point-Methods.pdf)
- Related reading: sections 11.1&ndash;11.5 of [*Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) by Boyd &amp; Vandenberghe and section 4.2 of [*Introductory Lectures on Convex Optimization*](http://link.springer.com/10.1007/978-1-4419-8853-9) by Y. Nesterov
