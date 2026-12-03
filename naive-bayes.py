# Import NumPy and Pandas
import numpy as np
import pandas as pd

# Load the Iris dataset
df = pd.read_csv("../Dataset/iris_csv (1).csv")

# Extract input features and target labels
X = df.iloc[:, :4].values
y = df.iloc[:, 4].to_numpy()

# Get four features from the user
x = np.array(input("Enter 4 features: ").split(), dtype=float)

# Check whether exactly four features are entered
if len(x) != 4:
    print("Please enter exactly 4 features")

else:
    # Create an empty dictionary to store class scores
    scores = {}

    # Calculate scores for each unique class
    for c in np.unique(y):

        # Select data belonging to the current class
        Xc = X[y == c]

        # Calculate mean and variance
        m = Xc.mean(axis=0)
        v = Xc.var(axis=0) + 1e-9

        # Calculate Gaussian Naive Bayes log score
        scores[c] = (
            np.log(len(Xc) / len(X))
            - np.sum(
                np.log(v) / 2 +
                (x - m)**2 / (2 * v)
            )
        )

    # Predict the class with the highest score
    print("Predicted:", max(scores, key=lambda class_label: scores[class_label]))
    