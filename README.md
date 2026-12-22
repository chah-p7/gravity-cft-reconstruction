# Gravity, CFT and reconstruction from sewing

**Research notes · 研究草稿 · 2026-12-22**

Can closed amplitudes recover a unitary field theory and its symmetries? How much of a gravitational bulk survives at the boundary? These notes give a reconstruction argument for a collared bosonic sewing system, a classical gravity comparison and a quantum obstruction. The general equivalence between quantum gravity and full CFT remains open.

## 统一记号

旧稿中表示万有迹的黑板体 T 和花体 T 统一写作 $\mathbb U$（universal trace）。几何中的 $\mathbb T$ 专指切复形。先看一次插入如何得到标量振幅。

$$
\mathrm{Obs}(M)\xrightarrow{\;\tau_M\;}\mathbb U_\hbar(M)
\xrightarrow{\;Z_M\;}R,\qquad R=k[[\hbar]].
$$

这里 $\tau_M$ 是万有迹映射，$Z_M$ 是选定的取值。给定可观测量 $O$，相应的振幅是 $Z_M(\tau_M(O))$。这个写法不预设经典取值，也不保证满足物理公理的 $Z_M$ 存在或唯一。

| 记号 | 含义 |
| --- | --- |
| $\mathbb U(M)$、$\mathbb U_A(M)$ | 时空 $M$ 上的万有迹对象。下标 $A$ 标出所用的局部代数数据 |
| $\mathbb U_{X/S}(M)$ | 基底 $S$ 上的相对万有迹。时空已固定时简写为 $\mathbb U_{X/S}$ |
| $\mathbb U^{\rm aff}$、$\mathbb U_{X_U/U}$ | 仿射探针上的相容族及其在 $U\to S$ 上的分量 |
| $\mathbb U^{\rm loop}$、$\mathbb U^{\rm conf}$ | 环空间模型、构型空间模型 |
| $\mathbb U_{\rm BV}$、$\mathbb U_{\rm Lag}$、$\mathbb U_{\rm op}$ | BV、拉格朗日和算符模型。模型间的比较需满足各章假设 |
| $\mathbb U_\hbar(M)$ | 系数为 $R$ 的量子万有迹。逐阶提升问题中 $\mathbb U_n$ 表示模 $\hbar^{n+1}$ 的导出约化 |
| $\mathbb U^\vee(M)$ | 万有迹的导出连续对偶。量子族取 $\mathbf R\operatorname{Hom}^{\rm cont}_R(\mathbb U_\hbar(M),R)$ |
| $\mathfrak Z_{\mathbb U}$ | 振幅的模函子，约束随所选公理指定 |
| $\mathcal Z_a(\mathbb U)$ | 固定部分取值 $a$ 后的相对提升空间，包含相容同伦 |
| $\mathsf{UTr}_\infty$ | 万有迹理论的 $\infty$-范畴。讨论时须指定保留的结构与态射 |
| $\mathbb T_X$、$\mathbb L_X$ | 导出叠 $X$ 的切复形、余切复形 |
| $\operatorname{Tr}$ | 普通迹或上下文指定的范畴迹 |

## 万有迹、同伦缝合与 BV 对偶

可以从圆周上的算符乘积读起，再按需要进入无穷范畴与分析部分。

| 研究笔记 | 核心问题 |
|---|---|
| [万有迹与量子场论](notes/universal-trace-and-qft.md) | 局部插入怎样产生全局取值？附算例和习题 |
| [同伦缝合与万有迹](notes/homotopy-sewing.md) | 同一条领圈上的匹配、复合和闭合怎样统一计算？ |
| [万有迹的公理、切除与重构](notes/universal-trace-theory.md) | 在什么条件下，盘上的算符决定全局迹？ |
| [万有迹的有限探针与手征重构](notes/universal-trace-density.md) | 哪些有限数据决定导出完备化和手征运算？ |
| [广义无穷拓扑斯上的万有迹与量子场论公理](notes/topos-trace-qft.md) | 何时得到拓扑场论或满足 Wightman 公理的理论？ |
| [BV 消解与万有迹的障碍理论](notes/interacting-bv-trace.md) | 如何区分量子化、归一化与取值的逐阶提升障碍？ |
| [从万有迹的导出连续对偶重构 BV 理论](notes/bv-dual-trace-reconstruction.md) | 如何从拉格朗日测试恢复主方程？怎样在无限晶格上检验连续对偶？ |

这组笔记区分几何测试与算符插入两种来源。比较它们时要标明维数移位、定向和完成方式。正性与量子化存在性另有条件。

## [内禀万有迹与相对 Čech 缝合](notes/intrinsic-sewing.md)

怎样忘掉人工切口，同时保留真实绕数和边界扭转？从标架盘嵌入的构型预层出发，用同伦余端定义万有迹。第 3–4 节证明单切口下降与多切口相容性，第 5–6 节用圆周和环面映射环面区分呈现无关性、领圈切除与物理扭转。

## [任意导出叠上的 BV 结构与万有迹](notes/derived-stack-bv-trace.md)

如果场空间有非平凡稳定子、奇点或无限多个分支，如何定义 BV 结构和相容的量子取值？[研究报告](notes/derived-stack-bv-trace.md)区分背景参数与场方向，在任意导出叠上构造相对 BV 无穷范畴、量子化提升空间和线性 Ward 取值的 Pro 余表示。

- 第 1–2 节证明相对单子性和下降，给出绝对括号无法沿任意映射拉回的反例。
- 第 3–4 节将 BV–Hochschild 消解推广到叠，证明万有迹的复合、切除、投影公式和基变换，并解释全局 Pro 对象与逐仿射系统的差别。
- 第 5–6 节构造高斯 BV 推前，证明离散群的自由环扇区如何合成交叉积代数的 Hochschild 链。

**范围。** 无条件成立的是相容线性取值的泛性质。非退化量子化、归一化积分及实际 BFV 边界作用仍有各自的存在条件。

## 从万有迹到无穷范畴重构

**[研究总纲与局部到整体判据](notes/infinity-framework.md)**

从可观测量反推场论时，哪些数据可以忘掉？两个理论即使具有逐层等价的线性单纯消解，经典临界环仍可不同。保留源算符的作用后，我们在有限形式坐标模型中重构了 BV 乘法、作用量和参数化多输入映射。总纲用提升空间、映射空间和下降分别检验存在性、唯一性与高阶相容性。

| 阅读路径 | 主要结果 |
|---|---|
| [1 · 从导出对偶到反射正性](notes/reflection-positivity.md) | 对有理二点函数给出有限正性检验，区分传播主部与标量取值 |
| [2 · 切口振幅与最小边界态空间](notes/minimal-boundary-sewing.md) | 从制备态的配对重构最小表示，检验未被探测的扇区 |
| [3 · 相互作用圆柱上的 BV 积分](notes/cylinder-bv.md) | 从标记边界动力学到局域接触项、链级缝合和周期热迹 |
| [4 · 万有 BV 取值与 Hochschild 链](notes/bv-hochschild-comparison.md) | 严格 BV 的单纯消解、连续多切口比较和旋转等变性的反例 |
| [5 · 从局域算符重构 BV 理论](notes/bv-reconstruction.md) | 不可重构反例、带源等价、二维相互作用标量场的逆问题与 Weiss 下降 |

**范围。** 固定自由参考与 Wick 方案，在已知势至多四次的二维环面模型中，任意非空开集内至多六点的全部精确分离关联函数足以确定非常数耦合。此结论需要各阶对任意允许测试函数的取值。向无穷维规范场推广带源等价仍是研究目标。

## 引力、共形场论与缝合重建

最直接的问题是，若已知每个闭曲面在所有允许背景下的配分函数，能否从中产生 Hilbert 空间、全部配边算子和理论的对称性？

在[本文的缝合模型](notes/reconstruction.md)中，答案是肯定的。取有正宽领圈的有向玻色配边，要求闭振幅有限、归一、乘法、反射相容，满足圆柱长度连续性和任意多切口反射正性。对每个允许的振幅 $\zeta$，从热谱得到逐能级换基群 $K_\zeta$，从闭图收缩得到张量方程解空间 $X_\zeta$。则有普通群胚的等价

$$
\coprod_{\zeta\in\mathcal P}[X_\zeta/K_\zeta]
\simeq \mathcal T_{\rm sew}^{\simeq}.
$$

其中 $\mathcal P$ 是合乎上述条件的标量振幅集合，右侧是相应算子理论及幺正幺半自然同构。等价诱导神经上的切片 $\infty$-拓扑斯等价。保留作用群胚至关重要，单独的标量集合不会记录自同构。

证明从多根圆柱的置换开始，先推出整数谱重数，再用有限维不变量论和正泛函构造张量。由此不必提前假定已有某个 Hilbert 空间实现。

## 从点源上同调到量子场论

**新结果的范围。** 有限阶点源函子在完美右微分模上由点模的导出对偶余表示。对 $d\ge3$ 的平直自由实标量，固定一个正欧氏时间点，反射内积的零空间恰为运动方程的像。点源商在这一内积下完备化就得到整个单粒子空间。高阶动力学的反例说明，余可表性本身不能保证反射正性。

| 阅读顺序 | 主要问题 | 可直接核对的结果 |
|---|---|---|
| 1. [点源上同调的可表性与唯一性](notes/point-source.md) | 改变线性动力学系统时，什么对象表示全部点源类？ | 分类与归一化、Koszul 对偶的维数平移、一般系数的 pro 余表示、点源参数的 ind 仿射性、扇区柱体 |
| 2. [乘积奇性与接触项](notes/ope-singularities.md) | 为什么延拓与微分不交换？ | Hochschild 一阶类拉回到点源商，四维伸缩留数，二维手征链到 BV 的已有定理 |
| 3. [自由场 OPE 的重构](notes/free-ope.md) | 何时点源强度强制 Wick 配对？ | 调和奇点可去性、径向对易关系、Fock 唯一性、嵌套展开的收敛范围 |
| 4. [自由标量场的公理](notes/scalar-axioms.md) | 点源商怎样给出正定态空间和实时间局域网？ | 反射正性、Wightman 公理、类空局域性、时间片公理及四阶算子的反例 |
| 5. [万有迹的缝合与 BV 接触项](notes/bv-contact-sewing.md) | 量子主方程何时足以完成缝合？ | Morita 一维场论、两侧反项的混合障碍、四次势反例、量子切口作用与 Koszul 实现 |

若从[万有迹与 BV 积分](notes/universal-trace.md)出发，可先读第 5 篇。若关心普通场论的正性，先读第 1 篇的定理 B 和第 4 篇。全部结论区分已给局域输入的缝合、反射内积的构造以及对具体模型的证明。相互作用的多点延拓和非微扰量子引力仍是开放环节。

## 其他推导

[从万有迹到二维 Yang–Mills 的配边函子](notes/yang-mills-trace.md)显式收缩紧群的连续 Hochschild 链，从共轭平均得到圆周态空间。用把手缝合和单面热核分别计算配分函数，并验证面积场论公理、Cardy 型恒等式和 Wilson 面积律。

[二维四次标量场的 Ward 商](notes/scalar-trace.md)证明有限区域内连续归一化取值的唯一性，区分代数同调、自由场 Hilbert 闭商和无限体积的外部定理。

[万有迹与 BV 积分的分解](notes/universal-trace.md)区分 Ward 恒等式给出的万有商与范畴迹，给出积分分解的障碍判据。纯四次势的带源态生成全部三阶 Schwinger–Dyson 形式解。扭曲 HKR 比较说明这些类何时落在负循环同调中。

[一次 Q 流形上的引力](notes/q-gravity.md)给出奇切丛上度规的严格对应，在带平行模线截面的李代数胚上推导 Einstein 方程，并为幺模李代数上的有限度规模型构造精确的形式量子主方程解。另一个带负次源的例子计算了非零三重 Massey 积。

[带源的形式 BV 量子态](notes/formal-bv-state.md)在一个固定的量子复形里构造上同调值的配分函数。用源空间的平坦联络导出二阶插入障碍，并证明在经典单位生成零次上同调、负一次上同调消失的条件下，两种相容取值只需比较一次真空值。四次相互作用例子完全由同调计算。

[协变 Einstein 形式模问题](notes/covariant-cauchy.md)用推迟与超前 Green 同伦直接证明 Cauchy 邻域上的限制等价。背景允许弯曲及宇宙学常数。量子侧若有相容的 Cauchy 传输，迹的循环性足以证明切口独立性，无需先证明圆柱幂等。

[从量子 BV 缝合到相对环迹](notes/sewing-loop-trace.md)从两片缝合推出 BFV 超迹，对相容插入构造 Hochschild 迹泛函。若一个导出完备的圆柱核可对偶、缝合幂等且经典约化可逆，则所有形式量子阶都等价于单位核。识别为自由环还需要切口范畴的几何模型。

[引力中的检验和反例](notes/gravity-trace-tests.md)在平直 Lorentz 圆柱上证明经典 BFV 端点的形式等价，计算引力波传播与齐次引力的约束积分。有限二阶规范理论说明，即使圆柱精确幂等，也不能把整个填充的积分普遍替换成该填充叠的无权环积分。

[相对自由环上的 BV 推前](notes/elliptic-loop-bv.md)把连续椭圆变形复形的环挠率化为有限维上同调上的行列式比。对紧群的所有环和非共振扭转，删零模长恒为一当且仅当等变指标为零。文中还给出分次对称空间上到单个真空的收缩，说明何种连续系数不改变有限群胚的环权重。

[任意维 Einstein 线性复形](notes/einstein-york.md)在 $n\ge3$ 的紧致黎曼背景上验证上述相消，包括固定边界共形类和平均曲率的 York 问题。四维平直环面的通常引力一圈积分仍保留逆行列式。[常值环的周期 BV 泛函](notes/formal-loop-trace.md)则在给定零移位 Poisson 数据后直接构造局部闭泛函，给出显式同伦及去掉周期变量的障碍。

[从填充的自同构到 Ising 真空权重](notes/filling-trace.md)用辅助圆柱的环迹和同一 Heegaard 截断下的闭体归一，分别推出每条真空射线的系数 $d_g/N_g$。前者在有限商加细下相容，后者给出多边界的精确因子化。对真实三维填充，即使允许有限可加性，全重标记不变的正平均也无法定义在所有有界函数上。

[AdS₃ 的带源重建](notes/ads-sources.md)证明，中心荷 $c>1$ 的紧致模不变酉 CFT 中，只用 Virasoro 和热核的圆环代数必有无限维交换子。带源球面的 Gram 矩阵和一个环面热迹可检验源是否生成全部态。另给出 $c=1/2$ 时的方形环面谱判据及 Ising 三点系数的推导。

[Ising 把手体真空的射线轨道](notes/handlebody-orbits.md)利用自旋基和模二辛群计算任意亏格的轨道大小。对每条不同射线的正交投影各加一次，相对对角恒等算子的系数在前三个亏格为 $8,384,245760$。因此单一的连通分支常数与 Euler 因子不能将它们同时消去。此处计数的是有限维 RT 模型的射线，引力积分中的填充与权重仍需独立构造。

[从微分同胚到配边的相对障碍](notes/diff-descent.md)给出延拓固定比较的障碍塔，计算圆周作用的第一陈类，并处理平坦反常线在无标记和偶数内标记曲面上的分类。

[两个圆环与一条裤形曲面](notes/segal-generators.md)证明，在文中指定的二维酉模型下，这三种曲面片及其镜像的闭合缝合值检测整个场论的酉等价。闭图数目和亏格没有上界。如果同一个酉算子精确匹配两个圆环、射影匹配裤形算子，则只需再比较一个亏格二的正振幅。

第 5 节给出亏格上界。若两个圆环连同伴随的交换子代数有限维，所需亏格有有限上界。若只有标量与它们对易，亏格一和二就够了。另一方面，对每个 $n\ge2$，存在一对二维酉拓扑场论在亏格 $n$ 才首次出现闭振幅差异。

[相对形式谱、焊接与三维引力的分类](notes/relative-spf.md)从导出 Artin 点给出齐性模型，计算焊接提升的 Atiyah 障碍，并证明三维一阶多项式作用量的分类。文中分别讨论时空的形式邻域和场模叠在给定解族处的形式邻域。

## 结果与范围

| 问题 | 本仓库给出的结果 | 尚未包含的内容 |
|---|---|---|
| [闭振幅与量子算子](notes/reconstruction.md) | 正宽配边模型中的存在、唯一性、实现群胚和解析依赖判据 | 连续谱、未消除的引力反常、完整导出族 |
| [三维真空引力](notes/foundations.md) | 任意符号宇宙学常数下，限制为形式等价当且仅当相对伴随上同调消失 | 任意边界条件及非微扰度规积分 |
| [三维拓扑模型和 WZW](notes/bulk-boundary.md) | TV 曲面态空间与手征共形块自同态空间的对应 | 完整解析 CFT 和纯 Einstein 量子引力 |
| [高阶缺陷与有理 CFT](notes/foundations.md) | 中心缺陷结合子、仿射手征代数识别和 ADE 分支判据 | 从裸模叠唯一选出物理作用量与左右配对 |

一个具体障碍来自 $E_8\oplus E_8$ 与 $D_{16}^+$。两个格点理论具有相同中心荷、相同环面特征标和相同的 TV 拓扑数据，权一流代数却不同。张量上任意固定的 $SU(2)_k$ 模型后，这一反例仍成立。[计算与原始文献](notes/bulk-boundary.md)解释了亏格五缝合如何检出差别。

## 可复现检验

[三项内禀缝合检验](tests/test_intrinsic_sewing.py)核对增广 Čech 链收缩、绕数的单纯面关系及有限规范场的扭转闭合。

[六项叠上 BV 检验](tests/test_stack_bv.py)用精确算术检验截断塔的 Tor 过渡、高斯收缩、接触与归一化、独立高斯对的积分顺序、交叉积与扭转 Hochschild 链。

[四项 BV 重构检验](tests/test_bv_reconstruction.py)核对经典临界环、源的二重交换子、单变量 Wick 势的矩反演和二阶群的正规化 bar 链。单变量计算只检验系数和符号。

[七项点源和场论检验](tests/test_point_sources.py)用精确算术核对 Koszul 收缩、四维调和多极矩的秩、四次势的缝合障碍及修正、量子梯度作用、Wick 配对数、反射 Gram 矩阵和高阶传播子的负方向。

[三个精确算例](tests/test_trace_models.py)用有限群 $S_3$ 检验链收缩和把手权重，并按微扰阶检验单模态四次 Wick 势的 Ward 关系。可运行 `python tests/test_trace_models.py`。

只需要 Python 3 标准库。在仓库根目录运行

```sh
python -B -m unittest discover -s tests -v
```

[四个精确算术测试](tests/test_examples.py)核对反对称化后的正性、水平六的模不变配对、前 300 个水平的 ADE 秩，以及格点理论 Casimir 四次矩的差 $2\,559\,836\,160$。另有[四项 Cartan 检验](tests/test_cartan.py)，覆盖参数逆变换、曲率与挠率、作用配对及二阶 Maurer–Cartan 障碍。[六项缝合检验](tests/test_descent.py)核对亏格二反例、高亏格反例族、Euler 因子、Fourier 模式、有限谱投影与正图的缩放。[五项 AdS 与 Ising 检验](tests/test_ads.py)独立枚举前三个亏格的真空支撑和相位群，并检验环面误差容限、零向量指数、带源制备态的热迹差。[六项填充检验](tests/test_filling_trace.py)比较环迹与普通积分，枚举环面模群的两个有限像，并检查空边界归一化。[八项环与 BV 检验](tests/test_loop_bv.py)核对谱截断、两个挠率例子、Fock 收缩、周期链映射、Einstein 内部与边界符号以及平直环面计数。[九项量子缝合检验](tests/test_sewing_loop.py)覆盖链同伦、Hochschild 边界、幂等核、有限规范模型、Einstein 传播与约束积分。[四项形式态检验](tests/test_formal_bv_state.py)计算高斯矩、四次项、带源方程和二阶障碍。[四项 Q 流形检验](tests/test_q_gravity.py)核对秩六曲率、表示迹、Stokes 障碍和带源量子主方程。测试验证具体算例。一般命题的证明在笔记中。

## 还要证明什么

任意背景的线性取值已有[Pro 表示](notes/derived-stack-bv-trace.md)。有规范场的椭圆模型与边界推前见[总纲第 6 节](notes/infinity-framework.md)。体边对应还须完成以下步骤。

1. 独立构造一个体量子理论对所有带源闭边界几何的振幅，并验证几何缝合、正性、有限性和不交并乘法。
2. 检验边界振幅能否区分体理论的同构类，检验体到边界的自同构群映射。
3. 对指定的边界理论子类证明体实现的存在性，再在参数族与高阶态射上验证下降。

[比较判据](notes/bulk-boundary.md)解释了这三步与整个体边等价的关系。文中列出的定理依各自假设成立。研究草稿未经同行评审，文献中的已知结果和本项目给出的推导在各篇中分别注明。

## 文献入口

- [McNamara–Wang，反射正性与重建](https://arxiv.org/abs/2607.01322)，2026 年预印本。
- [Canepa–Schiavina，三维引力的扩展 BV–BFV](https://arxiv.org/abs/1905.09333)。
- [Turaev–Virelizier，三维量子不变量的两种构造](https://arxiv.org/abs/1006.3501)。
- [Andersen–Ueno，WRT 与 WZW 模函子](https://arxiv.org/abs/1110.5027)。
- [Gaberdiel–Volpato，高亏格配分函数](https://arxiv.org/abs/0903.4107)。
