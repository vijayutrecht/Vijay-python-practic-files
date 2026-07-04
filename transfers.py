# Problem 1: Using break in a While Loop
# Write a Python program that takes a list of numbers as input numbers = [25, 30,
# 20, 40, 15, 25] and prints the sum of the numbers. However, if the sum exceeds
# 100, stop adding numbers and print "Sum exceeded 100".

count=0
number = [25, 30, 20, 40, 15, 25]
for i in number:
    if count >= 100:
        print("sum exceeded 100")
        break






# Problem 2: Using continue in a For Loop
# Write a Python script that uses a for loop to iterate through numbers from 1 to
# 600. Print only the odd numbers, skipping the even ones using the continue
# statement.

# for i in range(1,600+1):
#     if i % 2 == 0:
#         continue
#     print(i)


