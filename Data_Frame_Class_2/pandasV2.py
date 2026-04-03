import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

marks = pd.DataFrame([
    [11,22,33,4455],
    [55,77,11,33,66],
    [99,44,33,22,11],
    [44,55,66,77,88]
],columns=['iq','marks','packag','avg','hindi'])
A = marks.value_counts()
print(A)
print(marks)
data = pd.read_csv('ipl-matches_data.csv')
# find the player has own most pomt final and semiFinal winner
A = data[~data['MatchNumber'].str.isdigit()]['Player_of_Match'].value_counts()
print(A)
# //////////////////////////
# Toss decision plot
B =data['TossDecision'].value_counts().plot(kind='pie')
A=plt.show()
print(A)
# ////////////////////////////
# how many matches each team has playes
data2 = pd.read_csv('ipl-matches_data.csv')
d = (data2['Team2'].value_counts()+data2['Team1'].value_counts()).sort_values(ascending=False)
print(d)
# /////////////////////////////////
data3 = pd.read_csv('movies_data.csv')
A2 = data3.head()
print(A2)
# ////////////////////////////////
A3 = data3.sort_values(['year_of_release','title_x'],ascending=[True,False])
print(A3)
# ////////////////////////////
# show the index value movi name and side in relise date
data4 = pd.read_csv('movies_data.csv',index_col='original_title')
A4 = (data4['release_date'].head())
print(A4)
# /////////////////////////////////////
# rank method(serise at work not the dataframe)
data4 = pd.read_csv('batsman_runs.csv',index_col='batter')
d4=data4['batsman_run_rank'] = data4['batsman_run'].rank(ascending=False).astype(int)
# add the ranck new column
print(d4)

# //////////////////////

# sort the data index  index 
marks={
    'ankit':123,
    'vikash':432,
    'mohan':44,
    'moht':88,
    'Ajit':99
}
marks_serise = pd.Series(marks)
A5 = marks_serise.sort_index(ascending=False)
print(A5)

# ///////////////////////
# set_index(dataframe )->index
data4 = pd.read_csv('batsman_runs.csv',index_col='batter')
print(data4)
# reset_index
AA = data4.reset_index()
print(AA)
# ///////////////////////

# rename index(only dataframe apply)
data6 = pd.read_csv('movies_data.csv').head(15)
A3 = data6.rename(columns={'imdb_id':'imd','poster_path':'link'},inplace=True)
print(A3)
print("all change inde data: ",data6)

# //////////////////////////////////
# unique(only work serise)
data7 = pd.read_csv('ipl-matches_data.csv')
A4 = len(data7['Season'].unique())
print("\n total unick vlue ",A4)
# ///////////////////////////////////
data7 = {
    'name': ['nitish', 'ankit', 'rupesh', np.nan, 'mrityunjay', np.nan, 'rishabh', np.nan, 'aditya', np.nan],
    'college': ['bit', 'iit', 'vit', np.nan, np.nan, 'vlsi', 'ssit', np.nan, np.nan, 'git'],
    'branch': ['eee', 'it', 'cse', np.nan, 'me', 'ece', 'civ', 'cse', 'bio', np.nan],
    'cgpa': [6.66, 8.25, 6.41, np.nan, 5.60, 9.00, 7.40, 10.00, 7.40, np.nan],
    'package': [4.0, 5.0, 6.0, np.nan, 6.0, 7.0, 8.0, 9.0, np.nan, np.nan]
}
df = pd.DataFrame(data7)
# isnull methos(serise and dataframe)
A3 =df['name'] [df['name'].isnull()]
print(A3)
# notnull
A4 = df['name'][df['name'].notnull()]
print('\nnot null: ',A4)
# hasnans(serise& datframe  show null value hai ki nahi
A5 = df['name'].hasnans
print(A5)
# check the all at the data
A6 = df.isnull()
print(A6)
# /////////////////////////////
# delet the messing value
data8 = {
    'name': ['nitish', 'ankit', 'rupesh', np.nan, 'mrityunjay', np.nan, 'rishabh', np.nan, 'aditya', np.nan],
    'college': ['bit', 'iit', 'vit', np.nan, np.nan, 'vlsi', 'ssit', np.nan, np.nan, 'git'],
    'branch': ['eee', 'it', 'cse', np.nan, 'me', 'ece', 'civ', 'cse', 'bio', np.nan],
    'cgpa': [6.66, 8.25, 6.41, np.nan, 5.60, 9.00, 7.40, 10.00, 7.40, np.nan],
    'package': [4.0, 5.0, 6.0, np.nan, 6.0, 7.0, 8.0, 9.0, np.nan, np.nan]
}
df = pd.DataFrame(data8)
# ->dropn all deletthe messing value 1 bhi hoga to pura row delet hoga
# A8 = df.dropna()
# print(A8)
A9  = df.dropna(how='all')
print(A9)
# kis row me se messing value delet karna hai  es method apply kare
B1 = df.dropna(subset=['name'])
print(B1)
# us value ko dlet karo jisme name or gollage me messing value ho
B2 = df.dropna(subset=['name','college'])
print('\n** :delet the null value collage & name: **\n',B2)
# ///////////////////////////
# fillna messing value at put new value(serise and dtaframe At Work)
B3 = df['name'].fillna('unknow_name')
print('i Apply serise\n',B3)
print('\n')
B4 =df.fillna('not_name')
print('\n i apply dataframe\n',B4)
# ///////////////////////////////////
# droup dublicate value serise and dataframe
marks = pd.DataFrame([
    [11,22,33,4455],
    [55,77,11,33,66],
    [11,11,11,11,11],
    [44,11,11,77,11]
],columns=['iq','marks','packag','avg','hindi'])
A = marks.drop_duplicates()
print(A)
AS = marks.drop_duplicates()
print(AS)
# find the  last match played by virat kohli in delhi
data4 = pd.read_csv('ipl-matches_data.csv')
print(data4)