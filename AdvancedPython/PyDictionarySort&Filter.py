
import pandas as pd


#1. Filtering a DataFrame Using a Dictionary

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 40],
        'City': ['Nagpur', 'Mumbai', 'Delhi', 'Nagpur']}
df = pd.DataFrame(data)

print(df)