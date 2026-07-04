# Task 1: Reverse List:

# my_list = [10, 20, 30, 40, 50, 11]
# my_list.reverse()
# print(my_list)

# Task 2: Common Elements: Given two lists list1 and list2 , find and print the common elements between them.

# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# common_elements = []
# for i in list1:
#     for j in list2:
#         if i == j:
#             common_elements.append(i)
# print(common_elements)

# Task 3:Unique Elements:
# Create a new list unique_list containing only the unique elements from the given list original_list . Print the unique list.

# original_list = [1, 2, 2, 3, 4, 4, 5]
# unique_elements = []
# for i in original_list:
#     if i not in unique_elements:
#         unique_elements.append(i)
# print(unique_elements)

# Task 4:Remove Duplicates:
# Remove duplicate elements from the given list duplicated_list and print the list without duplicates while preserving the order.

# duplicated_list = [1, 2, 2, 3, 4, 4, 5]
# numbers = []
# for i in duplicated_list:
#     if i not in numbers:
#         numbers.append(i)
# print(numbers)

# Exercise 1: List Concatenation
# Write a Python script that concatenates two lists and prints the result.

# list1 = ["pythonlife"]
# list2 = ["welcome to pythonlife"]
# print(list1 + list2)

# Exercise 2: List Repetition
# # Write a Python script that repeats a list three times and prints the result.

# my_list = ["welcome to pythonlife"]
# print(my_list * 3)

# Exercise 3: List Removal Write a Python script that removes the elements at even indices from a list.
# my_list = [1,2,3,4,5,6,7,8,9,10]
# odd_indices = []
# for i in range(len(my_list)):
#     if i %  2 != 0:
#         odd_indices.append(my_list[i])
# print(odd_indices)


# Exercise 4: List Insertion
# Write a Python script that inserts the numbers 10, 11, and 12 at the beginning of a list
# list1 = [1,2,3,4,5,6,7]
# list1.insert(0,12)
# list1.insert(0,11)
# list1.insert(0,10)
# print(list1)

# list1 = [1,2,3,4,5,6,7]
# list1 = [10,11,12] + list1
# print(list1)

# List comprehensions
# 1. Square Numbers: Create a list of squares of numbers from 1 to 10.

# for i in range(1,11):
#     result = i ** 2
#     print(result)

# list = [i**2 for i in range(1,11)]
# print(list)

# 2. Even Numbers: Generate a list of even numbers from 1 to 20.

# list = [i for i in range(1,21) if i % 2 == 0]
# print(list)

# 3. Words Lengths: Given a list of words, create a list containing the lengths of each word.
# words = ["apple", "banana", "cherry", "date"]
# lengths = []
# for i in words:
#     lengths.append(len(i))
# print(lengths)






