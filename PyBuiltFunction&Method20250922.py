


# Python BuildIn Function
# https://docs.python.org/3/library/index.html
#https://docs.python.org/3/library/functions.html

#https://www.w3schools.com/python/python_ref_functions.asp

#import builtins
#print(dir(builtins))

#Function


#Methond

s='Python is easy to learn!'

#print('Hello')

# s1=reversed(s)
# for i in s1:
#     print(i)

# Methods

#print(help(str))

#Methods
s = 'PYTHON  is easy to learn!'

#print(type(s))

#print(help(str.find))

#print(help(str))



# String Methods
#
# capitalize()	Converts the first character to upper case
print("hello world".capitalize())

# casefold()	Converts string into lower case
print(s.casefold())

# center()	Returns a centered string
print("hi".center(10,"-"))

# count()	Returns the number of times a specified value occurs in a string
print(s.count("a"))

# encode()	Returns an encoded version of the string
print(s.encode())

# endswith()	Returns true if the string ends with the specified value
print(s.endswith("arn!"))

# expandtabs()	Sets the tab size of the string
print(s.expandtabs(6))

# find()	Searches the string for a specified value and returns the position of where it was found
print(s.find("arn!"))

# format()	Formats specified values in a string
print(s.format())

# format_map()	Formats specified values from a dictionary in a string
person = {"name": "Sam", "age": 25}
print("Name: {name}, Age: {age}".format_map(person))

# index()	Searches the string for a specified value and returns the position of where it was found
print("Bannana".index("na"))

# isalnum()	Returns True if all characters in the string are alphanumeric
print("abc123".isalnum())

# isalpha()	Returns True if all characters in the string are in the alphabet
print("abc".isalpha())

# isascii()	Returns True if all characters in the string are ascii characters
print("abc123".isascii())

# isdecimal()	Returns True if all characters in the string are decimals
print("123".isdecimal())

# isdigit()	Returns True if all characters in the string are digits
print("123".isdigit())

# isidentifier()	Returns True if the string is an identifier
print("var1".isidentifier())

# islower()	Returns True if all characters in the string are lower case
print("hello".islower())

# isnumeric()	Returns True if all characters in the string are numeric
print("½".isnumeric())

# isprintable()	Returns True if all characters in the string are printable
print("Hello!".isprintable())

# isspace()	Returns True if all characters in the string are whitespaces
print("     ".isspace())

# istitle()	Returns True if the string follows the rules of a title
print("Hello World".istitle())

# isupper()	Returns True if all characters in the string are upper case
print("HELLO".isupper())

# join()	Converts the elements of an iterable into a string
print("-".join(["a", "b", "c"]))

# ljust()	Returns a left justified version of the string
print("hi".ljust(10, "*"))

# lower()	Converts a string into lower case
print("HELLO".lower())

# lstrip()	Returns a left trim version of the string
print("   hello".lstrip())

# maketrans()	Returns a translation table to be used in translations
trans = str.maketrans("abc", "123")
print("abc".translate(trans))

# partition()	Returns a tuple where the string is parted into three parts
print("hello world".partition(" "))

# replace()	Returns a string where a specified value is replaced with a specified value
print("banana".replace("a", "o"))

# rfind()	Searches the string for a specified value and returns the last position of where it was found
print("banana".rfind("na"))

# rindex()	Searches the string for a specified value and returns the last position of where it was found
print("Banana".rindex("na"))

# rjust()	Returns a right justified version of the string
print("hi".rjust(10, "-"))

# rpartition()	Returns a tuple where the string is parted into three parts
print("hello world".rpartition(" "))

# rsplit()	Splits the string at the specified separator, and returns a list
print("hello   ".rstrip())

# rstrip()	Returns a right trim version of the string
print("a,b,c".rsplit(","))

# split()	Splits the string at the specified separator, and returns a list
print("a b c".split())

# splitlines()	Splits the string at line breaks and returns a list
print("a\nb\nc".splitlines())

# startswith()	Returns true if the string starts with the specified value
print("python.txt".startswith("py"))

# strip()	Returns a trimmed version of the string
print("hello   ".rsplit(","))

# swapcase()	Swaps cases, lower case becomes upper case and vice versa
print("Hello".swapcase())

# title()	Converts the first character of each word to upper case
print(s.title())

# translate()	Returns a translated string

# upper()	Converts a string into upper case
print("hello".upper())

# zfill()	Fills the string with a specified number of 0 values at the beginning
print("42".zfill(5))


s = 'Python Is Easy to learn! and Easy to understand!'

#print(s)
#print(s.capitalize())

#print(s.center(30,'*'))  # lpad , rpad

# print(s.count('a'))
#
# print(help(int))

#print(s.find('Isdfajkdf'))  # Return -1

#print(s.index('Isadfasdf')) # Error


#
# print(s.lower())
#
#
# print(s.replace('Easy','Very Easy'))
#
# print(help(str.split))


#lOfs = s.split()
#print(lOfs)
#print(type(lOfs))
# print(s.split())
# Check for multiple separator
# strCity='Pune#Mumbai#Delhi#JamNagar#Shrinagar'
#
# listOfCities = strCity.split('#')
#
# print(listOfCities)


listOfCities= ['Pune', 'Mumbai', 'Delhi', 'JamNagar', 'Shrinagar']


#s=' _ '.join(listOfCities)
#print(s)


#Nitin  ----> find (i) ----> Left to Right
#rfind -----> Right to Left














