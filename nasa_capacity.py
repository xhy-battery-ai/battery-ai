"""NASA PCoE 电池数据集：容量衰减与 SOH 计算。

数据来源：
    NASA Ames Prognostics Center of Excellence (Saha & Goebel, 2007)
    逐循环汇总值来自 https://lemonergy.com/data/ageing/nasa-pcoe/cycles.csv
    （NASA 原始 .mat 文件为 charge/discharge/impedance 时序记录，
      这里用的是从原始文件算出的每个充放电循环一行的汇总值）

运行：
    python nasa_capacity.py

输出：
    data/processed/capacity_clean.csv   清洗后的逐循环容量表
    figures/capacity_fade.png           四块电池的容量衰减曲线
    figures/soh_fade.png                健康状态 SOH 曲线
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

URL = "https://lemonergy.com/data/ageing/nasa-pcoe/cycles.csv"
CELLS = ["B0005", "B0006", "B0007", "B0018"]  # 最经典的 4 块 18650，室温 24℃

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "nasa_pcoe_cycles.csv"
OUT_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "figures"


def load_raw() -> pd.DataFrame:
    """读原始 CSV；本地没有就自动下载一次。"""
    if not RAW.exists():
        RAW.parent.mkdir(parents=True, exist_ok=True)
        print(f"本地无数据，正在下载：{URL}")
        pd.read_csv(URL).to_csv(RAW, index=False)
    return pd.read_csv(RAW)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    df = load_raw()
    print(f"原始数据：{df.shape[0]} 行 × {df.shape[1]} 列，{df['cell'].nunique()} 块电池")

    # 1. 只保留经典的四块电池
    df = df[df["cell"].isin(CELLS)].copy()

    # 2. 剔除异常循环：
    #    数据集里有些循环的放电容量几乎为 0（电压瞬间跌破截止电压，
    #    或者接触不良导致采集中断），这些点不是真实的容量衰减，
    #    留着会让曲线出现假的"断崖"，也会污染后面训练的模型。
    n_before = len(df)
    df = df[df["discharge_ah"] > 0.5].copy()
    print(f"剔除放电容量 < 0.5 Ah 的异常循环：{n_before - len(df)} 行")

    # 3. 计算 SOH：当前容量 / 初始容量
    #    初始容量取每块电池前 5 个循环的均值，避免单点噪声
    baseline = df.groupby("cell")["discharge_ah"].apply(lambda s: s.head(5).mean())
    df["soh"] = df["discharge_ah"] / df["cell"].map(baseline)

    # 4. 存清洗后的数据，给后面的建模用
    out_csv = OUT_DIR / "capacity_clean.csv"
    df.to_csv(out_csv, index=False)

    summary = df.groupby("cell").agg(
        cycles=("cycle", "size"),
        first_ah=("discharge_ah", "first"),
        last_ah=("discharge_ah", "last"),
    )
    summary["fade_pct"] = (1 - summary["last_ah"] / summary["first_ah"]) * 100
    print("\n各电池概况：")
    print(summary.round(3).to_string())
    print(f"\n清洗后数据已保存：{out_csv}")

    # 5. 画容量衰减曲线
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for cell in CELLS:
        d = df[df["cell"] == cell]
        axes[0].plot(d["cycle"], d["discharge_ah"], lw=1.2, label=cell)
        axes[1].plot(d["cycle"], d["soh"] * 100, lw=1.2, label=cell)

    axes[0].set(xlabel="Cycle", ylabel="Discharge capacity (Ah)", title="Capacity fade (NASA PCoE)")
    axes[1].set(xlabel="Cycle", ylabel="SOH (%)", title="State of health")
    axes[1].axhline(80, ls="--", c="gray", lw=1)
    axes[1].text(2, 81.5, "EOL threshold 80%", c="gray", fontsize=8)
    for ax in axes:
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "capacity_fade.png", dpi=150)
    print(f"图已保存：{FIG_DIR / 'capacity_fade.png'}")

    # 单独再存一张 SOH 图（后面做简历配图方便取用）
    fig2, ax = plt.subplots(figsize=(6, 4))
    for cell in CELLS:
        d = df[df["cell"] == cell]
        ax.plot(d["cycle"], d["soh"] * 100, lw=1.2, label=cell)
    ax.axhline(80, ls="--", c="gray", lw=1)
    ax.set(xlabel="Cycle", ylabel="SOH (%)", title="NASA PCoE: State of Health")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
    fig2.tight_layout()
    fig2.savefig(FIG_DIR / "soh_fade.png", dpi=150)
    print(f"图已保存：{FIG_DIR / 'soh_fade.png'}")


if __name__ == "__main__":
    main()
