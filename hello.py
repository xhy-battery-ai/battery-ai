"""第一个脚本：读一个 CSV，打印前几行，画一张图。

运行方式（在 C:\dev\projects\battery-ai 目录下）：
    C:\dev\miniconda3\envs\battery\python.exe hello.py
"""

import pandas as pd
import matplotlib.pyplot as plt

# 1. 读数据
df = pd.read_csv("sample_cycle.csv")

# 2. 看一眼数据长什么样
print("数据形状（行, 列）:", df.shape)
print("\n前 5 行:")
print(df.head())

# 3. 做一点最简单的计算
print("\n各循环的平均放电容量:")
print(df.groupby("cycle")["capacity_ah"].mean())

# 4. 画图存盘
plt.figure(figsize=(6, 4))
plt.plot(df["cycle"], df["capacity_ah"], "o-")
plt.xlabel("Cycle")
plt.ylabel("Discharge capacity (Ah)")
plt.title("Capacity fade")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("capacity_curve.png", dpi=150)
print("\n图已保存为 capacity_curve.png")
