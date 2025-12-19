# Parquet Files
# pyarrow ---> Library
# 1. Read the .csv file as dataframe ----->

import pandas as pd
dfClaimInfo = pd.read_csv('claims.csv')

pd.set_option('display.max_columns',None)
pd.set_option('display.max_rows',None)
pd.set_option('display.width',None)
print(dfClaimInfo)

dfclaimInfoApproved = dfClaimInfo[dfClaimInfo['Claim_Status']=='Approved']
print(dfclaimInfoApproved)

print('*' * 120)

dfclaimInfoApproved.to_csv(path_or_buf='ApprovedClaimsInfo.csv')
print(dfclaimInfoApproved)



#--->2 Dataframes ------> Join Operation 2 Dataframes ----> inner , left , right, full join, cross

# 1  ---> SQL server --- Df
# 2  ----> HDF  ------> Df
# 3  -----> Oracle  ------Df


# Read .csv file as DataFrame
dfPoliciesInfo = pd.read_csv(filepath_or_buffer='D:\\IntelliBI\\IntelliBI_Python\\BasicPython\\pythonProject\\AdvancedPython\\policies.csv')
pd.set_option('display.max_columns',None)
pd.set_option('display.max_rows',None)
pd.set_option('display.width',None)

# Read .parquet file as DataFrame
dfClaimInfo = pd.read_parquet('ClaimsData.parquet')
print(dfClaimInfo)






