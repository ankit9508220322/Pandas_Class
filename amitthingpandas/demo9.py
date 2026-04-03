import pandas as pd
student={
    'name':['ram','mohan','manoj','sita','radhe'],
    'age':[12,22,32,14,14],
    'village':['aara','bhabhuaa','patna','gaya','mau']
}
df = pd.DataFrame(student)
print(df)
# print the sape of dataframe
A1 = df.shape
print("shape od data \n",A1)