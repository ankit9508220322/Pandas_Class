import pandas as pd
student={
    'name':['ram','mohan','manoj','sita','radhe'],
    'age':[12,22,32,14,14],
    'village':['aara','bhabhuaa','patna','gaya','mau']
}
df = pd.DataFrame(student)
print(df)
# row column print
df1=df.loc[0,['name','age']]
print(df1)