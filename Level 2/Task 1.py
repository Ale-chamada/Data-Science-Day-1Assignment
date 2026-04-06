#level 1
#task 1: Find the largest number in a list
numbers = input("Enter numbers: ").split()

largest = int(numbers[0])

for num in numbers:
    if int(num) > largest:
        largest = int(num)

print("Largest number is:", largest)