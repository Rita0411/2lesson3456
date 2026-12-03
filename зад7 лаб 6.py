import pandas as pd 
df = pd.read_csv(r"C:\Users\admin\OneDrive\Рабочий стол\itogsat\telecom_churn.csv")
both = df[(df['International plan'] == 'Yes') & (df['Voice mail plan'] == 'Yes')]
share_both = len(both) / len(df)
print('Доля клиентов с обоими тарифами:', share_both)
share_intl = len(df[df['International plan'] == 'Yes']) / len(df)
share_vmail = len(df[df['Voice mail plan'] == 'Yes']) / len(df)
print('Доля с international plan:', share_intl)
print('Доля с voice mail plan:', share_vmail)