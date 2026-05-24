# Python 基础笔记

## 变量与数据类型

Python 是动态类型语言，变量不需要声明类型。

常见数据类型：
- int: 整数，如 1, 100, -5
- float: 浮点数，如 3.14, -0.5
- str: 字符串，如 "hello", 'world'
- bool: 布尔值，True 或 False
- list: 列表，如 [1, 2, 3]
- dict: 字典，如 {"name": "Alice"}

使用 type() 函数可以查看变量类型。

## 控制流

Python 使用缩进来表示代码块。

if 语句：
if x > 0:
    print("正数")
elif x == 0:
    print("零")
else:
    print("负数")

for 循环用于遍历可迭代对象：
for i in range(5):
    print(i)

while 循环在条件为真时持续执行：
while count < 10:
    count += 1

## 函数

使用 def 关键字定义函数：

def add(a, b):
    return a + b

函数可以有默认参数、可变参数和关键字参数。
使用 return 返回值，没有 return 则返回 None。

## 列表推导式

列表推导式提供了一种简洁创建列表的方式。

语法：[expression for item in iterable if condition]

示例：
squares = [x**2 for x in range(10)]
even_squares = [x**2 for x in range(10) if x % 2 == 0]
