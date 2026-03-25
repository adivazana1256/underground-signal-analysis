import numpy as np
import matplotlib.pyplot as plt

grid = np.zeros((100, 100))

grid[20:25, 10:70] = 1
grid[40:80, 75:78] = 2
grid[60:70, 20:30] = 3
grid[75:85, 45:55] = 4

plt.imshow(grid)
plt.show()