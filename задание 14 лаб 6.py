import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
df = pd.DataFrame({
    'x': [1, 2, 3, 4],
    'y': [5, 6, 7, 8]
})

df['sum'] = df['x'] ** 2 + df['y'] ** 2

print(df)