import numpy as np
import pandas as pd
data = pd.read_csv('batsman_runs.csv', index_col='batter')

B = data.sort_values("batsman_run",ascending=False).head(10)
# 10 top runs data
print(B)

A = data.head(10)
print(A)

C =data[data['batsman_run']>3000].shape(0)
print("\nthis value C",C)

# no of players having runs above means value
D = data[data["batsman_run"]>data["batsman_run"].mean()]
print(D)
# find no of players having runs above 3000
data1 = pd.read_csv("itemsCpX.csv",index_col=['item_name'])
print(data1)
# find nan value
D = data1.isna().sum()
print("\n ll missing value: ",D)


# all doller value change indean rupise 
data1 = pd.read_csv("itemsCpX.csv", index_col='item_name')
# def rupees(x):
# try:
#     y = float(x[1:])   # remove first character (like $)
# except:
#     y = float(x)      
# return y * 82.49

# C = data1.applymap(rupees)
# print(C)

# /////////////////////////////////////////////
# find value 2000 and 1000 between
data1 = pd.read_csv("itemsCpX.csv", index_col='item_name')
B = data1[(data1 > 1000) & (data1 > 2000)]
print("programe error: ",B)