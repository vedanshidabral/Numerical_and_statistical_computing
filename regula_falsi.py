# Regula Falsi Method
# Equation: f(x) = x^3 - 2*x - 5 = 0
# Interval: [2, 3]
# Tolerance: 0.001

def f(x):
    return x**3 - 2*x - 5

a = 2.0
b = 3.0
tol = 0.001

print("Iteration\t a\t\t b\t\t c\t\t f(c)")
iteration = 0

while abs(b - a) > tol:
    fa = f(a)
    fb = f(b)
    c = (a * fb - b * fa) / (fb - fa)
    fc = f(c)
    print(f"{iteration}\t\t {a:.6f}\t {b:.6f}\t {c:.6f}\t {fc:.6f}")
    if fc == 0:
        break
    elif fa * fc < 0:
        b = c
    else:
        a = c
    iteration += 1

print(f"\nRoot is approximately {c:.6f}")