for i in range(1,11):
    print(i)
score = 20
if score >= 60:
    print("及格")
else:
    print("不及格")
def seeHello():
    print("你好,AI工程师")
seeHello()
a = 2
b = 3
def addNum(x,y):
    return x + y
print(addNum(a,b))
def level(a):
    if a>=90:
        return "优秀"
    elif a>=60:
        return "合格"
    else:
        return "不合格"
print(level(200))
import random
print (random.randint(1,10))
import time
print("开始")
time.sleep(1)
print("1秒后")
import my_tool
print(my_tool.add(18,70))
def clean_data(text):
    return text.strip()
data = " I am AI training data "
print(clean_data(data))
def clean_text(text):
    return text.strip().lower()
print(clean_text(" I am AI training dAta "))