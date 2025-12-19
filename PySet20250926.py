# Set DataType
from typing import Union

# 1. Set is Mutable datatype
# 2. Set will use to store the multiple values
# 3. Set will not maintain the order of data
# 4. Set will not store / hold the duplicate values
# 5. Set can store the different datatype values (heterogeneous Data) but not mutable datatype values like list.
# 6. Set can be defined using '{}'
# 7. Empty Set can be defined using set() function
# 8. We can access (iterate) the Set element using it Loop.
# 9. Frozen set is Immutable version of Set. We can create frozen set using frozenset() method.



#s={101,102,108,113,108,104,110,103,120,140,106,140,130,120,120}
#print('s=',s)

#s= { 101, 102, 103, 104, 108, 110 }
#s= {101, 102, 103, 104, 106, 108, 140, 110, 113, 120}
#s= {130, 101, 102, 103, 104, 106, 108, 140, 110, 113, 120}

#s.add(155)
#s.add(170)
#s.add(165)

#s= {130, 101, 102, 103, 104, 165, 106, 170, 108, 140, 110, 113, 120, 155}
#s1={155,145,125}
#print("s=",s1)

#l = [5,7,9,10,4,7,9]
#print("l=",l)


#s3={(120,340,78),('Pune','Mumbai','Delhi'),('120L','130L'),'IntelliBI',120,90484884.8494}
#s3={(120,340,78),(120,340,78)}
#print(type(s3))
#print(s3)


#SET OPERATORS
# 1.Union
# 2.UnionAll
# 3.Intersect
# 4.Except

#UNION. Combine two or more result sets into a single set without duplicates.
#UNION ALL. Combine two or more result sets into one set, including all duplicates.
#INTERSECT. It takes the data from both result sets, which are in common.
#EXCEPT. Takes the data from the first result set, but not the second (i.e., no matching to each other)

setIndianODITeam={'Virat Kohli','Rohit Sharma','KL Rahul','Suryakumar Yadav','Rishabh Pant','Ishan Kishan','Hardik Pandya','Hardik Pandya'}

setIndianT20Team={'Virat Kohli','Rohit Sharma','Jasprit Bumrah','Suryakumar Yadav','Suryakumar Yadav','Ravichandran Ashwin','Ishan Kishan','Axar Patel'}

# # Intersection -------> Intersect
#print('setIndianODITeam',setIndianT20Team)
#print('setIndianT20Team',setIndianT20Team)

#setIndianWhiteBallCricketers = setIndianODITeam.intersection((setIndianT20Team))
#print(setIndianWhiteBallCricketers)


# Except/ Minus ----> Difference
# ODI Difference T20

#setIndianWhiteBallCricketers = setIndianODITeam.difference(setIndianT20Team)
#print(setIndianWhiteBallCricketers)

#  T20 Difference ODI
#setIndianWhiteBallCricketers = setIndianT20Team.difference((setIndianODITeam))
#print(setIndianWhiteBallCricketers)

# symmetric_difference  ---? T20 Difference ODI & ODI Difference T20
#setIndianWhiteBallCricketers =setIndianT20Team.symmetric_difference(setIndianODITeam)
#print(setIndianWhiteBallCricketers)

# Union
#setIndianWhiteBallCricketers = setIndianT20Team.union(setIndianODITeam)
#print(setIndianWhiteBallCricketers)


setIndianODITeam ={'Rishabh Pant', 'Ishan Kishan', 'Rohit Sharma', 'Hardik Pandya', 'KL Rahul', 'Virat Kohli', 'Suryakumar Yadav'}
setIndianT20Team ={'Ishan Kishan',  'Ravichandran Ashwin', 'Axar Patel', 'Rohit Sharma', 'Jasprit Bumrah', 'Virat Kohli', 'Suryakumar Yadav'}

#list(setIndianT20Team).sort()
#list =(type(setIndianODITeam))
#print(list)


l=[10,20,10,30,40,20,10]
print(l)
l1=list(set(l))
print(l1)


s1={1,2,3,4,5,6,7,8,9,10,12}  # Superset
s2={3,7,1,9,12}  # Subset


# IsSuperSet
#print(s1.issuperset(s2))# True

#IsDisjoint:

#s1={1,2,3,44,5}
#s2={11,22,33,44,55}
#print(s2.isdisjoint(s1))
#print(s1.isdisjoint(s2))
#print(s1)

# IsSubSet
#print(s2.issubset(s1)) # True


#s1.clear()
#print(s1)


# 7. Empty Set can be defined using set() function
# 8. We can access (iterate) the Set element using it Loop.
# 9. Frozen set is Immutable version of Set. We can create frozen set using frozenset() method.

#list =[]
#print('list:',list)
#print('type(list):',type(list))

#s=set()
#print('s: ',s)
#print('type(s):',type(s))



s2={11,22,33,44,55}
for i in s2:
    print(i+10)

s2={11,22,33,44,55}
s2.add(65)
print(s2)

#fs3 = frozenset(s2)
#print(fs3)
#print(type(fs3))

#Method & Function

s2={11,22,33,44,55}
s3={10,20,30,40,50}
print('Before Update S2')
print('s2 = ',s2)
print('s3 = ',s3)

s2.update(s3)
print('After Update S2')
print('s2 = ',s2)
print('s3 = ',s3)


