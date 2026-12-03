# 13. Stochastic Gradient Descent

*Mon 7 Dec (wk 50)*

[&larr; Back to course homepage](https://bpgvp.github.io/mm-continuous-optimization/)

## Contents

- Motivation: empirical risk minimization with huge data sets and stochastic optimization, where full gradients are too expensive
- Stochastic gradients: unbiased estimators with bounded variance; sampling with and without replacement (mini-batches)
- Variance reduction through importance sampling
- Stochastic gradient descent (SGD): cheap iterations, fast initial progress but slower asymptotic convergence
- Smooth strongly convex problems: with a fixed step size SGD converges linearly up to a noise floor proportional to the step size
- Diminishing step sizes h<sub>k</sub> = O(1/k) give the O(1/N) rate, which is optimal (Nemirovski &amp; Yudin)
- Non-smooth convex problems: averaged iterates and the O(1/&radic;N) rate

## Materials

- [Lecture slides (PDF)](https://bpgvp.github.io/mm-continuous-optimization/L13-Stochastic-Gradient-Descent.pdf)
- Related reading: sections 3 and 4 of [*Optimization Methods for Large-Scale Machine Learning*](https://arxiv.org/abs/1606.04838) by L. Bottou, F. E. Curtis &amp; J. Nocedal
