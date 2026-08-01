# wap to reverse a given number

num = int(input("Enter a number: "))
reverse_num = 0

while num > 0:
    rem = num % 10
    reverse_num = (reverse_num * 10) + rem
    num = num // 10

print("The reverse of the number is:", reverse_num)