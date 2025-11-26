def fibonacci(n):
    """Generate Fibonacci series up to n terms"""
    fib_series = [0, 1]
    while len(fib_series) < n:
        fib_series.append(fib_series[-1] + fib_series[-2])
    return fib_series

def main():
    n = 3  # Define the number of terms
    fib_series = fibonacci(n)
    print("Fibonacci Series:", fib_series)
    print("Sum of Fibonacci Series:", sum(fib_series))

if __name__ == "__main__":
    main()