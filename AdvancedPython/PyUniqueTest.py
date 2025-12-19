import pandas as pd

# Cust = [(101,'A'),(101,'A')]

# dfCust = pd.DataFrame(data=Cust)
# print(dfCust)
# print(dfCust.nunique())

# # Create a Pandas Series with duplicate values
listOfFruits= ['apple', 'banana', 'apple', 'orange', 'banana', 'grape','banana', 'grape','banana', 'grape']
NameOfS='FruitNames'
s = pd.Series(listOfFruits)
print('s:',s)

print('*' * 100)
#
s1 = s.unique()
# print(type(s1), type(s1))

s2=pd.Series(s1)
print('Type of S2:',type(s2))
print('S2:',s2)