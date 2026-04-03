import pandas as pd
student={
    'name':['ram','mohan','manoj','sita','radhe'],
    'age':[12,22,32,14,14],
    'village':['aara','bhabhuaa','patna','gaya','mau']
}
print("head method ")
df = pd.DataFrame(student)
print("\n print the 3 row \n",df.head(3))
print("\n print the 2 row \n",df.head(2))
