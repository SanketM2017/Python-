
import pandas as pd

dfIndianCities = pd.read_csv('C:\\Users\\Indian-Cities.Csv')
pd.set_option('display.max_columns',None)
pd.set_option('display.max_rows',None)

pd.set_option('display.max_rows', 25)
print(dfIndianCities)
print(dfIndianCities.head(10))

print(dfIndianCities)

