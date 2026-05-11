import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4])
y = x * 2

print("X:", x)
print("Y:", y)

plt.plot(x, y)
plt.title("Test Graph")
plt.xlabel("X")
plt.ylabel("Y")

plt.show()
