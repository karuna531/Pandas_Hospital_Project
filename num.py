import numpy as np
temprature = np.array([100, 200, 150, 350, 120, 400,100])
average = np.mean(temprature)
print("Average temperature:", average)
oned_array = np.array([1,2,3,4,5])
twod_array = np.array([[3,4,5,6,7], [1,3,5,7,9], [2,4,6,8,10]])
threed_array = np.array([[[1,2,3], [4,5,6]], [[7,8,9], [10,11,12]]])
print("1D Array:", oned_array)
print("2D Array:", twod_array)
print("3D Array:", threed_array)
print("Dimension of array:", oned_array.ndim)

# With Default values
# np.zeros(shape) for 1d np.zeros(5)  for 2d np.zeros((3,4)) for 3d np.zeros((2,3,4))
zeros_array = np.zeros((2,3,4))
print("Zeros Array:", zeros_array)

#ones(shape) fills the array with 1's
ones_array = np.ones((1,2))
print("ones Array:", ones_array)

# full(shape, fill_value) fills the array with a specified value
full_array = np.full((2,3),6)
print("Full Array:", full_array)

#creating suquences of number in numpy
#arange(start, stop, step) creates an array with a range of numbers
arrange_array = np.arange(1,15,2)
print("Arange Array:", arrange_array)

#creating Identity matrix eye(n) creates an identity matrix of size n x n
identity_matrix = np.eye(3)
print("Identity Matrix:", identity_matrix)

#to check shape size and type
print("Shape of 1D Array:", oned_array.shape)
print("Shape of 2D Array:", twod_array.shape) 
print("Shape of 3D Array:", threed_array.shape)
print("Size of 1D Array:", oned_array.size)
print("Size of 2D Array:", twod_array.size)
print("Size of 3D Array:", threed_array.size)
print("Data type of 1D Array:", oned_array.dtype)
print("multiplication of 1D Array with 2:", oned_array * 2)
print("power of 2D Array with 2:", twod_array ** 2)
print("sum of 2D Array:", np.sum(twod_array))
print("mean of 3d Array:", np.mean(threed_array))
print("max of 1d array:", np.max(oned_array))
print("standard deviation of 2D Array:", np.std(twod_array))

#indexing and slicing array[index] for 1d array, array[row_index, column_index] for 2d array, array[depth_index, row_index, column_index] for 3d array
print("first value of 1d Array:", oned_array[0])
print("3rd row of 2D Array", twod_array[1,2])
print("2nd row 3rd column of 3D Array", threed_array[0,0,2])
print("2nd row all column of 3D Array", threed_array[0,0, :])

#slicing in array array[start:stop:step] for 1d array, array[row_start:row_stop:row_step, column_start:column_stop:column_step] for 2d array, array[depth_start:depth_stop:depth_step, row_start:row_stop:row_step, column_start:column_stop:column_step] for 3d array
#start to end-1,   negative indexing -1 reverse
print("slicing of 1D Array", oned_array[1:2]) # it gives 1 position data only
print("slicing of 2D Array", twod_array[0:2, 1:4])
print(oned_array[:3]) # it give  0,1,2 data
print(oned_array[::5]) #picks every second element
print(oned_array[[0,3,4]])


#  condition 
print(oned_array[oned_array > 25])

#reshaping and manipulating arrays
# reshape( rows, columns)

arr = np.array([1,3,5,7,8,9])
reshape_arr = arr.reshape(2,3)
print(reshape_arr)
print(threed_array.reshape(-1))   #.ravel() return view and .flatten() return copy
print(threed_array.flatten())
print(threed_array.ravel())

#numpy iteration
arr1 = np.array([[2,4,5],[3,5,67]])
for x in arr1:
    print(x)
for x in arr1:
    for y in x:
        print(y)
for x in np.nditer(arr1):
    print(x)


#add, remove, stack, split, joining array
"""
array.insert(array, index, value, axis=None)
array = original array, index = position, value = actual data, axis= 0 or 1 , 0- rowsise insert, 1-columnwise insert
"""
arr2 = [12,56,67,34,23,78,54,343,34]
new_arr = np.insert(arr2, 1,344444, axis=None)
print(new_arr)


arr_2d = np.array([[23,4,23,111,34,5], [5,67,34,22,56,55]])
new_arr_2d = np.insert(arr_2d, 2,[26,34,45,23,12,66], axis =0)
new_arr_2d_ = np.insert(arr_2d, 2,[26,34], axis =1)
print(new_arr_2d_)

append_arr = np.append(arr_2d, [40,50,60,70,80,90])
print(append_arr)

"""
concatination np.concatenation((aar1, arr2), axis =0)
"""
arrc1 = np.array(["apple", "ball"])
arrc2 = np.array([1,3])
concat_array = np.concatenate((arrc1, arrc2),axis = 0)
print(concat_array)
concat_array1 = np.stack((arrc1, arrc2), axis = 0)
print(concat_array1)
stack_h = np.hstack((arrc1, arrc2))
print(stack_h)
stack_v = np.vstack((arrc1, arrc2))
print(stack_v)
stack_depth = np.dstack((arrc1, arrc2))
print(stack_depth)

#  removing elements of array np.delete(array, index)
print("delete function")
new_arr = np.delete(stack_depth, 0)
print(new_arr)
new_2d_arr = np.delete(twod_array, 0, axis=0)
print(new_2d_arr)

# splitting.py
print("split")
aar = np.array([1,2,3,4,5,6,7,8,90,9])
print(np.split(aar, 2))  # split equally only
print(np.array_split(aar, 6)) # split in 6 parts
print(np.split(aar,[2,5,3]))
print(np.hsplit(aar,2))
# print(np.vsplit(aar,2)) it is for 2d

"""
search np.where(arr==4)
(arr%2==1)

"""


"""
Broadcasting and visualization
"""
# without broadcasting

price = ([103,222,453,564,342,132,879,999])
discount = 10 #10 percent discount
final_price = []
for prices in price:
    prices = prices - (prices*discount/100) 
    final_price.append(prices)
print("final price")
print(final_price)

# with broadcasting
price1 = np.array([103,222,453,564,342,132,879,999])
discount1 =10
val1 = 2
print("multipicication with 2", price1*val1)
final_price  = price1 - (price1*discount/100)
print(final_price)
matrix = np.array([[1,2,3],[4,5,6]])
vector = np.array([12,45,34])
print(matrix + vector)
print(matrix* vector)

"""
Handeling misssing values
np.isnan
np.nan_to_num()
np.isinf() -- is infinite check garne
"""
bill = np.array([1000,34234, np.nan, 234, np.nan])
print(bill)
print(np.isnan(bill))
print(sum(np.isnan(bill)))
print(np.nan_to_num(bill))
print("try", np.nan_to_num(bill, nan=1))
result = bill/0
print(np.isinf(result))

