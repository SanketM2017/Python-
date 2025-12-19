from collections.abc import MutableSet
# 1.Numeric
#     1.Float,
#     2.int,
#     3.complex
# 2. Text
#     1.String -- str

# Two Types of Datatypes
    #1.Mutable
    #2.Immutable

#a =10
#print('a=',a)
#print(a)
#print(type(a))

#print('harshal=',a)

#b = 2.330483
#print('b=',b)
#print(type(b))

#c = 'priyanka'
#print('c=',c)
#print(type(c))

# int, float,str,complex are the immutable datatypes

a =10
print('a =', a)
print(type(a))
print(id(a))

a=20
print("After the Changes!")
print('a =', a)
print(type(a))
print(id(a))

#List
l=[10]

# print('l =',l)
# print(type(l))
# print(id(l))
#
# l.append(20)
# print('After the change in value:')
#
# print('l =',l)
# print(type(l))
# print(id(l))


c = 'Priyanka'
print('c =',c)
print(type(c))

print(c.upper())

print('c =',c)
print(c.count('a'))

print(c.swapcase())
