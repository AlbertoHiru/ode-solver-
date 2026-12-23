import numpy as np

def exact_solution(t):
    """
    Calculates the exact solution for dy/dt = t*y with y(0)=1.
    The analytical solution is y(t) = exp(t^2 / 2).
    """
    return np.exp(t**2 / 2.0)

def euler_method(f, t0, y0, t_end, h):
    """
    Approximates the solution using Euler's method.
    
    Args:
        f (function): The differential equation dy/dt = f(t, y).
        t0 (float): Initial time.
        y0 (float): Initial value y(t0).
        t_end (float): Final time for approximation.
        h (float): Step size.
        
    Returns:
        tuple: (list of t values, list of y approximations)
    """
    t_points = [t0]
    y_points = [y0]
    t = t0
    y = y0
    
    while t < t_end:
        # Calculate the next point
        slope = f(t, y)
        y_next = y + h * slope
        t_next = t + h
        
        t_points.append(t_next)
        y_points.append(y_next)
        
        # Update for next iteration
        t = t_next
        y = y_next
        
    return t_points, y_points

def solve_ode():
    """
    Main function to solve the ODE, display results, and compare methods.
    The ODE selected is: dy/dt = t * y, with initial condition y(0) = 1.
    """
    print("--- Differential Equation Solver ---")
    print("ODE Selected: dy/dt = t * y")
    print("Initial Condition: y(0) = 1")
    print("Interval: t = [0, 1], Step Size h = 0.2\n")

    # 1. Analytical Solution (Exact)
    print("=" * 50)
    print("1. Analytical Solution (Exact)")
    print("==================================================")
    print("The ODE is separable: dy/y = t*dt")
    print("Integrating yields: ln|y| = t^2/2 + C'")
    print("The exact solution is: y(t) = e^(t^2 / 2)")

    # 2. Euler's Method Approximation
    print("\n" + "=" * 50)
    print("2. Euler's Method Approximation")
    print("==================================================")
    
    # The function f(t, y) = t * y
    def f(t, y):
        return t * y
        
    t0 = 0.0
    y0 = 1.0
    t_end = 1.0
    h = 0.2

    t_euler, y_euler = euler_method(f, t0, y0, t_end, h)

    print(f"Approximation results for h = {h}:")
    print(f"{'t':<10} | {'Euler Approx.':<20} | {'Exact Solution':<20}")
    print("-" * 55)
    
    # Display results for key points
    for i in range(len(t_euler)):
        t_val = t_euler[i]
        y_euler_val = y_euler[i]
        y_exact_val = exact_solution(t_val)
        
        # Only print if t is close to the intended steps (0.0, 0.2, 0.4, ..., 1.0)
        # This helps keep the output clean and focused on the steps taken.
        if abs(t_val - round(t_val * 5) / 5) < 0.1:
            print(f"{t_val:<10.1f} | {y_euler_val:<20.6f} | {y_exact_val:<20.6f}")

if __name__ == "__main__":
    solve_ode()