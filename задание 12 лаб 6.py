import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
states_sorted = df.groupby('State')['Total day charge'].mean()
states_sorted = states_sorted.sort_values()

print(states_sorted)