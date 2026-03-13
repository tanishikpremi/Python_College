import numpy as np
arr = np.arange(1,17).reshape(4,4)
print("Row Sum:",arr.sum(1))
print("Column Sum:",arr.sum(0))