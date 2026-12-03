import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
charge_compare = df.groupby('Churn')['Total day charge'].mean()
print(charge_compare)