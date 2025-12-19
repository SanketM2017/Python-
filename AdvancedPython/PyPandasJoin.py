
import pandas as pd
#import pyarrow

dfClaimInfo = pd.read_csv('claims.csv')
#dfPoliciesInfo = pd.read_csv('policies.csv')
pd.set_option('display.max_columns',None)
pd.set_option('display.max_rows',None)
pd.set_option('display.width',None)
print(dfClaimInfo)
#print(dfPoliciesInfo)

dfClaimInfo.to_parquet(path='ClaimsData.parquet',engine='pyarrow')

#dfPoliciesInfo = pd.read_parquet(path='ClaimsData.parquet',engine='pyarrow')

print('')
#print(dfPoliciesInfo)

#.txt , .csv,

# .parquet , .orc  ----> Big Data Storage and Use it
# -- Columnar Files
# Policy_ID -- [POL1001,POL1002,POL1003,POL1004]
# Policy_Type -- [Auto,Life,Auto,Life]
#
# Compresssion
# .csv   ----> 10 times size smaller of compress
# Retrival will be faster
# Apache  ---> parquet
# Azure, AWS, GCS  -->
# Python, Spark, Java, Other Programming
# AWS Athena  ---- > AWS Service
# Not in Human readable format.