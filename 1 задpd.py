import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
mean_all = df['Total day calls'].mean()
print('Среднее по всему датафрейму:', mean_all)

