"""语法练习：14 个最小例子，每个 2-4 行，跑一遍就能看到输出。

怎么用：
    1. 直接运行：python learn_syntax.py
    2. 一边看输出，一边回到这个文件对照是哪几行print出来的
    3. 把某行的数字改掉，再跑一次，看输出怎么变

不要背，只要"哦，原来是这个意思"就够了。
"""

print("=" * 50)
print("01 变量 = 给一个东西起名字")
print("=" * 50)
x = 5
name = "电池"
print(x, name)


print("\n" + "=" * 50)
print("02 字符串 = 用引号包起来的文字")
print("=" * 50)
print("B0005")
print("B0005" + "B0006")      # 加号=拼接
print(len("B0005"))            # len=长度


print("\n" + "=" * 50)
print("03 列表 = 一串东西，用方括号，逗号隔开")
print("=" * 50)
cells = ["B0005", "B0006", "B0007"]
print(cells)
print(cells[0])                # 方括号里写数字=取第几个，从0开始数
print(len(cells))


print("\n" + "=" * 50)
print("04 字典 = 键值对，用花括号，冒号连接")
print("=" * 50)
info = {"容量": 1.86, "循环": 168}
print(info["容量"])            # 用键取对应的值


print("\n" + "=" * 50)
print("05 比较 = 得到 True（真）或 False（假）")
print("=" * 50)
print(1.86 > 1.5)
print(3 == 3)                  # 两个等号是"判断相等"，一个等号是"赋值"


print("\n" + "=" * 50)
print("06 if = 如果...就...，靠缩进决定哪几行归它管")
print("=" * 50)
n = 3
if n > 2:
    print("n 大于 2")          # 前面空4格，表示这行属于 if
else:
    print("n 不大于 2")


print("\n" + "=" * 50)
print("07 for = 把一串东西挨个拿出来处理")
print("=" * 50)
for c in ["B0005", "B0006"]:
    print("正在处理", c)      # 空4格，属于 for 的循环体


print("\n" + "=" * 50)
print("08 函数 = 把一段操作打包，起个名字，以后随叫随用")
print("=" * 50)


def double(v):                 # def = 定义一个函数，v 是传进来的东西
    return v * 2               # return = 把结果交出去


print(double(4))               # 调用：名字 + 括号 + 要传的值
print(double(100))


print("\n" + "=" * 50)
print("09 f-string = 在文字里插入变量的值，引号前加个 f")
print("=" * 50)
cell = "B0005"
cap = 1.86
print(f"{cell} 的容量是 {cap} Ah")   # 花括号里写变量名，会自动替换成值


print("\n" + "=" * 50)
print("10 import = 借用别人写好的工具箱")
print("=" * 50)
import math

print(math.sqrt(9))            # math 是工具箱，sqrt 是里面的工具，用点连接


print("\n" + "=" * 50)
print("11 表（DataFrame）= 一张带列名的表格，pandas 的核心")
print("=" * 50)
import pandas as pd

df = pd.DataFrame({
    "cell": ["B0005", "B0005", "B0006"],
    "cap": [1.86, 1.80, 2.05],
})
print(df)
print("\n形状（行数, 列数）:", df.shape)


print("\n" + "=" * 50)
print("12 筛选行 = df[条件]，Excel 里的'筛选'")
print("=" * 50)
print(df[df["cap"] > 1.9])


print("\n" + "=" * 50)
print("13 分组求平均 = groupby，Excel 里的'数据透视表'")
print("=" * 50)
print(df.groupby("cell")["cap"].mean())


print("\n" + "=" * 50)
print("14 加一列 = 直接给一个新列名赋值")
print("=" * 50)
df["soh"] = df["cap"] / 2.0    # 新列 soh = 每一行的 cap 除以 2
print(df)
