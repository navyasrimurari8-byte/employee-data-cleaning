import pandas as pd
import numpy as np
exam_data  = {'name': ['Anastasia', 'Dima', 'Katherine', 'James', 'Emily', 'Michael', 'Matthew', 'Laura', 'Kevin', 'Jonas'],
        'score': [12.5, 9, 16.5, 8, 7, 20, 14.5, np.NaN, 8, 19],
        'qualify': ['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'no', 'no', 'yes']}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
'''
Output:
1. even rows - 'b','d','f','h','j'
2. odd columns - name,qualify
3. even rows and odd columns
#use loc and iloc - 6 solutions
'''
df = pd.DataFrame(exam_data, index = labels)
#print(df)
#1.
#print(df.iloc[1::2,:])
#using loc
#print(df.loc[['b','d','f','h','j']])
#2.
#print(df.iloc[:,[0,2]])
#print(df.loc[:,["name","qualify"]])
#3.
#print(df.iloc[1::2,[0,2]])

data = pd.read_csv("C:/Users/hp/employees.csv")
#print(data)
#print(data.to_string())
#print(data.info())#summary of data
#print(data.describe())#description of numerical data

#Data Cleaning
#missing data: how to handle them
#1. remove data: when missing data is very less, when dataset is large
#dropna
#data1 = data.dropna()
#print(data1.info())
#print(data.info())
#data.dropna(inplace = True)
#print(data)
#2. fill the missing data
#fillna
data["Gender"].fillna("unknown",inplace = True)
#print(data2.to_string())
#print(data.to_string())
#print(data.describe())

#Statistics - Mean,Median and Mode
#Measures of central tendency

#Mean = Avg = sum of val./No. of values
#Median - sort the data - asc/desc order
#the middlemost value is median

#d = [2,5,7,9,11,14]

#mean = 48/6 = 8
#median = 7+9/2 = 8

#d = [2,5,7,9,100] 100 is extreme value/outlier
#mean = 123/5 = 24.2
#median = 7

#mode - most frequently occuring value

#mean - numerical values, no outliers, if we can't sort data
#median - numerical values, outliers, text data - order - ranking, types - S,M,L
#mode - text data, repeated values


#2. fill the missing data
med = data["Salary"].median()
data["Salary"].fillna(med,inplace = True)
#print(data.to_string())

mod = data["Senior Management"].mode()[0]
#print(mod)
data["Senior Management"].fillna(mod,inplace = True)
#print(data.to_string())

#2. Incorrect/Wrong data
#data.loc[6,"Salary"] = med
#print(data.to_string())
#if any record with sal < 10000, incorrect data
for i in data.index:
    if data.loc[i,"Salary"]<10000:
        data.loc[i,"Salary"] = med
        
#print(data.to_string())    

#print(data["Salary"])
#sorting data
#data.sort_values(by = ["Salary"],inplace = True)
#print(data["Salary"].tail(20))

#Duplicate data - 
#check for duplicate data
#print(data.duplicated())
#remove duplicates

data.drop_duplicates(inplace = True)
#print(data.info())

#Changing wrong data types
#to_numeric() - int,float
data["Start Date"] = pd.to_datetime(data["Start Date"], errors = "coerce")
#print(data.info())
#print(data.head(8))

data.to_csv("C:/Users/hp/emp_cleaned.csv")





