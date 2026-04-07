# level2 task 1
# Largest Number in List
numbers = list(map(int, input("Enter numbers: ").split()))
print("Largest:", max(numbers))


# level 2 task 2
# Count Vowels
text = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = sum(1 for char in text if char in vowels)
print("Vowels:", count)


# level 2 task 3
# Fibonacci Sequence
n = int(input("Enter number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b