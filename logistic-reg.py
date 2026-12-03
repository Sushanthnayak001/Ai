# Import NumPy for numerical calculations and Pandas for reading the dataset
import numpy as np
import pandas as pd

# Load the Iris dataset from the CSV file
df = pd.read_csv("../Dataset/iris_csv (1).csv")

# Extract the first four columns as input features
X = df.iloc[:, :4].values

# Convert the target column into binary labels:
# 1 (True) if the flower is Iris-virginica, otherwise 0 (False)
y = (df.iloc[:, 4] == "Iris-virginica").values

# Define the sigmoid activation function
# It converts any input value into a probability between 0 and 1
sig = lambda z: 1 / (1 + np.exp(-z))

# Initialize weights and bias with zeros
w, b = np.zeros(4), 0

# Train the logistic regression model for 1000 iterations
for i in range(1000):

    # Calculate the predicted probabilities for all training samples
    p = sig(X @ w + b)

    # Update weights using gradient descent
    # The learning rate is 0.1
    w -= 0.1 * X.T @ (p - y) / len(X)

    # Update the bias using the average prediction error
    b -= 0.1 * np.mean(p - y)

# Ask the user to enter four flower features
# Convert the entered values into a NumPy array of floating-point numbers
x = np.array(input("Enter 4 features: ").split(), float)

# Calculate the probability that the flower belongs to Iris-virginica
p = sig(x @ w + b)

# Display the predicted probability
print("Probability:", p)

# Classify the flower based on a threshold of 0.5
# If probability is greater than 0.5, predict Virginica; otherwise, Not Virginica
print("Predicted:", "Virginica" if p > 0.5 else "Not Virginica")