# Newton Backward Interpolation
# x: [0, 1, 2, 3, 4]
# y: [1, 2, 4, 8, 16]
# Interpolate at x = 2.5

def backward_difference(y, n):
    diff = [y[::-1]]  # reverse y
    for i in range(1, n):
        new_diff = []
        for j in range(len(diff[i-1])-1):
            new_diff.append(diff[i-1][j+1] - diff[i-1][j])
        diff.append(new_diff)
    return diff

x = [0, 1, 2, 3, 4]
y = [1, 2, 4, 8, 16]
xp = 3.5
h = x[1] - x[0]
p = (xp - x[-1]) / h

diff = backward_difference(y, len(y))

result = y[-1]
fact = 1
prod = 1
for i in range(1, len(diff)):
    fact *= i
    prod *= (p + i - 1)
    term = diff[i][0] * prod / fact
    result += term

print(f"Interpolated value at x={xp} is {result:.6f}")