# Gauss Elimination Method
# System: 2x + y - z = 8
#         x + 3y + 2z = 13
#         3x + y + 2z = 18

def gauss_elimination(A, b):
    n = len(A)
    for i in range(n):
        # Partial pivoting
        max_row = i
        for k in range(i+1, n):
            if abs(A[k][i]) > abs(A[max_row][i]):
                max_row = k
        A[i], A[max_row] = A[max_row], A[i]
        b[i], b[max_row] = b[max_row], b[i]
        for j in range(i+1, n):
            factor = A[j][i] / A[i][i]
            for k in range(i, n):
                A[j][k] -= factor * A[i][k]
            b[j] -= factor * b[i]
    # Back substitution
    x = [0] * n
    for i in range(n-1, -1, -1):
        sum_ax = 0
        for j in range(i+1, n):
            sum_ax += A[i][j] * x[j]
        x[i] = (b[i] - sum_ax) / A[i][i]
    return x

A = [[2, 1, -1], [1, 3, 2], [3, 1, 2]]
b = [8, 13, 18]

print("Original system:")
for i in range(len(A)):
    print(f"{A[i][0]}x + {A[i][1]}y + {A[i][2]}z = {b[i]}")

x = gauss_elimination(A, b)
print(f"\nSolution: x = {x[0]:.6f}, y = {x[1]:.6f}, z = {x[2]:.6f}")