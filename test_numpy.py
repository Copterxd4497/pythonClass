import numpy as np
# this is Numpy questions practice
#1 Creating Arrays
twenty=np.arange(2, 20, 2)
#print(twenty)

#2. Create a 3*4 array filed witih the number 7
sevenMatrixShit=np.full((3, 4), 7)
#print(sevenMatrixShit)

#3. Create an array of give evenly spaced numbers between 0 and 10
#print(np.linspace(0, 10, 5))

#Array Attributes and indexing
x = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
#4. Find the array's number of dimensions
#print(x.ndim, x.shape, x.size)

#5.Access the value 60 using row and column indices.
#print(x[1, 2])

# 6.Access the last element using negative indices.
#print(x[-1, -1])

# Slicing
# 7.select the first two rows and the last two columns, What is the shape of the result?
# print(x[:2, 2:]) #wrong
#print(x[:2, -2:]) # solution

# Combining and splitting
#13. Combine these arrays vertically, then horizontally
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

horizontally_hstack=np.hstack((a, b))
vectically_vstack=np.vstack((a, b))

print(horizontally_hstack, horizontally_hstack.shape)
print(vectically_vstack, vectically_vstack.shape)

print("hello world")