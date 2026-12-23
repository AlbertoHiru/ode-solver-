# Solución analítica y numérica de una ecuación diferencial separable

## De qué trata el problema

En este proyecto resuelvo una ecuación diferencial ordinaria separable de dos formas distintas para comparar el resultado exacto contra una aproximación numérica.

La ecuación elegida es:
$$\frac{dy}{dt} = t \cdot y$$

Con la condición inicial $y(0) = 1$, analizando el intervalo $t \in [0, 1]$.

## 1. Solución analítica por separación de variables

La ecuación es separable porque se puede reescribir como el producto de una función que depende solo de $t$ y otra que depende solo de $y$. Al separar las variables queda:

$$\frac{dy}{y} = t \, dt$$

Después integro ambos lados:
$$\int \frac{1}{y} \, dy = \int t \, dt$$
$$\ln|y| = \frac{t^2}{2} + C$$

Al despejar $y$ usando la exponencial se obtiene:
$$y(t) = A e^{t^2/2}$$

Aplicando la condición inicial $y(0) = 1$, queda $1 = A e^0$, por lo que $A = 1$. Entonces la solución exacta es:
$$y(t) = e^{t^2/2}$$

## 2. Aproximación numérica con el método de Euler

Como segundo enfoque uso el método de Euler para ir aproximando el valor de $y$ paso a paso con la siguiente fórmula iterativa:

$$y_{i+1} = y_i + h \cdot f(t_i, y_i)$$

En este caso:
- $f(t_i, y_i) = t_i \cdot y_i$
- $h = 0.2$ como tamaño de paso
- Intervalo de evaluación de $t = 0$ hasta $t = 1$

Al tratarse de una aproximación, los valores calculados con Euler van a mostrar una ligera diferencia frente a la solución exacta, algo normal en métodos numéricos según el tamaño del paso que se elija.

## Cómo ejecutar el código

Para ver los resultados y la comparación entre ambos métodos, solo corre el script desde tu terminal:

```bash
python solver.py
