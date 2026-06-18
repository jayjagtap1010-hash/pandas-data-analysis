import pandas as pd

# df = pd.DataFrame([[1,2,3],[4,5,6],[7,8,9],[10,11,12]],columns =['a','b','c'],index=['w','x','y','z'])
# print(df.head(2))
# print(df.tail(2))

#This converts that object into a clean, standard Python list of strings
# print(df.columns.tolist())

# print(df.index)
# print(df.describe())
# print(df.info())

#This goes through every column in your DataFrame, counts the number of distinct values (ignoring NaN/missing values by default), and returns a pandas Series.
#print(df.nunique())

# print(df['a'].unique())
# print(df.shape)

#data from csv file
df = pd.read_csv("https://raw.githubusercontent.com/KeithGalli/complete-pandas-tutorial/refs/heads/master/warmup-data/coffee.csv")
# print(df.head())

#random 5 datas
# print(df.sample(5))
# print(df.sample(5,random_state=1))

#loc
# print(df.loc[[0,1,3]])
# print(df.loc[0:5])
print(df.loc[0:5,["Coffee Type","Units Sold"]])

