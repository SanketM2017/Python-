

# 1. Given the expression a < b == c < d, what is happening here? Explain with an example.
# a. a, b, c, d = 1, 2, 2, 3
# b. print (a < b == c < d) # Test this code

# 2. Write a Python expression using the ternary operator to find the maximum of three
# variables, a, b, and c.





# 3. How do you convert a string to a list and a list to a string in Python?
# a. ['h', 'e', 'l', 'l', 'o']
# b. Hello
# a =['h','e','l','l','o']
# c = ''.join(a)
# print(c)
# print(type(c))

# 4. You have a list containing different data types: [1, "two", 3.0, [4,5], {"five": 5}, (6,)].
# Write a Python function that processes this list and outputs
# a. L=[12,’Python’,90.56,78,34,’Is’,65.90,’Easy’]
# b. The sum of all integers and floats.
# c. The concatenation of all strings.
# d. The total number of elements in all sequences (lists, tuples, dictionaries).

# def process_list(input_list):
#     l = [12, 'python', 90.56, 78, 34, 'is', 65.90, 'easy']
#     return l
# input_list = [1, "two", 3.0, [4, 5], {"five": 5}, (6,)]
# output_list = process_list(input_list)
# print(output_list)

# 5. Write a Python code to calculate the factorial of a number using a while loop
# num = int(input("enter a number: "))
# fac = 1
# i = 1
# while i <= num:
# 	fac = fac * i
# 	i = i + 1
# print("factorial of ", num, " is ", fac)

# 6. Write a Python code that processes a list of strings and ignores any empty strings
# or strings with only whitespace using the continue statement.
# a. ["hello", " ", "", "world", " ", "python"]
# b. Output= Hello, World, python
# a=["hello", " ", "", "world", " ", "python"]
#
# print("Output =", end=" ")
#
# for word in a:
#     # Skip empty strings or strings with only whitespace
#     if word.strip() == "":
#         continue
#     print(word.capitalize(), end=", ")

# 7. Write a Python program that keeps asking the user for a positive integer. If the user
# enters a negative number or zero, it should continue asking until a valid number is
# provided.


# while (True):
#     a = int(input("Please enter a number: "))
#
#     # Check if number is zero or negative
#     if a <= 0:
#         print("Please provide a positive number:", a)
#         continue
#     else:
#         print(" positive number:", a)
#         break   # exit the loop when a positive number is entered


# 8. Write a program to check whether the entered number is prime or not?

# 9. Write a python code using a for loop and break to find the first non-repeating
# character in a string.
# a. Input=people
# b. Output=o

#s = 'People'
# a = ''
# for i in Input:
#     c = 0
#     for j in Input:
#         if i == j:
#             c += 1
#             if c == 1:
#                 a = i
#                 break
#          print('OCCured with ', a)

# def a(s):
#     for ch in s:
#         if s.count(ch) == 2:
#             print(ch)
#             break
# a("people")

# 10. Write a Python code to validate a password based on specific criteria: it must be
# at least 8 characters long, contain at least one uppercase letter, one lowercase letter,
# and one digit. Use a for loop and if-elif conditions to implement the validation.
# password = input("Enter password: ")
#
# upper = False
# lower = False
# digit = False
#
# if len(password) < 8:
#     print("Password must contain at least 8 characters")
# else:
#     for i in password:
#         if i.isupper():
#             upper = True
#         elif i.islower():
#             lower = True
#         elif i.isdigit():
#             digit = True
#
#     if upper and lower and digit:
#         print("Your password is valid")
#     else:
#         print("Your password is invalid")
#         if not upper:
#             print("Your password does not contain an uppercase letter")
#         if not lower:
#             print("Your password does not contain a lowercase letter")
#         if not digit:
#             print("Your password does not contain a digit")




# 11. Write a python program to search for a specific word in a list of strings. Use a for
# loop with break to exit early once the word is found.
# a. 1.Fruit_list = ["apple", "banana", "cherry", "date", "fig"]
# b. input word="cherry"
# c. Output: Found 'cherry' in the Fruit Bucket!
# d. Input word "grapes"
# e. Output: 'grapes' not found in the fruit bucket try another fruit.
# Fruit_list = ["apple", "banana", "cherry", "date", "fig"]
# word = input("Enter a word: ").lower()
# found = False
# for fruit in Fruit_list:
#     if fruit == word:
#         print('Found in Fruit Bucket')
#         found = True
#         break
# if not found:
#         print('Not Found')



# 12. Take a string input from the user and print the string in reverse order using the
# following methods:
# a. Using a for loop.
# b. Using a while loop.
# c. Using string slicing.
# d. Use reverse method Input: hello
# e. Output: olleh
# string = input('ENter the String: ')
# rev = ''
# for ch in string:
#     rev = ch + rev
#     print("a) Using for loop:", rev)

# b. Using a while loop
# string = input("Enter a string: ")
# Reverse = ""
# i = len(string) - 1
# while i >= 0:
#     Reverse += string[i]
#     i -= 1
# print('Reversed String:', Reverse)

# c. Using string slicing.
# string = input("Enter a string:")
# Reverse = string[::-1]
# print('Reversed String:',Reverse)

# d. Use reverse method Input: hello
# e. Output: olleh
# string = input('Enter the string')
# reev_list = list(string)
# reev_list.reverse()
# ReverseList = ''.join(reev_list)
# print(ReverseList)


# 13. Take a username and password as input from the user. The username should be
# compared in a case-insensitive manner, while the password should be compared in a
# case-sensitive manner. The provided username and password should match the
# following:
# a. Username: admin
# b. Password: Admin@1234
# username = "admin"
# password = "Admin@1234"
# username = input("Enter a Username: ")
# password=input("Enter a Password: ")
# if username.lower() == username.lower() and password == password:
#     print("Login successful! Welcome,", username)
# else:
#     print("Invalid username or password. Please try again.")


# Print a welcome message if the username and password match otherwise give 3
# attempts to the user to provide the username and passwords.

# 14. Given a string containing both alphabetic characters and numeric digits, convert
# the string into a sorted sequence with alphabetic characters followed by numeric
# digits. The characters should be sorted in alphabetical order, and the digits should be
# sorted in numerical order. Example:
# a. Input: Al249ntxrt7879
# b. Output: Alnorttx2477899
# string = input('Enter the string')
# letter=[]
# Digit=[]
# for ch in string:
#     if ch.istitle():
#         letter.append(ch)
#     elif ch.isdigit():
#             Digit.append(ch)
# letter.sort(key=str.lower)
# Digit.sort()
# sorted_list = ''.join(letter)+''.join(Digit)
# print(sorted_list)




# 15. Write a python program to check if a given string is a palindrome. A string is
# considered a palindrome if it reads the same backward as forward, ignoring spaces,
# punctuation, and case sensitivity.
# a. Input: "racecar"
# string = input("Enter a String: ")
#
# Clear = ""
# for ch in string:
#     if ch.isalnum():      # only letters and digits
#         Clear += ch.lower()
#
# if Clear == Clear[::-1]:
#     print(' is a palindrome ')
# else:
#     print(' is not a palindrome ')

# 16. Write a program to check if a given year is a leap year or not. Logic:
# a. If a year is not divisible by 4, it's not a leap year.
# b. If a year is divisible by 4 and not divisible by 100, it’s a leap year.
# c. If a year is divisible by 4 and 100 then it should be divisible by 400 to be a leap
# year.
# year = int(input("Enter a Year:   "))
# if year % 4 != 0:
#     print(year, "is not a leap year.")
# elif year % 100 != 0:
#     print(year, "is a leap year.")
# elif year % 400 == 0:
#     print(year, "is a leap year.")
# else:
#     print(year, "is not a leap year.")

# 17. Write a program to find the highest frequency letter in a string passed as input?
# a. Input = Pratibha Pawar
# b. Output = a Occurred 4 times
# text = input("Enter a string: ")
# text = text.replace(" ", "").lower()
#
# F = {}
#
# for char in text:
#     F[char] = F.get(char, 0) + 1
#
#
# max_char = max(F, key=F.get)
# max_count = F[max_char]
#
# print("Maximum Character Count is: ")

# 18. Write a python code that takes in a string and returns the string with all the
# vowels removed.
# a. 1.Input=Hari
# b. Output=Hr
# text = input("Enter a string: ")
#
# vowels = "aeiouAEIOU"
# result = ""
#
# for char in text:
#     if char not in vowels:
#         result += char
#
# print("String after removing vowels:", result)

# 19. Predict the output of the below slicing operation. s='Sachin Patil'
#  print('s[:]',s[:])#
#  print('s[::]',s[::])#
#  print('s[1:5]',s[1:5])
#  print('s[2:5]',s[2:5])#
#  print('s[1:]',s[1:])#
#  print('s[:3]',s[:3])#
#  print('s[:]',s[:])#
#  print('s[-5:-2]',s[-5:-2])#
#  print('s[-3:]',s[-3:])#
#  print('s[:-4]',s[:-4])#
#  print('s[-4:-1]',s[-4:-1])#
#  print('s[1:6:2]',s[1:6:2])#
#  print('s[::0]',s[::0])#
#  print('s[5:5]',s[5:5])#
#  print('s[3:2]',s[3:2])#
#  print('s[-3:-4]',s[-3:-4])#
#  print('s[:8:3]',s[:8:3])#
#  print('s[2:10:4]',s[2:10:4])#
#  print('s[-10:-2:3]',s[-10:-2:3])#
#  print('s[::3]',s[::3])#
#  print('s[::]',s[::])#
#  print('s[::-1]',s[::-1])#
#  print('s[0:]',s[0:])#
#  print('s[:len(s)]',s[:len(s)])#
# #  print('s[2:7:2]',s[2:7:2])#
# #  print('s[4:-1:1]',s[4:-1:1])#
# print('s[-10:-3:2]',s[-10:-3:2])#
#  print('s[1:8:3]',s[1:8:3])#
#  print('s[5:1:-1]',s[5:1:-1])#
#  print('s[-3:-8:-2]',s[-3:-8:-2])#
#  print('s[10:2:-3]',s[10:2:-3])#
#  print('s[::-2]',s[::-2])#
#  print('s[::2]',s[::2])#
#  print('s[::-1]',s[::-1])#
#  print('s[-1:-6:-2]',s[-1:-6:-2])#
#  print('s[100:200]',s[100:200])
# #
#  print('s[-100:100]',s[-100:100]
# )#
#  print('s[5:100]',s[5:100])#
#  print('s[-100:5]',s[-100:5])#
#  print('s[1:-1]',s[1:-1])#
#  print('s[-3:3]',s[-3:3])#
#  print('s[2:-2]',s[2:-2])#
#  print('s[-5:5]',s[-5:5])#


# 20. Write a program to print the diamond like pattern below.
# *
# * * *
# * * * * *
# * * * * * * *
# * * * * *
# * * *
# *

# 21. Write a Python program to swap the first and last elements of a list or the
# first and last characters of a string. Handle cases where the input has only one
# element or character. List Input:
# a. Input: [1,2,3,4,5]
# b. Expected Output: [5, 2, 3, 4, 1]
# lst = [1,2,3,4,5]
# if len(lst)>1:
#     lst[0], lst[-1] = lst[-1], lst[0]
# print("Swapped List:", lst)

# 22. Fibonacci Number?
# n = int(input("Enter how many terms you want: "))
# a, b = 0, 1
# print("Fibonacci series:")
#
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b

# print("The last number in the series is:", a - b)
# 23. Anagram Number?
# str1 = input("Enter first value: ")
# str2 = input("Enter second value: ")
#
# if sorted(str1) == sorted(str2):
#     print("Anagram")
# else:
#     print("Not an Anagram")

# 24. Given a list, split it into two
# an odd number of elements, include the middle element in the first list.
# a. original_list = [1, 2, 3, 4, 5, 6, 7]
# b. Expected Output:
# i. lst_first_half = [1, 2, 3, 4]
# ii.lst_second_half =[5, 6, 7]
# original_list = [1, 2, 3, 4, 5, 6, 7]
#
# length = len(original_list)
# mid = (length + 1) // 2
#
# lst_first_half = original_list[:mid]
# lst_second_half = original_list[mid:]
#
# print("lst_first_half =", lst_first_half)
# print("lst_second_half =", lst_second_half)

# 25. Given a list, rotate (or shuffle) its elements by nth positions to the left. After the
# shift, elements that are moved out from the beginning of the list should appear at
# the end.
# a. Original_list = ['a', 'b', 'c', 'd', 'e']
# b. n = 2
# c. Expected Output - Shuffled_list = ['c', 'd', 'e', 'a', 'b']
# original_list = ['a', 'b', 'c', 'd', 'e']
# n = 2
# n = n % len(original_list)
# ShuffledList = original_list[n:] + original_list[:n]
#
# print("Original list:", original_list)
# print("Shuffled list:", ShuffledList)

# 26. Given a list, write a Python program to create two lists: one with unique values
# and another with duplicate values.
# a. Original_list = [1, 2, 3, 2, 4, 5, 1]
# b. Expected Output:
# i. unique_list = [3, 4, 5]
# ii. duplicate_list = [1, 2,2,1]
# Note: Use List comprehension.
# original_list = [1, 2, 3, 2, 4, 5, 1]

# unique_list = [x for x in original_list if original_list.count(x) == 1]
# duplicate_list = [x for x in original_list if original_list.count(x) > 1]
#
# print("Original List:", original_list)
# print("unique_list =", unique_list)
# print("duplicate_list =", duplicate_list)

# 27. Given a list, write a Python program to create two lists: one with unique values
# and another with duplicate values.
# a. Original_list = [1, 2, 3, 2, 4, 5, 1]
# b. Expected Output:
# i. unique_list = [3, 4, 5]
# ii. duplicate_list = [1, 2]
# original_list = [1, 2, 3, 2, 4, 5, 1]
#
# unique_list = [x for x in original_list if original_list.count(x) == 1]
# duplicate_list = list({x for x in original_list if original_list.count(x) > 1})
#
# print("Original List:", original_list)
# print("unique_list =", unique_list)
# print("duplicate_list =", duplicate_list)

# 28. Given a list of lists, write a Python program to flatten it into a single list
# containing all the elements of the nested lists.
# a. nested_list = [[1, 2], [3, 4], [5, 6]]
# b. Expected Output: [1, 2, 3, 4, 5, 6]
# nested_list = [[1, 2], [3, 4], [5, 6]]
#
# flattened_list = [item for sublist in nested_list for item in sublist]
# print("flattened_list =", flattened_list)
# print("Nested List:", nested_list)

# 29. You are developing a system to manage employee records where each
# employee's information is stored as a tuple with (employee_id, name, department,
# salary). Write a Python program to:
# a. Add a new employee record to the list of tuples.
# b. Remove an employee record by employee_id.
# c. Update the salary for a specific employee_id.
# d. Find and print the employee with the highest salary.
# employees = [(101, 'Alice', 'HR', 50000), (102, 'Bob', 'IT', 60000), (103,
# 'Charlie', 'Finance',70000)]
employees = [
    (101, 'Alice', 'HR', 50000),
    (102, 'Bob', 'IT', 60000),
    (103, 'Charlie', 'Finance', 70000)
]

# def add_employee(employee_list, employee_id, name, department, salary):
#     new_employee = (employee_id, name, department, salary)
#     employee_list.append(new_employee)
#     return employee_list
#
# employees = add_employee(employees, 103, "Charlie Brown", "Finance", 70000)

for emp in employees:
    print(emp)

 # Remove an employee record by employee_id

# def remove_employee(employee_list, employee_id):
#     updated_list = [emp for emp in employee_list if emp[0] != employee_id]
#     return updated_list
# employees = remove_employee(employees, 103)

# Update the salary for a specific employee_id
# def update_salary(employee_list, employee_id, new_salary):
#     updated_list = []
#     for emp in employee_list:
#         if emp[0] == employee_id:
#             updated_list.append((emp[0], emp[1], emp[2], new_salary))
#         else:
#             updated_list.append(emp)
#     return updated_list
#
# employees = update_salary(employees, 102, 68000)
# for emp in employees:
#     print(emp)

# Find and print the employee with the highest salary.
# def highest_salary_employee(employee_list):
#     # Use max with key to compare by salary (index 3)
#     return max(employee_list, key=lambda emp: emp[3])
#
# Highest_Salary= highest_salary_employee(employees)
#
# print("Employee with highest salary:")
# print(Highest_Salary)

# 30. You are given a list of tuples representing coordinates:
# coordinates = [(1, 2), (3, 4), (5, 6)]. Write a loop that unpacks the values in each
# tuple and prints them as x, y pairs with sum
# a. Expected Output
# i. x = 1, y = 2 - sm = 3
# ii. x = 3, y = 4 - sm = 7
# iii. x = 5, y = 6 - sm = 11
# coordinates = [(1, 2), (3, 4), (5, 6)]
# for x, y in coordinates:
#     sm = x + y
#     print(f"x = {x}, y = {y} - sm = {sm}")















