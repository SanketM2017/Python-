import pandas as pd

df1 = pd.DataFrame({'A': [1, 2, 3]}, index=['a', 'b', 'c']) # 'a', 'b', 'c' is the key
df2 = pd.DataFrame({'key_col': ['a', 'b', 'd'], 'B': [4, 5, 6]})

print(df1)
print(df2)

#df2 = df2.set_index('key_col')

result = df1.join(df2.set_index('key_col'))
print(result)

