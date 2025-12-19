from operator import truediv

import pandas as pd

dfIndianCities = pd.read_csv('C:\\Users\\Sanket\\Documents\\SQL Server Management Studio 21\\Intellbi\\TSQL\\Python\\Pandas_File\\Indian-Cities.csv')
# pd.set_option('display.max_columns',None)
# pd.set_option('display.max_rows',None)
# print(dfIndianCities)

# print('Info dfIndianCities',dfIndianCities.info())

# describe(): describe
#print('Info dfIndianCities',dfIndianCities.describe())

#Top n number:
# print('*' * 100)
# print(dfIndianCities.tail(10))
# print(dfIndianCities.head(10))


# #SELECT DISTINCT * FROM TABLE_NAME
#The drop_duplicates() method in pandas is used to remove duplicate rows from a DataFrame.

# df=dfIndianCities.drop_duplicates()
# print(dfIndianCities)

# Delete:
# dfIndianCities.drop_duplicates()(inplace=True)
# print(dfIndianCities)
#
# dfIndianCities.drop()

print('*' * 100)

# Add New column into Dataframe
# If Column Name is existing then its updating values of column else its add the new column.
#dfIndianCities['IsActive'] = 'Yes'
# dfIndianCities['IsAActive'] = 'YYes'
# dfIndianCities['Population'] = 1
#print(dfIndianCities)


# dfIndianCities.drop_duplicates(subset=['State','City'], inplace=True)
# print(dfIndianCities)
# dfIndianCities.drop_duplicates(subset=['State','City'] ,inplace=True)

# print(dfIndianCities)
# print(dfIndianCities[dfIndianCities['State'] == 'Kerala'])
# print(dfIndianCities.drop_duplicates(inplace=True,ignore_index=True))


# axis = 0 ---> rows
# axis = 1 ---> columns

# dfIndianCities.drop(axis=1,labels='IsActive',inplace=True)
# print('*' * 100)
# print(dfIndianCities)

# dfIndianCities.drop(axis=0,labels=[0,1,3,5,2],inplace=True)
# print('*' * 100)
# print(dfIndianCities)

# dfIndianCities.drop(axis=0,labels=range(0,11),inplace=True)
# print('*' * 100)
# print(dfIndianCities)

# dfIndianCities.drop(axis=0,labels=range(0,11),inplace=True,)
# print(dfIndianCities)

# print('*' * 100)
# # print(dfIndianCities[dfIndianCities['State']!='Maharashtra'])

# dfIndianCities = dfIndianCities[dfIndianCities['State']!='Maharashtra']
# print(dfIndianCities)

# dfIndianCities.to_csv(path_or_buf = 'CitiesWithoutMH.csv',sep='|',index=False)
# print(dfIndianCities.columns)

#print(dfIndianCities.index)
#dfIndianCities.unique()

# cust = [(101,'A'),(101,'A')]

# dfCust=pd.DataFrame(data=cust)
# print(dfCust.nunique())

# dfIndianCities.rename

# del dfIndianCities

#If We Want to delete the Specific Column then below Syntax
# dfIndianCities.drop(axis='columns',labels='IsActive',inplace=True)
# print('*' * 100)
# print(dfIndianCities)


