import numpy as np

array_example = np.array([[1, 2, 3],
                          [4, 5, 6]])
print(array_example)
print('dim: ', array_example.ndim)
print('size: ', array_example.size)
print('shape: ', array_example.shape)

# --------------------------------------------
try:
    bad_array = np.array([[1, 2],
                          [3, 4, 5]])
except:
    print('Error!')
# --------------------------------------------
array1 = np.zeros((2, 3))
print(array1, '\n')
array2 = np.ones((2, 3, 4))
print(array2, '\n')
array3 = np.empty((2, 5))
print(array3, '\n ')
array4 = np.arange(0, 10, 2)
print(array4, '\n ')
array5 = np.linspace(0, 11, 2)
print(array5, '\n ')
array6 = np.random.random((2, 4))
print(array6, '\n ')
array7 = np.random.randint(10, 100, size=15)
print(array7, '\n ')
