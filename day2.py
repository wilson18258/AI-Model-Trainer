print("hello")
a = 10
lst =[10,20,30]
data = ["第一条数据","第二条","第二条","第三条"]
print(data[:2])
print(data[1:3])
lst = [11,22,33,44]
for i in lst:
    print(i)
lst = [1,2,3]
lst.append(4)
lst.remove(2)
lst[0] = 99
print(lst)
person = {
    "name" : "张三",
    "age" : 33,
    "job" : "ai训练师"
}
print(person["name"])
#字典增删改查
d = {"a":1,"b":"2"}
d["c"] =3 #增
del d["a"] #删
d["b"] = 99 #改
print(d) #查
tel = {
    "小王":"13888888888",
    "小李":"13777777777"
}
print(tel["小王"])
score = {
    "语文":80,
    "数学":90,
    "英语":85
}
for k,v in score.items():
    print(k,v)

