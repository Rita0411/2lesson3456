import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
new_df = df.groupby('State')[['Total day calls', 'Total eve calls']].mean()
new_df = new_df.reset_index()

print(new_df)