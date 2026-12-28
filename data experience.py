import pandas as pd 
import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt 
df = pd.read_csv("Titanic Dataset.csv")
df.head()
df.columns
df.shape
df.isnull().sum()
plt.figure(figsize=(10, 6))
sns.heatmap(df.isnull(), cmap="spring")
plt.show()
df.drop("Cabin", axis=1, inplace=True)
df.head()
df.dropna(inplace=True)
