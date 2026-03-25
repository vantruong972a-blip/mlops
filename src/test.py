import pandas as pd 
df = pd.read_csv("data/car.csv")

print(df.head())      # xem 5 dòng đầu
print(df.columns)     # xem tên cột
print(df.info())      # xem kiểu dữ liệu