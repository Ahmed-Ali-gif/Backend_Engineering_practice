# List of numbers
numbers = [10, 20, 30, 40, 50, 60, 70, 80]

# First three elements
print(numbers[0:3])

# Last three elements through negative indexing
print(numbers[-3:])

# From index 2 to index 5
print(numbers[2:6])

# List in reverse order
i = len(numbers) - 1
while i >= 0:
    print(numbers[i])
    i -= 1
