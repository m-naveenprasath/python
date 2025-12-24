def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Example usage
for num in fibonacci(10):
    print(num, end=" ")




class functional_fib:
    def __init__(self, n):
        self.n = n

    def fibonacci(self):
        a, b = 0, 1
        for _ in range(self.n):
            yield a
            a, b = b, a + b

    
# Example usage

fib_calculator = functional_fib(10)
for num in fib_calculator.fibonacci():
    print(num, end=" ")




