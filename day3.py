#复习day2
#列表
lst = [10,20,30]
lst.append(40) #增
lst.remove(10)
lst[1] = 99
print(lst)
for i in lst :
    print(i)
#字典
d ={"name":"张三","sex":"男"}
d["age"] = 33
print(d)
del d["sex"]
d["name"] = "李四"
print(d)
for k,v in d.items():
    print(k,v)
score = 80
if score >= 60:
    print("及格")
else:
    print("不及格")
score = 95
if score >= 80:
    print("优秀")
elif score >= 60 :
    print("及格")
else:
    print("不及格")
for i in range(1,6):
    print(i)

i = 1
while i <= 5:
    print(i)
    i = i+1

num = 7
if num % 2 == 0:
    print("是偶数")
else:
    print("是奇数")
#猜数字
num  = 7
guess = int(input("猜猜我心里想的数字"))
if guess == 7:
    print("你好聪明")
else:
    print("猜错了")
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{j}*{i}={i*j}",end= " ")
sum = 0
for i in range(1,11):
    sum += i
print(sum)
sum1 = 0
for i in range(1,6):
    if i >3:
        sum1 += i
    print(sum1)