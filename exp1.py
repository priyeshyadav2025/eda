import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data=pd.read_csv('C:/Users/priye/Downloads/Auto.csv')
data.drop('origin',axis=1,inplace=True)

data.isnull().sum()   #it has no null values so nothing to fix ig
#now lets do univariate analysis for the horsepower , this will help us know the fastest cars in dataset
sns.histplot(data['horsepower'],bins=20)
plt.show()
#now for bivariate of weight and mpg
sns.scatterplot(x='weight',y='mpg',data=data)
plt.show()


