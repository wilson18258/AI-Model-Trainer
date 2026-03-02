import pandas as pd
df = pd.read_csv("data.csv")
print(df.head())
print(df.info())
print(df.columns)
df_filtered=df[["第1列","第2列"]]
df=df[df["第1列"]>30]
df["第4列"]=df["第4列"].str.strip()
print(df["第4列"])
df = df.drop_duplicates()
df = df.dropna()
df= df.reset_index(drop=True)
print("清洗完成")
df.to_csv("clean_data.csv",index=False)
print("保存新文件成功")
