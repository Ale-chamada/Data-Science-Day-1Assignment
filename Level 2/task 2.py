# Level 2
# Task 2: Count the number of vowels in a string
text = input("Enter a string: ").lower()

count = 0
for char in text:
    if char in "aeiou":
        count += 1

print("Number of vowels:", count)
