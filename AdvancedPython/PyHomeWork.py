import pandas as pd

l=[(1,'shubham',10000),
   (2,'damini',10000)
   ,(3,'shubham',10000)]
lcolumns = ['id','name','sal']

df = pd.DataFrame(data = l, columns = lcolumns)
# print(df)

# 2. Insert the row at the end of dataframe
# df.loc[len(df)] = (3,'shubham',30000)
# print(df)

# 3. Update the Value Based Condition ---- > MH Population increase by 10%
# df.loc[df['name'] == 'shubham','sal'] = df['sal'] + df['sal']*0.1
# print(df)


l=[(1,'shubham',10000),
   (2,'damini',10000)
   ,(3,'shubham',10000)]
lcolumns = ['id','name','sal']

df = pd.DataFrame(data = l, columns = lcolumns)
print(df)

# 2. Insert the row at the end of dataframe
# df.loc[len(df)] = (3,'shubham',30000)
# print(df)

# 3. Update the Value Based Condition ---- > MH Population increase by 10%
# df.loc[df['name'] == 'shubham','sal'] = df['sal'] + df['sal']*0.1
# print(df)


# rename columns
# df = df.rename(columns={'id':'nid','name' : 'nname'})
# print(df)

# 5. Update DF multiple columns based on conditions
# df.loc[0:, ['name', 'sal']] = [100, 200]
# print(df)

# df.loc[df['name'] == 'shubham', 'sal'] = df['sal']*1.10
# print(df)


# 6. drop entire dataframe
# print(df)
# del(df)
# print(df)

# 7. Remove every record from the dataframe.
# df = df.drop(range(len(df)))
# df = df[0:0]
#
# print(df)
# 8 Rename Dataframe
# df1 = df
# del(df)
# print(df1)

# 9. Delete specific Rows based on condition.
# df = df[df['sal'] > 10000]
# df = df[df['name'] != 'shubham']
# print(df)

# df.drop(df[df['name'] == 'shubham'].index, inplace=True)
# print(df)



StMHCityPop = [
    ('MH', 'Pune', 6450404),
    ('MH', 'Mumbai', 89450404),
    ('MH', 'Nagpur', 49450404),
    ('MH', 'Nagpur', 49450404)
]

StCityPopCols = ['State', 'City', 'Population']
dfStMHCityPop = pd.DataFrame(data=StMHCityPop, columns=StCityPopCols)

StMPCityPop = [
    ('MP', 'Bhopal', 4450404),
    ('MP', 'Indore', 9450404)
]

dfStMPCityPop = pd.DataFrame(data=StMPCityPop, columns=StCityPopCols)

# ✅ Find intersection (common rows)
df_intersect = pd.merge(dfStMHCityPop, dfStMPCityPop, On=('City'), how='inner',indicator=True)

print(df_intersect)
