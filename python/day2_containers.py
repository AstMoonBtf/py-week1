"""
第 1 周 Day 2：列表切片（list slicing）、字典（dict）与推导式
运行方式：在 VS Code 中点右上角 ▶ 运行
"""

# ==========================================
# 一、列表（list）与切片（和 range 一样：左闭右开）
# ==========================================
nums = [10, 20, 30, 40, 50]
print("第一个元素:", nums[0])
print("最后一个元素:", nums[-1]) 
print("最后一个元素:",nums[len(nums)-1])     # 负索引从后往前数
print("切片 [1:4]:", nums[1:4])       # 下标 1, 2, 3 -> [20, 30, 40]
print("切片 [1:]:", nums[1:])         # 下标 1, 2, 3, 4 -> [20, 30, 40, 50]
print("前 3 个 [:3]:", nums[:3])
print("每隔一个 [::2]:", nums[::2])
print("一键反转 [::-1]:", nums[::-1])

# 注意引用坑：b = nums 只是起别名（类似 C 指针），b = nums[:] 才是真拷贝
alias = nums
copy_nums = nums[:]
alias[0] = 999
print("改 alias 后，原 nums 也变了:", nums)
print("但 copy_nums 没受影响:", copy_nums)

# ==========================================
# 二、字典（dict）：底层是 408 学的哈希表，O(1) 查找
# ==========================================
scores = {"数据结构": 90, "计组": 85}
scores["操作系统"] = 92                 # 新增 / 修改
print("安全查询计网（不存在返回默认值 0）:", scores.get("计网", 0))

for subject, score in scores.items():
    print(f"  {subject} -> {score}")

for subject, score in scores.items():
    print(f" {subject} -> {score} ")

# ==========================================
# 三、列表推导式（AI 代码里非常常见）
# ==========================================
even_squares = [i * i for i in range(1, 10) if i % 2 == 0]
print("1~9 中偶数的平方:", even_squares)

# ==========================================
# Day 2 动手练习（今天或明天有空时完成）：
# ==========================================

# 练习 1：用切片一行判断一个字符串 s 是否是“回文串”（正着读反着读一样，如 "level"）
def is_palindrome(s: str) -> bool:
    if s == s[::-1]:
        return True
    else:
        return False 

print(is_palindrome("abba"))

# 练习 2：统计英文句子中每个单词出现的次数（统一转小写），按出现次数从高到低打印
# 提示：
#   text.lower().split() 可以把句子转小写并按空格拆成单词列表
#   counts[w] = counts.get(w, 0) + 1 可以统计次数
#   sorted(counts.items(), key=lambda x: x[1], reverse=True) 可以按次数降序排
def count_words(text: str) -> list[tuple[str, int]]:
    counts = {}
    for w in text.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return sorted(counts.items(), key=lambda x: x[1], reverse=True)


if __name__ == "__main__":
    # 写完后取消下面几行的注释（删掉前面的 # ）来测试：
    print("level 是回文吗:", is_palindrome("level"))
    print("python 是回文吗:", is_palindrome("python"))
    sample = "AI is fun and Python is fun and AI needs Python"
    print("词频排序结果:", count_words(sample))
    
