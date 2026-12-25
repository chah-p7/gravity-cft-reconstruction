# 研究成果总览

[主页](README.md) · [统一主稿](QUANTUM_THEORY_zh.md) · [证明与记号](proofs/README.md) · [专题原稿](notes/README.md) · [研究稿](research/README.md) · [复算](tests/README.md)

**2026-12-25 · [整理基线 a077523](https://github.com/chah-p7/gravity-cft-reconstruction/tree/a077523bf8e22194c72c55022ed8a9edc21e0970)**。基线含 115 个文件。以下按研究问题合并不同稿本，覆盖 40 篇专题、14 篇证明、15 篇研究目录下的 Markdown 正文及统一主稿。另列 8 份 PDF 的对应稿和 25 个程序。另有 5 份 README 和 1 份 .gitignore。本文依照各稿陈述区分证明范围与待核验项，未逐式独立审定全部论证，也不据此判断首创性。

[∞ 范畴统一稿](research/Infinity_zh.md) 的第 1–10 节与本页十个主题逐项对应。第 0 节证明空间值核的线性化比较，第 11 节给出整族比较的判据。

[十个方向的证明补篇](research/Closure_zh.md) 给出逐项推导、反例和剩余假设，包括固定时空的接触检验与正 Euler 混合的最优误差界。

## 先看结论

仓库把“从局域实验到整体振幅”拆成三步。**先构造容纳全部相容记录的万有迹，再选择数值或物理态读出，最后检验读出能恢复哪些原始结构。** 最有用的结论是，保留开放切口、再切割和参数族能改变逆问题的答案。把它们提前压成闭振幅会丢失可检测的信息。

| 要解决的问题 | 优先读 | 读完应能判断 |
|---|---|---|
| 几何缝合和 RG 如何联系 | [主稿 §§2–7](QUANTUM_THEORY_zh.md)、[几何篇](research/Quantum_Crystal_Geometric_Trace_zh.md) | 哪些变量被消去，哪些边界权必须留下 |
| 如何检验局域实验是否完备 | [1C](proofs/01c-relative-reconstruction.md)、[1D](proofs/01d-reflection-reconstruction.md)、[零次商](research/A_infty_II_Observable_Quotient_zh.md) | 区分缺少几何关系、封口丢失读数和商掉高阶操作 |
| BV 积分为何能由迹计算 | [证明 3](proofs/03-relative-trace.md)、[3A](proofs/03a-relative-composition.md)、[3B](proofs/03b-relative-anomaly.md) | 分开积分的定义域、取值映射与反常 |
| 真空和动力学能恢复多少 | [标量场重构](research/notes/Universal_Trace_QFT_Reconstruction_zh.md)、[真空完备性](research/notes/Vacuum_Completeness_Relative_Trace_zh.md)、[闭振幅逆问题](proofs/05-reconstruction.md) | 判别可见扇区与额外物理输入 |
| 引力比较有哪些可核算结果 | [证明 6](proofs/06-gravity.md)、[轨道公式](notes/handlebody-orbits.md)、[填充权重](notes/filling-trace.md) | 看清等价成立在哪一层，哪些归一化会失败 |

## 编号与结论强度

| 出处 | 记号的含义 | 目前的适用范围 |
|---|---|---|
| [总纲](README.md) 的 A / B / C | 局域决定性 / 从源重构 / 物理实现 | 开放方向。分别有条件定理、模型和反例 |
| [统一主稿](QUANTUM_THEORY_zh.md) 的定理 A / B / C | 几何余端 / 尺度复合 / 二维热核鉴别 | 各有独立输入。定理 C 不等于总纲猜想 C |
| [第二层](research/A_infty_II_Relative_Trace_zh.md) 的 $A_\infty$ | 带标架相对迹与开放记录的高阶重构 | 保留所指定的比较和局部化。零次标量表一般不足 |

**建议优先复核的三处。** 第一，[几何重构稿](research/A_infty_II_Geometric_Reconstruction_zh.md)要求的端点校准和开放记忆能否在具体连续理论中实现。第二，[二维响应稿](research/BV_Response_phi4_2_zh.md)的高阶估计与去截断闭域比较。第三，[时间片候选反例](research/papers/Cauchy_Contact_Obstruction.tex)中间嵌入的相对紧性。统一主稿 §10 还列出跨稳定化的 BV 下降和完整双模比较等缺口。

## 十个研究主题

### 1　量子晶体、几何缝合与尺度流

**主稿定理 A、B 与 A-Sym∞。** 给定完整领圈上的场下降和相容标记，两片的同伦匹配可以用余端计算，自缝合由循环余端计算。相容尺度投影给出逐级消元的复合律。局域可逆操作连同全部相干见证，对应于对称群对象上的作用。等变性可沿相容推前传递。

**适用边界。** 几何复合在标记层成立。数值实现还需控制收敛、共享边界的权和支撑。零长度恒等对应与正长度传播核要分别处理。只掌握标量对称表时，仍需证明它能提升为全体标记上的相干作用。

**研究稿**　[量子晶体、相对万有迹与重整化](QUANTUM_THEORY_zh.md) · [量子晶体与几何相对迹](research/Quantum_Crystal_Geometric_Trace_zh.md)

**专题**　[同伦缝合与万有迹](notes/homotopy-sewing.md) · [内禀万有迹与相对 Čech 缝合](notes/intrinsic-sewing.md)

### 2　局域源、相对障碍与猜想 A

**先检验盘比较，再检验实验是否分离原始记录。** 1C 用带标记制备、几何面和实验表构造相对复形 $K$ 及连接映射 $a$。自由制备满足盘重构时，$K[-1]$ 计算不可见关系的盘比较余纤维。1B 用球面陈数和有限窗口说明，某些非零相对类本身可测。

**反例与修正。** 仅有幺正缝合、反射正性和点插入生成，仍可能遗漏关系之间的关系。1D 把反射控制、支路补全、源变分、紧支撑细分和缝合传递分成五项检验。固定盘数据后的唯一性受这些输入及所选完备化限制。

**证明**　[1　局域操作怎样决定万有迹](proofs/01-local.md) · [1A　局域源、实验商与部分路径积分](proofs/01a-experimental-sources.md) · [哪些障碍必须保留？从有限实验到万有迹的 Yoneda 重构](proofs/01b-observable-obstructions.md) · [相对万有迹的实验重构](proofs/01c-relative-reconstruction.md) · [1D　定理 A 的五个条件与反射重构](proofs/01d-reflection-reconstruction.md)

**研究稿**　[从局域探针到万有迹](research/notes/Universal_Trace_A_Probe_Descent_zh.md) · [猜想 A 的检验：从局域源操作到万有迹](research/notes/Universal_Trace_Conjecture_A_zh.md) · [猜想 A 的物理条件能放宽到哪里](research/BV_Weiss_Physical_Criteria_zh.md)

**专题**　[万有迹与量子场论](notes/universal-trace-and-qft.md) · [万有迹的公理、切除与重构](notes/universal-trace-theory.md)

### 3　带记忆切口与猜想 A∞ 第二层

**开放记录如何从相对迹恢复。** 固定 $S=H^0_{\rm int}(A)$，在原文的连通性和局部化条件下，带标架的 $S\otimes_A^{\mathbf L}S$ 连同余乘和余模点可经 cobar 恢复开放代数，比较保留映射空间。几何稿在 E1–E4 下，从可独立校准的端点和跨切口记忆得到带系数闭合。

**两个容易混淆的判据。** 改取 $S=H^0(A)/I$ 后，余单位纤维达到前篇次数界当且仅当 $I^2=I$。对 $A\to B\to S$，在续篇命题 3 的次数条件下，换呈示保留带标架相对迹当且仅当 $B\otimes_A^{\mathbf L}B\to B$ 为等价。仅看零次读数无法验证全部再切割。

**研究稿**　[猜想 $A_\infty$ 第二层的相对迹重构与实验实现](research/A_infty_II_Relative_Trace_zh.md) · [猜想 $A_\infty$ 第二层续篇　零次实验商与导出局部化](research/A_infty_II_Observable_Quotient_zh.md) · [猜想 $A_\infty$ 第二层的几何重构定理](research/A_infty_II_Geometric_Reconstruction_zh.md)

### 4　BV 量子化、取值障碍与相对迹

**三个不同的结论。** 量子主方程给出复形，归一化取值还受提升障碍和初值约束。证明 3 的定理 3.1 在光滑下沉与适当支撑下把奇余切积分识别为 Verdier 余单位。定理 3.2 用双侧 bar 和 Spencer 消解识别带系数 Hochschild 链与半密度 BV 复形。定理 3.3 在保留换标架与 holonomy 标签的模型中比较切口闭合和积分。

**复合与反例。** 分次消元要保留剩余变量的操作、系数与 Jacobian。两片各自满足主方程仍可能出现混合接触项。普通 Hochschild 迹、周期化及旋转相干取值的比较需要分别核对。不可逆形式参数会留下挠元。

**证明**　[2　从主方程到取值障碍](proofs/02-quantization.md) · [3　BV 积分何时是相对迹](proofs/03-relative-trace.md) · [3A　分两次取迹，第一次应该留下什么？](proofs/03a-relative-composition.md) · [3B　积掉一部分场后，反常留在哪里？](proofs/03b-relative-anomaly.md)

**研究稿**　[BV 量子化的两种迹](research/notes/BV_Stack_Trace_zh.md)

**专题**　[万有迹的缝合与 BV 接触项](notes/bv-contact-sewing.md) · [万有 BV 取值何时由 Hochschild 链表示？](notes/bv-hochschild-comparison.md) · [任意导出叠上的 BV 结构与万有迹](notes/derived-stack-bv-trace.md) · [相对自由环上的线性 BV 推前与等变指标](notes/elliptic-loop-bv.md) · [把形式路径积分定义为带源的 BV 上同调类](notes/formal-bv-state.md) · [常值相对环附近的周期 BV 泛函](notes/formal-loop-trace.md) · [BV 消解与万有迹的障碍理论](notes/interacting-bv-trace.md) · [从量子 BV 缝合到相对自由环的范畴迹](notes/sewing-loop-trace.md) · [万有迹与 BV 积分的分解](notes/universal-trace.md)

### 5　从源响应反推作用量与 BV 数据

**可恢复的数据。** 3C 从可控变分检验对数导数的可表示性，以平坦条件得到局部势，并在图模型中用条件缝合检验局域性。连续对偶稿追踪过滤、接触项及 Bockstein 所携带的信息。

**限制。** 闭一形式是否具有全局势、允许哪些局域反项、能否等变下降，分别需要验证。只给低阶普通算符或丢弃碰撞数据时，无法一般性恢复整个 BV 增强。

**证明**　[3C　只给实验振幅，何时能反推局域作用量？](proofs/03c-logarithmic-derivative.md)

**专题**　[从万有迹的导出连续对偶重构 BV 理论](notes/bv-dual-trace-reconstruction.md) · [从局域算符重构 BV 理论](notes/bv-reconstruction.md) · [算子乘积的奇性与接触项](notes/ope-singularities.md)

### 6　反射正性、导出 GNS 与真空

**从取值到物理态。** 对有质量自由标量，点源商、反射完成和传播子给出 Fock 表示及实时间局域网。对一般标量源，需额外的解析、正性和聚类条件才能调用 OS 重构。4A 检验不定配对下降到零鬼数时是否出现额外闭态或高阶障碍。

**真空与局限。** 在指定的含幺可观测量代数、平移作用和全部有序插入下，正能谱切口迹的极端点对应不可约循环真空三元组。核对聚类与唯一概率分解时，还要保留原稿的局域性和可分性条件。二点反射正性单独不能保证高点正性。

**证明**　[4　反射正性怎样产生物理态](proofs/04-positivity.md) · [4A　先构造态复形，再取物理上同调](proofs/04a-derived-gns.md)

**研究稿**　[从导出反射配对到万有迹](research/notes/Derived_Hermitian_Trace_zh.md) · [配分函数的导出模空间与真空重构](research/notes/Partition_Function_Derived_Moduli_zh.md) · [从万有迹到量子场论](research/notes/Universal_Trace_QFT_Reconstruction_zh.md) · [真空完备性定理与相对迹](research/notes/Vacuum_Completeness_Relative_Trace_zh.md)

**专题**　[点源上同调的可表性与唯一性](notes/point-source.md) · [从导出对偶到反射正性](notes/reflection-positivity.md) · [从点源的表示对象到满足场论公理的自由标量场](notes/scalar-axioms.md) · [点源如何决定自由标量场的算符乘积](notes/free-ope.md) · [广义无穷拓扑斯上的万有迹与量子场论公理](notes/topos-trace-qft.md)

### 7　闭振幅、态空间与手征逆问题

**最小重构。** 由制备振幅形成 Gram 配对，商去零空间后完成。热迹与可制备矩阵元之间的缺额检测遗漏态。正宽领圈模型进一步研究整数谱重数与张量分解。有限探针和 Segal 生成元给出有条件的等价检测。

**识别极限。** 保留开放制备、端点操作和再切割，会改变逆问题。闭标量读数不能普遍决定带荷扇区、所有态射和导出局域操作。

**证明**　[5　振幅究竟能恢复什么](proofs/05-reconstruction.md)

**研究稿**　[万有迹的无条件重构问题](research/notes/Unconditional_Trace_Reconstruction_zh.md)

**专题**　[从万有迹到场论的无穷范畴重构](notes/infinity-framework.md) · [从切口振幅重建最小边界态空间](notes/minimal-boundary-sewing.md) · [从闭振幅构造量子缝合理论](notes/reconstruction.md) · [两个圆环与一条裤形曲面能否检测场论等价](notes/segal-generators.md) · [万有迹的有限探针与手征重构](notes/universal-trace-density.md)

### 8　连续相互作用、二维规范场与时间片

**连续模型。** 一维四次振子稿在正时间核、端点控制和紧支撑 Ind 完成下研究 BV 收缩与 Weiss 余下降。二维四次场有不同强度的结果。主稿 §8 在紧环面逐微扰阶控制 Wick 权、Ward 恒等式与条件期望缝合。物理取值稿讨论有限区域的连续归一化读出。响应稿的高阶估计与连续闭域比较仍待独立复核。

**二维 Yang–Mills。** 主稿 §9 在 $SU(2)$ 弱连续中心概率卷积半群中，以基本特征标 $x$ 的单面积矩 $m_n$ 恢复整个尺度流。$m_2\ge 1+3(m_1/2)^{8/3}$，等号刻画热核半群，含零扩散。该结果不涉及四维质量隙。

**待核对。** 时间片稿提出 Benini 等 Open Problem 5.6 的候选接触障碍。研究目录指出其与原比较定理存在冲突，需核对中间嵌入的相对紧性和同伦可加性。

**研究稿**　[连续四次振子的 BV 收缩、物理能量估计与 Weiss 余下降](research/BV_Energy_Weiss_Quartic_QM_zh.md) · [从二点响应到局域 BV 收缩](research/BV_Response_phi4_2_zh.md) · [Cauchy 接触障碍（TeX）](research/papers/Cauchy_Contact_Obstruction.tex)

**专题**　[从最小边界表示到相互作用标量场的 BV 积分](notes/cylinder-bv.md) · [二维四次标量场的 Ward 商与物理取值](notes/scalar-trace.md) · [从万有迹到二维 Yang–Mills 的配边函子](notes/yang-mills-trace.md)

### 9　Einstein 变形、规范下降与引力模型

**经典与线性层。** 从协变 Green 同伦、形式 Cauchy 邻域及 York 边界问题出发，研究切口独立性和线性 BV 的一圈相消。相对形式谱稿区分局部模型、焊接条件和三维一阶引力作用量的分类范围。Q 流形稿给出有限量子模型。

**失败机制。** 经典端点、全局约束平均或无权自由环积分都可能漏掉物理条件。Diff 等变结构延拓为配边数据还要检查相对障碍和反常线。一般非微扰引力测度仍未构造。

**专题**　[协变 Einstein 形式模问题与迹的切口独立性](notes/covariant-cauchy.md) · [从微分同胚到配边的相对障碍](notes/diff-descent.md) · [任意维 Einstein 线性 BV 复形的环相消](notes/einstein-york.md) · [引力中的圆柱、约束积分与自由环迹的检验](notes/gravity-trace-tests.md) · [一次 Q 流形上的 Einstein 作用量与有限量子模型](notes/q-gravity.md) · [相对形式谱、焊接与三维引力的分类](notes/relative-spf.md)

### 10　体边重构、Ising 把手体与填充权重

**体边比较。** 把态空间、手征共形块和解析 OPE 三个层次分开，以带源球面和环面热迹检验所选边界制备是否完备。

**一个精确的归一化限制。** 在 Ising RT 模型中，对不同真空射线各计一次，亏格 1、2、3 的投影和相对单位算子的系数分别为 8、384、245760。相邻比值不恒定，因此整体常数与单个 Euler 因子不能同时消去这些系数。射线计数与实际引力填充测度的识别仍是额外假设。

**证明**　[6　从边界数据检验体理论](proofs/06-gravity.md)

**专题**　[从 AdS/CFT 学到的边界重建方法](notes/ads-sources.md) · [不使用 AdS 的量子对应及其反例](notes/bulk-boundary.md) · [从填充的自同构到 Ising 真空权重](notes/filling-trace.md) · [不依赖 AdS 的场论重建与引力比较](notes/foundations.md) · [Ising 把手体的真空轨道与缝合归一化](notes/handlebody-orbits.md)

## 论文与讲义的版本关系

| 稿件 | 阅读版 | 可编辑稿 |
|---|---|---|
| 带记忆的几何重构 | [PDF](research/papers/A_infty_II_Geometric_Reconstruction_zh.pdf) | [同题 Markdown](research/A_infty_II_Geometric_Reconstruction_zh.md) |
| 第二层相对迹重构 | [PDF](research/papers/A_infty_II_Relative_Trace_zh.pdf) | [同题 Markdown](research/A_infty_II_Relative_Trace_zh.md) |
| BV 与 Hochschild | [PDF](research/papers/BV_and_Hochschild.pdf) | [TeX](research/papers/BV_and_Hochschild.tex) |
| 时间片接触障碍（候选反例） | [PDF](research/papers/Cauchy_Contact_Obstruction.pdf) | [TeX](research/papers/Cauchy_Contact_Obstruction.tex) |
| 全标记 Klein–Gordon 重构 | [PDF](research/papers/KG_Marked_Reconstruction.pdf) | [TeX](research/papers/KG_Marked_Reconstruction.tex) |
| 路径积分中的万有迹 | [PDF](research/papers/Path_Integral_Physics_zh.pdf) | [TeX](research/papers/Path_Integral_Physics_zh.tex) |
| 切开路径积分以后 | [PDF](research/papers/QFT_from_Cuts_zh.pdf) | [TeX](research/papers/QFT_from_Cuts_zh.tex) |
| Universal traces in quantum field theory | [PDF](research/papers/Universal_Traces.pdf) | [TeX](research/papers/Universal_Traces.tex) |

## 复算与证据范围

本次在 Windows、Python 3.14.5 下按基线提取全部测试脚本复跑。20 个自动发现文件共 **104 项通过**。另有 5 个独立脚本均以状态码 0 退出，其中零次商脚本另含 4 项测试。单元测试只覆盖指定的有限模型、截断及符号恒等式。它们不能验证一般的无穷范畴等价、连续极限和物理存在性。

| 方向 | 复算文件 |
|---|---|
| 几何晶体、尺度流与相对 Ward | [test_crystal_rg.py](tests/test_crystal_rg.py) · [test_quantum_crystal.py](tests/test_quantum_crystal.py) · [test_relative_ward.py](tests/test_relative_ward.py) |
| 实验源、盘下降与局域读数 | [test_experimental_action.py](tests/test_experimental_action.py) · [test_intrinsic_sewing.py](tests/test_intrinsic_sewing.py) · [test_point_sources.py](tests/test_point_sources.py) · [verify_observable_obstruction.py](tests/verify_observable_obstruction.py) · [verify_relative_trace.py](tests/verify_relative_trace.py) |
| 第二层 bar、商与记忆 | [verify_A_infty_II.py](tests/verify_A_infty_II.py) · [verify_A_infty_II_quotient.py](tests/verify_A_infty_II_quotient.py) |
| BV、闭合、环迹与双模 | [check_relative_composition.py](tests/check_relative_composition.py) · [test_bv_reconstruction.py](tests/test_bv_reconstruction.py) · [test_formal_bv_state.py](tests/test_formal_bv_state.py) · [test_loop_bv.py](tests/test_loop_bv.py) · [test_relative_bv_trace.py](tests/test_relative_bv_trace.py) · [test_sewing_loop.py](tests/test_sewing_loop.py) · [test_stack_bv.py](tests/test_stack_bv.py) · [test_trace_models.py](tests/test_trace_models.py) |
| 导出 GNS 与下降 | [test_derived_gns.py](tests/test_derived_gns.py) · [test_descent.py](tests/test_descent.py) |
| AdS、Cartan、格点、填充和 Q 引力 | [test_ads.py](tests/test_ads.py) · [test_cartan.py](tests/test_cartan.py) · [test_examples.py](tests/test_examples.py) · [test_filling_trace.py](tests/test_filling_trace.py) · [test_q_gravity.py](tests/test_q_gravity.py) |

```sh
python -B -m unittest discover -s tests -v
python -B tests/check_relative_composition.py
python -B tests/verify_A_infty_II.py
python -B tests/verify_A_infty_II_quotient.py
python -B tests/verify_observable_obstruction.py
python -B tests/verify_relative_trace.py
```

