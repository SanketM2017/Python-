# Numpy  -----> Numeric Python

#Array's=  1D, 2D, 3D, 4D  ......nd

import numpy as np
import time

from pandas.core.indexing import IndexingMixin

#
# l1=[10,20,30,20,40]
# l2=[50,60,70]
# print('l1:',l1)

# print('sum(l1): ',sum(l2))

# print('l2:',l2)
# l3= l1+l2
# print('l3:',l3)
# l4= l1 + l2

#
# l4= [x+2 for x in l1]
# print('l4:',l4)

# nparray = np.array(object = l1)
# print(nparray)
#
# print('nparray+2: ',nparray+2)

l=list(range(1,1000000))
# print('original list: ',l)
# start = time.time()
# Squareoflist = [x**2 for x in l]
# print('Square of list: ',Squareoflist)
# end = time.time()
# print('time', end-start)

#
# npArr=np.array(object=l)
# print('Original npArr:',npArr)
# npStart=time.time()
# npArr=npArr ** 2
# #print('Squre Of npArr:',npArr)
# npEnd=time.time()
# print('NumPy Array Ope Execution Time:',npEnd-npStart)


l1=[10,20,30,20,40]
l2=[50,60,70]
print('l1:',l1)
print('l2: ',l2)
l3 = l1+l2
print('l3: ', l3)
# Numpy Array Broadcast Operation
npArra1=np.array(object=[10,20,30,20,40])
npArra2=np.array(object=(50,60,70,30,10))

# print('npArra1: ', npArra1)
# print('npArra2: ', npArra2)

# npArra3 = npArra1 * npArra2
# print('npArra3:',npArra3)
#
npArra4=np.concat([npArra1,npArra2])
print('npArra4: ', npArra4)

print('np.add(npArra1,npArra2):',np.add(npArra1,npArra2))

# np.insert()
#
# np.delete()

# print('npArr4: ',npArra4)
# print('np.add(npArra1,npArra2):',np.add(npArra1,npArra2))
# print(npArra1[1:4] + 2)

lOfVals=[
    [10,20,40,1],
    [20,50,30,2],
    [30,10,40,3]
]

npArra2D = np.array(object=lOfVals)
# print('npArra2D:\n ',npArra2D)

# print('npArra2D: ', npArra2D.shape)
# print('npArra2D: ',npArra2D-2)
# print('pArra2D Dim: ',npArra2D.ndim)


# # print('npArra2D[1,:]',npArra2D[1,:])

# print('npArra2D[1,:]',npArra2D[1  , 2]) # [20, 50],  [ 20,3 0]

# print('npArra2D[1,:]',npArra2D[:  , 2]) # [40 30 40]

# print('npArra2D[1,:]',npArra2D[0:1, 1:2])  # [20,40,50,30],[20], []