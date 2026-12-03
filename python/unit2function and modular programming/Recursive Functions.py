def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
print("Factorial:", factorial(5))
print("Fibonacci:")
for i in range(6):
    print(fibonacci(i), end=" ")