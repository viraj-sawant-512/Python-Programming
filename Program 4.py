#Code to check whether the number is multiple of a given number
n = int(input("Enter a number: "))
num = int(input("Enter the number to check multiple of: "))
if (n % num == 0):
    print(n, "is a multiple of", num)
else:
    print(n, "is not a multiple of", num)

