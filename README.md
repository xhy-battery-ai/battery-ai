# battery-ai

锂离子电池健康状态（SOH）预测的入门项目：从 NASA 公开老化数据出发，做数据处理、可视化，后续接入机器学习模型。

> 目标不是复现某篇论文，而是走完"真实数据 → 清洗 → 特征 → 模型 → 可交互结果"的完整链路。

## 数据来源

| 项目 | 说明 |
| --- | --- |
| 实验来源 | NASA Ames Prognostics Center of Excellence（Saha & Goebel, 2007） |
| 实验对象 | 34 块 18650 锂离子电池，额定 2 Ah，9 组测试程序，环境温度 4–44 ℃ |
| 使用范围 | 经典四块：B0005 / B0006 / B0007 / B0018（室温 24 ℃，2 A 放电） |
| 逐循环汇总值 | [lemonergy.com](https://lemonergy.com/data/ageing/nasa-pcoe/) 由 NASA 原始 .mat 文件计算，每充放电循环一行 |
| 原始数据 | [NASA PCoE Data Set Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/) |

引用格式：

> B. Saha and K. Goebel (2007). "Battery Data Set", NASA Prognostics Data Repository,
> NASA Ames Research Center, Moffett Field, CA.

## 目录结构

```
battery-ai/
├── hello.py              # 环境自检：pandas 读写 + 画图
├── nasa_capacity.py      # 主脚本：载入 NASA 数据、清洗、算 SOH、画图
├── data/                 # 原始与处理后数据（不入库，脚本会自动下载）
├── figures/              # 输出图
└── requirements.txt
```

## 环境与运行

```bash
conda create -n battery python=3.11 numpy pandas matplotlib -y
conda activate battery

python hello.py           # 环境自检
python nasa_capacity.py   # 主分析，本地无数据时自动下载
```

> 本项目开发环境：Windows + Miniconda，Python 3.11.18，pandas 3.1.0，numpy 2.4.6，matplotlib 3.11.2

## 当前结果

脚本对原始数据做了两步处理：

1. **只保留 4 块经典电池**，避免不同工况混在一起比较
2. **剔除放电容量 < 0.5 Ah 的异常循环**（电压瞬间跌破截止电压或采集中断导致，共 3 条）——这些点不是真实衰减，留着会让曲线出现假断崖，也会污染后续模型

SOH 定义为：`当前放电容量 / 该电池前 5 个循环的容量均值`。

| 电池 | 循环数 | 首循环容量 (Ah) | 末循环容量 (Ah) | 衰减幅度 |
| --- | --- | --- | --- | --- |
| B0005 | 168 | 1.866 | 1.330 | 28.7% |
| B0006 | 168 | 2.050 | 1.207 | 41.1% |
| B0007 | 168 | 1.921 | 1.458 | 24.1% |
| B0018 | 132 | 1.871 | 1.364 | 27.1% |

![容量衰减与 SOH](figures/capacity_fade.png)

## 路线图

- [x] 环境搭建（Miniconda + VS Code + Git）
- [x] 跑通第一个 pandas 脚本
- [x] 接入 NASA 公开数据集，完成清洗与可视化
- [ ] 构造特征（前 N 个循环的容量斜率、内阻代理量、电压区间统计）
- [ ] 基线模型：线性回归 / 随机森林，预测剩余寿命
- [ ] 深度学习模型：LSTM / 1D-CNN 对比
- [ ] 封装为可交互 demo（输入前 30 个循环，输出预测寿命）
