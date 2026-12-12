
def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def sum_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def palindrome(n):
    return str(n) == str(n)[::-1]


def fibonacci(n):
    a = 0
    b = 1
    result = []

    for i in range(n):
        result.append(a)
        a, b = b, a + b

    return result
