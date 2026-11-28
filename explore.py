# Exercise 1: Pandas DataFrame

import pandas as pd

df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: The mechanics of Boolean filtering
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

#Exercise 3: Generating leaderboards with sorting
top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)

#Exercise 4: Compound filtering and the ampersand rule
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(big_south)

#Exercise 5: Vectorized math for calculated columns
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())

#Exercise 6: Categorical Aggregation Methods

#Method 1
print(df['region'].unique())

#Method 2
print(df['region'].value_counts())

#Exercise 7: Subsetting Columns and Bracket Syntax
df_subset = df[['region', 'product', 'revenue']]
print(df_subset.shape)

#Exercise 8: Saving the artifact cleanly
df.to_csv('data/explored.csv', index=False)