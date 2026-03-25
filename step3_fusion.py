import numpy as np
import matplotlib.pyplot as plt

# שלב 1 - ground truth
grid = np.zeros((100, 100))

grid[20:25, 10:70] = 1
grid[40:80, 75:78] = 2
grid[60:70, 20:30] = 3
grid[75:85, 45:55] = 4

# שלב 2 - sensors
sensor1 = np.zeros((100, 100))
sensor1[grid == 1] = 0.9
sensor1[grid == 2] = 0.8
sensor1 += np.random.normal(0, 0.1, (100, 100))

sensor2 = np.zeros((100, 100))
sensor2[grid == 3] = 0.7
sensor2[grid == 4] = 0.9
sensor2 += np.random.normal(0, 0.1, (100, 100))

sensor3 = np.zeros((100, 100))
sensor3[grid > 0] = 0.6
sensor3 += np.random.normal(0, 0.2, (100, 100))

# שלב 3 - fusion
fusion_map = (0.45 * sensor1) + (0.35 * sensor2) + (0.20 * sensor3)
detected_map = fusion_map > 0.3

# הצגה
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(fusion_map)
plt.title("Fusion Map")

plt.subplot(1, 3, 2)
plt.imshow(detected_map)
plt.title("Detected Areas")

plt.subplot(1, 3, 3)
plt.imshow(grid > 0)
plt.title("Real Objects")

plt.show()