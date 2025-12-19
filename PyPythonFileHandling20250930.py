

# Mode:
# r = Read Only  -- If File is not exists then it will through the FileNotFoundError
# w = Write Only  If File is not exists then it will create new file. And If File is existing then it override the data.
# rw = Read and Wrote Only,
# a = Append If File Exist then append, If File is not exists then it will create new file. And If File is existing then it will append the data.
# x = Exclusive

#print(help(open))

import os
print(os.getcwd())

#C:\Users\Sanket\Documents\SQL Server Management Studio 21\Intellbi\TSQL\Python\Sanket_Python_Practice

#f = open('SampleFile20251001.txt','w')
#fileData = 'Hope You are doing well.'
#f.write(fileData)

#print('File Write Operation Successful!')

#Append- Method in the FileHandling:-

#f = open('SampleFile20251001.txt','a')
#fileData = 'Hope You are doing well.'
#f.write(fileData)


#Read the Number of Character:
#f = open(r'SampleFile20251001.txt','r')
#fileContent = f.read()
#print(fileContent)
#print('File Write Operation Successful!')

# Read the file line by line
f = open(r'SampleFile20251001.txt','r')
for line in  f:
    print(line.strip())
    print('File Write Operation Successful!!')





