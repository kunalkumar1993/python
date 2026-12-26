import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)
x_scatter=np.random.rand(50)
y_scatter=np.random.rand(50)
plt.figure(figsize=(6,4))
plt.scatter(x_scatter,y_scatter, c='red', marker='o',alpha=0.7)
plt.title("scater plot")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.savefig("scatter_plot.png")
plt.show()