#задание 2 лаб6
import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
#Среднее для одного выбранного штата (например, NY)
ny_df = df[df['State'] == 'NY']
mean_ny = ny_df['Total day calls'].mean()
print('Среднее для штата NY:', mean_ny)
