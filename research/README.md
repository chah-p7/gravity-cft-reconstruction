# 从路径积分到万有迹

[研究主页](../README.md) · [六篇主线证明](../proofs/README.md) · [早期专题](../notes/README.md)

如果只知道谐振子的热配分函数，能否读出坐标算符的矩阵元？从这个问题开始，先让插入位置、边界态和测量次序进入计算，再看相对迹怎样记住这些数据。

## 物理路线

[Einstein 尺度消元](Einstein_Scale_zh.md) · [有限次上同调消失](Einstein_Scale_Cohomology_zh.md)。保留形状微分的复形正合，只对尺度取微分的相对复形则可有非零一次类。

[统一主稿 · 量子晶体、相对万有迹与重整化](../QUANTUM_THEORY_zh.md) 从场叠和作用量出发，依次构造几何相对迹、尺度流、BV 实现及实验读出。第 10 节汇总各定理的适用范围。

[量子晶体与几何相对迹](Quantum_Crystal_Geometric_Trace_zh.md) · [计算检验](../tests/test_quantum_crystal.py)。从两态链、有限群和二阶规范场到导出交与连续 Yang–Mills。

1. [切开路径积分以后](papers/QFT_from_Cuts_zh.pdf) · [TeX](papers/QFT_from_Cuts_zh.tex)（18 页）。从谐振子读出态空间，经过分部积分与 BV，构造自由场，再用四次势和相共存检验适用范围。
2. [路径积分里的万有迹](papers/Path_Integral_Physics_zh.pdf) · [TeX](papers/Path_Integral_Physics_zh.tex)（6 页）。查阅缝合公式、实时间响应和真空选择的物理含义。
3. [全标记相对万有迹与真空重构](papers/KG_Marked_Reconstruction.pdf) · [TeX](papers/KG_Marked_Reconstruction.tex)（9 页）。计算 Klein–Gordon 场的局域上同调、Fock 表示和因果传播子。最后三节区分操作重构、指定相的响应与跨相唯一性。

## 猜想 A 的连续模型

配合[相对重构定理与反例](../proofs/01c-relative-reconstruction.md)阅读。下列三稿分别检验物理条件和具体模型，一般非微扰完备化仍待证明。

1. [猜想 A 的物理条件能放宽到哪里](BV_Weiss_Physical_Criteria_zh.md)
2. [连续四次振子的 BV 收缩、物理能量估计与 Weiss 余下降](BV_Energy_Weiss_Quartic_QM_zh.md)
3. [从二点响应到局域 BV 收缩](BV_Response_phi4_2_zh.md)

## 猜想 A∞ 的第二层

[猜想 A∞ 第二层的相对迹重构与实验实现](A_infty_II_Relative_Trace_zh.md) · [PDF，20 页](papers/A_infty_II_Relative_Trace_zh.pdf) · [算例检验](../tests/verify_A_infty_II.py)

固定 $S=H^0_{\rm int}(A)$，研究带标架余环与导出代数的双向重构。第 5–7 节列出几何切割、参数族下降与实验弱等价的条件。第 8、10 节分别说明零次读数和正能谱的限制。一般非微扰场论是否满足这些条件仍须逐项验证。

[续篇　零次实验商与导出局部化](A_infty_II_Observable_Quotient_zh.md) 将端点推广到 $S=H^0(A)/I$，证明余单位纤维的次数判据和保留相对迹的乘法判据，并计算双扇区往返类。

[带记忆的几何重构定理](A_infty_II_Geometric_Reconstruction_zh.md) · [PDF，15 页](papers/A_infty_II_Geometric_Reconstruction_zh.pdf)

在 E1–E4 条件下，从独立端装置的局部校准推出几何缝合与带系数的 Hochschild 迹公式，再由带标架的相对迹恢复开放代数。第 8–9 节给出无限维辅助寄存器的正规放大，第 12 节给出单个切口的回接检验。

## 证明路线

| 问题 | 研究稿 |
|---|---|
| 局域操作何时决定整体 | [猜想 A 的检验](notes/Universal_Trace_Conjecture_A_zh.md) → [局域探针与同伦余下降](notes/Universal_Trace_A_Probe_Descent_zh.md) |
| BV 推前如何给出积分 | [BV 量子化的两种迹](notes/BV_Stack_Trace_zh.md) |
| 物理正性落在哪一层 | [从导出反射配对到万有迹](notes/Derived_Hermitian_Trace_zh.md) |
| 哪些读数能够区分真空 | [配分函数的导出模空间](notes/Partition_Function_Derived_Moduli_zh.md) → [真空完备性与相对迹](notes/Vacuum_Completeness_Relative_Trace_zh.md) |
| 从振幅能够重构多少结构 | [从万有迹到量子场论](notes/Universal_Trace_QFT_Reconstruction_zh.md) → [无条件重构问题与适用边界](notes/Unconditional_Trace_Reconstruction_zh.md) |

## English research drafts

- [Universal traces in quantum field theory](papers/Universal_Traces.pdf) · [TeX](papers/Universal_Traces.tex)
- [The Partition Function as a Trace: From BV to Hochschild Cohomology Class](papers/BV_and_Hochschild.pdf) · [TeX](papers/BV_and_Hochschild.tex)
- [A contact obstruction to the time-slice comparison](papers/Cauchy_Contact_Obstruction.pdf) · [TeX](papers/Cauchy_Contact_Obstruction.tex)

**待独立复核。** 最后一篇针对 [Benini 等的 Open Problem 5.6](https://arxiv.org/abs/2412.07318v2) 提出候选反例。论证与原文的普通范畴比较定理有冲突。第 5 节讨论中间嵌入的相对紧性，第 6 节给出同伦可加性消去该特定障碍的条件。一般同伦可加情形的等价性仍未解决。

## 编译

PDF 与同名源码放在一起。安装 XeLaTeX、Cambria、Cambria Math 和 Calibri。中文稿另需 xeCJK、宋体和微软雅黑，其他平台可修改导言区的字体设置。在仓库根目录运行

```sh
cd research/papers
latexmk -xelatex -halt-on-error QFT_from_Cuts_zh.tex
```

其余稿件替换文件名即可。仓库中的算例测试不验证一般定理，阅读时请保留各稿的假设和文献归属。
