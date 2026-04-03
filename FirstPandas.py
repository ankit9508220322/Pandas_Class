import pandas as pd

# df = pd.DataFrame([1,2,3,4],columns=['anit'])
# print(df)

# question 2
# data = {
#     'name':['ankit kumar','ajit kumar','mantu kumar','vishal kumar']
#     ,'age':[21,33,22,44],
#     'salary':[10000,20000,30000,40000]
# }
# total = pd.DataFrame(data)
# print(total)
# print(pd.DataFrame(data))
# ////////////////////////////////////////////////////////////////////////
# badic frame data frame in pandas all print top the rows

data = {
    'name':['ankit ','ajit ','mantu ','vishal']
    ,'age':[21,33,22,44],
    'salary':[10000,20000,30000,40000]
}
total = pd.DataFrame(data)
print(total)
# ///////////////////////////////////////////////////////////////
# only print the rows
# print(total.head(2))
# print(total.shape)
# print(total.columns)
# print(total.columns.to_list())

# rename the columns name
# exp2 = {
#     'name':['ankit ','ajit ','mantu ','vishal ']
#     ,'age':[21,33,22,44],
#     'salary':[10000,20000,30000,40000]
# }
# exp2 = pd.DataFrame(exp2)
# print(exp2)
# retotal = exp2.rename(columns={'salary':'monthely_pement'})
# print("change the name below")
# print(retotal)

# ///////////////////////////////////////////////////////////////////////////////////
# # all information data frame
# retotal = exp2.info()
# print(retotal)
# retotal = exp2.describe()
# print(retotal) 

# ///////////////////////////////////////////////////////////////////
# save the data in scv folder
# exp3 = {
#     'name':['ankit ','ajit ','mantu ','vishal','hhhh']
#     ,'age':[21,33,22,44,88],
#     'salary':[10000,20000,30000,40000,88888]
# }
# exp3 = pd.DataFrame(exp3)
# print(exp3)
# B1 = exp3.to_csv('pandas_practice.csv')
# B1 = exp3.to_csv('pandas_practice.csv',index=False)
# print(B1)
# B1 = pd.read_csv('pandas_practice.csv')
# print(B1)

# ///////////////////////////////////////////////////////////////////////////////////////
# column selection in pandas
# exp4 = {
#     'name':['ankit ','ajit ','mantu ','vishal','hhhh']
#     ,'age':[21,33,22,44,88],
#     'salary':[10000,20000,30000,40000,88888]
# }
# A2 = pd.DataFrame(exp4)
# A3 = A2['name']
# print(A3)
# print(A2[['name','salary']])
# //////////////////////////////////////////////////////////////////////////
#  select row   in pandas
# exp5 = {
#     'name':['ankit','ajit','mantu','vishal','hhhh']
#     ,'age':[21,33,22,44,88],
#     'salary':[10000,20000,30000,40000,88888]
# }
# A2 = pd.DataFrame(exp5)
# A3 = A2.loc[A2.name=='ankit']
# print(A3)
# A4 = A2.loc[(A2.name=='ajit')&(A2.salary>=20000)]
# print(A4)
# print(A2.iloc[0])  # Select the first row
# print(A2.iloc[0:2])  # Select the first two rows
# //////////////////////////////////////////////////////////////////////////////////
# filter data in pandas

# exp6 = {
#     'name':['ram','mohan','sita','radha','hanuman']
#     ,'age':[21,33,22,44,88],
#     'salary':[10000,20000,30000,40000,88888]
# }
# A2 = pd.DataFrame(exp6)
# print(A2)
# A3 = A2[A2['age'] > 22]
# print(A3)
# A4 = A2.where(A2['salary'] >13000)
# print(A4)
# A5 = A2.where(A2['salary'] >13000,other= 'not satifide')
# print(A5)
# ///////////////////////////////////////////////////////////////////////////////////////
# row and column perform operation(add, delete , update etc)

# Add new columns
# exp6 = {
#     'name': ['ram', 'mohan', 'sita', 'radha', 'hanuman'],
#     'age': [21, 33, 22, 44, 88],
#     'salary': [10000, 20000, 30000, 40000, 88888]
# }

# A2 = pd.DataFrame(exp6)
# print(A2)
# print("** add data answer// **")
# A2['address'] = ['andour', 'kochash', 'pana', 'banglor', 'delehi']
# print(A2)
# multiplication of salaray 
# print("** multiply data answer **")
# A2['bonus'] = A2['salary']*8
# print(A2)
# # add new row
# print("** add new row data answer **")
# A2.loc[len(A2)]=['chaubey',23,90000,'mumbai',300000]
# print(A2)
# # update the value index number
# print("** update data answer **")
# A2.loc[2,'name'] = 'shyam'
# print(A2)
# A2.loc[A2.name == 'ajit','salary'] = 40002
# print(A2)
# # update value  using column name
# print("update value column name se ")
# A2.loc[A2.name == 'ram','salary'] = 888888
# print(A2)
# deleat the  row and column
# print("** deleat the row ")
# A2.drop(A2[A2.name =='chaubey'].index)
# print(A2)
# # deleat the column
# print("** deleate the column **")
# A2.drop('age',axis=1,inplace=True)
# print(A2)
# sort value
# asc= A2.sort_values('salary',ascending=False)
# print(asc)
# add the date time 
# data = {
#     'name': ['ram', 'mohan', 'sita', 'radha', 'hanuman'],
#     'age': [21, 33, 22, 44, 88],
#     'salary': [10000, 20000, 30000, 40000, 88888],
#     'joining_date': ['2020-01-15', '2019-03-22', '2021-07-30', '2018-11-05', '2022-06-18']
# }

# df = pd.DataFrame(data)

# df['date'] = ['2023-01-11','2024-01-22','2022-12-23','2021-11-14','2020-10-05']

# # datetime me convert
# df['date'] = pd.to_datetime(df['date'])

# # year & month NIKALO (jab date datetime hai)
# df['year'] = df['date'].dt.year
# df['month'] = df['date'].dt.month

# # ab format change karo (display ke liye)
# df['date'] = df['date'].dt.strftime('%d-%m-%Y')

# print(df)

