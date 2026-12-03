import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
calls_df = df.groupby('Customer service calls')['Churn'].count()
calls_df = calls_df.reset_index()
calls_df.columns = ['Число звонков в поддержку', 'Число клиентов']

print(calls_df)