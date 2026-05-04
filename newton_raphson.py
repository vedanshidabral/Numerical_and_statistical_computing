# Newton-Raphson Method
# Equation: f(x) = x^3 - 2*x - 5 = 0
# Derivative: f'(x) = 3*x^2 - 2
# Initial guess: 2.5
# Tolerance: 0.001

def f(x):
    return x**3 - 2*x - 5

def fp(x):
    return 3*x**2 - 2

x = 2.5
tol = 0.001

print("Iteration\t x\t\t f(x)\t\t f'(x)\t\t x_new")
iteration = 0

while True:
    fx = f(x)
    fpx = fp(x)
    x_new = x - fx / fpx
    print(f"{iteration}\t\t {x:.6f}\t {fx:.6f}\t {fpx:.6f}\t {x_new:.6f}")
    if abs(x_new - x) < tol:
        break
    x = x_new
    iteration += 1

print(f"\nRoot is approximately {x_new:.6f}")