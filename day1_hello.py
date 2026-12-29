"""
第 1 周 Day 1：从 C 语言过渡到 Python 的第一个脚本
运行方式：在终端激活 conda activate ai_study 后，执行 python day1_hello.py
"""
import sys

# 1. 动态类型：不需要像 C 那样写 int / float / char*，赋值自动确定类型
name = "同学"
target_weeks = 12
is_ready = True

# 2. f-string 格式化输出：比 C 的 printf("%s ... %d\n", ...) 简洁得多，且自带换行
print(f"你好，{name}！欢迎开启 {target_weeks} 周 AI 复试项目之旅。")
print(f"当前 Python 版本：{sys.version.split()[0]}")
print(f"当前 Python 路径：{sys.executable}")

# 3. 缩进代替 C 的大括号 {}，且行尾不需要分号 ;
if is_ready:
    print("环境状态：正常！")

# 4. 循环：range(1, 6) 生成 1, 2, 3, 4, 5（左闭右开，类似 C 的 for (int i = 1; i < 6; i++)）
squares = []  # 动态数组（列表），不需要像 C 那样提前声明固定长度
for i in range(1, 6):
    squares.append(i * i)

print("1~5 的平方：", squares)

# ==========================================
# Day 1 动手练习（试着把下面两个函数补充完整）：
# ==========================================

# 练习 1：打印九九乘法表（提示：print(..., end="\t") 可以不换行，用制表符隔开）
def print_multiplication_table():
    for i in range(1, 10):
        for j in range(1,i+1):
            print(f"{j}*{i}={i*j}", end="\t")
        print()

print_multiplication_table()


# 练习 2：判断一个正整数 n 是否为素数，返回 True 或 False
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(1))  # True")