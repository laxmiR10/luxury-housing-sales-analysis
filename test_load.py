from src.cleaning.load_data import load_raw_data

df = load_raw_data()
print(df.shape)
print(df.head(3))
