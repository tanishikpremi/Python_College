import numpy as np
arr = np.array([1,2,3,4,5,6,7,8,9,10])
print("Original array:")
print(arr)
repalace_even = np.where(arr % 2 == 0, 0, arr)
print("Array after replacing even numbers with 0:")
print(repalace_even)