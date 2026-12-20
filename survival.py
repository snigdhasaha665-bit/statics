import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "age": [25, 30, 35, 40, 45],
    "fare": [100, 200, 150, 300, 250]
})

print(data.head())

mean_age = np.mean(data["age"])
print("Mean age:", mean_age)

mean_fare = np.mean(data["fare"])
print("Mean fare:", mean_fare)