def factorial_digits(n):
    fact = 1
    for i in range(2, n + 1):
        fact *= i

    return list(map(int, str(fact)))


n = int(input("Enter n: "))
print("Factorial digits =", factorial_digits(n))
