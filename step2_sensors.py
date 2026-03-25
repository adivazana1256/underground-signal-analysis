import numpy as np
import matplotlib.pyplot as plt

# יצירת ground truth (כמו קודם)
grid = np.zeros((100, 100))

grid[20:25, 10:70] = 1  # pipe
grid[40:80, 75:78] = 2  # cable
grid[60:70, 20:30] = 3  # rock
grid[75:85, 45:55] = 4  # cavity

# --------------------------
# יצירת חיישנים
# --------------------------

# חיישן 1 - מתכת (מגיב חזק ל-1 ו-2)
sensor1 = np.zeros((100, 100))
sensor1[grid == 1] = 0.9
sensor1[grid == 2] = 0.8

# רעש
sensor1 += np.random.normal(0, 0.1, (100, 100))

# חיישן 2 - אדמה (מגיב ל-3 ו-4)
sensor2 = np.zeros((100, 100))
sensor2[grid == 3] = 0.7
sensor2[grid == 4] = 0.9

sensor2 += np.random.normal(0, 0.1, (100, 100))

# חיישן 3 - כללי (רואה הכל קצת)
sensor3 = np.zeros((100, 100))
sensor3[grid > 0] = 0.6

sensor3 += np.random.normal(0, 0.2, (100, 100))

# --------------------------
# הצגה
# --------------------------

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(sensor1)
plt.title("Sensor 1 - Metal")

plt.subplot(1, 3, 2)
plt.imshow(sensor2)
plt.title("Sensor 2 - Ground")

plt.subplot(1, 3, 3)
plt.imshow(sensor3)
plt.title("Sensor 3 - Noisy")

plt.show()