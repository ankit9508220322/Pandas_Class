import pandas as pd
student={
    'name':['ram','mohan','manoj','sita','radhe'],
    'age':[12,22,32,14,14],
    'village':['aara','bhabhuaa','patna','gaya','mau']
}
df = pd.DataFrame(student)
print(df)
print("\n student record=\n ",df.iloc[[0,2]])