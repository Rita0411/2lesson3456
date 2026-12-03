import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
small_df = df.loc[[100, 102, 104], ['State', 'Churn']]
print(small_df)