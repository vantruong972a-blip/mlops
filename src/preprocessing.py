import pandas as pd

df = pd.read_csv("data/car.csv")

# bỏ cột không cần
df = df.drop(["car_ID", "CarName"], axis=1)

# encode dữ liệu chữ
df = pd.get_dummies(df, drop_first=True)

# tách dữ liệu
X = df.drop("price", axis=1)
y = df["price"]

print("X shape:", X.shape)
print("y shape:", y.shape)