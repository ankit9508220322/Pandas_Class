import pandas as pd
student={
    'name':['ram','mohan','manoj','sita','radhe'],
    'age':[12,22,32,14,14],
    'village':['aara','bhabhuaa','patna','gaya','mau']
}
data = {
    'marks':[78,89,90,56,45],
    'grade':['A','B','A+','C','D']
}
df = pd.DataFrame(student)
df1 = pd.DataFrame(data)
# joine the two data 
result = df.join(df1)
print("\n joined data \n",result)