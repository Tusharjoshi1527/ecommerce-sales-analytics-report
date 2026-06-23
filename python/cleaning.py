import pandas as pd

df=pd.read_csv("../dataset/train.csv")
print(df.info())
print(df.isnull().sum())
df['Postal Code']=df['Postal Code'].fillna(0)
print(df.isnull().sum())
print(df.duplicated().sum())

print(df["Order Date"].head())
df["Order Date"]=pd.to_datetime(df["Order Date"],format="%d-%m-%Y")
df["Ship Date"]=pd.to_datetime(df["Ship Date"],format="%d-%m-%Y")

df.to_csv("../dataset/cleaned.csv",index=False)