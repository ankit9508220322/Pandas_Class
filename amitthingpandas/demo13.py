import pandas as pd
student={
    'name':['ram','mohan','manoj','sita','radhe'],
    'age':[12,22,32,14,14],
    'village':['aara','bhabhuaa','patna','gaya','mau']
}
print("tail method\n")
df = pd.DataFrame(student)
print("\n Last 2 row print \n",df.tail(2))