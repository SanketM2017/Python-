# Tuple DataType

# 1. Tuple is Immutable datatype
# 2. Tuple will use to store the multiple values
# 3. Tuple will maintain the order of data
# 4. Tuple will store / hold the duplicate values
# 5. Tuple can store the different datatype values (heterogeneous Data)
# 6. Tuple can be defined using '()'
# 7. Empty Tuple can be defined using t=() and Tuple function
# 8. We can access (iterate) the Tuple element using it index value.

#t =(101, 102,103,104,105,106)
#print(t)
#print(type(t))

#t =(101, 102,103,104,105,106,101,101, 'Priyanka patil', 4.36432)
#print(t)
#print(type(t))




#t =( 'Mumbai',342.8499,677.46476,'Pune',5885.47,5885,'Pune',5885.47,5885 )
#print(t)
#print(type(t))

t1 = 'Mumbai', 342.8499, 677.46476, 'Pune', 5885.47, 5885,'Pune',5885.47,5885
print(t1[-3])
#print(type(t1))
print(t1.count('Pune'))

#print(t1.index(5885.47))

for tval in t1:
    print(tval)
print('#######################')
print(tval)

tCityInfo = (('Mumbai', 342.8499, 677.46476),('Pune',5885.47,5885))

print(tCityInfo)


tCityInfo = (['Mumbai', 342.8499, 677.46476],['Pune',5885.47,5885])

print(tCityInfo)
