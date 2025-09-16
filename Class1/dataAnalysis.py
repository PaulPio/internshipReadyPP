import numpy as np
import pandas as pd

df=pd.read_csv("Class1\starbucks_drinkMenu_expanded.csv")

print(df.head())
print(df.tail())
print(df.columns)
print(df.shape)

print(df.info())
print(df.describe())


df_n = df.select_dtypes(include=[np.number])  # Select only numeric columns
print(df_n)


print(df["Calories"])
#print(df[["Calories","Sugar (g)"]]) 

print(df["Calories"].mean())
print(df["Calories"].std())

print(df["Calories"].min())

print(df["Calories"].max())

print(df["Calories"].var())

print(df["Calories"].mode())


#conditions for filtering
condition1 = df["Calories"] > 250.00

condition2= df["Calories"] == 510.00

print(df[condition1])
print(df[condition2])


print(df[df["Calories"] > 250.00][["Beverage","Calories"]])

print(df.iloc[0]) # first row

print(df.iloc[18:25]) # rows from 18 to 24 

print(df.isna().sum()) # check for missing values

print(df[df["Caffeine (mg)"].isna()]) # rows with missing caffeine values
