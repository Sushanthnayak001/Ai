import numpy as np, pandas as pd
df = pd.read_csv("../Dataset/iris_csv (1).csv")
X, y = df.iloc[:, :4].values, df.iloc[:, 4].values
x = np.array(input("Enter 4 features: ").split(), float)
k = int(input("Enter k: "))
d = np.sum((X - x)**2, axis=1)
near = y[np.argsort(d)[:k]]
print("Predicted:", pd.Series(near).mode()[0])
