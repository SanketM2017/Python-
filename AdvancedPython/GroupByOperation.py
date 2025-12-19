
import pandas as pd

dfClaimInfo = pd.read_csv('ClaimInfo.csv')
# print(dfClaimInfo)

pd.set_option('display.max_columns',None) # 8
pd.set_option('display.max_rows',None)
#pd.set_option('display.max_colwidth',None)
pd.set_option('display.width',None)
print(dfClaimInfo)


# sum, max, min, size, mean, first,last, sdt,
# dfPolicyAGGInfo = dfClaimInfo.groupby(by='Policy_Type').aggregate(SumOfPremiumAmt= ('Premium_Amount','sum'))
# print(dfPolicyAGGInfo)

# dfPolicyAggInfo = dfClaimInfo.groupby(by='Policy_Type').aggregate(SumOfPremiumAmt= ('Premium_Amount','sum'),
#                                                                   CntOfPremiumAmt= ('Premium_Amount','size')
#                                                                   )

# select Policy_Type','Claim_Status',sum(premium_amount) as SumOfPremiumAmt,count(Premium_Amount) asCntOfPremiumAmt
# from tablename
# group by Policy_Type','Claim_Status';

dfPolicyAggInfo = dfClaimInfo.groupby(by=['Policy_Type','Claim_Status']).aggregate( SumOfPremiumAmt= ('Premium_Amount','sum'),
                                                                                    CntOfPremiumAmt= ('Premium_Amount','size')

                                                                                   )
#Having
print(dfPolicyAggInfo[dfPolicyAggInfo['SumOfPremiumAmt']> 100000])

