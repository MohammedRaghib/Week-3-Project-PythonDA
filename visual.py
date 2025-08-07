import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-18/food_consumption.csv"
df = pd.read_csv(url, sep=',')

east_africa_countries = ['Kenya', 'Uganda', 'Tanzania', 'Rwanda', 'Ethiopia']
east_africa_df = df[df['country'].isin(east_africa_countries)]

avg_co2_east_africa = east_africa_df.groupby('food_category')['co2_emmission'].mean().sort_values(ascending=False)
print("Average CO2 emission per person by food category in East Africa:")
print(avg_co2_east_africa)

beef_data_east_africa = east_africa_df[east_africa_df['food_category'] == 'Beef']
plt.figure(figsize=(10, 6))
plt.bar(beef_data_east_africa['country'], beef_data_east_africa['consumption'], label='Consumption (kg/person/year)', color='skyblue')
plt.bar(beef_data_east_africa['country'], beef_data_east_africa['co2_emmission'], label='CO2 Emission (kg/person/year)', color='salmon', alpha=0.7)
plt.title('Beef Consumption vs. CO2 Emission in East Africa')
plt.xlabel('Country')
plt.ylabel('Amount')
plt.legend()
plt.show()

animal_products = ['Beef', 'Lamb & Goat', 'Pork', 'Poultry', 'Fish', 'Milk - inc. cheese', 'Eggs']
df['product_type'] = df['food_category'].apply(lambda x: 'Animal' if x in animal_products else 'Non-Animal')
co2_by_product_type = df.groupby('product_type')['co2_emmission'].sum()
print("\nTotal CO2 emissions by product type (Animal vs. Non-Animal):")
print(co2_by_product_type)

beef_emissions_by_country = df[df['food_category'] == 'Beef'].set_index('country')['co2_emmission']
print("\nBeef CO2 emissions per country (kg/person/year) for mapping:")
print(beef_emissions_by_country.head())

plt.figure(figsize=(14, 8))
sns.boxplot(x='food_category', y='co2_emmission', data=df)
plt.title('CO2 Contributions of Food Categories')
plt.xticks(rotation=45, ha='right')
plt.xlabel('Food Category')
plt.ylabel('CO2 Emission (kg/person/year)')
plt.tight_layout()
plt.show()

total_emissions_by_country = df.groupby('country')['co2_emmission'].sum().sort_values(ascending=False)
top_10_countries = total_emissions_by_country.head(10)
print("\nTop 10 Countries with highest total CO2 emissions from food:")
print(top_10_countries)

plt.figure(figsize=(12, 7))
sns.barplot(x=top_10_countries.index, y=top_10_countries.values, palette='viridis', hue=top_10_countries.index, legend=False)
plt.title('Top 10 Countries by Total CO2 Emissions from Food')
plt.xlabel('Country')
plt.ylabel('Total CO2 Emission (kg/person/year)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()