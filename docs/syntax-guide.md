# Python 语法对照表（配合 `learn_syntax.py` 使用）

零基础看不代码，通常不是"不会编程"，而是**没有把符号和中文对上号**。
先把下面这 14 个符号认下来，再回去看 `nasa_capacity.py`，你会发现大部分行都能猜出来。

## 一、先认 14 个符号

| 符号 / 关键字 | 中文意思 | 类比 | 在 `nasa_capacity.py` 里 |
| --- | --- | --- | --- |
| `=` | 赋值：把右边的值放进左边的名字 | 给抽屉贴标签 | `URL = "https://..."` |
| `"文字"` | 字符串，引号里的都算文字 | Excel 里的文本单元格 | `"B0005"` |
| `[...]` | 列表：一串东西 | 一列数据 | `CELLS = ["B0005"]` |
| `{键: 值}` | 字典：按名字查内容 | 通讯录 | `{"容量": 1.86}` |
| `#` | 注释，后面到行尾都不执行 | 便签 | `# 1. 只保留经典的四块电池` |
| `"""..."""` | 多行注释，常用来写说明 | 文件抬头说明 | 文件第 1–16 行 |
| `if` / `else` | 如果…就…，否则… | Excel 的 IF 函数 | `if not RAW.exists():` |
| `for x in y:` | 把 y 里的东西挨个取出来 | 逐行扫表 | `for cell in CELLS:` |
| `def 名字():` | 定义函数：把一段操作打包 | 把一串操作存成"宏" | `def load_raw():` |
| `return` | 把结果交出去 | 函数的结果单元格 | `return pd.read_csv(RAW)` |
| `import` | 借用别人写好的工具箱 | 加载插件 | `import pandas as pd` |
| `f"..."` | 在文字里插入变量 | 邮件模板的占位符 | `f"图已保存：{FIG_DIR}"` |
| **缩进（空 4 格）** | 表示"这几行属于上面那句" | 大纲的层级 | `if` 下面那几行 |
| `.` 点 | "里面的"：工具箱里的工具、表里的列 | 文件夹层级 | `pd.read_csv`、`df["cell"]` |

**最容易绊住新手的两个：**

1. **缩进不是排版，是语法。** 该空 4 格的地方不空，程序直接报错 `IndentationError`。
2. **`=` 和 `==` 不一样。** `x = 5` 是"放进去"，`x == 5` 是"问是不是等于"。

## 二、逐行读懂 `nasa_capacity.py` 的骨架

去掉注释和画图，整个脚本就这 7 件事：

```python
# ① 准备好要用的工具和地址
from pathlib import Path        # 处理文件路径的工具
import pandas as pd             # 表格工具
import matplotlib.pyplot as plt # 画图工具

URL   = "https://..."           # 数据在哪
CELLS = ["B0005"]               # 只关心哪几块电池

# ② 定义"读数据"这个动作
def load_raw():
    if not RAW.exists():        # 如果本地没有这个文件
        下载它
    return pd.read_csv(RAW)     # 读成一张表，交出去

# ③ 主流程
def main():
    df = load_raw()                              # 拿到表
    df = df[df["cell"].isin(CELLS)]              # 只留指定的电池
    df = df[df["discharge_ah"] > 0.5]            # 只留正常循环
    df["soh"] = df["discharge_ah"] / baseline    # 加一列 SOH
    df.to_csv(...)                               # 存成新表
    plt.plot(...)                                # 画线
    plt.savefig(...)                             # 存图

main()                                           # 真正开始执行
```

`from ... import` / `import` 那段是"准备工具"，`def` 那段是"打包动作"，`main()` 是"按顺序干活"，最后一行 `main()` 是"发令枪"。**任何脚本基本都是这个结构。**

## 三、遇到看不懂的一行，用这三步

1. **先切词**：把一行按空格和点号断开，逐个看。
   例：`df = df[df["cell"].isin(CELLS)].copy()`
   → `df` `=` `df[` `df["cell"]` `.isin(` `CELLS` `)]` `.copy()`

2. **找出你真不认识的**：大概率只有一个词，比如 `isin`。
   其余你能认出：`df` 是表、`["cell"]` 是那一列、`CELLS` 是你定义的列表。

3. **猜大意 + 验证**：`isin(CELLS)` 猜作"是否在这个列表里"，然后去 `learn_syntax.py` 或直接改代码试，看结果对不对。

**绝大多数时候，一行代码里你只需要查一个词。** 整段看不懂，是因为把 10 个词当成一个整体看了。

## 四、下一步

- 跑一遍 `python learn_syntax.py`，看第 11–14 节（表格操作），那就是你项目里用得最多的部分
- 打开 `nasa_capacity.py`，用上面的"三步法"逐行读 `main()` 函数
- 有不认识的行，把那一行发出来单独问，比自己琢磨半小时快
