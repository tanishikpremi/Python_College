
import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [2, 2, 5, 2, 10]

# Line chart
plt.plot(x, y, color='red', marker='^', linestyle='--')
plt.title("Simple Line Chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()