import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
new_df = df.groupby('State')[['Total day calls', 'Total eve calls']].mean()
new_df = new_df.reset_index()
new_df['Day > Eve'] = new_df['Total day calls'] > new_df['Total eve calls']
print(new_df)