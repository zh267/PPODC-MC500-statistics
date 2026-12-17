# Data provenance

The two SHA-256 values below refer to the source files **before** the public dataset was prepared. All 1,500 rows and the first nine columns of the original trial log were retained in the same order and at the recorded precision. Six constant configuration columns were omitted. The original summary was renamed to `data/summary_original.csv` without changing its contents.

For the checksums of the files in this download, see [SHA256SUMS](SHA256SUMS). The table below documents provenance. It cannot be used to check the reduced trial file directly.

# 来源与处理范围

下列源文件保存在每种方法 500 次的实验资料中。两个文件均与同期返修包内同名文件逐字节一致。

| 原文件 | 原文件 SHA-256 | 本包处理 |
|---|---|---|
| monte_carlo_trials_500_each.csv | `f876e7ac2e091a8420618be6dc96529b6112031fb54bfe26cac89e8d3bdc94f5` | 保留前 9 列全部 1,500 行，不对数值重新舍入 |
| monte_carlo_summary_500_each.csv | `5dcec05558617cc916d043926250fc0a2b5dd2c5071a4276d66add4b50a99e8c` | 原样保留，文件名改为 summary_original.csv |

复核时逐一检查每种方法的试验编号、严格包络判据、任务未完成编号及各项汇总值。原始逐次结果是本包的统计起点。现有记录不包含逐采样点总残差，因此不能从该包反推理论假设是否在每一时刻都成立。
