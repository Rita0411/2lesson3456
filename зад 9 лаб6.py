import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
import matplotlib.pyplot as plt

df = pd.read_csv('telecom_churn.csv')

# Среднее по столбцу True/False дает долю True (долю оттока)
churn_df = df.groupby('Customer service calls')['Churn'].mean()
churn_df = churn_df.reset_index()
churn_df.columns = ['Звонки в поддержку', 'Доля оттока']

print(churn_df)

# Строим столбчатый график
churn_df.plot(x='Звонки в поддержку', y='Доля оттока', kind='bar')
plt.show()