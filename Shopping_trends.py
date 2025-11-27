import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Loading data from CSV file
shopping_data = pd.read_csv('shopping_trends.csv')
#PHASE 1: DATA UNDERSTANDING
print("******************************PHASE 1:UNDERSTAND DATA******************************")
#Displaying first few rows of the dataset
print("******************************FEW ROWS OF THE DATASET******************************")
print(shopping_data.head(20))
#getting information about the dataset
print("******************************DATASET INFORMATION******************************")
print(shopping_data.info())
 #lets gert the summary of the dataset
print("******************************DATASET SUMMARY******************************")
print(shopping_data.describe())
#Lets chekc the number of rows and columns in the dataset
print("******************************DATASET SHAPE******************************")
print("the number of rows and columns is",shopping_data.shape)
#lets check for missing values in the dataset using boolean
print("******************************MISSING VALUES IN THE DATASET******************************")
print(shopping_data.isnull())
#lets check for total missing values in each column
print("******************************TOTAL MISSING VALUES IN EACH COLUMN******************************")
print(shopping_data.isnull().sum())
#Lets check for duplicate rows in the dataset
print("******************************DUPLICATE ROWS IN THE DATASET******************************")
duplicate_rows = shopping_data.duplicated()
print(duplicate_rows)
#Lets get the total number of duplicate rows
print("******************************TOTAL DUPLICATE ROWS IN THE DATASET******************************")
total_duplicate_rows = duplicate_rows.sum()
print("The number is duplicate rows is",total_duplicate_rows)
#PHASE 2: DATA ANALYSIS
print("******************************PHASE 2:DATA ANALYSIS******************************")
#Lets check the distribution of age groups in the dataset
print("******************************AGE GROUP DISTRIBUTION******************************")
#ploting histogram for age distribution
plt.figure(figsize=(10,6))
sns.histplot(shopping_data['Age'], bins=10)
plt.title('Age Group Distribution')
plt.xlabel('Age')
#plt.show()
#Lets generate a bar graph for gender distribution
print("******************************GENDER DISTRIBUTION******************************")
#plt.figure(figsize=(6,8))
sns.countplot(x='Gender', data=shopping_data)
plt.title(' Gender Distribution')
plt.xlabel('Gender')
#plt.show()
#mean for category purchase
print("******************************MEAN PURCHASE BY CATEGORY******************************")
mean_purchase = shopping_data.groupby('Category')['Purchase Amount (USD)'].mean()
print(mean_purchase)
#visualizing mean purchase by category using pie chart
print("******************************MEAN PURCHASE BY CATEGORY PIE CHART******************************")    
plt.figure(figsize=(8,8))
mean_purchase.plot.pie(autopct='%1.1f%%')
plt.title('Mean Purchase by Category')
plt.ylabel('')
#plt.show()
#subscription status distribution
print("******************************SUBSCRIPTION STATUS DISTRIBUTION******************************")   
print(shopping_data['Subscription Status'].value_counts())
#visualizing subscription status distribution using count using a pboxplot
plt.figure(figsize=(8,8))
sns.countplot(x='Subscription Status', data=shopping_data)
plt.title('Subscription Status Distribution')
plt.xlabel('Subscription Status')
#plt.show()
#color used distrubution
print("******************************COLOR USED DISTRIBUTION******************************")
color_used =shopping_data['Color'].value_counts().head(7)
print("Top 7 colors used are",color_used)
#visualizing color used distribution using countplot
#ploting bar graph for color used distribution
plt.figure(figsize=(10,6))
sns.barplot(x=color_used.index, y=color_used.values)
plt.title('Top 7 Colors Used Distribution')
plt.xlabel('Color')
plt.ylabel('Count')
plt.show()
#plot a pis chat of top 7 colors used
plt.figure(figsize=(8,8))
color_used.plot.pie(autopct='%1.1f%%')
plt.title('Top 7 Colors Used Distribution')
plt.ylabel('')
plt.show()