# filter in data
import pandas as pd
data = pd.read_csv('simple.csv')
# find the all only Newark  city Data
A = data['City']== 'Newark'
B = data[A]
# only find 2 data
c = B[['City','Sub-Category']]
print(c)
# one line code
D = data[data['City']=='Newark'][['City','Sub-Category']]
print(D)
# find the your choice data es date par kitna complite huaa order
D1 = data[data['Order Date'] == '11/8/2016'].shape[0]
print(D1)

# ////////////////////////////////////////////////
# Add the new column

data = pd.read_csv('simple.csv')
print(data)
data['City1'] = 'india'
print(data.head())
# /////////////////////////////////
# Dataframe function
data = pd.read_csv("ipl-matches_data.csv")
# find all the final match
A=data["MatchNumber"]=="Final"
B = data[A]
c = B[['Season','WinningTeam']]
print(c)
# one line code

data = pd.read_csv("ipl-matches_data.csv",index_col='City')
A1 = data[data['MatchNumber']=='Final'][['Season','WinningTeam']]
print(A1)
# /////////////////////////////////
# how many super over finish have occurd
data = pd.read_csv("ipl-matches_data.csv",index_col='City')
A = data[data['SuperOver']== 'N']
print(A)
# //////////////////////////////////
data = pd.read_csv("ipl-matches_data.csv", index_col='Season')
A = data[(data['City'] == 'Kolkata') & (data['WinningTeam'] == 'Chennai Super Kings')]
print(A)