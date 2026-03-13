import numpy as np
matrix_a = np.arange(1,10).reshape(3,3)
matrix_b = np.arange(9,0,-1).reshape(3,3)

print("Matrix A X Matrix B:")
print(matrix_a @ matrix_b)


#output

