import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
avg_intl = df['Total intl minutes'].sum() / df['Total intl calls'].sum()
print('Средняя длительность международного звонка:', avg_intl)