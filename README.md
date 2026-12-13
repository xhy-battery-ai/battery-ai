# battery-ai

锂离子电池健康状态（SOH）预测 —— 从公开数据集出发的入门项目。

## 环境

- Python 3.11（conda 环境名 `battery`）
- 解释器路径：`C:\dev\miniconda3\envs\battery\python.exe`

## 文件

| 文件 | 作用 |
| --- | --- |
| `hello.py` | 第一个脚本：读 CSV、做聚合、画图 |
| `sample_cycle.csv` | 自造的电池循环数据（容量随循环衰减） |
| `capacity_curve.png` | 脚本输出的图 |

## 运行

```
C:\dev\miniconda3\envs\battery\python.exe hello.py
```

## 进度

- [x] 环境搭好
- [x] 跑通第一个 pandas 脚本
- [ ] 下载 NASA / Severson 公开数据集
- [ ] 复现 baseline 模型
- [ ] 做成可交互 demo
