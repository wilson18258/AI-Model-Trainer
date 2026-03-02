import pandas as pd
df = pd.read_csv("day6data.csv")
df["年龄"].fillna(0,inplace=True)#空值改成0
df["年龄"]=pd.to_numeric(df["年龄"],errors='coerce')
df = df.dropna(subset=['年龄'])#找到不符合要求的数据并删除
df = df.drop_duplicates()#去除重复项
print(df)
#df.to_csv("clean_data3.csv",index=False)