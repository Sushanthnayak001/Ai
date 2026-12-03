# Import NumPy, Pandas and Matplotlib libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Read the Iris dataset from the CSV file
df = pd.read_csv("../Dataset/iris_csv (1).csv")

# Select columns 2 and 3 (Petal Length and Petal Width) as input features
X = df.iloc[:, 2:4].values

# Get the number of clusters (K) from the user
k = int(input("Enter k: "))

# Initialize K centroids by selecting rows from the dataset
C = X[::len(X) // k][:k]    

# Repeat the clustering process 100 times
for i in range(100):
 # Calculate the squared distance between each data point and each centroid
 # Assign each data point to its nearest centroid
 labels = np.argmin(((X[:, None] - C)**2).sum(2), axis=1)

# Update each centroid by calculating the mean of its assigned data points
C = np.array([X[labels == j].mean(0) for j in range(k)])
# Display the final centroid positions
print("Centroids:\n", C)

# Plot the data points using different colors for different clusters
plt.scatter(X[:, 0], X[:, 1], c=labels)

# Plot the centroids using black X-shaped markers
plt.scatter(C[:, 0], C[:, 1], marker="x", c="black")

# Display the clustering graph
plt.show()