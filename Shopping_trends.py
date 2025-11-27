import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Loading data from CSV file
shopping_data = pd.read_csv('shopping_trends.csv')
#Displaying first few rows of the dataset
print(shopping_data.head(20))
#getting information about the dataset
print(shopping_data.info())
 #lets gert the summary of the dataset
print(shopping_data.describe())