import pandas as pd
df = pd.read_csv('Data.csv')

col = 'Country'
i = df.columns.get_loc(col)

d = pd.get_dummies(df[col], prefix=col)  

df = df.drop(col, axis=1)

for j, c in enumerate(d.columns):
    df.insert(i + j, c, d[c])

print(df)