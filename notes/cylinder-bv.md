# 从最小边界表示到相互作用标量场的 BV 积分

**研究笔记 · 2026-12-22**

考虑空间为圆的二维 $P(\phi)_2$ 理论。给定有标记的边界场和圆柱传播子，能否恢复一个量子 BV 微分，使其积分给出同一传播子、同一批关联函数和同一个闭柱配分函数？

下文证明一个带条件的肯定结论。固定自由参考、Wick 处方、相互作用类别和实积分轮廓。在这个范围内，从边界得到的动力学生成元可以恢复相互作用。由其构造的 BV 微分可以在无穷多个高斯模上定义。相对 BV 推前把相邻两段的几何缝合送到算子复合，绝对 BV 积分给出闭柱热迹。证明不用展开耦合常数。最后说明为何这一结论不能仅由抽象配分函数推出。

[无穷范畴总纲](infinity-framework.md) · [研究索引](../README.md)

## 1. 命题与独立输入

取 $S=S_L^1$、$m>0$、$\hbar=1$，约定欧氏权重为 $e^{-S_E}$，内积第一槽反线性。记

$$
b=\sqrt{-\partial_x^2+m^2},\qquad
\nu=\mathcal N(0,(2b)^{-1}),\qquad
\mathcal H=L^2(\mathcal D'(S),\nu),\qquad H_0=d\Gamma(b).
$$

在高斯表示中自由真空为 $1$，自由真空能取零。给定实下有界多项式 $P$，令

$$
V(q)=\int_S :\!P(q(x))\!:\!_\nu\,dx,\qquad
H=\overline{H_0+V},\qquad E=\inf\sigma(H),\qquad B=H-E.
$$

场是分布。等时 Wick 积分由空间涂抹或 Fourier 截断后减除自由收缩、再取极限来定义。下文所有切割始终保留同一个减除方案。

**需要引用的构造性结果。** 按 [Gérard–Jäkel，§4.1、引理 5.1、§5.2、式 (5.5)–(5.10)](https://arxiv.org/pdf/math-ph/0403048)，取其空间为圆、温度为零的方向。$V$ 是有限 Wiener 混沌的和，属于所有有限 $L^p(\nu)$，对每个 $u>0$ 有 $e^{-uV}\in L^1(\nu)$。$H$ 自伴有下界，有唯一基态射线，自由平稳过程 $X_u$ 的 Feynman–Kac–Nelson 公式为

$$
\langle f,e^{-tB}g\rangle
=\mathbb E_0\left[\overline{f(X_0)} W_t g(X_t)\right],
\qquad W_t=e^{-I_t},\quad
I_t=\int_0^t(V(X_u)-E)\,du .
$$

算子和在 $D(H_0)\cap D(V)$ 上本质自伴，参见 [Gérard–Panati，定理 2.7](https://www.imo.universite-paris-saclay.fr/~christian.gerard/publis/p-phi-2-variable.pdf)。由 Jensen 不等式和上面的负指数矩，$W_t$ 在自由路径测度下有所有有限正阶矩。我们没有假设 $W_t^{-1}$ 可积。

**主要结论。** 设 $\mathscr C_t$ 为第 4 节定义的相对密度复形，$\mathcal C_t$ 为其端点 Hilbert–Schmidt 范数版本，$\mathcal C_{\rm per}$ 是闭柱版本。在相应的拓扑下存在链收缩

$$
\mathscr C_t\simeq\mathbb D^\infty(q_t)[0],\qquad
\mathcal C_t\simeq\mathfrak S_2(\mathcal H)[0],\qquad
\mathcal C_{\rm per}\simeq\mathbb C[0].
$$

其中 $q_t$ 是两个自由端点的联合律。对 $\mathscr C_t$ 的推前记作 $\Pi_t$，在端点核的坐标中有

$$
\boxed{\quad
\Pi_t(1)=e^{-tB},\qquad
\Pi_{s+t}(F\#G)=\Pi_s(F)\Pi_t(G).
\quad}
$$

$1$ 是每段上的空插入，宽度 $t$ 是几何的一部分。$\#$ 是第 5 节定义的操作。任意两个正宽段闭合后，带插入振幅为 $\operatorname{Tr}(\Pi_s(F)\Pi_t(G))$，也等于第 6 节的独立周期高斯积分。

## 2. 怎样从边界反向得到作用量

取 $W(f)=e^{i\phi(f)}$，$f$ 为实光滑空间源。设已知一个固定间距 $a>0$ 的全部振幅

$$
K_a(f,g)=\langle W(f)\Omega,e^{-aB}W(g)\Omega\rangle .
$$

这里 $\Omega$ 是归一化正基态，$W(f)$ 与路径密度 $W_t$ 由括号或下标区分。先回顾最小边界表示的重构。$G(f,g)=K_a(0,g-f)$ 是等时 Gram 核，给出时间零测度 $\mu$ 的特征泛函。在 $L^2(\mu)$ 中，标签 $f$ 对应指数函数 $\chi_f$。由柱 Fourier 唯一性，它们张成稠密子空间。$K_a$ 是唯一正收缩 $R$ 在这些向量间的矩阵元。

在当前模型中 $d\mu=\Omega^2d\nu$ 且 $\Omega>0$ 几乎处处。后一个断言可由保正半群的基态投影和自由混合性验证。若非负基态在正测度集 $A$ 为零，取正测度集 $D=\{\Omega>\epsilon\}$。充分大时间后，自由过程从 $A$ 到 $D$ 的联合概率为正。FKN 权重严格为正，与 $\langle1_A,e^{-tB}\Omega\rangle=0$ 矛盾。

故 $U:L^2(\mu)\to\mathcal H$，$Uf=\sqrt{d\mu/d\nu}\,f$ 酉。对数取谱定义域。由于 $1\in D(H_0)\cap D(V)$，直接得到

$$
\boxed{\quad B=U(-a^{-1}\log R)U^{-1},\qquad
B1=V-E .\quad}
$$

此处 $1$ 是自由真空。相互作用真空为 $\Omega$，满足 $B\Omega=0$。混淆两者会错误地得到零势。若从未知候选数据出发，还须验证 $\mu\sim\nu$、$R$ 单射、$B1$ 属指定势类以及 $B$ 在共同算子核上等于 $H_0+M_{B1}$。只看算子作用于一个向量不能推出它是乘法扰动。

**热核的逆作用在哪里。** 在有限能量向量上用 $\|v\|_r=\|e^{rB}v\|$ 完备化，得到 $\mathcal H_r$，$r\in\mathbb R$。物理内积给出连续反对偶 $\mathcal H_r^\vee=\mathcal H_{-r}$。算子 $e^{-aB}:\mathcal H_r\to\mathcal H_{r+a}$ 是等距满射，因为在有限能量向量上保持相应范数且像稠密。特别地，热配对在 $\mathcal H_{-a/2}$ 上完美，逆从 $\mathcal H_{a/2}$ 返回。因而上一轮的广义逆等式 $bsb=b$ 在这对空间间有严格意义。这里没有为固定的 $\mathcal H_0$ 上的紧热核构造有界逆，也不要求所有场插入保持每一级能量空间。

## 3. 内部反场与量子主方程

### 3.1. 相对方向

令 $\gamma_t$ 为自由平稳过程在 $[0,t]$ 上的路径律，

$$
\mathbb E_0[X_u(f)X_v(g)]
=\langle f,(2b)^{-1}e^{-|u-v|b}g\rangle .
$$

两端点保留为外部变量。内部 Cameron–Martin 空间为

$$
I=H^1_0((0,t)\times S),\qquad
\|h\|_I^2=\int_0^t(\|\dot h\|^2+\|bh\|^2)\,du .
$$

这里 $H^1_0$ 指两个时间端点迹为零。自由高斯空间按端点与独立 Dirichlet 桥分解为 $\gamma_t=q_t\otimes\gamma_D$，等式通过减去给定两端点的条件均值来理解。逐空间模验证即可。频率 $\omega$ 的条件均值为

$$
\frac{\sinh(\omega(t-u))}{\sinh(\omega t)}x+
\frac{\sinh(\omega u)}{\sinh(\omega t)}y,
$$

剩余协方差是 $-\partial_u^2+\omega^2$ 的 Dirichlet 逆。各模独立，得到所述分解。

记 $\partial_h$ 为沿内部方向的导数，$Y_h$ 为相应标准高斯线性变量，$\partial_kY_h=\langle k,h\rangle_I$。对内部紧支光滑 $h$，

$$
Y_h=\phi((-\partial_u^2-\partial_x^2+m^2)h).
$$

一般零迹方向以高斯等距延拓定义 $Y_h$，不把上式无条件套到边界。

### 3.2. 真正的 BV 代数

记 $\mathbb D^\infty(\gamma;E')=\bigcap_{k\ge0,1<p<\infty}\mathbb D^{k,p}(\gamma;E')$，其中 $E'$ 是 Hilbert 系数空间，范数用全部 Malliavin 导数的 $L^p$ 半范数。定义

$$
\mathscr A_t^{-r}=\mathbb D^\infty(\gamma_t;\Lambda^r I_{\mathbb C}).
$$

用 Hilbert 外幂，每个次数固定，乘法为系数相乘与外积。反场 $\xi_h$ 次数 $-1$。令 $d_I$ 为内部高斯梯度的外微分，$\Delta_0=-d_I^*$。在有限反场表达式上定义

$$
\begin{aligned}
Q_t(F\xi_{h_1}\cdots\xi_{h_r})
&=\sum_{j=1}^r(-1)^{j-1}
(\partial_{h_j}F-Y_{h_j}F-(\partial_{h_j} I_t)F)
\,\xi_{h_1}\cdots\widehat{\xi_{h_j}}\cdots\xi_{h_r},\\
Q_t&=\Delta_0-\iota_{D_I I_t}.
\end{aligned}
$$

这里 $D_I$ 是内部 Malliavin 梯度，$\iota$ 为收缩。实方向上的公式按复线性延拓。$I_t$ 是有限混沌的和，因为每个时间层是有限混沌，时间积分在这些闭子空间内取极限。故 $I_t$ 及其各阶导数有全部有限矩。由截断指数、链式法则和 Hölder 不等式，$W_t=e^{-I_t}\in\mathbb D^\infty$。例如 $D^kW_t$ 的每项均为 $W_t$ 乘若干 $D^j I_t$ 的张量积。用光滑截断压住 $I_t$ 的负尾即可逐阶通过极限。

**连续性说明。** 外积由 Leibniz 公式及 Hölder 控制。高斯散度在 $\mathbb D^\infty$ 上连续。一个不依赖截断维数的证明如下。对有限柱 Hilbert 值张量 $U$，把单槽散度 $\delta U$ 的 $2p$ 次范数矩写成 $2p$ 个因子的指标配对。每次对一个散度分部积分，利用 $D\delta U=U+\delta DU$（按槽交换），余下的散度总数至少减一。所得各项都是不同因子间的完全收缩，每个因子是某个 $D^jU$，$j\le2p$。无自收缩，因为每次导数只作用在其他因子上。按相邻因子间的全部公共指标逐次作 Hilbert 张量收缩，范数受各因子范数之积控制。再用 Hölder 得

$$
\|\delta U\|_{2p}\le C_p\sum_{j\le 2p}\|D^jU\|_{2p}.
$$

交换更高阶导数得相应估计。由柱函数逼近延拓，固定外次的 $\Delta_0$ 只是这种散度再作交替化。粗估计已经足够，无须对无穷多个 Hessian 对角元作形式求和。

**命题 1。** $Q_t$ 是次数 $+1$、平方为零、消灭单位的二阶 BV 算子。其生成括号为

$$
\{F,G\}=(-1)^{|F|}
\big(Q_t(FG)-(Q_tF)G-(-1)^{|F|}FQ_tG\big).
$$

对普通场泛函 $f$ 有 $\{f,\xi_h\}=\partial_h f$，两个场泛函或两个常反场间的括号为零。这里采用以自由高斯散度为基准的相对量子主方程。

**证明。** 乘以纯场密度时的链式法则给出

$$
W_t Q_tF=\Delta_0(W_tF).
$$

自由外微分平方为零，故 $\Delta_0^2=0$。$W_t>0$ 保证乘法单射，从而 $Q_t^2=0$。二阶性及括号可在有限个反场方向上直接展开，$Y_h$ 和 $\partial_h I_t$ 两项在导出括号中抵消，再由连续性延拓。若 $S=-I_t$，则

$$
\Delta_0 e^S=0,\qquad
\Delta_0 S+\tfrac12\{S,S\}=0,\qquad Q_t=\Delta_0+\{S,-\}.
$$

本模型的相互作用没有反场，所以主方程前两项分别为零。这一点本身不检验场论是否正确，真正的检验在积分、接触项与缝合。自由极限可与 [Costello–Gwilliam，§4.2.6](https://ncatlab.org/nlab/files/CostelloGwilliam-FactorizationAlgebras.pdf) 的自由标量量子可观测量在共同的紧支涂抹多项式核上比较，欧氏符号取负作用量。

### 3.3. 与此前万有迹的比较

取 $A=\operatorname{Sym}_{\rm alg}(I_{\mathbb C})$，右模 $N=\mathbb C$ 取增广，左模 $L_t=\mathbb D^\infty(\gamma_t)$ 上的线性生成元按

$$
p_h\cdot F=(\partial_h-Y_h-\partial_h I_t)F
$$

作用。$\partial_h Y_k$ 对称且 $I_t$ 的二阶方向导数对称，所以这些作用两两对易。对增广取 Koszul 消解，按 [双边 bar 的循环缝合](bv-contact-sewing.md) 得到

$$
\mathbb{HH}_{\rm alg}(A,L_t\otimes_{\mathbb C}N)
\simeq N\otimes_A^{\mathbb L}L_t
\simeq
\big(L_t\otimes\Lambda_{\rm alg} I_{\mathbb C},Q_t\big).
$$

对有限维方向子空间结论由多项式环的正则序列给出。对全部有限维子空间取过滤余极限，得到自由消解。这里是复代数的代数 Hochschild 链。最后一个模型是上文光滑 BV 代数中的有限反场子复形。接下来指定在此模型上所作的完成；未假设任意代数准同构经任意完成后继续是准同构。

## 4. 相对 BV 推前与收缩

### 4.1. 保留几何乘法的密度复形

令

$$
\mathscr C_t^{-r}
=\{F:W_t F\in\mathbb D^\infty(\gamma_t;\Lambda^r I_{\mathbb C})\}
$$

并按 $W_tF$ 的光滑半范数赋予拓扑。用 $W_t Q_t=\Delta_0W_t$ 延拓微分。$F$ 是可测系数，可在除去零测集后定义。此空间中没有假设同一区域上任意两个 $F$ 可相乘。光滑代数 $\mathscr A_t$ 稠密嵌入。事实上对自由光滑张量 $G$，取 $F_\epsilon=G/(W_t+\epsilon)$，则 $F_\epsilon\in\mathscr A_t$，且

$$
W_t F_\epsilon=\frac{G}{1+\epsilon e^{I_t}}
\xrightarrow{\ \mathbb D^\infty\ }G .
$$

因为 $z\mapsto(1+\epsilon e^z)^{-1}$ 各阶导数有与 $\epsilon$ 无关的界，其正阶导数逐点趋零。链式法则及 $I_t$ 的各阶矩给出结论。以有限反场张量逼近 $G$ 即得有限反场核心的稠密性。

令 $\operatorname{pr}_0$ 取无反场分量，定义保留端点的推前和截面

$$
\pi_tF=\mathbb E_0[W_t\operatorname{pr}_0 F\mid X_0,X_t],
\qquad j_t g=W_t^{-1}g(X_0,X_t).
$$

$g$ 在两个端点的联合律 $q_t$ 上。$\pi_tj_t=1$。$j_t$ 只作链截面，物理单位 $1$ 的像仍需计算。条件期望在正交高斯分解下与保留方向的导数交换，故是光滑空间上的连续映射。

**定理 2。** 存在显式的连续次数 $-1$ 同伦 $h_t$，使

$$
\pi_tQ_t=0,\qquad
Q_th_t+h_tQ_t=1-j_t\pi_t.
$$

**证明。** 先乘 $W_t$。令 $n$ 为内部 Hermite 混沌阶，$r$ 为内部反场数，$N_I$ 在第 $n$ 阶上作用为 $n$。在自由正交坐标中，$a_i=\partial_i$，$a_i^*=Y_i-\partial_i$，$\varepsilon_i$ 为外乘，$\iota_i$ 为内乘。于是

$$
d_I=\sum_i\varepsilon_i a_i,\qquad
\Delta_0=-\sum_i\iota_i a_i^*,\qquad
d_I\Delta_0+\Delta_0d_I=-(N_I+r).
$$

末式由 $[a_i,a_j^*]=\delta_{ij}$ 及 $\iota_i\varepsilon_j+\varepsilon_j\iota_i=\delta_{ij}$ 展开得到。先在有限柱张量上计算。取 $h_0=-d_I/(n+r)$，在 $n+r=0$ 处取零。剩下的投影恰为保留两端点、对全部内部变量取高斯平均。自由散度的内平均为零，故推前是链映射。这也是 [Yang 所述 Shigekawa 分解，式 (1) 与定理 2.1](https://arxiv.org/pdf/1111.1295) 的伴随形式。

在 $L^2$ 中 $\|h_0\|\le1$，由上面的反对易式逐总阶得到。在光滑拓扑中，可写为

$$
h_0 F=-\int_0^\infty e^{-ur}d_I e^{-uN_I}F\,du .
$$

内部梯度穿过内部 Ornstein–Uhlenbeck 半群产生 $e^{-u}$，端点导数直接交换。由高斯平均的 $L^p$ 收缩性得 $\|h_0F\|_{k,p}\le C_r\|F\|_{k+1,p}$。因此在两种拓扑下都有有效延拓。最后取 $h_t=W_t^{-1}h_0W_t$ 即得结论。

### 4.2. 恰好得到 Hilbert–Schmidt 核所需的完成

记 $p_t^0=dq_t/d(\nu\otimes\nu)$。它不是常数。若忽略这一因子，连自由传播子都会算错。对每个 $t>0$，$p_t^0$ 几乎处处严格正，并且有某个 $\epsilon_t>0$ 使 $p_t^0\in L^{2+\epsilon_t}(\nu\otimes\nu)$。

**验证。** 在实正交 Fourier 基中标准化每个模，两端为相关系数 $r_k=e^{-t\omega_k}$ 的标准正态对，$\omega_k=\sqrt{m^2+(2\pi k/L)^2}$，重数按实基计。若 $p_r$ 是单模密度对独立边缘的比，则由二维高斯积分

$$
\int p_r^a\,d(\nu_1\otimes\nu_1)
=(1-r^2)^{-(a-1)/2}\big(1-(a-1)^2r^2\big)^{-1/2}
$$

对 $a>1$ 且 $(a-1)r<1$ 成立。选 $(1+\epsilon_t)e^{-tm}<1$，由 $\sum r_k^2<\infty$，有限乘积的密度鞅在 $L^{2+\epsilon_t}$ 有界。其对数是独立项之和，尾部各项的均值绝对值及方差均为 $O(r_k^2)$，故对数几乎处处有限收敛，极限严格正。不能据此声称所有高阶矩存在。

令

$$
\Pi_t F(x,y)=p_t^0(x,y)\,\pi_tF(x,y)
$$

并把它看成 $L^2(\nu)$ 上的积分核，第一变量为输出坐标。对 $g\in\mathbb D^\infty(q_t)$，

$$
\|p_t^0g\|_{L^2(\nu^2)}^2
=\int p_t^0 |g|^2\,dq_t
\le\|p_t^0\|_{1+\epsilon_t,q_t}
\|g\|_{2(1+\epsilon_t)/\epsilon_t,q_t}^2.
$$

所以该算子是 Hilbert–Schmidt 的。其核在全体 Hilbert–Schmidt 核中稠密。若 $u\in L^2(\nu^2)$ 正交于所有这样的核，则 $\bar u p_t^0\,d\nu^2$ 是有限复测度且柱 Fourier 变换为零。故 $u=0$。

在每一外次上先赋予密度范数

$$
\|F\|_{\rm den}^2=\mathbb E_0[p_t^0(X_0,X_t)\|W_tF\|^2].
$$

平方落在链范数中，物理积分仍只用一次 $W_t$。在自由端点与桥的分解中，

$$
F\longmapsto p_t^0 W_tF
$$

等距映入 $L^2(\nu^2\otimes\gamma_D;\Lambda^r I_{\mathbb C})$。其像稠密，因为上面的端点稠密族乘以有限桥混沌及有限反场已在像中。此变换把微分送到自由内部散度；$p_t^0$ 只依赖端点。

取微分的图闭包，逐次定义 $\mathcal C_t$。具体地，先在 $L^2$ 完成中取闭算子，再用各次定义域及其图范数作为链空间。有限总阶桥张量与稠密端点系数组成自由微分的图核心，因为微分在 $n+r=N$ 的块上范数不超过 $\sqrt N$ 且不改变 $N$。光滑复形的连续嵌入对微分同样成立，故该闭包也是从原有限反场核心得到的闭包。上述 $h_0$ 保持图域，由反对易式在有限块上成立并取图极限可知。

于是 $\Pi_t$ 在这一完成中是到全体 $\mathfrak S_2(\mathcal H)[0]$ 的链同伦等价，截面为 $K\mapsto K/(p_t^0W_t)$。这也明确了两个结论的区别。光滑密度复形直接支持下一节的几何缝合，图完成给出完整的 Hilbert–Schmidt 上同调。

## 5. 一条切口的链级缝合

令 $s,t>0$。用 $r_1,r_2$ 表示把长路径限制到两个相邻区段，第二段平移回自己的起点。内部反场方向沿各段作零延拓。由于端点迹为零，延拓落在长段的 Cameron–Martin 空间中，两组方向正交。定义

$$
F\#G=(r_1^*F)\wedge(r_2^*G).
$$

**定理 3。** 这个操作在光滑 BV 代数和光滑密度复形上分别有定义，连续、结合，满足

$$
\begin{aligned}
Q_{s+t}(F\#G)
&=(Q_sF)\#G+(-1)^{|F|}F\#(Q_tG),\\
\Pi_{s+t}(F\#G)&=\Pi_s(F)\Pi_t(G).
\end{aligned}
$$

**证明。** 自由路径限制诱导高斯一粒子空间的等距嵌入，因此光滑柱函数拉回保持各 Malliavin 范数。再用外积的 Hölder 估计。对密度复形，利用 $I_{s+t}=r_1^*I_s+r_2^*I_t$，得到

$$
W_{s+t}(F\#G)=(W_s F)\#(W_t G).
$$

这也说明必须用共同的 Wick 处方。在同一段上乘两次密度则没有这条恒等式。

一段内部的反场方向不作用于另一段的系数，其自由高斯线性变量也随零延拓嵌入。后一点可先对内部紧支光滑方向由局域算子 $-\Delta+m^2$ 验证，再按能量范数极限推广。故跨段的 BV 括号项为零。展开有限反场公式得到第一式，由连续性推广。任意次数的结合性来自路径限制和外乘的结合性。

固定长段两端 $(x,z)$，中间值 $y$ 的自由条件律为

$$
\frac{p_s^0(x,y)p_t^0(y,z)}{p_{s+t}^0(x,z)}\,d\nu(y).
$$

给定三个端点，两个 Dirichlet 桥独立。先对两个桥分别推前，再对 $y$ 积分，正好消去分母，得到

$$
\Pi_{s+t}(F\#G)(x,z)
=\int\Pi_s(F)(x,y)\Pi_t(G)(y,z)\,d\nu(y).
$$

有反场时两边先取外次零，仍成立。乘积可积性由光滑密度的 Hölder 估计以及核的 Hilbert–Schmidt 界保证。证毕。

**新反场方向没有被忽略。** 长段内部方向比分段内部方向多了界面上的调和延拓。固定中间迹后最小能量延拓给出正交补，其范数平方对应的边界算子为 $b\coth(sb)+b\coth(tb)$，逐模解 Dirichlet 方程即可得到。$\#$ 的像没有这些反场；长段微分和第 4 节的收缩包含它们。不能把 $\#$ 本身宣布成准同构。对涂抹界面场做微分时，只能使用一次界面高斯散度。若把两个独立边缘的散度直接相加，就会重复计算这个变量。

**与粗完成相容到什么程度。** 在图完成上有连续双线性操作

$$
F\star G=\iota_{s+t}\big(\Pi_s(F)\Pi_t(G)\big),
$$

其中 $\iota$ 是第 4.2 节的链截面。因两 Hilbert–Schmidt 算子之积为迹类，$\star$ 有界。$\Pi\iota=1$ 给出严格结合性。在共同光滑输入上，设 $\mathsf m(F,G)=F\#G$，$d_\otimes$ 为张量积微分，长段的收缩记作 $h$，则

$$
\mathsf m-\star=Q_{s+t}h\mathsf m+h\mathsf m\,d_\otimes .
$$

故两种操作在此域上链同伦。并未把按同一界面取值的几何乘法无条件延拓为裸 $L^2$ 上的有界乘法，也未由二元同伦推出全部几何高阶相干性。

### 5.1. 与重构动力学的逐项比较

由 FKN 公式，$\Pi_t(1)=e^{-tB}$。令 $0<u_1<\dots<u_n<t$，取时间切片上有界光滑柱插入 $F=\prod_j f_j(X_{u_j})$。沿插入处切开并用定理 3，

$$
\boxed{
\Pi_tF=e^{-u_1B}M_{f_1}e^{-(u_2-u_1)B}
\cdots M_{f_n}e^{-(t-u_n)B}.
}
$$

因此 $\langle\Omega,\Pi_tF\,\Omega\rangle$ 给出原理论所有此类真空有序关联函数。固定有限个涂抹场后对指数源求导，可得到相应多项式矩。正时间间隔的积分由高斯矩及 $W_t$ 的有限矩控制。对真空端点也可直接用 $\Pi_t$ 的 Hilbert–Schmidt 连续性。式中出现的 $M_f$ 先对有界函数解释，不把任意未涂抹场当作有界算子。

**局域 Ward 检验。** 设 $h$ 为内部紧支光滑函数，$F=\prod_{j=1}^n\phi(f_j)$。由 $\Pi_t Q_t(F\xi_h)=0$，得到带端点核的 Schwinger–Dyson 恒等式

$$
\begin{aligned}
\Pi_t\left[
\left(\phi((-\Delta+m^2)h)
+\int h:\!P'(\phi)\!:\!_\nu\right)F
\right]
=\sum_{j=1}^n\left(\int h f_j\right)
\Pi_t\left[\prod_{k\ne j}\phi(f_k)\right].
\end{aligned}
$$

$\partial_h I_t$ 的公式先在平滑 Wick 多项式上计算，按固定混沌阶的导数连续性取极限。四次势 $P(u)=g u^4/4!$ 给出 $g:\!\phi^3\!:/3!$。右边正是微分击中插入时产生的接触项，系数由 $\partial_h\phi(f)=\int hf$ 固定。若 $P=0$，取一个插入并在自由真空间取值，便得 $(-\Delta+m^2)C=\delta$ 的涂抹形式。这一步检验了相互作用力、传播子和接触项的相对符号。

### 5.2. 反方向的唯一性

**命题。** 固定自由参考、构型空间、全部内部反场方向和第 3 节的光滑代数。若另一个连续的次数 $+1$ BV 算子 $\widetilde Q$ 生成相同的反括号，且其连续零次取值在所有分时指数源上等于第 5.1 节的振幅，并消灭 $\widetilde Q$ 的边界，则 $\widetilde Q=Q_t$。只用一个标量取值就足够，可以把两端都与自由真空 $1$ 配对。

**证明。** 所用的标量泛函为

$$
\ell_t(F)=\langle1,\Pi_t(F)1\rangle
=\mathbb E_0[W_t F]\qquad (|F|=0).
$$

它在光滑代数上连续。有限个时刻的涂抹线性场张成稠密的第一混沌，因为这些坐标生成高斯路径的可测结构。对有限个高斯坐标的光滑紧支函数，用 Fourier 反演和频率截断、Riemann 和可在任意有限组 Sobolev 半范数下用指数插入逼近。频率导数因子至多多项式增长而 Fourier 系数快速下降。再以光滑截断逼近通常的光滑柱函数，并在一粒子范数中逼近所用的高斯坐标。因此有限个时刻的指数源的线性包在 $\mathscr A_t^0$ 中稠密。两个连续标量取值相同。

因二者生成同一括号，差 $D=\widetilde Q-Q_t$ 为次数 $+1$ 的导子，自动消灭全部零次系数。对常反场 $\xi_h$ 和任意分时指数插入 $\chi$，两条 Stokes 恒等式相减给出

$$
0=\ell_t(D(\chi\xi_h))
=\mathbb E_0[\chi\, W_t\,D\xi_h].
$$

由于 $W_tD\xi_h$ 可积，柱 Fourier 唯一性给出 $W_tD\xi_h=0$ 几乎处处。$W_t$ 严格正，所以 $D\xi_h=0$。导子法则给出有限反场子代数上的结论，连续性给出全部结论。证毕。

这说明在指定的光滑多向量场代数及其标准括号上，动力学的漂移项由实积分的全部带源振幅强制确定。它没有从观测值唯一推出反场种类、反括号本身或任意拓扑完成。

## 6. 闭合成环面时的配分函数

仅由一个 Hilbert–Schmidt 核不能合法地沿对角线积分。这里独立构造闭合路径测度，再与两个正宽核乘积的迹比较。

取 $\beta=s+t$，令 $Z_\beta^0=\operatorname{Tr} e^{-\beta H_0}=\prod_k(1-e^{-\beta\omega_k})^{-1}$。令 $\gamma_\beta^{\rm per}$ 为周期自由高斯场，其协方差为平坦环面上 $(-\Delta+m^2)^{-1}$。对一对分割点，其联合律为

$$
(Z_\beta^0)^{-1}p_s^0(x,y)p_t^0(y,x)\,d\nu(x)d\nu(y).
$$

给定这两个端点，区段上是独立的自由 Dirichlet 桥。逐空间模可将两个 Mehler 核相乘并归一化验证。具体地，一模沿时间的周期协方差为

$$
C_\omega(u)=\frac{e^{-\omega u}+e^{-\omega(\beta-u)}}
{2\omega(1-e^{-\beta\omega})},\qquad 0\le u\le\beta .
$$

它是周期 Green 函数，给出上述联合律及条件桥。多模由高斯投影极限得到。两个核的乘积积分就是 $Z_\beta^0$，故这里采用的周期自由测度是概率测度。

定义 $I_\beta^{\rm per}=\int_0^\beta(V(X_u)-E)\,du$，$W_\beta^{\rm per}=\exp(-I_\beta^{\rm per})$。仍以 $\nu$ 定义 Wick 多项式，不能换成周期边缘后省略有限反项。对任一真子段，其周期路径边缘相对于自由平稳段的密度为 $p_t^0(y,x)/Z_\beta^0$，这里 $t$ 表示剩余长度。由 $p_s^0,p_t^0$ 各属某个 $L^{2+\epsilon}$，Hölder 给该比值在子段路径律下属于某个 $L^{1+\delta}$。故子段 $I_s$ 的 Wick 截断在周期边缘下也对每个有限 $p$ 收敛，且 $W_s$ 的各有限矩保留。分两段再用 Hölder 即得周期权重的各有限矩。周期 $I_\beta^{\rm per}$ 是有限阶 Gaussian 多项式的 $L^2$ 极限，因而在有限混沌中。

绝对复形现在取全部周期 Cameron–Martin 方向 $H^1(S_\beta^1\times S)$，不留下端点。重复第 3、4 节，用 $W_\beta^{\rm per}$ 乘法和自由散度，密度范数取 $\|W_\beta^{\rm per}F\|_{L^2(\gamma_\beta^{\rm per})}$。自由收缩只留下常数。因此

$$
H^{-r}(\mathcal C_{\rm per})=0\ (r>0),\qquad
H^0(\mathcal C_{\rm per})\cong\mathbb C,\qquad
\mathcal I_\beta(F)=Z_\beta^0\,
\mathbb E_{\gamma_\beta^{\rm per}}[W_\beta^{\rm per}\operatorname{pr}_0 F].
$$

最后一式是一个选择了自由热迹归一化的链映射。真空热迹和归一化期望应区分，后者还要除以 $\mathcal I_\beta(1)$。

**定理 4（闭合）。** 对两段的光滑插入，将两端按圆周顺序识别，反场沿两段零延拓，记所得插入为 $F\#_{\rm per}G$。则

$$
\begin{gathered}
\mathcal I_\beta(F\#_{\rm per}G)
=\operatorname{Tr}\left(\Pi_s(F)\Pi_t(G)\right),\\
\boxed{\quad \mathcal I_\beta(1)
=\operatorname{Tr}e^{-\beta B}\quad}.
\end{gathered}
$$

**证明。** 在周期端点联合律中先积分两个桥，两个 $p^0$ 恰好将两个条件期望转为 $\Pi_s,\Pi_t$。概率律分母被 $Z_\beta^0$ 抵消。余下的 $\int\Pi_s(F)(x,y)\Pi_t(G)(y,x)\,d\nu^2$ 由 Hilbert–Schmidt 配对等于算子迹。对带反场的情形，零延拓的内方向仍然相互正交，和定理 3 一样与微分相容。子段的光滑拉回由上面的密度界和高斯方向的有界限制保证；也可以先对柱函数证明再取极限。取两个单位即得第二式。

任意有限个正宽段的闭合由结合性和迹的循环性给出。这里得到的是 $H-E$ 的配分函数。若要 $\operatorname{Tr}e^{-\beta H}$，需再乘 $e^{-\beta E}$。对任意曲面的几何行列式归一化还需额外数据。构造性场论中更广的曲面缝合可对照 [Lin，推论 6.7、6.8、6.12](https://arxiv.org/pdf/2403.12804)。

### 6.1. 闭合操作作为 Hochschild 迹

将所有正宽 $\mathscr C_t$ 作代数直和，用 $\#$ 作乘法，宽度相加，得到非幺 dg 代数。取其中由至少两个正宽因子乘积线性张成的子代数 $\mathcal J$。定理 3 给出到算子代数的链乘法映射，$\Pi(\mathcal J)$ 在迹类理想中。故

$$
\tau_{\rm loop}(F)=\operatorname{Tr}\Pi(F),\qquad F\in\mathcal J
$$

消灭内部微分及分次交换子，定义代数 Hochschild 链上的闭泛函（高长度分量取零）。它与第 3.3 节的带系数 Koszul 比较分别处理两个问题。前者刻画移动圆周切口后的闭合值，后者给出区段内部的反场和 Ward 微分。

## 7. 若暂时保留切口场，BV 微分怎样变化

对周期场按一组切口分解。令 $J$ 为保留的高斯方向，$I$ 是待积掉的正交方向，$\gamma=\gamma_J\otimes\gamma_I$，$\rho=e^{-A}$ 是上述全局权重。写

$$
Z_J=\mathbb E_I\rho,\qquad
pF=Z_J^{-1}\mathbb E_I[\rho\,\Lambda\operatorname{pr}_J F],
\qquad Q_J=Z_J^{-1}\Delta_{0,J}Z_J .
$$

$\Lambda\operatorname{pr}_J$ 投影掉任何含有内部反场的分量。$Z_J$ 几乎处处严格正。目标链范数用 $\|Z_J f\|_2$，因此无需 $Z_J^{-1}$ 在自由测度下有矩。

**定理 5。** $pQ=Q_Jp$，而且 $p$ 是指定密度图完成之间的链同伦等价。对嵌套的保留空间 $K\subset J$，先推到 $J$ 再推到 $K$ 与直接推到 $K$ 相同。

**证明。** 用 $\rho$ 和 $Z_J$ 共轭后，$p$ 变为自由条件期望和外幂投影。自由散度分成保留与待积分两个部分，待积分散度的内平均为零，保留散度与条件期望交换。截面为 $f\mapsto \rho^{-1}Z_J f$。自由同伦取 $-d_I/(N_I+r_I)$，在内部总阶零时取零。它与保留方向的散度反对易，故同伦公式保持不变。先在有限混沌上验证，再由有界性和图极限延拓。嵌套推前由条件期望的塔式性质及外幂投影的复合得到。

在光滑柱测试上，令 $A_{\rm eff}=-\log Z_J$。对保留方向 $h,k$，有

$$
\begin{aligned}
\partial_h A_{\rm eff}&=p(\partial_h A),\\
\partial_k\partial_h A_{\rm eff}
&=p(\partial_k\partial_h A)
-\operatorname{Cov}_{\rho\mid J}(\partial_k A,\partial_h A).
\end{aligned}
$$

这里取实方向，协方差用归一化条件概率 $\rho\,d\gamma_I/Z_J$ 计算。先对 $Z_J$ 求导，得到 $\partial_h Z_J=-\mathbb E_I(\rho\,\partial_h A)$ 及相应二阶式，再用对数导数公式。等式可按每个固定有限维保留方向切片理解。$Z_J$ 及各分子在这些切片上有光滑版本。由 Jensen，$Z_J\ge\exp(-\mathbb E_I A)$，右侧在切片上连续严格正，故除法合法。各条件平均在加权边缘概率下的矩由条件 Jensen 控制。特别地，消元后有效力的一阶变化包含连接二点项。只取裸作用量二阶变分的平均会漏掉它。

## 8. 哪些结论依赖完备化

**一变量检验。** 令 $V(x)=\lambda x^4$，$\lambda>0$。多项式反场复形的微分为

$$
Q(f\xi)=f'-xf-4\lambda x^3f .
$$

非零 $n$ 次多项式的像恰为 $n+3$ 次。逐次消去最高项得到零次线性商以 $1,x,x^2$ 为基。采用实高斯密度 $e^{-V}$ 的图完成后，第 4 节同一收缩给出一维零次上同调。由此可见，选取实积分轮廓和完成确实改变了同调。不能把代数 Hochschild 复形到密度复形的映射当作自动的准同构。

**为什么还保留光滑代数。** 就算在高斯一维例子，$F=e^V$ 属于密度完成，但 $F^2$ 不属于该完成，因为 $e^V$ 在自由高斯下不平方可积。物理插入、乘法及 BV 括号在 $\mathscr A$ 中定义。密度复形支持积分和收缩，区段之间的 $\#$ 则依赖局域作用量的可加性。三者各有定义域。

**可以据此主张的结论。** 对具有所述输入的无规范欧氏标量理论，得到光滑量子 BV 代数、可积密度的链推前、相互作用的 Schwinger–Dyson 接触项、严格的时间缝合以及真空能归一化热迹。这里没有证明任意代数 BV 完成唯一，也没有求出未完备复形的全部同调。更没有从零次可见振幅恢复规范理论的鬼场、约束与反常。一般有边界规范系统还必须处理 BFV 边界微分、极化、残余场和修正的量子主方程。参见 [Cattaneo–Mnev–Reshetikhin 的定理 2.9、2.15 及注 2.37](https://arxiv.org/pdf/1507.01221)。

这项构造的关键物理检验是两条独立路线给出相同结果。由标记边界数据先算出 $B$，用谱演算得到传播和热迹。另一条路线从 $B1$ 提取乘法势，构造内部 BV 复形，再按实密度积分。二者在所有正宽圆柱、上述涂抹插入与闭合环面上一致。存在性、指数估计与自由参考仍是实质输入，因此这是一条重构与相容性定理。

---

[第 3 卷 · BV 积分何时是相对迹](../proofs/03-relative-trace.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从万有迹到二维 Yang–Mills 的配边函子](yang-mills-trace.md)
