# Bisection Method
# Equation: f(x) = x^3 - 2*x - 5 = 0
# Interval: [2, 3]
# Tolerance: 0.001

def f(x):
    return x**3 - 2*x - 5

a = 2.0
b = 3.0
tol = 0.001

print("Iteration\t a\t\t b\t\t mid\t\t f(mid)")
iteration = 0

while abs(b - a) > tol:
    mid = (a + b) / 2.0
    f_mid = f(mid)
    print(f"{iteration}\t\t {a:.6f}\t {b:.6f}\t {mid:.6f}\t {f_mid:.6f}")
    if f_mid == 0:
        break
    elif f(a) * f_mid < 0:
        b = mid
    else:
        a = mid
    iteration += 1

print(f"\nRoot is approximately {mid:.6f}")