# Number Of Lines?
# Number Of Words?
# Number Of Characters?
# Number Of Spaces ?


# f = open("SampleFile20251002.txt", 'r')
# lines = words = chars = spaces = 0
# for line in f:
#     print(line.strip())
#     lines += 1  # line = line +1
#     chars += len(line)
#     words += len(line.split())
#     spaces += line.count(' ')
#
# print(f"Number of lines: {lines}")
# print(f"Number of words: {words}")
# print(f"Number of characters: {chars}")
# print(f"Number of spaces: {spaces}")
# print('File Write Operation Successful!')

# s = 'Hope you all are doing the practice on Python Programming.'
#print('Chars:',len(s)) # 58
#
# print(s.split()) # List
# print('Words:',len(s.split()) )# List 10
#
# print('space:',s.count(' '))#
#
# Hello Everyone!
# Good Morning
# How are you doing ?
# Hope you all are doing the practice on Python Programming.

""""
f = open('SampleFile20251002.txt', 'r')
lcount=0
charcount=0
space=0
word=0
for line in f: print(line.strip())
lcount +=1
charcount+=len(line)
space+=line.count(' ')
word+=line.split()
print(lcount)
print(charcount)
print(space)
print(word)
print('File Write Operation Successful!')

"""

f = open('SampleFile20251001', 'r')
lcount=0
charcount=0
space=0
word=0
for line in f:
    print(line.strip())
    lcount +=1
    charcount+=len(line)
    space+=line.count(' ')
    word+=line.split()
print(lcount)
print(charcount)
print(space)
print(word)
print('File Write Operation Successful!')

