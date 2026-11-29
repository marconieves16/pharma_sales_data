"""
1-What are the total sales quantities for each drug category (ATC code)?

2-Which individual drug brands have the highest total sales?

3-Which three drugs have the highest sales in January 2015, July 2016, September 2017.

4-Which drug has sold the most often in 2017?

5-Which drug category has the highest average daily sales?

6-Are respiratory drugs (R03) sold more during specific months?
"""

# Imports
import pandas as pd
# import matplotlib.pyplot as plt

df = pd.read_csv("salesdaily.csv")
# print(df)

# 1 - What are the total sales quantities for each drug category (ATC code)?
drug_columns = ['M01AB', 'M01AE', 'N02BA', 'N02BE', 'N05B', 'N05C', 'R03', 'R06']
df_1 = pd.DataFrame()
df_1["total_sales"] = df[drug_columns].sum()
print('total sales quantities for each drug category (ATC code)', df_1)

# 2 - Which individual drug brands have the highest total sales?
print('drug with the highest total sales',
       df_1['total_sales'].sort_values(ascending=False))
