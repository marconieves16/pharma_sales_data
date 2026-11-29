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
import matplotlib.pyplot as plt

df = pd.read_csv("salesdaily.csv")
# print(df)

# 1 - What are the total sales quantities for each drug category (ATC code)?
drug_columns = ['M01AB', 'M01AE', 'N02BA', 'N02BE', 'N05B', 'N05C', 'R03', 'R06']
df_1 = pd.DataFrame()
df_1["total_sales"] = df[drug_columns].sum()
print('total sales quantities for each drug category (ATC code)', df_1)

# Plotting 1
plt.figure(figsize=(10, 6))
df_1['total_sales'].plot(kind='bar')
plt.title('Total Sales by Drug')
plt.xlabel('Drug Category')
plt.ylabel('Total Sales')
plt.show()
                       
# 2 - Which individual drug brands have the highest total sales?
print('drug with the highest total sales',
       df_1['total_sales'].sort_values(ascending=False))

# Plotting 2
df_1['total_sales'].sort_values(ascending=False).plot(kind='bar')
plt.title('Highest Total Sales')
plt.show()

# 3 - Which three drugs have the highest sales in January 2015, July 2016, September 2017.
print('Highest sales in January 2015, July 2016, September 2017')

# Selecting the periods
january_15 = df[drug_columns][(df['Year'] == 2015) & (df['Month'] == 1)][drug_columns].sum().sort_values(ascending=False).head(3)
july_2016 = df[drug_columns][(df['Year'] == 2016) & (df['Month'] == 7)][drug_columns].sum().sort_values(ascending=False).head(3)
september_2017 = df[drug_columns][(df['Year'] == 2017) & (df['Month'] == 9)][drug_columns].sum().sort_values(ascending=False).head(3)
print(january_15, july_2016, september_2017)

# Plotting 3
plt.title('Three Highest Sales January 2015')
january_15.plot(kind='bar')
plt.xlabel('Drug Category')
plt.ylabel('Total Sales')
plt.show()

plt.title('Three Highest Sales July 2016')
july_2016.plot(kind='bar')
plt.show()

plt.title('Three Highest Sales September 2017')
september_2017.plot(kind='bar')
plt.show()
