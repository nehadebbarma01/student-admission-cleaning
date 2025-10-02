#importing necesaary libraries
import pandas as pd
import numpy as np 

#loading the dataset
df = pd.read_csv("E:\SELF NUMPY PYTHON\Capstone Project\student_admission_record_dirty.csv")
print(df.head())

#checking the missing values
print('Missing values in each column')
print(df.isnull().sum())

df.fillna({
    'Age':df['Age'].mean(),
    'Admission Test Score':df['Admission Test Score'].mean(),
    'High School Percentage':df['High School Percentage'].mean()
},inplace = True)

df.fillna({
    'Name':'Unknown',
    'Gender':'Not Specified',
    'City':'Not Specified',
    'Admission Status':'Not Specified'
},inplace = True)

print(df.isnull().sum())
print(df)

#Remove duplicate records
df.drop_duplicates(inplace = True) #column wise it will remove all the duplicates

numeric_df = df.select_dtypes(include=[np.number])
print(np.isinf(numeric_df.values).any())

df['Age'] = np.where(df['Age']<0,df['Age'].mean(),df['Age'])

age_mean = df['Age'].mean()
age_std = df['Age'].std()
lower_bound = age_mean - (3 - age_std)
upper_bound = age_mean + (3 - age_std)

df = df[(df['Age'] >= lower_bound) & df['Age'] <= upper_bound]

df.to_csv("Cleaned_Student_Admission_records.csv",index=False)

print("Data Cleaning Completed! Saved as Cleaned_Student_Admission_records")
