#listofCities = ['Pune', 'Mumbai','Delhi', 'JamNagar', 'Shrinagar','Pune','Nashik','Bhopal','Nagpur','Goa','Kochi']
#print(listofCities)

 #Create copy or clone or backup of List
 #Copy pop, remove

# listOfEmployeInfo =[1001,'Priyanka Patil',35980.50,'12-Sep-2025',1002,'Amit Kumar',98789.50,'15-Sep-2025',1001]
#
# print('Before Copy')
# print('listOfEmployeInfo:',listOfEmployeInfo)
# print('id(listOfEmployeInfo):',id(listOfEmployeInfo))
#
#
# # Create copy or clone or backup of List
#
#
# lOfEmp = listOfEmployeInfo
#
#
# print('After Copy with Assignment Operator (=) : -------------------------------->')
# print('listOfEmployeInfo:',listOfEmployeInfo)
# print('id(listOfEmployeInfo):',id(listOfEmployeInfo))
#
# print('lOfEmp:',lOfEmp)
# print('id(lOfEmp):',id(lOfEmp))
#
#
# lOfEmp.append('999999')
#
# print('After Change in List ------------------------------------------------------>')
#
#
#
# print('listOfEmployeInfo:',listOfEmployeInfo)
# print('id(listOfEmployeInfo):',id(listOfEmployeInfo))
#
# print('lOfEmp:',lOfEmp)
# print('id(lOfEmp):',id(lOfEmp))
# # copy , pop , remove

#
# print('------------------------------------------------------------------------>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')
#
#
# listOfEmployeInfo =[1001,'Priyanka Patil',35980.50,'12-Sep-2025',1002,'Amit Kumar',98789.50,'15-Sep-2025',1001]
#
# print('Before Copy')
# print('listOfEmployeInfo:',listOfEmployeInfo)
# print('id(listOfEmployeInfo):',id(listOfEmployeInfo))
#
#
# # Create copy or clone or backup of List
#
#
# lOfEmp = listOfEmployeInfo.copy()
#
#
# print('After Copy with copy Method : -------------------------------->')
# print('listOfEmployeInfo:',listOfEmployeInfo)
# print('id(listOfEmployeInfo):',id(listOfEmployeInfo))
#
# print('lOfEmp:',lOfEmp)
# print('id(lOfEmp):',id(lOfEmp))
#
#
# lOfEmp.append('999999')
#
# print('After Change in List ------------------------------------------------------>')
#
#
#
# print('listOfEmployeInfo:',listOfEmployeInfo)
# print('id(listOfEmployeInfo):',id(listOfEmployeInfo))
#
# print('lOfEmp:',lOfEmp)
# print('id(lOfEmp):',id(lOfEmp))
# copy , pop , remove


# listOfEmployeInfo = [1001, 'Priyanka Patil', 35980.50, '12-Sep-2025', 1002, 'Amit Kumar', 98789.50, '15-Sep-2025', 1001]
#
# print('Before Pop')
# print('listOfEmployeInfo--->',listOfEmployeInfo)
#
#
# listOfEmployeInfo.pop(3) #Remove index Value
# #listOfEmployeInfo.pop(30889) #IndexError: pop index out of range
#
# print('After Pop')
# print('listOfEmployeInfo--->',listOfEmployeInfo)

#listOfEmployeInfo = [1001, 'Priyanka Patil', 35980.50, '12-Sep-2025', 1002, 'Amit Kumar', 98789.50, '15-Sep-2025', 1001]

#print('Before remove')
#print('listOfEmployeInfo--->',listOfEmployeInfo)


#listOfEmployeInfo.remove('Amit Kumar') #Remove Value
#listOfEmployeInfo.remove(874579) #ValueError: list.remove(x): x not in list

#print('After Remove')
#print('listOfEmployeInfo--->',listOfEmployeInfo)

#print('Priyanka Patil' in listOfEmployeInfo)


# set- -----> remove & discard

# enumerate
# zip


#-------------------------------------------------------------------------------------------------->
# Hotel management Program

# Enter Number of Guests: 2
# Guest-2 Name:
# Guest-2 Aadhar Number:
# Guest-2 Age:
# Guest-2 Room Type: (Single, Double, Suite, Duplex)


#dictGuestDetails = {
                   # 'Guest-1': {'GuestName':'Priya Patil','Aadhar Num': 838388, 'GuestAge': 23, 'RoomType':'Single','Guest Category' : 'Silver'},
                    #'Guest-2': {'GuestName':'Priti Patil','Aadhar Num': 6767, 'GuestAge': 20, 'RoomType':'Double'}
                   # }

# Room Type --> Single
# Guest Category = Silver
#
# Room Type --> Double
# Guest Category = Golden
#
# Room Type --> duplex, Suite
# Guest Category = Platinum



# Hotel management Program

# Enter Number of Guests: 2
# Guest-2 Name:
# Guest-2 Aadhar Number:
# Guest-2 Age:
# Guest-2 Room Type: (Single, Double, Suite, Duplex)


#dictGuestDetails = {
                 #   'Guest-1': {'GuestName':'Priya Patil','Aadhar Num': 838388, 'GuestAge': 23, 'RoomType':'Single','Guest Category' : 'Silver'},
                   # 'Guest-2': {'GuestName':'Priti Patil','Aadhar Num': 6767, 'GuestAge': 20, 'RoomType':'Double'}
                   # }

# Room Type --> Single
# Guest Category = Silver
#
# Room Type --> Double
# Guest Category = Golden
#
# Room Type --> duplex, Suite
# Guest Category = Platinum






###Enumerate List###

#The basic syntax is  enumerate(sequence, start=0)
 #The start parameter is optional.If the start parameter is set to one, counting will start from one instead of zero

#Fruit = ["Apple","Berry", "Mango"]
#for i,j in enumerate(Fruit):
 #   print(i,j)


#Enumerating a Tuple
""""
fruits = [(15,"Fifteen"), (12,"Twelve"), (19,"Nineteen")]
for i,j in enumerate(fruits):
    print(i,j)


# create a sequence
browsers = ['Chrome','Firefox','Opera','Vivaldi']
# create an enumeratable and convert to list
x = list(enumerate(browsers))
print(x)
"""

listOfEmployeInfo = [1001, 'Priyanka Patil', 35980.50, '12-Sep-2025', 1002, 'Amit Kumar', 98789.50, '15-Sep-2025', 1001]

listEmplId = [101,102,103]
listEmploeeName = ['Mahesh','kirti','Kavya']
listEmploySalary = [746653.45,237653.30,266553.20,987663.60]
listofEmpGen = ['M','F','F']


#Zip: Dataframe Convert that time we want to Use

listOfEmployeInfo = zip(listEmplId,listEmploeeName,listEmploySalary,listofEmpGen)
print(list(listOfEmployeInfo))

for  i in zip(listEmplId,listEmploeeName,listEmploySalary,listofEmpGen):
    print(i)












