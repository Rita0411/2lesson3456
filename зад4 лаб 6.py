import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
mean_all = df['Total day calls'].mean()
print('Среднее по всему датафрейму:', mean_all)
states_df = df.groupby('State')['Total day calls'].mean()
states_df = states_df.reset_index()  
result_df = states_df[states_df['Total day calls'] > mean_all]
print(result_df)