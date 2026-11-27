import pandas as pd
df = pd.read_csv('/mnt/d/crypto-data/sigval/ft_okx_2025.csv')
print(df.columns.tolist())
print(df.head(3).to_string())