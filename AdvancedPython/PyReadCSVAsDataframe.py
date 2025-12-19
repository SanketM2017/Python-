

import pandas as pd

dfIndianCities = pd.read_csv('C:\\Users\\Indian-Cities.Csv')
#dfIndianCities = pd.read_csv('IndianCities.csv')
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
#print(dfIndianCities)

#print(help(pd.read_csv))

#Select DISTINCT State from INDIANCITES
#print(dfIndianCities[['City','Population']])

#SELECT city from dataframe
print(dfIndianCities[['City']])

