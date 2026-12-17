# Table 6 | Monte Carlo outcomes and statistical verification

**Prescribed-Performance Relay Guidance with Command–Response Disturbance Compensation**

**Quick start** — Download and extract the ZIP, then open [TABLE6.html](TABLE6.html) in a browser. It shows the full results in English and works offline. To check the numbers independently, follow [Verification](#verification).

This dataset contains all 1,500 recorded trial outcomes for Table 6. Each method has 500 records, including unsuccessful trials. The pair `(method, seed)` identifies each row. Seeds 0–499 occur exactly once for every method.

[Trial outcomes](data/trials.csv) · [Original summary](data/summary_original.csv) · [Recalculated Table 6](data/table6.csv) · [Joint counts](data/cross_table.csv) · [Data guide](data/README.md)

| Method | Task completion (95% Wilson CI) | Envelope satisfaction | Mean saturation duty |
| --- | ---: | ---: | ---: |
| PN-align | 498/500, 99.6% (98.55–99.89%) | 0/500, 0.0% | 2.897% |
| PPC-inversion | 483/500, 96.6% (94.62–97.87%) | 401/500, 80.2% | 3.270% |
| Proposed | 498/500, 99.6% (98.55–99.89%) | 484/500, 96.8% | 7.388% |

## Verification

Use Python 3.9 or later. Open a terminal in the extracted folder containing `verify.py`. The check uses only the standard library and leaves all files unchanged.

| Platform | Read-only verification |
| --- | --- |
| Windows with the Python launcher | `py -3 verify.py --checksums` |
| macOS or Linux | `python3 verify.py --checksums` |

A successful run reports two PASS lines covering the 1,500 records, the original summary, both derived tables and nine file checksums. The first check recomputes the statistics. The second compares the distributed files byte-for-byte with the SHA-256 manifest. Use the original ZIP for the checksum check because some Git clients convert line endings.

To regenerate the two derived CSVs in a working copy, run `python3 verify.py --write` (Windows, `py -3 verify.py --write`). The trial file and original summary remain unchanged.

## Reading the results

- Envelope satisfaction uses the strict test `max_normalized_error_ratio < 1` **before rounding**. Completion and envelope satisfaction have separate flags and the same denominator. In the Proposed group, 14 trials completed but exceeded the envelope and 2 trials met neither criterion.
- The mean time and saturation duty are averages of the respective trial-level fields over all 500 rows per method. Time is not restricted to successful trials. The two total duration fields sum durations across individual units within a trial. Overlapping intervals can therefore produce totals longer than the elapsed time. The reported duty uses the recorded percentages directly.
- The spread of the trial maxima uses the sample standard deviation. Q1, the median and Q3 use linear interpolation. The Wilson intervals apply to task completion.
- The two derived CSVs have Chinese column headings. In `table6.csv` the columns follow the first 15 fields of [the English-header summary](data/summary_original.csv) in the same order. The four joint outcomes in `cross_table.csv` are explained in the [English data guide](data/README.md).

## Dataset citation

Linjunhao Li, Dongjun Zhang and Hao Zhuge. *Table 6 Monte Carlo trial outcomes and statistical verification for Prescribed-Performance Relay Guidance with Command–Response Disturbance Compensation*. Version 1.0.0 (2026).

The trial data and statistical tables are available under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). When reusing the data, credit the creators, link to the dataset and license, and indicate any changes.

## Scope and provenance

The trial file preserves the first nine fields of the original log, omitting six fixed configuration fields. The original summary is unchanged. [Source file hashes](SOURCE.md) document the input files. [SHA256SUMS](SHA256SUMS) covers the distributed files.

The [original repository](https://github.com/zh267/PPODC) contains the summaries for Tables 3–5 and a historical 20-trial summary. Its software archive ([Zenodo v1](https://doi.org/10.5281/zenodo.23660447)) is separate from this dataset. Table 6 uses the labels recorded in the 500-trial dataset. The two experimental series differ in their comparison methods and evaluation samples. Do not pool their results or infer identical implementations from shared labels.

The included script verifies aggregate statistics from recorded outcomes. The dataset contains neither a simulation engine nor time histories. It cannot establish whether the residual assumptions of Proposition 1 held at every instant.

---

# 表 6 的蒙特卡洛统计资料

解压后双击 [TABLE6.html](TABLE6.html) 即可离线查看英文统计结果。Windows 可在解压目录执行 `py -3 verify.py --checksums`，macOS 或 Linux 可执行 `python3 verify.py --checksums`。核对通过后会显示两行 PASS。

本数据集用于核对《Prescribed-Performance Relay Guidance with Command–Response Disturbance Compensation》所报告的表 6。每种方法有 500 条记录，共 1,500 条。不同方法按相同编号配对，编号范围为 0 至 499。统计范围仅限本轮 500 次版本，不混入早期每种方法 20 次的汇总。

## 核对结果

| 原始标签 | 完成且满足 | 完成但未满足 | 未完成但满足 | 未完成且未满足 | 包络满足率 | 平均饱和占比 |
|---|---:|---:|---:|---:|---:|---:|
| PN-align | 0 | 498 | 0 | 2 | 0.0% | 2.897% |
| PPC-inversion | 401 | 82 | 0 | 17 | 80.2% | 3.270% |
| Proposed | 484 | 14 | 0 | 2 | 96.8% | 7.388% |

各列中的“完成”表示任务完成，“满足”表示该次试验的最大归一化误差严格小于 1。两项指标的分母均为该方法的全部 500 次试验。四格表反映两种结果如何同时出现，不能据此判断某次试验违反约束的具体原因。

## 文件说明

- `data/trials.csv` 保留原逐次统计表的前 9 列。原始顺序和原始字段值均未更改，去除了 6 列固定实验配置。所有未完成及未满足包络的记录均保留。
- `data/summary_original.csv` 为随 500 次版本保存的原汇总表，文件内容未修改。未完成试验编号的次序不影响集合核验。
- `data/table6.csv` 由逐次结果复算，按论文表 6 的精度显示。
- `data/cross_table.csv` 为三个方法的任务完成情况与包络满足情况交叉表。
- `verify.py` 只使用 Python 3.9 或更高版本的标准库，无需联网。解压后在本目录执行 `python3 verify.py` 可只读核对表格。执行 `python3 verify.py --write` 可从逐次记录重新生成表 6 和交叉表。
- `SOURCE.md` 说明源文件校验值和数据处理范围。`SHA256SUMS` 列出包内其他文件的 SHA-256 校验值。

## 统计口径

每行由方法标签与试验编号唯一确定。任务完成率为任务完成标记的平均值，区间为双侧 95% Wilson 置信区间。样本标准差按自由度 n−1 计算，四分位数采用线性插值。每种方法的平均饱和占比由各次试验提供的占比等权平均得到。平均时间取每组 500 行时间字段的均值，含未完成任务的记录。两列累计时长按试验内各个对象分别统计后求和，重叠时段可重复计入，因此累计值可超过单次试验时长。饱和占比直接使用原表的逐次百分数。

| 字段 | 含义 |
|---|---|
| method | 原记录中的方法名称 |
| seed | 配对试验编号 |
| success_all_targets | 原始任务完成标记，1 表示完成 |
| max_normalized_error_ratio | 单次试验在规定评价样本中的最大归一化误差 |
| constraint_satisfied | 包络满足标记，1 表示满足严格判据 |
| mean_hit_time_s | 该次试验报告的平均时间，单位为秒 |
| mean_saturation_duty_percent | 该次试验报告的平均饱和占比，单位为百分数 |
| total_saturation_duration_s | 该次试验汇总的饱和时长，单位为秒 |
| total_performance_violation_duration_s | 该次试验汇总的越界时长，单位为秒 |

## 适用范围

本资料可从已有逐次记录复算汇总统计，不含仿真程序及逐时间点轨迹。保留原方法标签以便追溯。两组实验的对比方法和评价样本范围有差异，同名 Proposed 也不能作为实现完全一致的证据。表 6 不能直接与早期确定性实验合并，也无法凭本资料验证连续时间模型的全部假设。
