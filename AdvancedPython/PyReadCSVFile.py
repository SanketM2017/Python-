import pandas as pd

a = pd.read_csv('C:\\Users\\Indian-Cities.Csv')
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
print(a)


