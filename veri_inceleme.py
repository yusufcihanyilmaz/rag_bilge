import pandas as pd

df = pd.read_csv("data/train.csv")

print("Satır, sütun sayısı:", df.shape)
print("Sütunlar:", df.columns.tolist())

ilk_satir = df.iloc[0]
for sutun in df.columns:
    print(f"\n----- {sutun} -----")
    print(ilk_satir[sutun])