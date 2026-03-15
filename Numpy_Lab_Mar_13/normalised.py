import numpy as np

arr = np.random.rand(10)                 # 10 random numbers between 0 and 1
normalized = (arr - arr.min()) / (arr.max() - arr.min())

print(normalized)
