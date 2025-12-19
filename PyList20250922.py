
# List DataType

# 1. List is Mutable datatype
# 2. List will use to store the multiple values
# 3. List will maintain the order of data
# 4. List will store / hold the duplicate values
# 5. List can store the different datatype values (heterogeneous Data)
# 6. List can be defined using '[]'
# 7. Empty list can be defined using l=[] and list function
# 8. We can access (iterate) the list element using it index value.

#ListisDepartmentId = [101,102,103,104,105,106,107,108,109,110,110,108,110,110]
#print(ListisDepartmentId)
#print(type(ListisDepartmentId))

#listofEmployeeInfo = [1001,'Priyanka Patil',35980.50,'12-Sep-2025',1002,'Amit Kumar',98789.50,'15-Sep-2025']
#print(listofEmployeeInfo)
"""
listOfEmployeDetails =[
                        [1001,'Priyanka Patil',35980.50,'12-Sep-2025'],
                         [1002,'Amit Kumar',98789.50,'15-Sep-2025'],
                         [1003,'Priti Patil',10789.50,'13-Sep-2025'],
                      [1003,'Priti Patil',10789.50,'13-Sep-2025']
]
print(listOfEmployeDetails)

#---->Execute the Queries as Dataframe ----- Convert it into list

Result = []
l1 =[1,2,3]
l2 =[10,20,30,40]
Result = l1 + l2
print(Result)
print(type(Result))

########################################

listOfEmployeInfo = [1001, 'Priyanka Patil', 35980.50, '12-Sep-2025', 1002, 'Amit Kumar', 98789.50, '15-Sep-2025']
print(listOfEmployeInfo)

print((listOfEmployeInfo[1]))
print((listOfEmployeInfo[0]))
print((listOfEmployeInfo[2]))
print(listOfEmployeInfo[-4])
print(listOfEmployeInfo[4])


listOfEmployeInfo = [
                        [1001,'Priyanka Patil',35980.50,'12-Sep-2025'],
                         [1002,'Amit Kumar',98789.50,'15-Sep-2025'],
                         [1003,'Priti Patil',10789.50,'13-Sep-2025'],
                         [1003,'Priti Patil',10789.50,'13-Sep-2025']
]

#print(listOfEmployeInfo)
#print(listOfEmployeInfo[0][1])
#print(listOfEmployeInfo[-4])
"""
#listOfEmployeInfo =[1001,'Priyanka patil',35980.50,'12-Sep-2025',1002,'Amit Kumar',98789.50,'15-Sep-2025',1001]
#print(listOfEmployeInfo)

#print((listOfEmployeInfo.count(1001)))
#print((listOfEmployeInfo.index(1002)))

#add & append

listOfDepartmentId=[101,102,103,104,105,106,107,108,109,110,110,108,110,110]
print(listOfDepartmentId)
listOfDepartmentId.sort(reverse=True)
print(listOfDepartmentId)

listOfDepartmentId.insert(4,9999)
print(listOfDepartmentId)
listOfDepartmentId.clear()


print(listOfDepartmentId)

#for list in listOfEmployeInfo:
#    print(list)

l1 =[1,2,3]
l2=[10,20,30,40]
print('l1=',l1)
print('l2=',l2)
l1.extend(l2)
print('l1=',l1)
print('l2=',l2)

