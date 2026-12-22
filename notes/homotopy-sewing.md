# 同伦缝合与万有迹

## 第一讲　切口、粘合映射与闭合

本讲接续《万有迹与量子场论》。目标是将一条缝的匹配、任意多条缝的复合和绕回自身的迹写成同一个构造。固定特征零域 $k$，记 $\mathcal S$ 为空间的无穷范畴，$\mathcal V=\operatorname{Mod}_k$ 为复形的稳定无穷范畴。下文的极限、余极限、张量积和余端均取导出意义。一般的证明只用到 $\mathcal V$ 对称幺半、具有小余极限、张量分别保余极限。涉及余纤维时再用稳定性。

## 1　先规定哪些变化是等价

剪开一个带有几何结构的时空，给切口两侧各保留一小段领圈，记其边界为 $\Sigma_-,\Sigma_+$。选择粘合映射 $\varphi:\Sigma_-\to\Sigma_+$，要求与方向、标架、自旋或其他已指定背景相容。以下把入边界的对偶约定吸收到记号中。

| 变化 | 如何处理 | 原因 |
|---|---|---|
| 在固定外边界下移动人工切口 | 对保持所选几何且已证明不改变理论的变形取等价 | 应消去辅助选择 |
| 两侧场在边界上相差一次规范变换 | 在同伦拉回中把该变换作为匹配数据 | 稳定子和闭环单值性可能有物理后果 |
| 改变粘合映射的同位类 | 将映射类作为参数，比较相应的扭转迹 | 闭合后的流形可能不同 |
| 改变欧氏圆柱长度 | 对度规敏感的理论保留传播算子 | 长度相加给出半群律，正长度圆柱一般不充当单位 |

形式化地，先给定带领圈与参数化的几何范畴 $\mathcal B$，指定允许反演的箭头 $W$。只有一个理论已将 $W$ 中每条箭头送到等价时，才可通过 $\mathcal B[W^{-1}]$ 分解。对于相干作用，还要检查这些等价绕闭路的单值性。一个可逆的自同态仍可能非平凡。

设 $A_\Sigma$ 为边界场的空间。粘合映射通过传送给出 $u:A_{\Sigma_-}\simeq A_{\Sigma_+}$，若场由反变拉回定义，就取 $u=(\varphi^{-1})^*$。把两个限制映射记作 $r_-,r_+$。匹配条件是

$$
\gamma:u(r_-(x_-))\simeq r_+(x_+).
$$

这里 $\gamma$ 本身是数据，两个 $\gamma$ 之间的同伦也在数据之中。只保留“存在某个匹配”会丢失这些信息。

## 2　用一张图同时定义多重缝合

取有限有向图 $\Gamma$，允许多重边和自环。每个顶点 $v$ 代表一块时空，每条内边 $e$ 代表一对待缝合的边界。外腿为保留的边界。顶点带场空间 $X_v$，每条边指定边界场空间 $A_e$。用粘合映射先将两端传送到同一个 $A_e$。记传送后的输出、输入限制为 $s_e,t_e$。

**定义 2.1　匹配空间。** 令

$$
X_\Gamma=
\left(\prod_v X_v\right)
\times^h_{\prod_e(A_e\times A_e)}
\left(\prod_e A_e\right).
$$

第一张箭头汇集 $(s_e,t_e)$，第二张箭头是各对角映射之积。等价地，给出每块上的场和每条边上一条 $s_e\simeq t_e$ 的路径。对自环也用两张限制映射，不能先把两张箭头合并。固定外边界态时再对外腿限制取同伦纤维。

这个公式假设各条接缝有互不相交的领圈。若多块在角点交汇，须把角点及高阶交叠也纳入图式。只列两两匹配不能编码三重交叠上的相容同伦。

**命题 2.2　分批缝合。** 将内边分为若干批。每批先加上它们的匹配条件，保留所有未处理的限制箭头。所得空间与 $X_\Gamma$ 规范等价，所有分批方式之间的比较相干。

**证明。** 对任意试验空间 $T$，由映入极限的泛性质，一个 $T$ 点是各顶点的一族 $T$ 参数场，以及所有边的相容匹配路径。分批构造仅改变给出这些数据的次序。更形式地，对每个内边子集 $J$ 同时构造只加 $J$ 的匹配空间 $X_J$。忘记匹配给出一个由子集偏序反向索引的立方体。加入一条新边的面是沿新对角的基变换。迭代拉回都代表同一个完整锥，带锥的极限选择空间可缩。故长路径、短路径及所有更高比较相容。证毕。

**几何实现条件。** 设实际拼好的流形为 $M_\Gamma$。从 $M_\Gamma$ 的场限制到各块得到一个比较

$$
\mathcal F(M_\Gamma)\longrightarrow X_\Gamma .
$$

称该比较为等价的条件为这套分解上的场下降。命题 2.2 计算右边，并未自动证明场下降。一个直接例子是 $\mathcal F(M)=\operatorname{Map}(M,T)$。若领圈粘合计算空间的同伦推出，映到固定 $T$ 将该推出变成同伦拉回。对带方程、边界约束或规范约化的场，需验证实际限制图。

## 3　从匹配空间到传播核

设每块场空间上有一个系数局部系统 $L_v:X_v\to\mathcal V$，可以携带复形和规范群作用。记 $p_v:X_\Gamma\to X_v$，$r_\Gamma:X_\Gamma\to A_{\rm ext}$ 为外边界限制。

**定义 3.1　线性化。** 定义

$$
L_\Gamma=\bigotimes_v p_v^*L_v,\qquad
K_\Gamma=(r_\Gamma)_!L_\Gamma,\qquad
K_\Gamma(a)=\operatorname*{colim}_{x\in\operatorname{hofib}_a(r_\Gamma)}L_\Gamma(x).
$$

这里 $!$ 是沿空间映射的左 Kan 延拓。外边界为空时 $A_{\rm ext}=*$，得到一个闭合复形。若相邻块的系数带对偶线，先在接缝上指定收缩。下文证明采用上式的外张量系数，使用收缩时需另证收缩和高阶复合相容。

**定理 3.2　同伦缝合与线性化交换。** 考虑两段对应

$$
A\xleftarrow{l}X\xrightarrow{r}B,\qquad
B\xleftarrow{s}Y\xrightarrow{t}C.
$$

取其系数 $L_X,L_Y$。把核写成 $K_X:A^{op}\times B\to\mathcal V$ 与 $K_Y:B^{op}\times C\to\mathcal V$，其中输入腿用路径求逆把反向群胚与原群胚识别。则

$$
\boxed{
K_{X\times_B^hY}(a,c)
\simeq\int^{b\in B}K_X(a,b)\otimes K_Y(b,c).
}
$$

右侧积分号是同伦余端，保留边界自同态对两个因子的平衡作用。若经 $u:B\to B'$ 粘合，第二因子换为 $K_Y(u b,c)$。

**证明。** 固定 $a,c$，令 $X_a,Y_c$ 为固定这两个外部条件的场空间。以 $k[P]=C_*(P;k)$ 记空间 $P$ 的链复形，即常值 $k$ 沿 $P$ 的余极限。则

$$
\begin{aligned}
K_X(a,b)&\simeq \operatorname*{colim}_{x\in X_a}
 L_X(x)\otimes k[\operatorname{Map}_B(rx,b)],\\
K_Y(b,c)&\simeq \operatorname*{colim}_{y\in Y_c}
 k[\operatorname{Map}_B(b,sy)]\otimes L_Y(y).
\end{aligned}
$$

对 $x$ 或 $y$ 的路径用群胚逆路径传送对应映射空间。这两式将同伦纤维中的边界识别显式写出。把两式代入余端，交换余极限次序，使用余 Yoneda 公式

$$
\int^{b\in B} k[\operatorname{Map}_B(rx,b)]\otimes
 k[\operatorname{Map}_B(b,sy)]
\simeq k[\operatorname{Map}_B(rx,sy)].
$$

两条路径合成一条。对一条固定合成路径，中间点及带指定合成同伦的分解有可缩的总选择空间。于是剩下的余极限正是沿三元组 $(x,y,\gamma:rx\simeq sy)$ 求和，且带有 $L_X(x)\otimes L_Y(y)$。由同伦拉回的定义，此即左侧。证毕。

**三个后果。**

1. 对角对应 $B\leftarrow B\to B$ 配常值单位，给出核 $k[\operatorname{Map}_B(b,b')]$。余 Yoneda 证明它是复合单位。这对应拓扑圆柱。
2. 任意多段复合都等于一次多重余端。所有分批都带有到同一余端的规范余锥，故结合子满足五边形及更高相容性。不交并对应外张量，由张量分别保余极限得到。
3. 对任意有限图包括自环，先将各顶点分开，以各边的余端收缩相应参数，重复上面的路径计算，就得到定义 3.1。因而先闭合一个环再缝其余部分与其他次序相容。

**适用边界。** 若一套实际的场和系数对所有允许分解都满足下降、外张量识别以及圆柱条件，且这些比较随几何参数相干，那么上述计算给出它的核值缝合律。由匹配图自身定义的模型无须另作几何比较。一般重整化 BV 推前是否就是这种线性化，需要独立证明。

## 4　闭合一条传播核

给定 $B\xleftarrow{l}X\xrightarrow{r}B$ 以及边界自等价 $u$。约定将输出经 $u$ 送回输入。定义

$$
X^{\rm cl}_u=
X\times^h_{B\times B}B,\qquad
x\longmapsto (r x,l x),\qquad b\longmapsto (b,u b).
$$

等价地，一个闭合场是 $x$ 连同路径 $u r x\simeq l x$。定理 3.2 的自环情形给出

$$
\boxed{
\mathbb U_u(X,L)=
\int^{b\in B}K_X(u b,b)
\simeq\operatorname*{colim}_{x\in X^{\rm cl}_u}L(x).
}
$$

这是一种带扭转参数的万有迹。对任意 $V$，从它映向 $V$ 的空间是闭合场上的相容取值空间。圆柱 $X=B$ 的恒等闭合给出自由环空间 $\mathcal L B$，扭转闭合给出由 $b$ 和路径 $u b\simeq b$ 组成的同伦等化子。这里的“同伦不动点”仅指一个自等价生成的循环作用，若要求另一个有限群作用的不动点，还须加上群关系的相容数据。

若 $B=BG$ 为离散群的分类空间，$\mathcal L BG\simeq G/\!/G$，作用为共轭。沿接缝出现的匹配同构就是绕环一周的 holonomy。若先取同构类 $\pi_0 BG=*$ 再闭合，将看不见它。

### 4.1 代数侧的对应公式

在双模的 Morita 范畴中，领圈代数 $A$ 的两侧有右模 $P$ 和左模 $Q$。传播的复合为

$$
P\otimes_A^{\mathbb L}Q
\simeq\left|[q]\mapsto P\otimes A^{\otimes q}\otimes Q\right|.
$$

粘合诱导代数自同构 $\varphi$ 时，可以将 $Q$ 的左作用改为 $a\cdot q=\varphi(a)q$。对自双模 $K$，约定把扭转放在右作用 $m\cdot a=m\varphi(a)$ 上，则闭合给出

$$
\mathbb{HH}(A;K_\varphi)=K_\varphi\otimes^{\mathbb L}_{A^e} A.
$$

在普通代数的零次，这给出商关系 $m\varphi(a)\sim am$。扭转放在另一侧时须随约定取逆。单位缝合与圆周 Hochschild 公式见 [1]。群胚情形可取群胚的 $k$ 线性化，单对象 $BG$ 对应群代数 $k[G]$。任意边界场空间的线性化不能一概用其普通函数环代替。

### 4.2 一个导出几何版本

若边界场为导出叠，且对应的 $X\to B\leftarrow Y$ 全是完美叠，则有 [3, 定理 1.2]

$$
\operatorname{QCoh}(X\times_B^h Y)
\simeq\operatorname{QCoh}(X)
\otimes_{\operatorname{QCoh}(B)}
\operatorname{QCoh}(Y).
$$

左边是叠上的层范畴，右边是可呈示范畴的相对张量积。它说明在适当条件下，场空间的匹配有范畴值的缝合公式。仿射导出代数的纤维积则直接由交换代数的导出张量积计算。两种比较都没有自动给出量子测度。

## 5　有限规范场的精确检验

### 5.1 将闭合场积分成标量

当所有场空间为有限群胚时，可以另外选择群胚积分。对同构不变函数 $f$ 定义

$$
\int_X f=\sum_{[x]\in\pi_0 X}\frac{f(x)}{|\operatorname{Aut}(x)|}.
$$

下面用它构造一套确实满足传播复合的标量模型。务必区别这个积分和第 3 节的链复形余极限。即使特征为零，$C_*(BG;k)$ 的零次维数为一，群胚体积却是 $1/|G|$。

给边界 $B$ 赋态空间 $\mathcal H_B=\operatorname{Fun}(\pi_0 B,k)$。给对应 $A\leftarrow X\to B$ 赋传播

$$
(Z_X f)(b)=\int_{X_b}f(l x),\qquad X_b=\operatorname{hofib}_b(r).
$$

这里纤维含有 $r x\cong b$ 的指定识别。固定 $[x]$ 且 $r x\cong b$ 后，这种识别有 $|\operatorname{Aut}(b)|$ 个，再除以 $\operatorname{Aut}(x)$ 的作用，得

$$
(Z_X f)(b)=
\sum_{[x]:r x\cong b}
\frac{|\operatorname{Aut}(b)|}{|\operatorname{Aut}(x)|}f(lx).
$$

**命题 5.1**　$Z_{X\times_B^hY}=Z_Y Z_X$，对角给出恒等，外积给出张量积。

**证明。** 每对 $x,y$ 若能拼接，匹配集合 $\operatorname{Iso}(rx,sy)$ 的大小为 $|\operatorname{Aut}(sy)|$。对这个集合取 $\operatorname{Aut}(x)\times\operatorname{Aut}(y)$ 作用群胚，由轨道稳定子公式，其体积为

$$
\frac{|\operatorname{Aut}(sy)|}
{|\operatorname{Aut}(x)|\,|\operatorname{Aut}(y)|}.
$$

再固定输出 $c$ 带来 $|\operatorname{Aut}(c)|$。这正好是两次传播的系数之积。对角的同伦纤维可缩，乘积群胚的体积相乘。证毕。

同理，令 $(U f)(b)=f(u^{-1}b)$。对角求和给出

$$
Z(X^{\rm cl}_u)=|X^{\rm cl}_u|_{\rm grpd}
=\operatorname{Tr}_{\mathcal H_B}(U Z_X).
$$

等式左侧计算实际匹配同构，右侧计算态空间矩阵迹。这个等式对本节指定的有限群胚积分成立。有限规范场与弱拉回的背景见 [2]。

### 5.2 同一块圆柱，两种闭合

取 $G=\mathbb Z/3$，$\mathcal F(M)=\operatorname{Map}(M,BG)$，边界 $\Sigma=T^2$。对连通 $M$，场群胚等价于 $\operatorname{Hom}(\pi_1 M,G)/\!/G$。由于 $G$ 交换，共轭作用平凡。边界有 $9$ 个同构类 $(a,b)$，每个自同构群大小为 $3$，态空间维数为 $9$。

将 $\Sigma\times[0,1]$ 两端按定向保持映射 $\varphi$ 粘成映射环面 $M_\varphi$。圆柱的传播是恒等，闭合振幅等于 $\varphi$ 在 $G^2$ 上置换的不动点数。

| 粘合映射在一阶同调上的矩阵 | 边界不动点 | 闭合场的同构类数 | 群胚积分 |
|---|---:|---:|---:|
| $I$ | 9 | 27 | 9 |
| $-I$ | 1 | 3 | 1 |

直接从体侧也能算出。映射环面的基本群为 $\mathbb Z^2\rtimes_{\varphi_*}\mathbb Z$。一个到 $G$ 的表示由一对不动 holonomy 加上绕时间方向的任意 $t\in G$ 决定，故有三倍的不动点数。每个表示的自同构群为 $G$，积分时再除以三。$-I$ 情形要求 $2a=2b=0$，只有零解。作为交叉核验，取 $G=\mathbb Z/5$ 和 $\mathbb Z/7$ 时按三元组逐一枚举，恒等闭合分别为 $25,49$，负恒等闭合均为 $1$。

这里的 $-I$ 在实线性正定向矩阵群中有到 $I$ 的路径，但在环面的微分同胚群中没有到恒等的同位，因为它在整系数一阶同调上的作用不同。若只看局部切标架的连续变形，就可能错误地把两种振幅识别。

## 6　什么时候可以忘掉切口

设 $\mathcal J(M)$ 为选定的切割与加细的无穷范畴，$D_M$ 为各切割给出的候选振幅图。必须先构造相干比较锥 $D_M\to\operatorname{const}W(M)$，不能只列出若干对象两两同构。

**命题 6.1　辅助切割的判据。** 若上述锥逐点为等价，则

$$
\operatorname*{colim}_{\mathcal J(M)}D_M
\simeq C_*(|\mathcal J(M)|;k)\otimes W(M).
$$

因此，当切割范畴弱可缩时，忘切口映射为等价。更一般地，该映射的纤维恰为

$$
\widetilde C_*(|\mathcal J(M)|;k)\otimes W(M),
$$

其中约化链定义为增广到 $k$ 的纤维。

**证明。** 以给定锥更换为常值图。常值对象的余极限是它与指标范畴分类空间的张量。忘切口映射由增广诱导。张量正合，故纤维公式成立。证毕。

**反例。** 若人为给圆周标一个可移动切口，选择空间取 $S^1$，且振幅恒为 $W$，则对全部切口直接取同伦余极限得到 $W\oplus W[1]$。额外的一份完全来自切口本身。若理论还有旋转单值性，得到的会是带作用的同伦轨道。只有物理问题本身要求取这种轨道时，它才是所需答案。

这也解释了为何定理 3.2 中对边界路径取余端与对所有切法取余极限是两个不同步骤。前者实现物理匹配，后者会额外计入切割参数的拓扑。若只要求结果独立于切口，已有的相干比较锥本身就足够。

## 7　对 BV 与万有迹的结论

给定几何场论，要把本讲的计算应用到实际 BV–BFV 系统，至少需分别证明以下比较。

1. 经典或导出的解空间满足场下降，连同边界规范变换和稳定子。
2. 每个领圈有相容的边界作用，缝合后的可观测量由相对张量或相应核的余端计算。
3. 量子推前与这些基变换及迭代积分相容。若取值在反常线中，必须给出线的缝合律。
4. 物理上应忽略的切割加细有相干的等价比较。若把加细本身作为求余极限的指标，另检验第 6 节的判据。

在有限规范场中，上述传播与闭合可以直接计算。在一般连续 BV 系统中，第二、三项不能由第一项单独推出。特别是第五节的群胚积分无须使用无限维测度，这一优点不能无条件转移给引力路径积分。

## 参考文献

1. D. Ayala、J. Francis，[Factorization homology of topological manifolds](https://arxiv.org/pdf/1206.5522)，引理 3.18、定理 3.19。领圈切除与圆周闭合。
2. J. C. Morton，[Cohomological Twisting of 2-Linearization and Extended TQFT](https://arxiv.org/pdf/1003.5603)，§2 及后续的群胚对应复合。本文第 5 节只用未扭曲权重的群胚积分，几何粘合映射可以非平凡。
3. D. Ben-Zvi、J. Francis、D. Nadler，[Integral Transforms and Drinfeld Centers in Derived Algebraic Geometry](https://arxiv.org/pdf/0805.0157)，定理 1.2。完美叠纤维积的范畴公式。

---

[第 1 卷 · 局域操作怎样决定万有迹](../proofs/01-local.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[万有迹的公理、切除与重构](universal-trace-theory.md)
