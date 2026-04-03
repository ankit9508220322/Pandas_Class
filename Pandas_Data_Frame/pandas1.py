import pandas as pd
import numpy as np

# how to create data frame
data = [
    [100,200,32,12],
    [33,65,78,908],
    [88,89,19,99]
]
b = pd.DataFrame(data,columns=['id','sgpa','number','abcid'])
print(b)
# # using dictnory
student_dict = {
    'name':['ankit','bikash','binod','ajit'],
    'mark':[12,33,44,55],
    'id':[1,2,3,4]
}
A  = pd.DataFrame(student_dict)
print(A)

# ///////////////////////working thecsv file
A = pd.read_csv('simple.csv')
print(A)
#   ////////////////shape
print('shape value\n',A.shape)
# dtype
print('dtype value\n',A.dtypes)
# index
print('index value\n',A.index)
# columns
print('column\n',A.columns)
# value
print('value show\n',A.values)
# head topvalue shoe
print('head\n',A.head())
# tail last 5 value show
print('tail last 5 value show\n',A.tail())
# simple show random value
print('simple random value\n',A.sample())
# info (high level show information ans missing value)
print("info value\n",A.info())
# describe all show numrical value
print("describe value\n",A.describe())
# isnull check the null value 
print(A.isnull().sum())
# Dublicate value check
print("\nDublicate value:\n ",A.duplicated())
# rename only columan name use before time

# //////////////////////////////////////////////
B = pd.read_csv('student.csv')
print("this value id discribe\n",B.describe())

B = pd.read_csv('student.csv')
print(B)