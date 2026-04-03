import pandas as pd
import numpy as np
# i. Create a DataFrame birds from the above dictionary data which has the index labels.
# ii. Display basic information about the dataFrame.
# iii. Show Alternate rows of the dataframe.
# data = {'birds': ['Cranes', 'Cranes', 'plovers', 'spoonbills', 'spoonbills', 'Cranes', 'plovers', 'Cranes', 'spoonbills', 'spoonbills', 'Cranes'],
#         'age': [3.5, 4, 1.5, np.nan, 6, 3, 5.5, np.nan, 8, 4, 3.5], 'visits': [2, 4, 3, 4, 3, 4, 2, 2, 3, 2, 2],
#         'priority': ['yes', 'yes', 'no', np.nan, 'no', 'no', 'no', 'yes', 'no', 'no','yes']}
# labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k']

# A = pd.DataFrame(data = data,index=labels)
# print(A)
# C = A.info()
# print(C)
# print(A.describe())
# print(A.iloc[::2])

# /////////////////////////////////
###`Q-2:`
# i. Show only rows [1st, 3rd, 7th] from columns ['bird', 'age']
# Q2 = A[['birds','age']].iloc[[0,2,6]]
# print(Q2)
###`Q-3:`
# i. Select all rows with nan values in age and visits column.
data = {'birds': ['Cranes', 'Cranes', 'plovers', 'spoonbills', 'spoonbills', 'Cranes', 'plovers', 'Cranes', 'spoonbills', 'spoonbills', 'Cranes'],
        'age': [3.5, 4, 1.5, np.nan, 6, 3, 5.5, np.nan, 8, 4, 3.5], 'visits': [2, 4, 3, 4, 3, 4, 2, 2, 3, 2, 2],
        'priority': ['yes', 'yes', 'no', np.nan, 'no', 'no', 'no', 'yes', 'no', 'no','yes']}
labels = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k']

A = pd.DataFrame(data = data,index=labels)
B = A[A.age.isna()|A.visits.isna()]
print(B)
# ii. Fill nan with respective series mode value.
A['age'].fillna(A['age'].mode()[0])
print(A)
