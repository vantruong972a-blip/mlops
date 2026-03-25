import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle
import os

df = pd.read_csv("data/car.csv")

# bỏ cột không cần
df = df.drop(["car_ID", "CarName"], axis=1)

# CHỈ dùng 5 feature
X = df[["symboling", "horsepower", "enginesize", "citympg", "highwaympg"]]
y = df["price"]

# chia train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# train model bằng Thuật toán Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)

# tạo thư mục models
os.makedirs("models", exist_ok=True)

# lưu model
pickle.dump(model, open("models/car_model.pkl", "wb"))

print("Train xong!")