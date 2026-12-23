# 1D　定理 A 的五个条件与反射重构

[总纲](../README.md) · [证明目录](README.md) · [原盘比较](01-local.md) · [相对万有迹](01c-relative-reconstruction.md) · [导出 GNS](04a-derived-gns.md)

研究稿。上链次数非正，系数为复数，余极限取导出意义，链模型使用代数直和全化。

**要分开检验两张映射。** 给定实际过程图 $Q_U$，设 $F(U)=\operatorname{colim}_i Q_U(i)$。盘比较问能否从小区域拼出 $F$。读数比较问普通实验能否辨识原图。即使第一个答案为是，第二个也可能为否。

$$
\eta_U:\operatorname*{colim}_{D\in\mathcal B/U} F(D)\longrightarrow F(U),
\qquad
\Psi_i:Q_U(i)\longrightarrow B_U^{\rm op}(i).
$$

$\mathcal B$ 由有限不交坐标球并组成，含空集。这里讨论有标记、尚能接入源的过程。封口后仅剩的一个数字通常不能充当同一个接口。

## 1　五个条件怎样检查

**A1　反射和相干控制。** 同一输入、输出类型的过程可线性组合，串接与并置双线性。几何反射给出反线性对合，反转复合次序，保持并置。允许在两条可干涉的支路间标定相对相位。记 $b(u,v)=u^\dagger v$，$q(u)=u^\dagger u$。取第一变量共轭线性，则

$$
b(u,v)=\tfrac14\sum_{k=0}^3 i^{-k}q(u+i^kv).
$$

若实际制作的是 $v+i^ku$，系数须改为 $i^k$。四次换相位可以读出交叉项。只能随机选择两条路径时，混合会丢失交叉项。这个恒等式本身不推出正性。

**A2　有界支路可补全，且记录一致。** 对每个输入 $X$，令 $P_X$ 为所有有限和 $\sum g_j^\dagger g_j$，其中各 $g_j$ 从 $X$ 出发。要求非零接口满足 $-1_X\notin P_X$。对有界支路 $f:X\to Y$ 要求存在 $r>0$ 使

$$
r1_X-f^\dagger f=\sum_jg_j^\dagger g_j .
$$

即衰减后把未选中的输出也保留，遗忘全部标签时得到完整预算。若支路是可逆仪器一列中的分量，列归一化立即给此式。证明只用该等式。无界点场须另在涂抹或截断后检查。正性只施加于物理零次操作。

**A3　源变分与有向扫掠。** 一类插入有有限维光滑参数空间 $Y$。原始复形 $Q$ 的每一项带光滑乘法 $M_h$，边界 $d$ 是一阶算子，即 $[M_h,d]=\iota_{dh}$ 按光滑一形式线性，且与乘法交换。未加额外权重的闭读数 $\ell$ 满足 $\ell(ds)=0$。带源读数 $h\mapsto\ell(M_h a)$ 是分布。要求无穷小扫掠 $c_v$ 为次数 $-1$、对输入系数线性的局域操作，满足

$$
\{d,c_v\}=L_v,\qquad [M_h,L_v]=M_{v(h)} .
$$

例如路径扫掠满足 $dH_t+H_td=T_t-1$，且 $M_hT_t=T_tM_{h\circ\varphi_t}$，在零点求导即得两式。只对可独立开放的坐标如此要求。改变耦合常数造成的真实动力学响应未必是扫掠。连续性另需验证，例如在每个紧集上用有限阶测试半范数控制响应。不能从逐个有界推出。

**A4　紧支撑可切小。** 每种程序有连续位置表 $s:Y\to M^n$，$Y(U)=s^{-1}(U^n)$。允许 $n$ 随类型任意增大。对原图或实验商中要做盘比较的每一项，要求紧支撑、可按联合参数乘光滑权重，且支撑落在 $Y(V)$ 的项可在 $V$ 中制作。精确地，使用同一环境中的紧支撑截面，包含为延零，微分不扩大支撑。对实验商需验证截断后缩小制作区域仍是允许的操作，且记录不会因扩大区域而丢失。只在原始标签上能切小不够。

例如两个涂抹场的联合核可在 $U^2$ 上切开，包括对角线接触项。若可按联合参数施加相位，实权重 $|h|<C$ 可用两臂 $C(e^{i\arccos(h/C)}+e^{-i\arccos(h/C)})/2$ 实现。整体相位不能给出空间掩模。不可缩 Wilson 圈也不能只登记一个起点。

**A5　缝合与源传递。** 在共同操作类型图中，缩小支撑与缝合相容。对固定光滑几何推前 $f$，链操作 $T_f$ 满足 $M_hT_f=T_f M_{h\circ f}$，后接的裸读数拉回为允许的裸读数或其线性组合。移动操作由实际定向参数族的乘积扫掠与推前组成，所有面及光滑加权推前须存在并在接口中封闭。例如 $x\mapsto(x,x)$ 的推前读 $h(x,x)$。反向限制奇异核到对角线可能无定义，必须另检验。区域变化时若指标也变化，先验证能用共同类型、变化支撑来表示，或给出相应的基变换比较。

## 2　条件版定理 A

- A1–A2 给出全部相容正表示的共同零理想，无须先给定标量迹和 Hilbert 空间。
- A3 对指定的全部零次读数给出最大稳定不可见子复形 $J$，以及 $Q/J\cong\operatorname{Sp}_c(\mathcal N)$。A5 使之对所列几何操作自然。可用 A1–A2 的全部相容表示，也可固定实际可制备的较小读数族，两种商须分别计算。
- A4 给出逐类型的 Weiss 同伦余下降和盘比较，A5 将比较传到全图的余极限。结论适用于满足 A4 的原图，亦适用于独立验证 A4 后的实验商。
- 原始导出增强与实验商的等价另有内部障碍，见 §6。五个条件没有断言任意 QFT 都只含有限位置程序。

## 3　从记录到正表示

在自伴部分按 $P_X$ 排序。对 $a=a^\dagger$，将 $r1-a^2$ 与 $(a\pm1)^2$ 相加即得 $(r+1)1/2\pm a\in P_X$。故 $p(a)=\inf\{t:t1-a\in P_X\}$ 有限且次线性，一致性保证 $p(t1)=t$。Hahn–Banach 对每个 $a$ 给出支撑泛函 $\omega\le p$ 且 $\omega(a)=p(a)$。由 $\pm1$ 上的界得归一，由 $p(-b)\le0$ 对 $b\in P_X$ 得正性。复线性延拓后

$$
p(a)=\sup_\omega\omega(a).
$$

对输入 $A$ 的正状态 $\omega$，用 $\omega(u^\dagger v)$ 对从 $A$ 到 $X$ 的过程取零空间商并完备化。后复合给出表示 $\pi_{A,\omega}$。若 $r1_X-f^\dagger f\in P_X$，则 $v^\dagger(r1_X-f^\dagger f)v\in P_A$，故算子范数至多 $\sqrt r$。反向取 $A=X,v=1_X$，得到

$$
\sup_{A,\omega}\|\pi_{A,\omega}(f)\|^2=p(f^\dagger f).
$$

共同零理想恰由所有 $\epsilon>0$ 下 $\epsilon1_X-f^\dagger f\in P_X$ 刻画。后接、前接由表示保复合保证，并置辅助恒等由正分解张量恒等保证。此处的分离性针对全部数学正表示。实际可制备态是否分离同一商、是否满足正能谱，均需物理证明。

## 4　从零次读数到整个可见复形

令 $\rho_0(a)_\ell(h)=\ell(M_h a)$，取其联合像 $N$，保留各生成元。用紧支撑及单位分解作局部拼接时记像层为 $\mathcal N$。右作用约定为 $(nD)(h)=n(Dh)$。由 A3 和分次交换子恒等式，

$$
\{d,\iota_{dh}\}=0,\quad
\{\iota_{dh},\iota_{dg}\}=0,\quad
\{\iota_{dh},c_v\}=M_{v(h)}.
$$

最后一式由 $[M_h,\{d,c_v\}]$ 展开得到。对 $a\in Q^0$ 有 $\rho_0(dc_va)_\ell(h)=\ell(M_{v(h)}a)$，所以联合像对微分封闭。这里用的是裸读数消去边界，带权读数一般不消去边界。

对 $x\in Q^{-q}$ 定义

$$
\Psi(x)_\ell(h_0dh_1\wedge\cdots\wedge dh_q)
=\rho_0(\iota_{dh_q}\cdots\iota_{dh_1}x)_\ell(h_0).
$$

一阶符号和反对易性保证它是流，局部系数属于 $N$。把 $d$ 移过收缩，并用 $\ell(M_hdy)=\ell(\iota_{dh}y)$，即得 $\Psi(dx)(\beta)=\Psi(x)(d_{\rm dR}\beta)$。目标是紧支撑 Spencer 复形，其第 $-q$ 项为 $\Gamma_c(Y,\mathcal N\otimes\Lambda^q TY)$。再将 $c_v$ 移过 $q+1$ 次收缩，末项因 $Q^{>0}=0$ 消失，故 $\Psi(c_vx)=v\wedge\Psi(x)$。对任一系数选零次原像后反复扫掠，局部坐标和单位分解给出满射。

设 $J'$ 对边界和调制稳定，且 $\rho_0(J'^0)=0$。则 $J'$ 对所有收缩稳定，每个公式右端为零。反之 $\ker\Psi$ 自身满足这些条件。因此

$$
J=\ker\Psi=\text{最大这样的子复形},\qquad
Q/J\cong\operatorname{Sp}_c(\mathcal N).
$$

A5 给 $\iota_{dh}T_f=T_f\iota_{d(h\circ f)}$，故 $\Psi T_f=f_*\Psi$。对实际方块族 $F$，推前 $H_F(C)=F_*([0,1]^k\times C)$ 的 Hom 微分由 Stokes 给出交错面和，复合由方块乘积给出。这里只覆盖真实可实施的族，没有为任意 Ward 面填入同伦。

**局部化的含义。** 在保调制、扫掠、读数和几何标记的模型与相容态射中，若允许上述可见模型并保留同一响应标签，则 $LQ=Q/J$ 具有自然单位 $\Psi$，$L\Psi=\Psi L$ 在典范识别下为恒等。令 $W$ 为诱导联合响应模同构的态射。$L$ 反演 $W$，且 $\Psi_Q\in W$。故任一反演 $W$ 的函子 $G$ 都通过自然等价 $G\to GL$ 经可见子范畴因子化，限制与预合 $L$ 互逆。这是对指定操作的局部化，不意味着任意裸拟同构保持严格实验商。

## 5　直接证明盘比较

先固定一种类型及内部次数。对 $E(U)$ 取该次紧支撑截面。考虑增广 bar 复形，第 $p$ 项是各 $D_0\subseteq\cdots\subseteq D_p\subseteq U$ 对应的 $E(D_0)$ 的直和，增广项为 $E(U)$。

取水平循环 $z$。它只含有限多个系数，支撑之并 $K$ 紧。对 $y\in K$，所有支撑含 $y$ 的系数的首盘并都含有限位置集 $s(y)$。在这些首盘并的交中选更小的盘并 $D_y$ 包含该集。增广项按首区域 $U$ 处理。取 $y$ 在 $Y(D_y)$ 内的邻域，避开其余不含 $y$ 的有限多个闭支撑。在 $K$ 附近取从属有限单位分解 $\chi_j$。

各 $\chi_j z$ 仍为水平循环，且每个非零系数均可延零自对应的同一个小盘并 $D_j$。在链首添加 $D_j$，第一面恢复原项，其余面与先取边界再添加顶点的项相消。这里用到共同支撑实现以保证小区域内的消去。故每个 $\chi_jz$ 都是水平边界，求和即得行正合。对 Weiss 覆盖将 $D_y$ 换成含 $s(y)$ 的覆盖成员，向交集添加该成员，得到同样的 Čech 收缩。

按内部链次数 $q\ge0$ 和平移一格后的增广次数取第一象限总复形。对总循环从最大 $q$ 开始水平填充，内部微分产生的误差只落在 $q-1$，有限步终止。无需 $d$ 与 $\chi_j$ 交换，无需统一链长。共同类型图下交换两次余极限，得到

$$
\operatorname*{colim}_{D\in\mathcal B/U} F(D)\simeq F(U),
\qquad
\operatorname{Map}(F(U),V)\simeq
\lim_{D\in(\mathcal B/U)^{op}}\operatorname{Map}(F(D),V).
$$

因此在满足比较的图中，给定盘限制后的延拓唯一到可缩选择。代数滤过并可逐层处理。对无限位置完成、闭算子定义域或任意拓扑直和，须另证上述收缩可用。

## 6　两个障碍的区别

**盘比较缺陷。** 记 $\Delta F=\operatorname{cofib}(\eta_F)$。若 $F_J\to F_Q\to F_{\rm op}$ 来自 §4 各顶点的正合列，稳定范畴中 $\Delta$ 正合。只要 $\Delta F_{\rm op}=0$，就有 $\Delta F_Q\simeq\Delta F_J$。即便两侧都为零，也不能推出 $F_J=0$。

例如圆周上只记录平坦 $\mathbb Z/2$ 场的规范不变函数。所有盘并只见常数，而整圆见两个 holonomy 的函数。其反射配对为两项的平均内积，正定。盘图常值且有空盘为初对象，比较为 $z\mapsto(z,z)$，余纤维由 $(1,-1)$ 生成。Wilson 圈的整体支撑不满足 A4。开放带标架的平行输运会改变接口。

**原始增强缺陷。** 局部令 $P(Q)=\bigcap_i\ker\iota_{dx^i}$，$K_{\rm int}=\ker(P(Q)\to\mathcal N[0])$。线性化采用

$$
\operatorname{Lin}(Q)=Q\otimes_{\mathcal O}\mathcal D,\qquad
d_{\rm lin}(x\otimes D)=dx\otimes D-\sum_i\iota_i x\otimes\partial_iD .
$$

比较到 $\mathcal N$ 在零次为 $\rho_0(x)D$，其余次为零。链性来自 §4。按至多可收缩次数 $p$ 过滤 $Q$，即 $p+1$ 重收缩为零。取全部 $p$ 重收缩将关联分次嵌入 $P(Q)\otimes\Lambda^p TY$，用 $p$ 次扫掠与混合反对易关系得满射。再按 $p$ 加微分算子阶数过滤线性化。关联分次是 $P(Q)$ 与多项式变量 $\xi_i$ 的 Koszul 复形的张量积。正总权部分由标准 Koszul 收缩消去，权零留下 $P(Q)$。过滤递增且每个元素权有限。因此 $p\mapsto p\otimes1$ 给出底层复形拟同构 $P(Q)\simeq\operatorname{Lin}(Q)$，从而

$$
\operatorname{Lin}(Q)\longrightarrow\mathcal N
\text{ 为拟同构}\quad\Longleftrightarrow\quad K_{\rm int}\simeq0 .
$$

这是局部层意义下的判据。若另有保持控制的几何拉直 $dH+Hd=1-C$，$H$ 保持该核且切开的 $C$ 经裸零次可读通道因子化并消去该核，则 $H$ 在核上给出收缩。此条件需独立证明。仅在点上把 $\mathbb C$ 换成多一个次数 $-1$ 闭生成元的外代数，所有零次标量记录就可保持不变，而负次同调不同。因此普通读数不足以识别任意增强。

## 参考与适用范围

- [Paulsen–Tomforde，Vector spaces with an order unit](https://arxiv.org/abs/0712.2613)，序单位与正状态。
- [Fiorot，On derived categories of differential complexes](https://arxiv.org/abs/math/0403153)，微分复形局部化的背景。本文使用的光滑一阶比较在上文单独计算。
- [Freed–Quinn，Chern-Simons Theory with Finite Gauge Group](https://arxiv.org/abs/hep-th/9111004)，有限规范场的背景。§6 只计算指定读数接口。
- [原始源关系](01a-experimental-sources.md) · [导出 GNS 的严格商问题](04a-derived-gns.md)。本文不主张一般非微扰 QFT 自动满足五项条件。
