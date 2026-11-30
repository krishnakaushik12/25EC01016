import pandas as pd

df = pd.read_csv('mosfet_output.csv')
print(df.columns)
print(df.shape)
print(df.describe())
