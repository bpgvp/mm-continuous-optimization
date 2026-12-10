# 14. Neural Networks & Automatic Differentiation

*Mon 14 Dec (wk 51)*

[&larr; Back to course homepage](https://bpgvp.github.io/mm-continuous-optimization/)

## Contents

- Deep learning as empirical risk minimization: huge, non-convex, and yet solved routinely by SGD
- Neural networks: layers, activation functions, why a nonlinearity is needed, and a short history
- Automatic differentiation: computational graphs, forward mode and reverse mode (backpropagation)
- The cheap-gradient principle (Baur&ndash;Strassen): a gradient costs a small constant times a function evaluation
- Adaptive methods: why plain SGD struggles, momentum (heavy ball), AdaGrad/RMSProp and Adam
- Generalization: the bias&ndash;variance tradeoff, overparameterization and double descent
- Implicit regularization: gradient descent finds the minimum-norm interpolant in least squares, and sharp minima are unstable for (S)GD

## Materials

- [Lecture slides (PDF)](https://bpgvp.github.io/mm-continuous-optimization/L14-Neural-Networks.pdf)
- [Adam counterexample (Reddi et al.)](https://colab.research.google.com/github/bpgvp/mm-continuous-optimization/blob/main/Lectures/L14-Neural-Networks/python/adam_counterexample.ipynb) [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/bpgvp/mm-continuous-optimization/blob/main/Lectures/L14-Neural-Networks/python/adam_counterexample.ipynb)
- Related reading: chapters 6 and 8 of [*Deep Learning*](https://www.deeplearningbook.org/) by I. Goodfellow, Y. Bengio &amp; A. Courville
