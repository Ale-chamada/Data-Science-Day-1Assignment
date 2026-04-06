#Level 1
#task 1: Check if a number is prime

num = int(input("Enter a number: "))

if num <= 1:
    print("Neither prime nor composite")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not prime")
            break
    else:
        print("Prime")
