# Underground Multi-Sensor Signal Analysis

## 📌 Overview
This project simulates an underground mapping system using multiple sensors.  
The goal is to detect hidden underground objects by analyzing noisy signals and combining multiple data sources.

## 🧠 Problem
Each sensor provides partial and noisy information about the underground environment.  
The challenge is to:
- Identify real underground objects
- Filter noise
- Combine multiple sensor signals into a reliable decision

## ⚙️ Approach

### 1. Ground Truth Simulation
A 2D grid represents the underground environment, including:
- Metal pipe
- Cable
- Rock
- Cavity

### 2. Sensor Simulation
Three different sensors were created:
- **Sensor 1** – detects metallic objects (pipes, cables)
- **Sensor 2** – detects ground changes (rocks, cavities)
- **Sensor 3** – general noisy sensor

Each sensor includes random noise to simulate real-world conditions.

### 3. Sensor Fusion
Sensor outputs are combined using a weighted average:
Fusion = 0.45 * Sensor1 + 0.35 * Sensor2 + 0.20 * Sensor3

A threshold is applied to detect suspicious underground areas.

### 4. Evaluation
Model performance is evaluated using:
- Precision
- Recall

## 📊 Results (example)
- Precision: 1.0
- Recall: 0.96

This shows high accuracy with minimal false positives and strong detection capability.

## 🧪 Key Insights
- There is a tradeoff between precision and recall
- Adjusting the threshold affects detection sensitivity
- Sensor fusion improves reliability compared to single sensors

## 🚀 Tech Stack
- Python
- NumPy
- Matplotlib

## 📌 Summary
This project demonstrates signal analysis, noise handling, sensor fusion, and evaluation — similar to real-world underground mapping systems.