# Python program to check if the number is an Armstrong number or not

# take input from the user
num = int(input("Enter a number: "))

# initialize sum
sum = 0

# find the sum of the cube of each digit
temp=num
while num > 0:
 digit = num % 10
 sum += digit ** 3
 num //= 10

# display the result
if temp== sum:
 print(num,"is an Armstrong number")
else:
 print(num,"is not an Armstrong number")
