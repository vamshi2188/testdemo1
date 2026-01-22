import numpy as np

print(type(np))
print(dir(np))

arr1 = np.array([1, 2, 3, 4, 5])

arr2 = np.array([[1, 2, 3], [4, 5, 6]])

zeros = np.zeros((3, 3))
ones = np.ones((2, 4))

range_arr = np.arange(95, 120, 2)   
linspace_arr = np.linspace(12, 40, 8)  

print(arr1)
print('-------------------------------')
print(arr2)
print('-------------------------------')
print(zeros)
print('-------------------------------')
print(ones)
print('-------------------------------')
print(range_arr)
print('-------------------------------')
print(linspace_arr)
#
#print(arr1[arr1 > 2])
#
#rand_ints = np.random.randint(1, 10, size=5)
#rand_floats = np.random.rand(3)
#rand_norm = np.random.randn(4)
#
#print(rand_ints)
#print(rand_floats)
#print(rand_norm)