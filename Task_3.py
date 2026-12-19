import pandas as pd

data=pd.read_csv("unclean_data.csv")
# print(data)

# Missing Values
# print("\n Missing values")
print(data.isnull().sum())

# filling values
data['Study_Hours']=data['Study_Hours'].fillna(data['Study_Hours'].mean())
# print(data)

# attendance
data['Attendance']=data['Attendance'].fillna(data['Attendance'].mean())
# print(data)

# mark
data['Marks']=data['Marks'].fillna(data['Marks'].mean())
print(data)

