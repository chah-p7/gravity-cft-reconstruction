# 真空完备性定理与相对迹

**从能动量谱、正性和切口缝合到纯真空**  
研究稿 · 2026 年 12 月 22 日

## 结论与范围

设 $A$ 为物理可观测量的含幺 $C^*$ 代数，$\alpha$ 为逐点范数连续的时空平移作用，$C$ 为闭未来锥。本文构造一个不依赖所选真空的切口模 $K_C$。在允许全部有序观测的带标记切口上，归一化正相对迹构成一个紧凸集 $\mathcal T_C$，有自然双射

$$
\boxed{\operatorname{Ext}\mathcal T_C
\ \cong\
\{\text{具有正能谱的不可约循环真空三元组}\}/\text{酉等价}.}
$$

这里的酉等价保留真空向量和可观测量的标记。纯性指全局物理代数上 GNS 表示不可约。平移不变性和谱条件足够，不要求质量隙、唯一真空、聚类或所有内部对称性均未破缺。若还有类空间局域性，在无限空间中可将右端换成聚类真空。若再有可分性，则每个物理取值具有唯一的纯真空概率分解。

**边界。** 这是固定动力学、固定物理代数上的态和带源振幅定理。极端点取在普通物理读数的实凸集上。完整对称幺半场论之间的凸组合一般不保持不交并乘法，不能直接对所有量子场论扩张取极端点。本文不假定鬼场链上正定，也没有从任意裸场叠构造出 $C^*$ 完成。

## 1　用物理实验确定真空约束

设时空平移群为 $\mathbb R^d$，$C$ 是包含零的闭锥，满足 $C\cap(-C)=\{0\}$。相对论情形取闭未来光锥。仅考虑时间时取 $d=1$，$C=[0,\infty)$，此时结论为基态结论，不额外断言空间平移不变。

令 $f$ 为 Schwartz 函数，约定

$$
\widehat f(p)=\int f(x)e^{ip\cdot x}\,dx,\qquad
a_f=\int f(x)\alpha_x(a)\,dx.
$$

取全部 $\widehat f\in C_c^\infty(\mathbb R^d\setminus C)$ 和全部 $a\in A$，记相应的 $a_f$ 的集合为 $\mathcal N_C$。这些操作只携带真空不可能吸收的能动量转移。逐点范数连续保证积分在 $A$ 内存在。只取稠密局域子代数中的 $a$ 也够，因为 $\|a_f\|\le\|f\|_1\|a\|$。滤波会将严格局域操作变成准局域操作。

### 引理 1　谱条件等价于一族零读数

对归一化正泛函 $\omega$，以下两条等价。

1. $\omega$ 平移不变，其 GNS 规范实现 $U(x)=e^{iP\cdot x}$ 的联合谱包含于 $C$。
2. 对每个 $b\in\mathcal N_C$，$\omega(b^*b)=0$。

**证明。** 正向由
$$
\pi_\omega(a_f)\Omega_\omega=\widehat f(P)\pi_\omega(a)\Omega_\omega=0
$$
立即得到。反向从 Cauchy–Schwarz 得 $\omega(a_f)=0$。因此有界连续函数 $F_a(x)=\omega(\alpha_x(a))$ 的频谱支撑在 $C$ 中（频率按 $e^{ip\cdot x}$ 标记）。又 $F_{a^*}=\overline{F_a}$，故支撑也在 $-C$ 中。频谱仅在零点的温和分布是多项式，有界性迫使它为常数。这就导出了平移不变性。

定义 $U(x)\pi(a)\Omega=\pi(\alpha_x(a))\Omega$。不变性保证酉性，逐点范数连续给出强连续性。由零范数和谱定理，所有上述 $\widehat f(P)$ 都在稠密的 $\pi(A)\Omega$ 上消失，故谱包含于 $C$。证毕。

### 引理 2　真空条件切出一个闭面

写 $S(A)$ 为态空间，$V_C$ 为满足引理 1 的态集。对每个 $b$，函数 $\omega\mapsto\omega(b^*b)$ 弱星连续、仿射、非负。其零集是闭面，取交得到 $V_C$。具体地，若 $0<t<1$ 且

$$
\omega=t\omega_1+(1-t)\omega_2\in V_C,\qquad \omega_i\in S(A),
$$

则两个非负项的加权和为零，故 $\omega_1,\omega_2\in V_C$。特别地

$$
\operatorname{Ext} V_C=V_C\cap\operatorname{Pure}(A).
$$

这一步允许先在**全部态**中任意分解。若只有平移不变性而没有谱条件，通常只能得到遍历性，不能由此推出纯性。

## 2　由谱条件构造一个与真空无关的相对迹

令

$$
L_C=\overline{\operatorname{span}}\{ab:a\in A,\ b\in\mathcal N_C\},
\qquad K_C=A/L_C,\qquad K_C^r=A/L_C^* .
$$

闭包用 $C^*$ 范数。$L_C$ 是左理想。一个禁戒操作作用于真空后，继续作用任何算符都得零。先制备激发再施加该操作却可能有非零结果，所以不能取双边理想。$K_C$ 是左模，$K_C^r$ 是其反射右模，两者尚未选定内积。

**存在性。** $V_C$ 非空当且仅当 $L_C\ne A$。一个真空的 GNS 零向量左理想必包含 $L_C$。反之，真左理想没有可逆元，因此单位到该理想的距离为一。由 Hahn–Banach 在 $A/L_C$ 上取范数一、在 $[1]$ 处为一的泛函，拉回到 $A$。含幺 $C^*$ 代数上这样的泛函自动为正，且 $b^*b\in L_C$，故由引理 1 得到真空。非空时紧凸性与 Krein–Milman 还保证纯真空存在。

在 $\mathbf V=\mathbf{Mod}_{H\mathbb C}(\mathbf{Sp})$ 内，先对上述物理代数及模取底层复向量空间，以次数零复形看待。定义

$$
\begin{aligned}
P_C&=K_C\otimes_{\mathbb C}K_C^r,\\
\mathbb U_C^{\rm vac}
&=\mathbb{HH}_{\mathbb C}(A;P_C)
\simeq K_C^r\otimes_A^{\mathbb L}K_C .
\end{aligned}
$$

这里的相对迹指保留制备与反射边界的带系数 Hochschild 迹。张量积取代数导出张量积。范数用于构造切口模与检验物理读数，未把代数张量积当成算子空间完成张量积。

**泛性质。** 对任意目标 $W\in\mathbf V$，

$$
\operatorname{map}_{\mathbf V}(\mathbb U_C^{\rm vac},W)
\simeq
\operatorname{map}_{\mathbf{RMod}_A}
\left(K_C^r,\underline{\operatorname{Hom}}_{\mathbb C}(K_C,W)\right).
$$

将带系数 Hochschild 链的 $K_C$ 移到最末端，得到单纯对象 $K_C^r\otimes A^{\otimes n}\otimes K_C$。两端面为模作用，中间面为操作复合。几何实现得到双侧 bar，再用张量与 Hom 的伴随性。此证明对一般导出模同样成立，覆盖全部相干缝合。

取零次有

$$
H^0\mathbb U_C^{\rm vac}\cong A/(L_C+L_C^*),\qquad
[x^*]\otimes[y]\longmapsto q(x^*y).
$$

逆为 $q(a)\mapsto[1]\otimes[a]$，由平衡关系立即验证。这里是线性商，通常没有从 $A$ 下降的乘法。单位为指定向量 $q(1)$，正锥取 $q(A_+)$。所有正归一化读数拉回后自动连续。

## 3　主定理的证明

定义

$$
\mathcal T_C=
\left\{\tau:H^0\mathbb U_C^{\rm vac}\to\mathbb C\ \text{复线性}
\mid \tau q(1)=1,\ \tau q(a^*a)\ge0\quad(\forall a\in A)\right\}.
$$

这些条件有直接的实验含义。对所有有限制备族 $a_i$，矩阵 $(\tau q(a_i^*a_j))_{ij}$ 半正定。这等价于上式的正性，因为可以令 $a=\sum_i c_i a_i$。只检验单个生成元的平方通常不够。

取 $\omega_\tau=\tau q$，它是态。$b^*b\in L_C$ 给出所有禁戒读数为零，故 $\omega_\tau\in V_C$。反向对 $\omega\in V_C$，有 $\pi_\omega(L_C)\Omega_\omega=0$，从而 $\omega(L_C+L_C^*)=0$。这唯一确定

$$
\tau_\omega([x^*]\otimes[y])=\omega(x^*y).
$$

两方向仿射互逆，按逐点收敛拓扑均连续。因此 $\mathcal T_C\cong_{\rm aff} V_C$。引理 2 与 GNS 纯态判据给出

$$
\boxed{
\tau\text{ 极端}
\iff
\pi_{\omega_\tau}(A)'=\mathbb C\,1
\iff
\omega_\tau\text{ 是纯真空}.
}
$$

回顾 GNS 判据的理由。非平凡对易代数投影将循环向量分成两个非零正交分量，给出非平凡的态分解。反过来若 $t\varphi\le\omega$，则 $t\varphi(x^*y)$ 在 GNS 稠密子空间上定义一个受内积控制的正型，对应对易代数中的正压缩算子。若对易代数只有标量，归一化迫使 $\varphi=\omega$。

物理 Hilbert 空间也可从相对迹恢复。以 $\langle[x],[y]\rangle_\tau=\tau q(x^*y)$ 对 $K_C$ 商去零向量并完成，单位类给出真空，左乘给出有界表示。于是不同真空共享同一个切口模，每个读数自行决定零向量商与内积。

## 4　为什么普通循环迹会丢掉激发

**命题。** 若 $\omega\in V_C$ 同时是 $A$ 上的循环迹，则其 GNS 平移表示恒为单位。

**证明。** 任取 $\widehat f$ 支撑避开 $C$，则 $\omega(a_f^*a_f)=0$。循环性给出 $\omega(a_fa_f^*)=0$。由于 $a_f^*=(a^*)_{\bar f}$，而 $\widehat{\bar f}(p)=\overline{\widehat f(-p)}$，这又给出以 $-C$ 为允许谱锥的全部零读数。故联合谱落在 $C\cap(-C)=\{0\}$。证毕。

若还满足类空间渐近交换性，平移平凡使所有表示中的交换子都为零，故这样的纯真空表示只能是一维。这里的结论针对同一个物理操作代数上的循环态，不排斥更大代数上的迹与边界插入共同给出真空期望。

**具体形式。** 令 $\Pi_\Omega=|\Omega\rangle\langle\Omega|$。即使 Hilbert 空间无限维，仍可写

$$
\omega(a)=\operatorname{Tr}(\Pi_\Omega\pi(a)).
$$

有限秩插入保证乘积为迹类。循环旋转时要把 $\Pi_\Omega$ 一起带走，通常不能把算符直接移过它。这解释了边界标记。

更一般地，若只允许 $B\to A$ 中的操作穿过标记，则由导出张量结合律

$$
\mathbb{HH}(A;A\otimes_B^{\mathbb L} A)
\simeq\mathbb{HH}(B;A).
$$

具体地，将系数写成 $A^e\otimes_{B^e}^{\mathbb L}B$，再与右对角模取张量。普通代数时零次商为 $A/[B,A]$。$B=\mathbb C$ 给出完全标记的自由切口，$B=A$ 给出通常的循环迹。谱条件在自由切口两端额外施加左、右模约束，得到第 2 节的系数。

## 5　实际计算高阶同调

### 5.1　物理代数的代数导出张量

对上述含幺 $C^*$ 代数和**范数闭**左理想 $L=L_C$，有

$$
H^{-j}\mathbb U_C^{\rm vac}
=\operatorname{Tor}_j^A(A/L^*,A/L)=0,\qquad j>0.
$$

这个消失有赖于闭理想因式分解。下面直接证明，以免预先截去未知的高阶信息。

**第一步。** $L$ 作为代数左模平坦。对有限个 $\ell_i\in L$，令

$$
h=\left(\sum_i\ell_i^*\ell_i\right)^{1/4}\in L\cap L^*,
\qquad c_i=\lim_{\epsilon\downarrow0}\ell_i(h+\epsilon1)^{-1}.
$$

连续函数演算保证 $h$ 属于该闭自伴子代数。由 $\ell_i^*\ell_i\le h^4$ 得 $\|\ell_i g(h)\|\le\|h^2g(h)\|$。函数 $t^2/(t+\epsilon)$ 一致收敛到 $t$，故上述极限存在，且 $c_i h=\ell_i$。每条关系 $\sum_i a_i\ell_i=0$ 都蕴含 $\sum_i a_i c_i=0$，因为可先右乘 $(h+\epsilon1)^{-1}$ 再取极限。

设 $N\subset F$ 为自由右模的任意子模。若 $\sum_i n_i\otimes\ell_i$ 在 $F\otimes_A L$ 中为零，则逐坐标使用上面的关系可得 $\sum_i n_i c_i=0$ 于 $F$，故也在 $N$ 中为零。于是原张量 $(\sum_i n_i c_i)\otimes h$ 已在 $N\otimes_A L$ 中为零。对每个右模取自由表示即得到平坦性。

**第二步。** 用平坦分解 $0\to L\to A\to A/L\to0$，只剩

$$
\operatorname{Tor}_1^A(A/L^*,A/L)
\cong (L^*\cap L)/(L^*L).
$$

分母取有限和。$D=L^*\cap L$ 为闭自伴子代数，任意元素均是有限个正元素的线性组合，每个正元素是其正平方根的平方。因此 $D=L^*L$，证毕。

这说明在此特定模型中，高阶消失来自物理算子代数的闭理想结构。对一般微分分次代数、不同系数、拓扑导出张量或整个时空的万有迹，不能套用这个消失结论。

### 5.2　已有高阶局域操作时如何保留它们

给定一般 $\mathcal A\in\mathbf{Alg}_{E_1}(\mathbf{Mod}_{H\mathbb C}(\mathbf{Sp}))$，使用自由标记切口有

$$
\mathbb U^{\rm mark}(\mathcal A)
=\mathbb{HH}(\mathcal A;\mathcal A\otimes\mathcal A)
\simeq\mathcal A .
$$

原因是外作用下系数是秩一自由双模。特别地，若已给出物理实现 $H^0\mathcal A\twoheadrightarrow A$，则上述每个真空态拉回得到自由标记迹的标量取值同伦类。域上

$$
\pi_i\operatorname{Map}_{\mathbf V}(\mathbb U^{\rm mark}(\mathcal A),\mathbb C)
\simeq H^i(\mathcal A)^\vee,\qquad i\ge0 .
$$

这里使用次数零的线性读数，未声称 $H^0$ 的商自动提升为 $E_1$ 代数态射。若需在原导出理论中提升 $K_C$ 及所有缺陷缝合，需要额外的相干模数据。极端点分类只作用于 $\pi_0$ 上的物理凸集。

## 6　局域性推出聚类和唯一概率分解

设空间至少一维，取类空方向 $e$，假设物理代数由有界区域的局域代数范数稠密生成，足够远的类空局域操作可交换。则逼近给出

$$
\lim_{s\to\infty}\|[\alpha_{se}(a),b]\|=0 .
$$

**纯真空推出聚类。** 在不可约 GNS 表示中，有界族 $\pi(\alpha_{se}(a))$ 的任意弱算子极限子网在对易代数中，故为标量。不变性使该标量等于 $\omega(a)$。由有界球的弱算子紧性，全族收敛。因此

$$
\lim_{s\to\infty}\omega(b\alpha_{se}(a))=\omega(b)\omega(a).
$$

**聚类推出纯真空。** 设 $\omega=t\varphi+(1-t)\psi$ 为任意非平凡凸分解。引理 2 保证两分量平移不变。令 $b=a-\omega(a)1$，$b_R=R^{-1}\int_0^R\alpha_{se}(b)\,ds$。聚类与平移不变性给出

$$
t|\varphi(b)|^2
\le\omega(b_R^*b_R)
=\frac1{R^2}\int_0^R\!\int_0^R
\omega(b^*\alpha_{(s-u)e}(b))\,ds\,du
\longrightarrow 0 .
$$

负向差值由共轭得到同样衰减，固定宽度对角带的面积占比趋零。故 $\varphi=\omega$，分解平凡。

**唯一分解。** 若 $A$ 可分，紧凸集 $V_C$ 可度量。Choquet 定理给出支撑在极端点上的表示概率测度 $\mu$。对任意 $a_1,\ldots,a_m$，记 $a_{j,R}$ 为相同的空间平均，则

$$
\boxed{\lim_{R\to\infty}\omega(a_{1,R}\cdots a_{m,R})
=\int_{\operatorname{Ext} V_C}\prod_{j=1}^m\rho(a_j)\,d\mu(\rho).}
$$

在每个纯真空中，上面的方差估计给出 $(\pi_\rho(a_{j,R})-\rho(a_j))\Omega_\rho\to0$。从右至左逐项用标量替换，误差由其余因子的统一范数界控制。再由支配收敛得到公式。将测度视为整个 $V_C$ 上的测度，所有评价函数及其共轭生成含单位且分离点的代数。Stone–Weierstrass 定理说明这些矩确定测度，故分解唯一。

物理上，即使单个局域期望值无法区分混合的来源，所有大尺度平均量的联合矩也能恢复真空概率分布。若 $A$ 不可分，这里没有把普通可度量 Choquet 结论直接外推。

## 7　有限维检验和反例

取 $A=M_3(\mathbb C)$，$H=\operatorname{diag}(0,0,\Delta)$，$\Delta>0$，$\alpha_t(a)=e^{itH}ae^{-itH}$。用时间谱条件 $C=[0,\infty)$。记 $p=E_{11}+E_{22}$。

负频算符为 $E_{13},E_{23}$ 的线性组合。它们生成的左理想是 $A(1-p)$，所以

$$
K_C=Ap,\quad K_C^r=pA,\quad
\mathbb U_C^{\rm vac}\simeq pA\otimes_A^{\mathbb L}Ap
\simeq pAp\simeq M_2(\mathbb C).
$$

这里 $q(a)=pap$。极端物理取值由基态子空间中的射线给出，形成 $\mathbb{CP}^1$，所有混合基态形成 Bloch 球。若错取双边理想，则 $M_3$ 的单性会使整个商消失。若取普通循环迹，则唯一归一化迹赋予 $E_{33}$ 权重 $1/3$，违反真空零读数。

例如基态 $|1\rangle$ 满足

$$
\omega_1(E_{13}E_{31})=1,\qquad
\omega_1(E_{31}E_{13})=0.
$$

这正是先激发再退激发与先尝试从真空降能的区别。基态空间上的最大混合态有多种纯态分解，说明仅凭谱条件无法推出第 6 节的唯一测度。

**额外对称性。** 令 $A=\mathbb C^2$，平移平凡，内部群 $\mathbb Z_2$ 交换两坐标。两个纯真空是坐标评价。若再要求每个真空保持交换对称性，仅余 $(1/2,1/2)$，它在受限集合中极端，却在原代数上混合。研究自发破缺时，应先保留对称群在真空集上的作用，再讨论不变点。对规范冗余则先说明选定的物理可观测量代数和扇区，纯性相对于该代数判断。

## 8　与原万有迹的比较判据

对当前的有序切口实验，有一个直接的可检验条件。设原万有迹相应部分的零次读数对象是复向量空间 $Q$，所有有序字经缝合归约为线性插入 $i:A\to Q$。设它满射，归一化和正性只需在 $i(1),i(a^*a)$ 检验，并要求全部禁戒读数消失。则其物理标量取值集恰为

$$
\{\omega\in V_C:\omega|_{\ker i}=0\}.
$$

证明是沿 $i$ 拉回和按核分解。因而恢复全部真空的充要条件为

$$
\ker i\subseteq\bigcap_{\omega\in V_C}\ker\omega .
$$

一个无需枚举真空的充分条件是 $\ker i\subseteq\overline{L_C+L_C^*}$。第 2 节的模型满足该条件。若有序字只给出稠密像，还需控制读数的连续延拓。若 $Q$ 有额外独立闭合振幅，又无公理将其固定，限制映射可能失去单射性。

具体而言，若时间片上的允许操作包括每个局域代数的全部元素及其有序缝合，正归一化读数在每个局域 $C^*$ 代数上范数为一，由相容性唯一延至准局域完成。反方向每个真空自动定义所有这些字的读数 $\omega(a_1\cdots a_n)$。延展缺陷若改变扇区，需要把允许的端点和复合加入实验系统，再检查上述生成与关系条件。任意闭时空、带反常的相对理论或所有高阶缺陷都满足这些条件，仍未得到一般证明。

## 参考与归属

- [Porrmann, The Concept of Particle Weights in Local Quantum Field Theory](https://arxiv.org/abs/hep-th/0005057)，定义 2.2 及后续的真空湮灭算符与左理想。
- [Cha、Naaijkens、Nachtergaele, The complete set of infinite volume ground states for Kitaev's abelian quantum double models](https://arxiv.org/abs/1608.04449)，式 (2.7) 后回顾基态闭面定理，援引 Bratteli–Robinson II 定理 5.3.37。
- [Laca、Neshveyev、Yamashita, Crystallization of C*-algebras](https://arxiv.org/abs/2402.08665)，几乎周期时间演化时的零温代数和基态对应。这里的一般线性商没有预设为代数。
- [Hess、Rasekh, Shadows are Bicategorical Traces](https://arxiv.org/abs/2109.02144)，带双模系数的 Hochschild 同调背景。本文使用的双侧 bar 等价在第 2 节直接证明。
- [Phelps, Lectures on Choquet's Theorem](https://link.springer.com/book/10.1007/b76887)，可度量紧凸集的极端点表示。

基态闭面、GNS、聚类和凸分解均有经典背景。本文将这些工具与带标记的谱约束切口模放在同一构造中，给出完整计算和适用条件，不主张这些单独结果首次出现。
