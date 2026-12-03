#задание 3 лаб 6
import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
#Новый датафрейм со средним для каждого штата
states_df = df.groupby('State')['Total day calls'].mean()
states_df = states_df.reset_index()  
print(states_df)