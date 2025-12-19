#  31. You have two tuples’ names = ('Alice', 'Bob') and ages = (25, 30). Write code to
# combine these
# a. tuples into a list of tuples like [(Alice, 25), (Bob, 30)].
# Note: use zip method
# names = ('Alice', 'Bob')
# ages = (25, 30)
# c = list(zip(names, ages))
# print(c)

# 32. You are given two sets A = {1, 2, 3, 4} and B = {3, 4, 5, 6}. Write code to find:
# • The union of A and B.
# • The intersection of A and B.
# • The difference between A and B.
# • The difference between B and A.
# • The difference between A and B. AND The difference between B and A
# Note use Operator (|, &, -) as well methods (intersection, union, difference)
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Union
# union_op = A | B
# union_method = A.union(B)
# print(f"Union (operator): {union_op}")
# print(f"Union (method): {union_method}\n")
#
# # Using intersection_op operators
#
# intersection_op = A & B
# print("Intersection (&):", intersection_op)
# intersection_method = A.intersection(B)
# print("Intersection (method):", intersection_method)
#
# # • The difference between A and B.
#
# diff_A_B_op = A - B
# print("Difference A - B (-):", diff_A_B_op)
# diff_A_B_method = A.difference(B)
# print("Difference A - B (method):", diff_A_B_method)
#
# # • The difference between B and A.
# diff_B_A_op = B - A
# print("Difference B - A (-):", diff_B_A_op)
# diff_B_A_method = B.difference(A)
# print("Difference B - A (method):", diff_B_A_method)
#
# # • The difference between A and B. AND The difference between B and A
# both_diff_op = (A - B) | (B - A)
# print("Symmetric Difference (A - B and B - A):", both_diff_op)
# both_diff_method = A.symmetric_difference(B)
# print("Symmetric Difference (method):", both_diff_method)



# 33. Given a sentence "apple orange apple banana orange apple", write code to count
# the occurrences of each word and store the result in a dictionary.
# • Expected Output
# • {'apple': 3, 'orange': 2, 'banana': 1}

# sentence = "apple orange apple banana orange apple"

# w_counts = {}
# words = sentence.split()
# for word in words:
#     if word in w_counts:
#         w_counts[word] += 1
#     else:
#         w_counts[word] = 1
#
# print(w_counts)

# 34. You have a dictionary score = {'Alice': 90, 'Bob': 85, 'Charlie': 95}. Write code to find
# the name of the student with the highest score.
# • Expected Output:
# • Charlie
# score = {'Alice': 90, 'Bob': 85, 'Charlie': 95}
#
# top_student = max(score, key=score.get)
#
# print(top_student)


# 35. We have a log file containing IPv4 addresses. Write a Python program to extract all
# the valid IP addresses from the file and write them to a new output file.
# a. Read from a file (log.txt) containing multiple lines, some with valid IPv4
# addresses.
# b. A valid IPv4 address contains four numbers (0-255) separated by periods (e.g.,
# 192.168.0.1).
# c. Ignore invalid IPs (e.g., 256.300.888.1).
# d. Write the extracted valid IPs to extracted_ips.txt, ensuring no duplicates.

# 36. Write a Python program to read and merge the content of two files while organizing
# the data in a structured way. The merged data should be written to a third file with
# clear
# section headers.
# a. Read the content from both File_Data_1.txt and File_Data_2.txt
# b. Merge the content from both files into a new file called organized_data.txt.
# c. Add meaningful headers to clearly separate the contents of each file in the new
# file. For example, add a header like "Content from File 1" for the content of
# data1.txt, and "Content from File 2" for data2.txt

# 37. Write a python program to remove the duplicate name from the file.
# a. Read the names from List_of_Customers.txt.
# Read names from the input file
with open("SampleFile20251001.txt", "r") as infile:
    names = infile.read().splitlines()
    print(names)

# b. Removes duplicates while maintaining the original order.
# c. Writes the unique names to a new file called Unique_List_Of_Customers.txt.

# 38. Write a Python program to process the grades in Grades.txt, calculate the average
# grade, and identify students who scored above average.
# a. Your program should read the data from Grades.txt. Each line contains a student
# name and their grade, separated by a comma.
# b. Extract the grades from the file and compute the average grade of all students.
# Create a list of students whose grades are above the calculated average.
# c. Create a new file named Above_average_students.txt
# d. Write the average grade to this file, followed by the names of the students who
# scored above average, each on a new line.

# 39. Write a Python program that allows users to search for a recipe by name and saves
# the result in a new file.
# a. Your program should read the data from Recipes.txt, where each recipe contains
# the recipe name and its details. Recipes are separated by Recipe Numbers.
# b. Prompt the user to enter the name of a recipe they would like to search for.
# c. Search through the recipes in recipes.txt to find a matching recipe name. If the
# recipe is found, retrieve its details.
# d. If the recipe is not found, prepare a message saying "Recipe not found."
# e. Create a new file named Found_recipe.txt. and If the recipe is found, write the
# recipe details to this file



# 40. List down all runtime errors and can We handle the syntax errors?
# Common Python Runtime Errors:
# ZeroDivisionError: When dividing a number by zero.
# TypeError: Performing operations on incompatible data types (e.g., adding a string and an integer).
# NameError: Using a variable or function name that is not defined.
# IndexError: Accessing an index that is out of the valid range for a list, tuple, or string.
# KeyError: Accessing a dictionary key that does not exist.
# FileNotFoundError: Trying to open a file that does not exist.
# AttributeError: Accessing an attribute or method that an object does not have.
# MemoryError: Running out of memory.
# RecursionError: Exceeding the recursion limit.

# Can Syntax Errors Be Handled?:
# Syntax errors happen when the code structure violates Python's grammar rules (e.g., missing colons, unmatched parentheses).
# These errors are detected before runtime by the Python interpreter.
# Syntax errors cannot be handled using standard exception handling (try/except) because the program won't run at all until syntax errors are fixed.
# They must be corrected in the code itself before execution.
