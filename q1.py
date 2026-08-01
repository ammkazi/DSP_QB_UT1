# wap to print the sum of digits given by the user
# 479 - 4 + 7 + 9 = 20
num = int(input("Enter a number: "))

sum_of_digits = 0

while num > 0:
    rem = num % 10
    sum_of_digits = sum_of_digits + rem
    num = num // 10

print("The sum of digits is:", sum_of_digits) 