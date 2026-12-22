# 把形式路径积分定义为带源的 BV 上同调类

[协变形式解叠](covariant-cauchy.md)描述经典场和规范同伦。[量子缝合](sewing-loop-trace.md)还涉及推前与取迹。本篇先定义一个更早就能构造的对象。它把所有形式插入装进同一个 BV 上同调空间，在这一阶段无须给无限维度规空间指定可数可加测度。

## 1. 量子主方程与相对指数

用上同调次数。取特征零域 $k$，固定幺元 dg BV 代数 $(A,Q,\Delta)$，$Q$ 和 $\Delta$ 的次数均为一，后者至多二阶，$Q^2=\Delta^2=[Q,\Delta]=0$。采用使 $\Delta(fg)=(\Delta f)g+f\Delta g+\{f,g\}$ 对偶次 $f$ 成立的号约定。给定交换的零次形式参数 $t=(t_1,\ldots,t_m)$ 与次数零的量子作用量 $I(t)\in A[[\hbar,t]]$。欧氏约定可取 $I=-S$。假设对所有形式参数满足

$$
QI(t)+\tfrac12\{I(t),I(t)\}+\hbar\Delta I(t)=0.
$$

记

$$
D_t=Q+\hbar\Delta+\{I(t),-\},\qquad C_t=(A[[\hbar,t]],D_t).
$$

于是 $D_t^2=0$ 且 $D_t1=0$。下标 $0$ 只将 $t$ 置零，不将 $\hbar$ 置零。量子态 $e^{I(t)/\hbar}$ 可作为形式指数模的生成元，约定其上作用由
$(Q+\hbar\Delta)(f e^{I(t)/\hbar})=(D_t f)e^{I(t)/\hbar}$ 给出。一般不能把绝对指数当作普通 $\hbar$ 幂级数。

**命题 1。** 在先取 $\hbar$ 的 Laurent 系数、再取 $t$ 进完备化的空间 $A((\hbar))[[t]]$ 中，乘法算子

$$
T_{0t}=\exp\frac{I(t)-I(0)}{\hbar}
$$

给出从 $D_t$ 到 $D_0$ 的链同构。因此可定义相对于基准作用量的形式配分函数

$$
\boxed{\mathscr Z(t)=[T_{0t}1]\in H^0(A((\hbar)),D_0)[[t]],\qquad
\mathscr Z(0)=[1].}
$$

**证明。** 令 $F=I(t)-I(0)$。它至少含一个源参数，故每个固定的源单项式只需要有限多个指数项，允许其 $\hbar$ 极点阶数随源次数增长。两条量子主方程相减得

$$
D_0 F+\tfrac12\{F,F\}=0 .
$$

由二阶乘法公式，

$$
D_0(e^{F/\hbar}f)=
e^{F/\hbar}\left(D_t f+
\frac{D_0 F+\frac12\{F,F\}}{\hbar}f\right).
$$

故 $D_0T_{0t}=T_{0t}D_t$。逆同构乘以 $e^{-F/\hbar}$。取 $f=1$ 即得所述闭元。$\square$

因此这个定义用的是**同一个**复形里的不同类。只在各个变化的复形里写 $[1]_t$ 会掩盖源依赖。若基准、源和第三个作用量共用一个形式中心，比较算子严格满足 $T_{ab}T_{bc}=T_{ac}$。这给出局部比较的相容性。跨越不同 BV 算子、反常线或不同量子理论的图时还需要独立的下降数据。

## 2. 源空间上的平坦联络

写 $M_b$ 为乘以 $b$ 的算子。由命题 1，变化的复形族上有联络

$$
\nabla_i=T_{0t}^{-1}\partial_i T_{0t}
=\partial_i+\hbar^{-1}M_{\partial_i I(t)} .
$$

它满足 $[\nabla_i,D_t]=[\nabla_i,\nabla_j]=0$。在固定的基准复形里，前两个源导数为

$$
\begin{aligned}
\hbar\partial_i\mathscr Z|_0&=[I_i],\\
\hbar^2\partial_i\partial_j\mathscr Z|_0
&=[I_i I_j+\hbar I_{ij}],
\end{aligned}
$$

其中 $I_i=\partial_i I|_0$，$I_{ij}=\partial_i\partial_j I|_0$。不能默认 $I_i I_j$ 自己闭，因为 $D_0$ 一般不是乘法导子。对量子主方程取两次导数得

$$
D_0 I_{ij}=-\{I_i,I_j\}.
$$

这正好抵消 $D_0(I_i I_j)$ 的交叉项。由此也得到一个实际障碍。若只给一阶闭插入 $I_i,I_j$，延拓到二阶至少要求 $[\{I_i,I_j\}]=0$ 于 $H^1(C_0)$。若要求插入局域、协变且满足给定边界条件，应在相应的允许反项复形中解这个方程。即使全体泛函中可解，局域解也需要证明。

## 3. 何时可以唯一取成标量

令 $D_{\rm cl}=D_0\bmod\hbar$。设经典复形满足

$$
H^{-1}(A,D_{\rm cl})=0,\qquad
H^0(A,D_{\rm cl})=k\cdot[1]
$$

且 $[1]\ne0$。假设量子提升已经给定，系数为逐次完备、无 $\hbar$ 扭结的 $A[[\hbar]]$。

**命题 2。** 自然映射 $k[[\hbar]]\to H^0(C_0)$，$c\mapsto c[1]$ 是同构。此结论不要求消灭所有正次数上同调。

**证明。** 给定闭元 $f$，模 $\hbar$ 可写为 $c_0+D_{\rm cl}b_0$。减去 $c_0+D_0b_0$ 后余项可除以 $\hbar$，所得仍闭。归纳并取完备极限得到 $f=c(\hbar)+D_0b$。若 $D_0b=c(\hbar)1$ 且 $c$ 的最低非零阶为 $r$，在阶数低于 $r$ 时 $b$ 的最低项对经典微分闭。由 $H^{-1}=0$，可从 $b$ 减去一个 $D_0$ 恰当项以去掉这一最低项。重复到 $\hbar^r$ 阶，得到非零标量乘单位为经典边界，矛盾。$\square$

于是有唯一归一化的上同调取值 $[f]=\langle f\rangle_0[1]$。这里唯一的是对闭插入在上同调层面的取值。没有选出所有非闭链上的唯一泛函。在可逆化 $\hbar$ 后，

$$
\mathscr Z(t)=Z_{\rm rel}(t)[1],\qquad Z_{\rm rel}(0)=1 .
$$

用 $[\partial_i I(t)]_t=a_i(t)[1]_t$ 定义系数，命题 1 和平坦性立即给

$$
\hbar\partial_i\log Z_{\rm rel}=a_i(t).
$$

该式是纯代数的源响应公式。若量子主方程尚未构造，逐阶求解 $I=\sum_r\hbar^r S_r$ 还有独立障碍。例如 $D_{\rm cl} S_1=-\Delta S_0$ 要求相应的一次上同调类消失。

## 4. 无测度的四次相互作用例子

取 $k$ 为特征零域，$m\in k^\times$。令 $A=k[[x]]\otimes\Lambda(\xi)$，$|x|=0$，$|\xi|=-1$，$Q=0$，$\Delta=\partial_x\partial_\xi$。用两个形式参数 $J,g$，

$$
I(J,g)=-\frac{m x^2}{2}+Jx-\frac{g x^4}{24}.
$$

它不含 $\xi$，所以量子主方程成立。基准微分满足

$$
D_0(f(x)\xi)=\hbar f'(x)-mx f(x).
$$

模 $\hbar$ 后是乘以 $-mx$ 的二项 Koszul 复形，满足命题 2。代入 $f=x^a$ 得到

$$
[x^{a+1}]=\frac{\hbar a}{m}[x^{a-1}]\quad(a\ge1),\qquad [x]=0.
$$

因此所有奇矩为零，偶矩为 $(2r-1)!!(\hbar/m)^r[1]$。展开相对指数，直接得

$$
Z_{\rm rel}(J,0)=e^{J^2/(2m\hbar)},\qquad
Z_{\rm rel}(0,g)=1-\frac{g\hbar}{8m^2}+\frac{35g^2\hbar^2}{384m^4}+O(g^3).
$$

且

$$
\left(m\hbar\partial_J+\frac{g}{6}(\hbar\partial_J)^3-J\right) Z_{\rm rel}=0.
$$

全程没有定义实轴上的积分。这里做了基准高斯归一化，故没有得到绝对高斯体积。有限维 BV 同调给出 Wick 规则的原理参见 [Gwilliam–Johnson-Freyd](https://arxiv.org/abs/1202.1554)。

还有一个有反场的检验。在同一代数上取 $I(0)=0$，两个新源 $s,t$，奇元 $\xi$ 与偶元 $x$ 不能直接同时充当零次插入。为了在零次得到非平凡括号，可另取一对坐标 $c,c^*$，其次数分别为 $1,-2$，增加相应 BV Laplacian。此时 $I_s=x$、$I_t=\xi c$ 均为零次闭元，$\{x,\xi c\}=c$。它在未可逆化 $\hbar$ 的基准复形中不可能是 $\hbar\Delta$ 边界，因为不被 $\hbar$ 整除。故这两个一阶源不允许在原幂级数类内同时延拓到二阶。

## 5. 对引力与环迹比较的意义

在有边界的 BV–BFV 模型中，若已构造到边界态及残余场半密度复形 $B_M$ 的链推前 $P_M$，则形式态为

$$
\Psi_M(t)=H^0(P_M)\mathscr Z(t).
$$

具体的修正主方程、残余半密度和缝合假设见 [Cattaneo–Mnev–Reshetikhin，式 (2.22) 与备注 2.40](https://arxiv.org/pdf/1507.01221)。把带源变形吸收到插入内要求外部复形、基准量子算子与推前保持固定，或先通过已知的相容比较将它们搬到同一模型。源直接改变边界极化或反常线时不能忽略这一步。

若[范畴迹构造](sewing-loop-trace.md)也给出同一复形到 $B_M$ 的取值 $P_{\rm tr}$，那么两者对全体这些形式源相等，当且仅当 $H^0(P_M-P_{\rm tr})$ 消去 $\mathscr Z$ 的所有 Taylor 系数。特别地，在命题 2 的情形，比较一次真空值 $H^0(P_M)[1]=H^0(P_{\rm tr})[1]$ 就足够。在有剩余场的情形，更自然的目标是比较由源生成的子空间上的两个映射。

有两个限度。其一，场无关的改动 $I(t)\mapsto I(t)+\hbar c(t)$ 不改变 $D_t$，却使 $\mathscr Z(t)$ 乘以 $e^{c(t)-c(0)}$。必须保留作用量族或源联络，绝对归一还需单独给定。其二，在最简单的零模例子 $I=Q=0$ 中，$D(x\xi)=\hbar$，单位类在可逆化 $\hbar$ 后消失。不能普遍要求 $[1]$ 是非零生成元。对实际 Einstein 理论仍需说明重整化量子算子、允许的局域源、反常消除、零模和相干缝合。以上结论只涉及形式级数。

[算术检验](../tests/test_formal_bv_state.py)核对高斯矩、四次相互作用、源方程和混合二阶障碍。

---

[第 2 卷 · 从主方程到取值障碍](../proofs/02-quantization.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[BV 消解与万有迹的障碍理论](interacting-bv-trace.md)
