
s2={11,22,33,44,55}
s3={10,20,30,40,50}

#print('Before remove',s2)
#s2.remove(22)
#print(s2)

#print('Before Remove:',s2)
#s2.remove(222323) # KeyError: 222323
#print('After Remove:',s2)

print('Before Discard:',s2)
s2.discard(22)
print('After Discard:',s2)


#Error handling

s2={11,22,33,44,55}
print('Line:',1)
print('Line:',2)
print('Line:',3)
#prin('Line:',4)
#s2.remove(3434)
s2.discard(3434)
print('Line:',5)
print('Line:',6)
print('Line:',7)
print('Line:',8)


