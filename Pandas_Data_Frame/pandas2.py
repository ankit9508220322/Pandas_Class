import pandas as pd
import numpy as np
# Math Method
data = pd.read_csv('student.csv')
# fetch single column
A=data['english']
print(A)
# fetch multiple column 
B =data[['name','english','math']] #decide your order
print(B)

# ///////////////(find single Row)
data = pd.read_csv('simple.csv')
B = data.iloc[3]
print(B)
# ////// multiple col
c = data.iloc[0:5]
print(c)
d = data.iloc[:5] #(0 se 5 tak )
print(d)
f = data.iloc[[0,2,7]]   #fancy index your choice 
# choese multiple choice value row column
A = data.iloc[0:8,0:8]
print(A)

# ///////////////////////////////
student_dict = {
    'name':['ankit','bikash','binod','ajit'],
    'mark':[12,33,44,55],
    'id':[1,2,3,4]
}
A = pd.DataFrame(student_dict)
b = A[A['name'] == 'ankit']
print(b)
recort = pd.DataFrame(student_dict)
A=recort.loc['ankit']
print(A)
# ////////////////////////////////////
student_dict = {
    'name':['ankit','bikash','binod','ajit'],
    'mark':[12,33,44,55],
    'id':[1,2,3,4]
}
data  = pd.DataFrame(student_dict)
B=data.set_index('name')
print(B)
#//////////////////////////////////////////
