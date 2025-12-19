# Dictionary DataType

# 1. Dictionary is Mutable datatype
# 2. Dictionary will use to store the key and value pair data
# 3. Dictionary will maintain the order of data
# 4. Dictionary will not allow us to store the duplicate key, but We can have duplicate value
# 5. Dictionary can store the different datatype values (heterogeneous Data)
# 6. Dictionary can be defined using '{}'
# 7. Empty Dictionary can be defined using l={} and dict function
# 8. We can access (iterate) the Dictionary element using it key.

#dictCustRec = {'CustId': 1001, 'CustName': 'Hema Ransingh', 'CustCity': 'Pune', 'CustTotalPurchaseVal': 567890.70}
#print("Before")
#print(dictCustRec)

#print(type(dictCustRec))

#print(dictCustRec['CustId'])
#print(dictCustRec['CustName'])
#print(dictCustRec['CustCity'])
#print(dictCustRec['CustTotalPurchaseVal'])

# If the key is present then it will update the value and if key is not present then it will add the new key value pair.

#dictCustRec['CustCity']='Mumbai'
# dictCustRec['CustGender']='Female'
# print('After Update')
# print(dictCustRec)


#print(dictCustRec.keys())
#print(type(dictCustRec))

#print(dictCustRec.values())

dictCustRec = {'Cust-1':{'CustId' : 1001, 'CustName' : 'Hema Ransingh','CustCity':'Pune', 'CustTotalPurchaseVal': 567890.70},
                'Cust-2':{'CustId' : 1002, 'CustName' : 'Priti Hande','CustCity':'Mumbai', 'CustTotalPurchaseVal': 997890.87}
               }
#print(dictCustRec) #['Cust-1','Cust-2']
#print(dictCustRec.keys())
#print(dictCustRec.values())

#cust_1 = {'CustId' : 1001, 'CustName' : 'Hema Ransingh','CustCity':'Pune', 'CustTotalPurchaseVal': 567890.70}
#cust_2 = {'CustId' : 1002, 'CustName' : 'Priti Hande','CustCity':'Mumbai', 'CustTotalPurchaseVal': 997890.87}

#print(cust_1)
#print(cust_2)

dictCustRec = {'CustId' : 1001, 'CustName' : 'Hema Ransingh','CustCity':'Pune', 'CustTotalPurchaseVal': 567890.70}
print(dictCustRec.items())

