# Numerical and Analytical Solution of a Separable ODE

## Problem Statement

This project aims to solve a simple, yet fundamental, Ordinary Differential Equation (ODE) using two methods: the analytical solution via separation of variables, and the numerical approximation using Euler's method.

The selected ODE is:
$$\frac{dy}{dt} = t \cdot y$$

We use the initial condition: $y(0) = 1$.

## 1. Analytical Solution (Separation of Variables)

The ODE is separable because it can be written in the form $f(t)g(y)$.

$$\frac{dy}{y} = t \, dt$$

Integrating both sides:
$$\int \frac{1}{y} dy = \int t \, dt$$
$$\ln|y| = \frac{t^2}{2} + C'$$

Solving for $y$ and applying the initial condition $y(0)=1$:
$$\ln|y(t)| = \frac{t^2}{2} + K$$
$$y(t) = A e^{t^2/2}$$
Since $y(0)=1$, we have $1 = A e^0$, so $A=1$.

**The exact analytical solution is:**
$$y(t) = e^{t^2/2}$$

## 2. Numerical Approximation (Euler's Method)

Euler's method provides an iterative approximation of the solution $y(t_{i+1})$ given the current state $(t_i, y_i)$:

$$y_{i+1} = y_i + h \cdot f(t_i, y_i)$$

Where:
*   $f(t_i, y_i) = t_i \cdot y_i$ (the right-hand side of the ODE)
*   $h = 0.2$ (the step size)

This script approximates the solution over the interval $t \in [0, 1]$. Due to the nature of numerical methods, the approximations will show slight deviations from the exact analytical solution, especially for larger step sizes.

## Instructions

1.  Run the `solver.py` script to execute the calculations and see the comparison.
2.  The code demonstrates the implementation of both mathematical approaches in Python.

***
*Author: AI Agent*