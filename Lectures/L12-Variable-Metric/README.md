# 12. Variable Metric & Quasi-Newton Methods

*Mon 30 Nov (wk 49)*

[&larr; Back to course homepage](https://bpgvp.github.io/mm-continuous-optimization/)

## Contents

- The contradiction of gradient descent: gradients live in the dual space, so the Euclidean metric is not always natural (e.g. the KL divergence on probability distributions)
- Proximal interpretation of gradient descent; Bregman divergences
- Mirror descent: equivalent formulations and its convergence analysis, which mirrors that of the subgradient method
- Example (optimization over distributions): gradient descent, accelerated gradient descent and the entropic mirror descent method compared
- Newton's method revisited: fast local convergence, but an expensive and possibly ill-defined Hessian
- Quasi-Newton methods: descent directions, the secant condition and least-change updates
- The BFGS and DFP updates; global convergence with line search and local superlinear convergence
- Example: computing the analytic center with Newton and quasi-Newton methods under an equality constraint

## Materials

- [Lecture slides (PDF)](https://bpgvp.github.io/mm-continuous-optimization/L12-Variable-Metric.pdf)
- Related reading: section 1.3.1 of [*Introductory Lectures on Convex Optimization*](http://link.springer.com/10.1007/978-1-4419-8853-9) by Y. Nesterov (variable metric and quasi-Newton methods) and [*Mirror descent and nonlinear projected subgradient methods for convex optimization*](https://doi.org/10.1016/S0167-6377%2802%2900231-6) by A. Beck &amp; M. Teboulle
