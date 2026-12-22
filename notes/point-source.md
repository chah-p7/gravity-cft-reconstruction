# 点源上同调的可表性与唯一性

[目录](../README.md) · [自由场的 OPE](free-ope.md) · [从点源到场论公理](scalar-axioms.md) · [碰撞与延拓](ope-singularities.md)

给定线性动力学系统 $E$，能否把每个点源上同调类写成从同一个对象到 $E$ 的态射？可以。这个对象在右微分模范畴中，维数平移由点的法向 Koszul 消解决定。第 3 节给出公式，第 4 节证明它直接满足的缝合恒等式，也给出它无法直接产生传播子的理由。

本篇在 $\mathbb C$ 上取上链分次，$C[n]^i=C^{i+n}$。用 $\mathrm D$ 表示导出 $\infty$-范畴，$[U,V]=\pi_0\operatorname{Map}(U,V)$。这里的可表性指富集函子的可表性。用一个几何叠表示所有场论的模问题是另一个问题。

## 1. 输入和公理

在 $\mathbb R^d$ 的原点固定有序坐标。令 $D$ 为复系数 Weyl 代数，生成元为 $x_i,\partial_i$，关系为 $[\partial_i,x_j]=\delta_{ij}$，坐标之间、微分之间各自对易。左点源模为

$$
K=\mathcal D'_{\{0\}}(\mathbb R^d)
=\mathbb C[\partial_1,\ldots,\partial_d]\delta_0
\simeq D/\sum_i D x_i .
$$

这里用到点支撑分布的有限阶结构。也可以直接用最右的商作代数定义。把 $p^\alpha$ 记作 $\partial^\alpha\delta_0$，则 $\partial_i$ 乘以 $p_i$，$x_i$ 作用为 $-\partial/\partial p_i$。有限阶是逐元素的，没有统一的阶数上界。

令 $\mathsf{Dyn}_d=\operatorname{Perf}(D^{op})$ 为完美右 $D$-模范畴。它由有限自由右模复形及其直和因子生成。一个算子 $P\in D$ 给出次数 $0,1$ 上的系统

$$
E_P=[D\xrightarrow{L_P}D],\qquad L_P(a)=Pa .
$$

左乘使箭头右线性。允许矩阵和多步复形，例如由线性规范作用、运动方程和恒等式组成的复形，条件是矩阵复合为零。本文不假定非线性 BV 作用量本身是这种复形。

考虑如下公理。

1. **线性与协变性。** $F:\mathsf{Dyn}_d\to \mathrm D(\mathbb C)$ 是 $\mathbb C$-线性稳定范畴之间的富集函子，保留态射的复合与高阶同伦。
2. **正合性。** $F$ 把余纤维列送到余纤维列，因而加入可缩辅助对不改变结果。
3. **支撑。** 记 $N=F(D)$。由 $\operatorname{End}_{D^{op}}(D)=D$，它是左微分模复形。每个 $v\in H^jN$ 都满足 $\mathfrak m^a v=0$，其中 $\mathfrak m=(x_1,\ldots,x_d)\subset\mathbb C[x]$，$a$ 可以依赖 $v$。
4. **归一化。** 共同被 $x_i$ 消灭的子空间 $\bigcap_i\ker(x_i:H^jN\to H^jN)$ 只在 $j=0$ 非零，且在该次指定一个基向量 $e$，维数为一。

第 3 条作用于基本对象。一般的 $H^j F(E_P)$ 只继承与方程相容的作用。例如 $[x_i,-\Delta]=2\partial_i$，通常不能在 $K/(-\Delta)K$ 上再任意乘以 $x_i$。

## 2. 分类定理

**定理 A.** 满足前 3 条公理的函子范畴等价于 $\mathrm D(\mathbb C)$。对应于系数复形 $W$ 的函子为

$$
F_W(E)=(E\otimes_D^{\mathbb L}K)\otimes_{\mathbb C}W .
$$

加上第 4 条且要求等价保持 $e$ 后，理论的空间可缩。把归一化函子记为 $\mathbb L_0$。特别地

$$
\mathbb L_0(E_P)\simeq[K\xrightarrow P K],\quad
H^0=\ker(P|_K),\quad H^1=K/PK .
$$

**证明。** 先用导出 Eilenberg–Watts。把正合函子沿 $\operatorname{Ind}(\mathsf{Dyn}_d)\simeq\mathrm D(D^{op})$ 延拓成保余极限函子。取正则模上的值与相对张量积给出互逆对应 $F\leftrightarrow N$，即 $F(E)\simeq E\otimes_D^{\mathbb L}N$。比较映射来自 $E\simeq\mathbf R\operatorname{Hom}_{D^{op}}(D,E)$ 在 $N$ 上的评价。它在 $D$ 上是等价，由有限余纤维、平移和直和因子传到全部完美对象。这里需要富集的正合函子，单独给各阶向量空间和若干长正合列缺少这些相容性。参见 [Higher Algebra §4.8.4](https://www.math.ias.edu/~lurie/papers/HA.pdf)。

接着证明点支撑情形的 Kashiwara 等价。对满足第 3 条的普通左模 $M$，令 $B=\bigcap_i\ker x_i$。自然映射

$$
K\otimes B\longrightarrow M,\qquad
\partial^\alpha\delta_0\otimes b\longmapsto\partial^\alpha b
$$

是同构。若有限关系的最高次数是 $n$，对每个 $|\beta|=n$ 作用 $x^\beta$，只有 $(-1)^n\beta! b_\beta$ 留下，故逐次得到单射。给定 $\mathfrak m^{n+1}v=0$，取 $b_\alpha=(-1)^n x^\alpha v/\alpha!$，$|\alpha|=n$。从 $v$ 减去 $\sum\partial^\alpha b_\alpha$ 后余项被 $\mathfrak m^n$ 消灭，由归纳得满射。

为保留导出信息，令 $U=\mathbb C^d$，以 $e_i\mapsto x_i$ 记坐标序列。用 $D\otimes\Lambda^a U$ 放在次数 $-a$，微分为右乘 $x_i$ 与外代数收缩之和。这是左模 $K$ 的自由消解，因为 $D$ 作为右 $\mathbb C[x]$-模自由，可以把坐标 Koszul 消解沿它张量。于是

$$
\mathbf R\operatorname{Hom}_D(K,K)
\simeq
(\mathbb C[p]\otimes\Lambda^\bullet U^*,
-\sum_i e_i^*\wedge\partial_{p_i})
\simeq\mathbb C .
$$

最后一个等价是多项式 de Rham 复形的收缩。在正总次数 $n$ 上取负的 Euler 向量场收缩除以 $n$，其中总次数为多项式次数加形式次数。

现取 $W=\mathbf R\operatorname{Hom}_D(K,N)$。以同一个有限消解计算，谱序列

$$
\operatorname{Ext}_D^p(K,H^qN)\Longrightarrow H^{p+q}W
$$

只有 $p=0$ 列非零，因为 $H^qN\simeq K\otimes B^q$ 且消解有限自由。横向只有 $d+1$ 列，所以 $N$ 无界也无收敛歧义。评价 $K\otimes W\to N$ 在上同调上正是刚证明的同构。反向单位也是等价，因此得到函子范畴的分类。一般闭嵌入可参照 [Ginzburg 讲义，定理 3.3.13.1](https://gauss.math.yale.edu/~il282/Ginzburg_D_mod.pdf)。

归一化使 $W$ 成为带指定基的 $\mathbb C[0]$。无标记时自然自等价群是离散的 $\mathbb C^\times$，固定基后只剩恒等元，也无高阶自同伦。证毕。

**自由标量检验。** 令 $P=-\Delta$，$R=\mathbb C[\partial_1,\ldots,\partial_d]$，$q=\sum_i\partial_i^2$。因 $q$ 在 $R$ 上单射，

$$
H^jF_W(E_P)=(R/(q))\otimes H^{j-1}W .
$$

对这个群取普通的平移后裔商，即模掉 $\sum_i\partial_i H^j$，恰得 $H^{j-1}W$。因此可以用一个标量场的测试替换第 4 条，要求这个商只在 $j=1$ 有一个指定生成元。若只检查 $j=1$，取 $W=\mathbb C\oplus\mathbb C[-2]$ 就有相同的检验结果和额外的三次上同调。

## 3. 可表性与万有类

**定理 B.** 令

$$
Q=\mathbf R\operatorname{Hom}_D(K,D)
\simeq (D/\sum_i x_iD)\otimes\det(U)^*[-d].
$$

取定坐标次序后可以平凡化行列式线。在完美右模上，甚至在任意右模复形上，存在自然等价

$$
\boxed{\mathbb L_0(E)\simeq
\mathbf R\operatorname{Hom}_{D^{op}}(Q,E).}
$$

这是协变的余可表性，变量在 Hom 第二个位置。取上同调得

$$
H^i\mathbb L_0(E)\cong[Q[-i],E].
$$

**证明。** 对上一节的左自由消解取 $D$-对偶，得次数 $0$ 到 $d$ 的右模复形，箭头由左乘 $x_i$ 给出。按另一侧的 PBW 正规序，$D$ 作为左 $\mathbb C[x]$-模自由。对偶 Koszul 复形只在最高次有上同调，给出公式中的右模与行列式线。在一维这个检查为 $[D\xrightarrow{L_x}D]\simeq(D/xD)[-1]$，正好与上链平移一致。

对每个有限自由左模 $L$，评价给出

$$
E\otimes_D L\longrightarrow
\operatorname{Hom}_{D^{op}}(\operatorname{Hom}_D(L,D),E),
\qquad e\otimes l\longmapsto(f\mapsto e f(l)).
$$

它是同构。在有限自由消解上以通常的分次对称约定逐项应用并取总复形，即得所求自然等价。左边的 $K$ 在 $\mathbb C$ 上无限维，它在 $D$ 上的完美性足以完成证明。证毕。

**如何使用万有类？** 取 $\eta\in H^0\mathbb L_0(Q)$ 对应于 $1_Q$。对任何 $\alpha\in H^i\mathbb L_0(E)$，恰有一个态射同伦类 $a:Q\to E[i]$ 满足 $\mathbb L_0(a)(\eta)=\alpha$。富集 Yoneda 进一步恢复态射之间的同伦。特别地，场方程给出的点源类 $[J]\in K/PK$ 就是从 $Q[-1]$ 到 $E_P$ 的箭头。改变 $J$ 为 $J+PT$ 对应改变链代表元。

**另一个变量。** 若固定 $P\ne 0$，让左系数模 $B$ 变化，则

$$
[B\xrightarrow P B]\simeq
\mathbf R\operatorname{Hom}_D(D/DP,B)
$$

对普通左模成立，对复形取相应总复形。这里使用左自由消解 $D\xrightarrow{\cdot P}D$，因 Weyl 代数无零因子而单射。这个代表对象与 $Q$ 回答的是不同问题。前者固定方程改变系数，后者固定点源改变动力学系统。

### 一般系数与无限长度

**命题。** $F_W$ 在 $\mathsf{Dyn}_d$ 中有余表示对象，当且仅当 $W$ 在 $\mathbb C$ 上完美，即总上同调有限维。此时对象是 $Q\otimes W^\vee$。

充分性由有限对偶性。若完美右模 $A$ 余表示它，在 $D$ 上取值给出左模等价 $\mathbf R\operatorname{Hom}_{D^{op}}(A,D)\simeq K\otimes W$，左端紧。域上的复形可分裂到其上同调，若 $W$ 总上同调无限维，右端是无穷个非零 $K$ 的平移的直和。其恒等映射不能经过任何有限部分和，矛盾。在全部右模上也不能用一个非紧对象补救，因为 $F_W$ 保持任意直和，代表对象必须紧。

一般写 $W\simeq\operatorname{colim}_a W_a$ 为完美复形的过滤余极限。于是

$$
F_W(E)\simeq
\operatorname{colim}_a\mathbf R\operatorname{Hom}_{D^{op}}(Q\otimes W_a^\vee,E).
$$

逆系统 $\{Q\otimes W_a^\vee\}$ 给出 pro 余表示。这里系数的无限性和动力学输入 $E$ 的无界性必须分开。固定 $K$ 后，定理 B 对无界 $E$ 仍成立。若还要求保持过滤余极限，则从完美输入到全部输入的延拓由 Ind 万有性唯一决定。这没有把代数张量换成拓扑完备张量，也没有交换重整化尺度极限。

### 若改问点源参数空间，答案如何变化？

固定 $P=-\Delta$ 和 $d\ge3$，只对普通交换 $\mathbb C$-代数 $B$ 变基，不作拓扑完备化。考虑

$$
\mathcal J(B)=H^1(\mathbb L_0(E_P)\otimes_{\mathbb C}B)
=V\otimes_{\mathbb C}B,\qquad V=\mathbb C[p]/(p^2).
$$

等号用到了域上的平坦性。记 $V_{\le n}$ 为阶数不超过 $n$ 的点源类。每阶参数空间是有限维仿射空间，整个函子有具体的 ind 仿射表示

$$
\mathcal J\simeq\operatorname{colim}_{n}
\operatorname{Spec}\operatorname{Sym}(V_{\le n}^\vee)
$$

（在仿射测试对象上的函子范畴取余极限，各步为闭嵌入）。它不能由单个仿射概形表示。事实上仿射可表函子 $\operatorname{Hom}_{\mathrm{CAlg}}(A,-)$ 保持任意乘积，而

$$
V\otimes\prod_{j\ge0}\mathbb C\longrightarrow\prod_{j\ge0}V
$$

的像只能包含共同落在一个有限维子空间里的序列。逐阶取非零齐次元素，例如 $p_1^j$ 的类，就不在像中。这也解释了为什么不能直接把完整对偶的对称代数取谱充当有限阶点源空间。此处的 ind 仿射性、上面的 pro 余表示以及定理 B 的余可表性分别针对不同的变量。

## 4. 表示对象直接给出的缝合公理

取双模的合成方向为左 $A$ 右 $B$ 的双模给出 $A\to B$。于是 $Q:\mathbb C\to D$，$K:D\to\mathbb C$。由定理 B 和完美对偶，

$$
Q\otimes_D^{\mathbb L}K
\simeq\mathbf R\operatorname{Hom}_{D^{op}}(Q,Q)
\simeq\mathbb C .
$$

单位对应 $1_Q$。令 $B=K\otimes_{\mathbb C}Q$。则有

$$
B\otimes_D^{\mathbb L}B\simeq B,\qquad
\mathbb{HH}(D,B)\simeq Q\otimes_D^{\mathbb L}K\simeq\mathbb C.
$$

第一个等价收缩中间的 $Q\otimes_D^{\mathbb L}K$，在任意长的复合中不同收缩次序相容。第二个等价是[双边 bar 的循环缝合](bv-contact-sewing.md)。更精确地，$J(V)=V\otimes Q$ 左伴随于 $\mathbb L_0$，单位 $V\to\mathbb L_0J(V)$ 是等价。于是 $J$ 全忠实，$E\otimes_D^{\mathbb L}B\simeq J\mathbb L_0(E)$ 在 $J$ 的本质像上满足柱体恒等公理。幂等性的相干性也由这个伴随的三角恒等式给出。

把两个独立的法向空间作直积，$D_{d+e}=D_d\otimes D_e$，$K_{d+e}=K_d\otimes K_e$。交换有限自由消解与外积就有

$$
\mathbb L_{0,d+e}(E\boxtimes F)\simeq
\mathbb L_{0,d}(E)\otimes\mathbb L_{0,e}(F).
$$

这条 Künneth 公式描述独立坐标块。一般时空不交并和物理缝合需要另外指定几何赋值。

**直接配对不能传播。** 移动支撑点得到 $Q_x,K_y$。若 $x\ne y$，某个坐标差 $X_i-x_i$ 在 $K_y$ 上是非零常数加局部幂零，逐元素可逆，相应 Koszul 复形可缩。因此 $Q_x\otimes_D^{\mathbb L}K_y=0$。点源核只投影到指定扇区。物理的异点二点函数还要用动力学 Green 核，[下一篇](scalar-axioms.md)逐步构造这个配对并检查正性。

## 5. 从一个点到全部碰撞层

在光滑对角线附近用法向坐标 $r$ 和切向坐标 $s$。法向满足第 3 条时，引理逐个法向坐标给出 $\mathbb C[\partial_r]\delta(r)\otimes W(s)$。切向作用与法向作用对易，因而 $W$ 仍是切向微分模复形。一般光滑闭嵌入要按 Kashiwara 推前粘合。单点唯一性没有指定各个 $W$、不同碰撞层之间的映射或反项。

若已给定完整局域因子化图，并有对有限交封闭的因子化基 $\mathcal B$ 和 Weiss 余层下降，则

$$
\mathcal F(U)\simeq\operatorname{colim}_{B\in\mathcal B,\ B\subset U}\mathcal F(B).
$$

这是一条带固定局域识别的左 Kan 延拓唯一性，见 [Assembly of Constructible Factorization Algebras，命题 2.4.10](https://arxiv.org/abs/2403.19472)。如果只给点上的同型，周期为 $2\pi$ 的平坦环面上，平凡线丛与第一方向具有单值性 $-1$ 的平坦线丛给出反例。它们局部都是 $-\Delta$，全局谱却分别是 $|n|^2$ 和 $(n_1+1/2)^2+\sum_{i>1}n_i^2$。前者有常数零模，后者没有，二者的全局两项复形不能等价。

最后，支撑条件限定了所研究的奇性。穿孔圆盘上的 $e^{1/z}$ 有无限极部，超出有限阶点源模型。对相互作用场还须独立构造高阶碰撞运算和量子主方程的相容解。以上分类没有声称这些结构唯一。

---

[第 4 卷 · 反射正性怎样产生物理态](../proofs/04-positivity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从导出对偶到反射正性](reflection-positivity.md)
