# Gauss-Seidel Iteration Method
# System: 10x + y + z = 12
#         2x + 10y + z = 13
#         2x + 2y + 10z = 14
# Initial: x=0, y=0, z=0
# Tolerance: 0.001

def gauss_seidel(A, b, x0, tol):
    n = len(A)
    x = x0[:]
    iteration = 0
    while True:
        x_new = x[:]
        print(f"Iteration {iteration}: x={x[0]:.6f}, y={x[1]:.6f}, z={x[2]:.6f}")
        for i in range(n):
            sum_ax = 0
            for j in range(n):
                if j != i:
                    sum_ax += A[i][j] * x_new[j]
            x_new[i] = (b[i] - sum_ax) / A[i][i]
        # Check convergence
        converged = True
        for i in range(n):
            if abs(x_new[i] - x[i]) > tol:
                converged = False
                break
        if converged:
            break
        x = x_new
        iteration += 1
    return x

A = [[10, 1, 1], [2, 10, 1], [2, 2, 10]]
b = [12, 13, 14]
x0 = [0, 0, 0]
tol = 0.001

solution = gauss_seidel(A, b, x0, tol)
print(f"\nSolution: x = {solution[0]:.6f}, y = {solution[1]:.6f}, z = {solution[2]:.6f}")