# 一次 Q 流形上的 Einstein 作用量与有限量子模型

[形式 BV 态](formal-bv-state.md)给出了已知量子微分时的带源构造。这里改变时空几何，从一次非负分次 $Q$ 流形构造经典作用量，在一个有限维子类上直接给出量子主方程的解。最后再把外部源也升级为 $Q$ 流形。三处微分各有不同的作用。

## 1. 普通度规在奇切丛上的严格分类

$Q$ 流形带有次数一的向量场 $Q$，满足 $Q^2=0$。在 $T[1]M$ 上记坐标为 $(x^i,\theta^i)$，其中 $|\theta^i|=1$，$Q=\theta^i\partial_i$。函数代数就是 $(\Omega^\bullet(M),d)$。设投影为 $\pi$。

**命题 1。** 对于正维 $M$，普通伪黎曼度规与 $T[1]M$ 上次数一、$\mathcal L_Q$ 不变、严格非退化的分次对称二张量之间存在自然一一对应。具体地，

$$
G_g=\mathcal L_Q\pi^*g
=\theta^k\partial_k g_{ij}\,\delta x^i\delta x^j
+2g_{ij}\,\delta x^i\delta\theta^j .
$$

在此使用 Kähler 微分 $\delta$ 的内部次数与分次对称乘法，$\delta\theta^i$ 相互反对易。这里讨论的是对称张量，不是移位辛二形式。

**证明。** 次数一张量的一般式为
$A_{ijk}\theta^k\delta x^i\delta x^j+2B_{ij}\delta x^i\delta\theta^j$，其中 $A_{ijk}=A_{jik}$。因 $\mathcal L_Q\delta x^i=\delta\theta^i$ 且 $\mathcal L_Q\delta\theta^i=0$，不变性的双 $\delta\theta$ 项给 $B_{ij}=B_{ji}$，混合项给 $A_{ijk}=\partial_k B_{ij}$。剩余项由 $Q^2=0$ 自动消失。零截面上的混合块正是底流形上的双线性型 $B$，它可逆当且仅当整个分次配对非退化。反之所写的 Lie 导数全局定义且自动不变。

保次数的 $Q$ 微分同胚由底映射 $f$ 唯一确定，因为 $\theta^i=Q x^i$ 强制奇坐标按 $df$ 变换。因此上述对应也保持等距群胚。$\square$

普通零次度规在这个分次空间的垂直方向会退化。另一个限制是 $G_g$ 本身为 $\mathcal L_Q$ 恰当元。只取张量复形的上同调会抹去这份度规数据。这个分类没有把任意导出等价提升为严格等距。

## 2. 从切丛推广到李代数胚

实向量丛 $E\to M$ 上，$E[1]$ 的次数一同调向量场等价于李代数胚结构。局部有

$$
Q_E=\rho^i_a\theta^a\partial_i
-\tfrac12 C^a_{bc}\theta^b\theta^c\partial_{\theta^a}.
$$

$Q_E^2=0$ 给出锚相容性和 Jacobi 恒等式，函数复形为 $\Omega_E^\bullet=\Gamma(\Lambda^\bullet E^*)$。取 $E=TM$ 恢复第 1 节。一般情形将动力学度规 $g$ 放在 $E$ 上，即奇纤维去移位后的向量丛上。这里没有假定 $\rho$ 可逆，也不把第 1 节的严格混合块公式照搬到任意秩。

设 $M$ 紧致定向无边界，$E$ 定向、秩 $n\ge3$。要求模线

$$
L_E=\det E\otimes\det T^*M
$$

带有一个处处非零的平行截面 $\sigma$。其典范 $E$ 联络为
$\nabla^L_X(v\otimes\mu)=[X,v]_E\otimes\mu+v\otimes\mathcal L_{\rho X}\mu$，括号延拓到外幂。在这里的定向条件下，存在这样的截面等价于模类消失。**选取**一个平行截面仍然是额外数据。对顶次 $E$ 形式定义

$$
\int_\sigma\alpha=\int_M\langle\alpha,\sigma\rangle,\qquad
\int_\sigma Q_E\beta=0,\quad \beta\in\Omega_E^{n-1}.
$$

第二式由 [Evens–Lu–Weinstein 定理 5.2](https://arxiv.org/pdf/dg-ga/9610008) 对 $\beta\otimes\sigma$ 应用 Stokes 公式得出。$E=TM$ 时取模线的典范单位。这个配对在时空方向做分部积分，和场空间上的量子 BV Laplacian 是两项不同的数据。

### 2.1 Einstein 变分

给定固定符号的非退化度规 $g\in\Gamma(\operatorname{Sym}^2 E^*)$，定义 $E$ 上的 Levi–Civita 联络

$$
\begin{aligned}
2g(\nabla_XY,Z)
&=\rho X\,g(Y,Z)+\rho Y\,g(X,Z)-\rho Z\,g(X,Y)\\
&\quad+g([X,Y]_E,Z)-g([Y,Z]_E,X)+g([Z,X]_E,Y).
\end{aligned}
$$

直接交换 $X,Y$ 或 $Y,Z$ 可得无挠性与度规相容性。设
$R(X,Y)=[\nabla_X,\nabla_Y]-\nabla_{[X,Y]_E}$，
$\operatorname{Ric}(Y,Z)=\operatorname{tr}_{E}(X\mapsto R(X,Y)Z)$。这里沿 $E$ 取普通迹。记 $\operatorname{vol}_g$ 为定向 $E$ 体积形式。背景几何可参考 [Boucetta 的 Riemannian Lie algebroids](https://arxiv.org/abs/0806.3522)。

**定理 2。** 作用量及其对协变度规变分 $h$ 的导数为

$$
\begin{aligned}
S_E(g)&=\int_\sigma(\operatorname{Scal}_E(g)-2\Lambda)\operatorname{vol}_g,\\
\delta_h S_E &=-\int_\sigma
\langle\operatorname{Ric}_E-\tfrac12\operatorname{Scal}_E g+\Lambda g,h\rangle_g
\operatorname{vol}_g .
\end{aligned}
$$

特别地，临界点恰好是 $\operatorname{Ric}_E=2\Lambda g/(n-2)$ 的解。

**证明。** 固定锚和括号，令 $A(X,Y)=\delta_h\nabla_XY$。无挠条件使 $A$ 对称。微分曲率定义给出 $\delta R(X,Y)Z=(\nabla_XA)(Y,Z)-(\nabla_YA)(X,Z)$。于是

$$
g^{ab}\delta\operatorname{Ric}_{ab}
=g^{ab}(\nabla_c A^c_{ab}-\nabla_a A^c_{cb})
=\nabla_c V^c,\qquad
V^c=g^{ab}A^c_{ab}-g^{cb}A^a_{ab}.
$$

由无挠和 $\nabla\operatorname{vol}_g=0$，有
$(\nabla_cV^c)\operatorname{vol}_g=Q_E(\iota_V\operatorname{vol}_g)$，故这项积分为零。其余两项来自 $\delta g^{-1}=-g^{-1}hg^{-1}$ 与 $\delta\operatorname{vol}_g=\tfrac12\operatorname{tr}_g(h)\operatorname{vol}_g$。得到变分公式。因 $\sigma$ 非退化，可局部任意变分，取迹得结论。$\square$

$E$ 的内导子给出无穷小规范作用 $\delta_X g=\mathcal L^E_Xg$。由 Koszul 公式的自然性，拉氏顶次形式的变分为其 $E$ Lie 导数，等于 $Q_E$ 恰当项，故 $S_E$ 不变。在锚退化时可能仍有核或其他对称性。相关的另一条几何路线是 [Grigoriev–Kotov 的预辛 AKSZ 引力](https://arxiv.org/abs/2008.11690)，其从 $T[1]M$ 和移位李代数靶得到标架形式的引力 BV 作用量。

### 2.2 一个不能直接积分的例子

取三维李代数 $[X,Y]=Y$，$Z$ 中心。相应 $Q_E\theta^Y=-\theta^X\theta^Y$。于是 $Q_E(\theta^Y\theta^Z)=-\theta^X\theta^Y\theta^Z$。任何消去恰当元的积分都在顶次上为零。可见 $Q_E^2=0$ 自身没有给出所需的非退化积分。

## 3. 有限维量子主方程

令 $M$ 是一点，$E=\mathfrak g$ 为任意 $n\ge3$ 维实幺模李代数。$Q_E$ 是 Chevalley–Eilenberg 微分。取非零不变顶多向量 $\sigma$。场空间 $V$ 是 $\operatorname{Sym}^2\mathfrak g^*$ 中固定符号的可逆度规开集。选取内自同构的无穷小作用，其线性表示为

$$
(R(X)g)(u,v)=-g([X,u],v)-g(u,[X,v]).
$$

在 $V\times\mathfrak g[1]$ 上取奇鬼 $c$，定义

$$
s g=-R(c)g,\qquad s c=-\tfrac12[c,c].
$$

这采用左奇导子约定。取移位余切丛 $T^*[-1](V\times\mathfrak g[1])$。令 $\mathsf H_s$ 为余切提升 Hamiltonian，采用 $\{\mathsf H_s,f\}=sf$ 的符号约定。写 $z=(g,c)$ 时，它就是配以对应 Koszul 号的 $\langle z^*,s z\rangle$。取线性坐标给出的平直 Berezin 密度与标准余切 BV Laplacian。

**定理 3。** $S_{\rm BV}=S_E+\mathsf H_s$ 满足

$$
\boxed{\tfrac12\{S_{\rm BV},S_{\rm BV}\}
+\hbar\Delta S_{\rm BV}=0.}
$$

**证明。** Jacobi 恒等式和 $R(c)^2=R([c,c])/2$ 蕴含 $s^2=0$。由上节 $s S_E=0$，而 $S_E$ 不含反场，因此经典主方程成立。$\Delta S_E=0$，$\Delta\mathsf H_s$ 为 $s$ 的散度，整体号无关。若 $A$ 为 $n$ 维向量空间的端同态，则其在对称平方上的无穷小迹为 $(n+1)\operatorname{tr}A$，在对偶上取相反号。故度规块的迹正比于 $(n+1)\operatorname{tr}\operatorname{ad}_c$，鬼块正比于 $\operatorname{tr}\operatorname{ad}_c$。幺模性使两项分别为零。$\square$

这给出指定内自同构作用的精确形式量子主方程解。没有假定该作用自由，没有消去剩余场，也没有宣称已得所有可能规范冗余的 proper BV 分辨。即使 $\Delta S_{\rm BV}=0$，计算可观测量仍可有圈修正。

**带曲率的例子。** 取紧半单李代数及 $g=-\mathrm{Kill}$。由不变性和 Koszul 公式，

$$
\nabla_XY=\tfrac12[X,Y],\quad
R(X,Y)Z=-\tfrac14[[X,Y],Z],\quad
\operatorname{Ric}=-\tfrac14\mathrm{Kill}=\tfrac14 g.
$$

这里 $\Lambda=(n-2)/8$。取 $\mathfrak g=\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ 得秩六、$\Lambda=1/2$，同因子和跨因子的截面曲率不同。这个几何也能解释为紧李群上左不变度规的截断。六是李代数胚的秩，普通底空间仍是一个点。它没有六维连续场的全部传播模。

**该模型的带源态。** 把宇宙学常数改成 $\Lambda+t$，记 $\mathcal V(g)=\langle\operatorname{vol}_g,\sigma\rangle$。因 $s\mathcal V=0$ 且体积不含反场，$D_\Lambda=\{S_{\rm BV}(\Lambda),-\}+\hbar\Delta$ 消去 $\mathcal V$ 的每个幂。故可直接写出

$$
\mathscr Z_\Lambda(t)=\big[e^{-2t\mathcal V/\hbar}\big],
\qquad
\hbar^j\partial_t^j\mathscr Z_\Lambda(0)=(-2)^j[\mathcal V^j].
$$

这个式子按每个源阶允许 Laurent 系数解释。若希望留在原幂级数环中，改取 $\Lambda+\hbar v$，得到 $[e^{-2v\mathcal V}]$。在上面的 Einstein 鞍点令鬼与反场全为零，经典 BV 向量场为零，故在那里评价消去所有经典边界，却不消去单位及体积的幂。因此这些类在未倒置 $\hbar$ 的量子复形中非零。此论证不能排除 $\hbar$ 扭结，亦未选定数值积分。

## 4. 外部源也可以带 Q 结构

令 $(R,q)$ 为带基点形式 $Q$ 流形的完备函数代数，$\mathfrak m$ 为增广理想。允许一般整数次数。设 $(A,D_0)$ 为[带源形式态的基准量子复形](formal-bv-state.md)，$D_0$ 的二阶部分为 $\hbar\Delta$。对总次数零的 $F\in\mathfrak m\widehat\otimes A[[\hbar]]$，相对量子主方程为

$$
(q+D_0)F+\tfrac12\{F,F\}=0 .
$$

在逐源阶允许有限的 $\hbar$ 极点后，由二阶乘法公式

$$
(q+D_0)\left(\hbar(e^{F/\hbar}-1)\right)
=e^{F/\hbar}\left((q+D_0)F+\tfrac12\{F,F\}\right).
$$

所以相对指数给出总复形中的闭态。指数有反变换 $\hbar\log(1+G/\hbar)$，但反变换不一定保持局域性与非负 $\hbar$ 次数。相关一般机制见 [Braun–Lazarev 定理 3.7](https://arxiv.org/pdf/1304.6373)。

**前文二阶障碍的精确解。** 沿用坐标 $x,\xi$ 和两个鬼 $c_1,c_2$ 及其反场，次数依次为 $0,-1,1,-2$，$D_0=\hbar\Delta$，约定 $\{x,\xi c_i\}=c_i$。引入三个普通源与两个负一次源

$$
R=k[[s,t,u]]\otimes\Lambda(\eta_1,\eta_2),
\qquad q\eta_1=st,\quad q\eta_2=su .
$$

其余生成元微分为零。令

$$
F=sx+t\xi c_1+u\xi c_2-\eta_1c_1-\eta_2c_2 .
$$

直接计算 $\Delta F=0$、$qF=-stc_1-suc_2$、$\{F,F\}/2=stc_1+suc_2$。所以相对主方程在原 $\hbar$ 幂级数环上精确成立。若没有负次源，$c_i$ 不被 $\hbar$ 整除，无法由 $D_0$ 消去相应混合项。这个例子只用有限 BV 代数，和第 3 节的引力模型是两项独立的计算。

这里源问题已经改变，$H^0(R)=k[[s,t,u]]/(st,su)$。还有非平凡高阶信息。令 $z=u\eta_1-t\eta_2$，则 $qz=0$，且 $q(\eta_1\eta_2)=-s z$。因 $t,u$ 的关系模由 $(u,-t)$ 生成，

$$
H^{-1}(R)=k[[t,u]]\cdot[z].
$$

三重 Massey 积 $\langle[t],[s],[u]\rangle$ 的代表为 $\pm[z]$，不定性为 $(t,u)H^{-1}(R)$，故不含零。这是一个非形式的源代数，单独记录分次上同调环仍会遗漏数据。

[算术检验](../tests/test_q_gravity.py)包含六维曲率、表示迹、顶次 Stokes 障碍与相对量子主方程。

---

[第 6 卷 · 从边界数据检验体理论](../proofs/06-gravity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从微分同胚到配边的相对障碍](diff-descent.md)
