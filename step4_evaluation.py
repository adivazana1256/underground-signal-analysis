import numpy as np

# --------------------------
# ground truth
# --------------------------
grid = np.zeros((100, 100))

grid[20:25, 10:70] = 1
grid[40:80, 75:78] = 2
grid[60:70, 20:30] = 3
grid[75:85, 45:55] = 4

real_map = grid > 0

# --------------------------
# sensors
# --------------------------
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

# --------------------------
# fusion
# --------------------------
fusion_map = (0.45 * sensor1) + (0.35 * sensor2) + (0.20 * sensor3)
detected_map = fusion_map > 0.3

# --------------------------
# evaluation
# --------------------------

# True Positive (מצא נכון)
TP = np.sum((detected_map == 1) & (real_map == 1))

# False Positive (חשב שיש אבל אין)
FP = np.sum((detected_map == 1) & (real_map == 0))

# False Negative (פספס)
FN = np.sum((detected_map == 0) & (real_map == 1))

# Precision
precision = TP / (TP + FP)

# Recall
recall = TP / (TP + FN)

print("True Positives:", TP)
print("False Positives:", FP)
print("False Negatives:", FN)
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))