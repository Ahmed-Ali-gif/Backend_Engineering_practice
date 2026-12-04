numbers = (10, 20, 30, 40, 50)

# Length
numbers_length = len(numbers)

# Count how many times 20 repeats
count = 0
for num in numbers:
    if num == 20:
     count += 1
print(f"Count: {count}")
# OR
print(numbers.count(20))

# finds 40 in tuple index 
indx = numbers.index(40)
print(indx)

# Accessing first three elements by indexing
print(numbers[0:3])

# Rverse slicing
i = len(numbers) - 1
while i >= 0:
    print(numbers[i])
    i -= 1

