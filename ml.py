import numpy as np, pandas as pd, matplotlib.pyplot as plt

# import the data

data = pd.read_csv("Data.csv")

X = data.iloc[:,:-1].values
y = data.iloc[:,-1].values 

print(X,y)

# manage the missing value 

