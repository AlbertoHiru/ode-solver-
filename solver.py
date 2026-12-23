import math


def f(t: float, y: float) -> float:
    """Ecuación diferencial: dy/dt = t * y"""
    return t * y


def solucion_exacta(t: float) -> float:
    """Solución analítica: y(t) = e^(t^2 / 2)"""
    return math.exp((t ** 2) / 2)


def metodo_euler(t0: float, y0: float, h: float, t_fin: float) -> list[tuple[float, float]]:
    """Aproxima la solución usando el método de Euler."""
    pasos = round((t_fin - t0) / h)
    t = t0
    y = y0
    resultados = [(t, y)]

    for _ in range(pasos):
        y = y + h * f(t, y)
        t = round(t + h, 10)  # evita ruido de punto flotante (ej. 0.6000000000000001)
        resultados.append((t, y))

    return resultados


def main() -> None:
    t0 = 0.0
    y0 = 1.0
    h = 0.2
    t_fin = 1.0

    resultados_euler = metodo_euler(t0, y0, h, t_fin)

    print("dy/dt = t * y  |  y(0) = 1  |  t en [0, 1]  |  h = 0.2\n")
    print(f"{'t':>6} | {'Euler':>12} | {'Exacta':>12} | {'Error abs.':>12}")
    print("-" * 51)

    for t, y_euler in resultados_euler:
        y_exacta = solucion_exacta(t)
        error = abs(y_exacta - y_euler)
        print(f"{t:6.1f} | {y_euler:12.6f} | {y_exacta:12.6f} | {error:12.6f}")


if __name__ == "__main__":
    main()
