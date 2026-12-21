
import numpy as np

# 1. Broadcasting
a = np.array([10, 20, 30])
b = 5

print("Broadcasting:")
print(a + b)

# 2. Vectorised Operations
x = np.array([1, 2, 3, 4, 5])
y = np.array([10, 20, 30, 40, 50])

print("\nVectorised Addition:")
print(x + y)

print("Vectorised Multiplication:")
print(x * y)

print("Vectorised Square:")
print(x ** 2)

# 3. Matrix Multiplication
A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

result = np.matmul(A, B)

print("\nMatrix Multiplication:")
print(result)
