import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
unique_count = df['Area code'].nunique()
print('Число уникальных Area code:', unique_count)