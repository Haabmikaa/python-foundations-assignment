# level 1 task 1
# Prime Number Check
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

num = int(input("Enter a number: "))
print("Prime" if is_prime(num) else "Not Prime")

# level 1 task 2
# Factorial Calculation
def factorial(n):
    result = 1  
    for i in range(1, n+1):
        result *= i
    return result

num = int(input("Enter a number: "))
print("Factorial:", factorial(num))

# level 1 task 3
# Reverse String
text = input("Enter a string: ")
print("Reversed:", text[::-1])