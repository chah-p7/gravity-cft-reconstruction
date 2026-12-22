# 算子乘积的奇性与接触项

[返回目录](../README.md) · [点源上同调](point-source.md) · [自由场的算子重构](free-ope.md) · [BV 缝合障碍](bv-contact-sewing.md)

在四维欧氏空间中，$1/|x|^2$ 和 $1/|x|^4$ 都在碰撞时发散。第一个核局部可积，施加动力学算子后产生点源。第二个核需要先作分布延拓，施加伸缩生成元后留下一个无法用同伸缩度反项消去的留数。两次计算都出现 $\delta_0$，物理含义却不同。

本文在两点的相对坐标上构造一个微分模扩张。它同时保留分离点奇性、接触项以及两者之间的连接映射。第 3 节证明，这个连接映射可以由一个 Hochschild 一阶类的拉回计算。第 5 节说明在二维手征模型中，怎样将这类局部结构接到全局的 BV 迹上。

## 1. 点源来自插入的变分

取有限格点，格距为 $a$，取 $\hbar>0$。设欧氏作用量 $S_a$ 使 $e^{-S_a/\hbar}$ 可积，并保证以下多项式插入无穷远的分部积分边界项为零。例如取正定的二次型或有正四次最高项的格点标量势。用归一化积分定义期望，并记 $E_i=a^{-d}\partial_{\phi_i}S_a$。对 $\partial_{\phi_i}(F e^{-S_a/\hbar})$ 积分，得到

$$
\langle E_i F\rangle
=\frac{\hbar}{a^d}\langle \partial_{\phi_i} F\rangle,
\qquad
\langle E_i\phi_j\rangle=\frac{\hbar}{a^d}\delta_{ij}.
$$

用格点体积 $a^d$ 求和时，右端核把测试函数送到第 $j$ 点的值乘以 $\hbar$。若相应的分布极限及相容的复合算子定义存在，连续 Schwinger–Dyson 关系就是

$$
\left\langle E(x)\prod_i\phi(x_i)\right\rangle
=\hbar\sum_i\delta(x-x_i)
\left\langle\prod_{j\ne i}\phi(x_j)\right\rangle .
$$

取 $E=P\phi$，二点核 $C$ 满足 $P_x C(x,y)=\hbar\delta(x-y)$。分离点上可用运动方程，跨过插入点时必须保留右端。整个有限格点推导无须无穷维 Lebesgue 测度。

同一个机制有三种读法。

* **BV 微分。** 反场 $\xi_i$ 取次数 $-1$，令 $D=\sum_i(\hbar\partial_{\phi_i}-\partial_{\phi_i}S_a)\partial_{\xi_i}$。Hessian 对称性给出 $D^2=0$。有 $D(\xi_i\phi_j)=(D\xi_i)\phi_j+\hbar\delta_{ij}$。量子微分的二阶部分记录了插入的变分。
* **时间排序。** 取 Lorentz 号差 $(+,-,\ldots,-)$，$G_F=\langle T\phi(x)\phi(y)\rangle$，$\pi=\dot\phi$。一次时间微分中的等时场对易子为零，二次微分给出 $\delta(x^0-y^0)\langle[\pi(x),\phi(y)]\rangle$。自由场正则对易关系于是给出 $(\Box_x+m^2)G_F=-i\hbar\delta^{(d)}(x-y)$。
* **对称性的 Ward 恒等式。** 约定局域化的内部变换满足 $\delta_\epsilon S=\int(\partial_\mu\epsilon)j^\mu$ 及 $\delta_\epsilon O_i=\epsilon(x_i)\delta O_i$。若测度与正则化相容、无反常，令 $O=\prod_i O_i$，将 $\langle O\delta_\epsilon S\rangle=\hbar\langle\delta_\epsilon O\rangle$ 对 $\epsilon$ 分部积分，得到

$$
\partial_\mu\langle j^\mu(x)O\rangle
=-\hbar\sum_i\delta(x-x_i)
\left\langle(\delta O_i)\prod_{j\ne i}O_j\right\rangle .
$$

取仅围住一个插入的小球，流的通量便给出该插入的变换。若变换本身含 $\epsilon$ 的导数，还要加上相应的 $\delta$ 导数项。

## 2. 从分离点到对角线

局部固定碰撞中心，用 $r=x-y\in\mathbb R^d$ 作法向坐标，先研究一个标量 OPE 系数。取复系数的芽空间如下。

| 记号 | 对象 |
|---|---|
| $R$ | 原点附近的光滑函数芽 |
| $E$ | 在原点以外光滑的分布芽 |
| $U$ | 在穿孔邻域光滑且有分布延拓的芽 |
| $K$ | 支撑在原点的分布芽，即 $\mathbb C[\partial_r]\delta_0$ |

限制映射 $\rho:E\to U$ 依定义满射，核为 $K$。光滑函数在穿孔邻域上的值决定它在整个邻域上的值。商掉两边相同的 $R$，得到

$$
0\longrightarrow K\longrightarrow
\widetilde{\mathcal S}=E/R
\xrightarrow{\rho}
\mathcal S=U/R\longrightarrow0.
\tag{1}
$$

$\mathcal S$ 记录可见的分离点奇性，$\widetilde{\mathcal S}$ 还记录碰撞点上的取值选择。相应的导出三角以 $\mathcal S\to K[1]$ 结束。这里将可光滑延拓的差视为正则，便于对任意有限阶微分封闭。[Costello–Gwilliam 第二卷第 10 章](https://bpb-us-e2.wpmucdn.com/websites.umass.edu/dist/8/48667/files/2025/04/factorization2.pdf) 的定义 10.2.0.2 采用可连续延拓的差，第 10.3 节研究一阶量子 OPE。两种正则性约定需要区分。

**伸缩度过滤。** 令 $\operatorname{sd}(u)$ 为使 $\lambda^s u(\lambda\,\cdot)\to0$ 在 $\lambda\downarrow0$ 时分布成立的 $s$ 的下确界，穿孔情形用支撑避开原点的测试函数。[Brunetti–Fredenhagen 定理 5.2、5.3](https://arxiv.org/pdf/math-ph/9903028) 给出有限伸缩度核的保伸缩度延拓。对固定上界 $s\ge0$，两种这样的延拓之差属于

$$
K_s=\operatorname{span}
\{\partial^\alpha\delta_0\mid d+|\alpha|\le s\}.
$$

这是因为点支撑分布是有限阶 $\delta$ 导数的和，且 $\operatorname{sd}(\partial^\alpha\delta_0)=d+|\alpha|$。若 $s<d$ 则延拓唯一。一般 $\partial_i$ 将上界提高一，固定过滤层并不对全部微分算子封闭。以下第 3 节在未截断空间中工作。

## 3. 一个扩张类如何产生不同的接触项

令 $\mathscr D$ 为 $r$ 上多项式系数微分算子的 Weyl 代数，采用左模。序列 (1) 中的对象都带 $\mathscr D$ 作用。取任意复线性截面 $s:\mathcal S\to\widetilde{\mathcal S}$，定义

$$
c_s(P)=P\circ s-s\circ P.
$$

**命题 1。** $c_s$ 取值于 $B=\operatorname{Hom}_{\mathbb C}(\mathcal S,K)$，是一个 Hochschild 一阶余循环，代表 (1) 的扩张类

$$
\eta\in HH^1(\mathscr D,B)
\simeq\operatorname{Ext}^1_{\mathscr D}(\mathcal S,K).
$$

**证明。** 左作用为后复合，右作用为前复合。应用 $\rho$ 得 $\rho c_s=0$，而

$$
c_s(PQ)=P c_s(Q)+c_s(P)Q,\qquad
c_{s+h}(P)-c_s(P)=Ph-hP.
$$

这分别给出余循环与余边界公式。按截面写 $\widetilde{\mathcal S}=K\oplus\mathcal S$，微分算子作用矩阵的右上角就是 $c_s(P)$。反过来，任一这样的余循环都给出一个上三角模作用，改变截面等价于加余边界。由此得到所述对应。证毕。

**命题 2。** 对非零 $P\in\mathscr D$ 和满足 $Pu=0$ 的 $u\in\mathcal S$，沿 $1\mapsto u$ 的模映射 $\mathscr D/\mathscr D P\to\mathcal S$ 拉回 $\eta$，所得类恰为

$$
\operatorname{Res}_P(u)=[P\widetilde u]\in K/PK.
\tag{2}
$$

此式中的 $\widetilde u$ 是 $\widetilde{\mathcal S}$ 中的提升，$P\widetilde u$ 先在模光滑项的商中计算，再用 (1) 识别为 $K$ 中的元素。

**证明。** 用左自由模消解

$$
0\longrightarrow\mathscr D
\xrightarrow{\,Q\mapsto QP\,}\mathscr D
\longrightarrow\mathscr D/\mathscr D P\longrightarrow0.
$$

首箭头单射由 Weyl 代数的伴随分次为多项式整环得出。应用 $\operatorname{Hom}_{\mathscr D}(-,K)$ 得到 $[K\xrightarrow{P}K]$。将生成元的像 $u$ 提升为 $\widetilde u$ 后，关系 $P$ 在提升上的取值就是连接类。改变提升时只增添 $PK$ 中的元素。证毕。

因而[点源复形](point-source.md)可以直接检验特定方程的延拓。若目标 Ward 方程已规定接触源 $b\in K$，应检验的是

$$
[P\widetilde u-b]\in K/PK .
$$

它为零当且仅当能以点支撑项修正提升，使该方程成立。这个判据只处理单个方程，未施加过滤、对称性或多点相容性。若要求保伸缩度，允许的修正必须相应缩小。

**与 de Rham 复形的关系。** 限制到交换子代数 $A=\mathbb C[\partial_1,\ldots,\partial_d]$。用 $A\otimes A$ 上的正则序列 $\partial_i\otimes1-1\otimes\partial_i$ 的 Koszul 消解计算 $HH^\bullet(A,B)$，得到

$$
B\otimes\Lambda^\bullet(\mathbb C^d)^*,
\qquad
d\,b=\sum_i dr_i\wedge(\partial_i b-b\partial_i).
$$

这是一组对易导子给出的带系数 de Rham 型复形。它并未计算整个 Weyl 代数的所有上同调。[Nikolov 第 3 节，特别是公式 (3.1) 与定理 3.4](https://arxiv.org/pdf/0903.0187) 研究多点重整化映射的同类余循环，在特定有理系数空间上进一步联系构型空间的 de Rham 上同调。满足全部因子化条件的反项只占线性截面变化中的一部分。

## 4. 四维场论的两次检验

### 4.1 基本传播子

令 $P=-\Delta$，$d=4$，取 $C(x)=\hbar/(4\pi^2|x|^2)$。在伸缩度 $2$ 下它有唯一延拓。通量

$$
\int_{|x|=\epsilon}-\partial_r C\,dS=\hbar
$$

与半径无关。对测试函数作分部积分得到 $PC=\hbar\delta_0$。故 (2) 给出 $\hbar[\delta_0]\ne0$，因为 $PK$ 中没有零阶的 $\delta_0$ 分量。若目标是 Schwinger–Dyson 方程，$b=\hbar\delta_0$，修正后的障碍正好为零。

### 4.2 复合算子的伸缩留数

在[自由场的 Wick 乘法](free-ope.md)中，$:\!\phi^2(x)\!:\,:\!\phi^2(0)\!:$ 的单位算子系数是两种完全收缩的和，

$$
u(x)=2 C(x)^2=\frac{\hbar^2}{8\pi^4|x|^4}.
$$

仅在 $x\ne0$ 处先作这个乘法。记 $A_0=\hbar^2/(8\pi^4)$，$\mathcal E=x\cdot\partial_x$。在穿孔空间上 $(\mathcal E+4)u=0$。对 $\mu>0$ 和紧支撑光滑测试函数 $\psi$ 定义

$$
\langle\widetilde u_\mu,\psi\rangle
=A_0\lim_{\epsilon\downarrow0}
\left(
\int_{|x|>\epsilon}\frac{\psi(x)}{|x|^4}\,d^4x
+2\pi^2\log(\mu\epsilon)\psi(0)
\right).
$$

极限存在，因为球面上 $\psi(r\omega)-\psi(0)=O(r)$，余项乘 $dr/r$ 后可积。分布意义下 $(\mathcal E+4)^*=-\mathcal E$，且 $\mathcal E\psi(0)=0$，所以

$$
\begin{aligned}
\langle(\mathcal E+4)\widetilde u_\mu,\psi\rangle
&=-A_0\int_{S^3}\int_0^\infty\partial_r\psi(r\omega)\,dr\,d\omega\\
&=2\pi^2 A_0\psi(0).
\end{aligned}
$$

综上，

$$
(\mathcal E+4)\widetilde u_\mu
=\mu\partial_\mu\widetilde u_\mu
=\frac{\hbar^2}{4\pi^2}\delta_0 .
$$

保持伸缩度的反项只有 $a\delta_0$，而 $(\mathcal E+4)\delta_0=0$。所以严格齐次延拓的障碍非零。把测试函数限制到一层径向壳 $\epsilon<r<\lambda\epsilon$，常数 Taylor 项的贡献就是 $2\pi^2 A_0\log(\lambda)\psi(0)$。这解释了为何同一系数同时出现在伸缩缺陷和尺度导数中。若允许 $a$ 本身依赖 $\mu$，尺度导数还会改变，伸缩缺陷则保持不变。参见 [Nikolov–Stora–Todorov 第 4.4 节](https://arxiv.org/pdf/1307.6854)。

留数只读出部分信息。例如用球面均值为零的非零光滑函数 $a(\omega)$ 替换 $u$ 的常数角向系数，$r^{-4}a(\omega)$ 仍有奇性，伸缩留数却为零。只保存接触项会丢掉这种角向数据。

## 5. 复曲线上的极部与手征迹

在固定局部坐标中令 $u=z-w$。对普通顶点代数 $V$，每对固定场的乘积 $Y(a,u)b$ 有有限阶极点。沿对角线的形式局部上同调由两项复形计算，

$$
[V[[u]]\longrightarrow V((u))],\qquad
H^1_{(u)}(V[[u]])=V((u))/V[[u]] .
$$

若 $Y(a,u)b=\sum_n a_{(n)}b\,u^{-n-1}$，只看 $[Y(a,u)b]$ 就能由留数读出全部 $n\ge0$ 的乘积。要恢复完整乘法，还须保留运算

$$
(f,a,b)\longmapsto[f(u)Y(a,u)b],\qquad f\in\mathbb C((u)).
$$

取 $f=u^n$ 后再取 $du$ 的留数得到全部 $a_{(n)}b$，其中 $n=-1$ 给出正规序乘积。这里先乘再取商，因为 $u^{-1}$ 并不作用于极部商，正则的 $1$ 乘上它就成为非零极部。

用 $\bar\partial=(\partial_x+i\partial_y)/2$，$u=x+iy$，通过对局部可积核 $1/u$ 取分布导数选定高阶极点的延拓。由 Cauchy 公式，

$$
\bar\partial\frac1{u^{n+1}}
=\frac{\pi(-1)^n}{n!}\partial_u^n\delta^{(2)}(u).
$$

例如 $T(z)\Phi(w)$ 的极部为 $h\Phi/u^2+\partial_w\Phi/u$，经 $\bar\partial_z$ 得到 $-\pi h\Phi\,\partial_u\delta^{(2)}+\pi\partial_w\Phi\,\delta^{(2)}$。$T(z)T(w)$ 中的 $c/(2u^4)$ 同理给出 $-\pi c\,\partial_u^3\delta^{(2)}/12$。这是在其他插入远离碰撞点时的局部分布公式。

对光滑曲线 $X$，记 $j:X^2\setminus\Delta\hookrightarrow X^2$，$\iota:X\to X^2$ 为对角嵌入。采用右微分模，手征乘法的几何形式是

$$
j_*j^*(\mathcal A\boxtimes\mathcal A)\longrightarrow\iota_*\mathcal A .
$$

输入可有极点，输出保留法向导数。还须满足反对称、Jacobi 及相应的单位条件。参见 [Beilinson–Drinfeld 引言第 0.13–0.15 节](https://math.uchicago.edu/~drinfeld/langlands/chiral/cha_intro.pdf)。

**已有的 BV 比较。** 取紧致光滑黎曼曲面 $X$，全纯 Hermitian 向量丛 $E$ 带非退化辛配对 $E\otimes E\to\omega_X$，超版本用偶辛配对。自由手征作用量来自 $\int_X\langle\phi,\bar\partial\phi\rangle$。局部 Green 核的奇性由 $1/(\pi u)$ 给出，紧致情形的逆算子需扣除调和投影。[Gui 定理 1.1、5.11](https://arxiv.org/pdf/2310.15086) 对相应的手征 Weyl 代数证明了拟同构

$$
\operatorname{Tr}_{\mathcal A_E}:
(\widetilde C^{\mathrm{ch}}(X,\mathcal A_E)_{\mathcal Q},d^{\mathrm{ch}})
\xrightarrow{\sim}
(\mathcal O_{\mathrm{BV}},-\Delta_{\mathrm{BV}}).
$$

右端是调和场上的多项式 BV 复形。传播子的 Wick 收缩与手征乘法相容，非零模被消去后仍保留零模。要得到数值还需给出相容的 BV 取值。参见 [Gui–Li 在椭圆曲线上的构造](https://arxiv.org/abs/2112.14572) 与[万有迹的分解](universal-trace.md)。

## 6. 多点碰撞还要检验什么

对三个插入，先把 $1,2$ 合并或先把 $2,3$ 合并，各自的展开一般有不同的收敛域。需在共同可比较的区域验证重展开，并使不同部分对角线上的延拓一致。同样的要求还须沿更长的嵌套碰撞成立。对一般分布，不能任意相乘或拉回对角线。构造这些运算时要证明其波前集条件或给出相容的重整化延拓。

这里有两种不同的 Hochschild 问题。式 (1) 的一阶类记录给定延拓与微分是否交换。[Hollands 第 5–6 节](https://arxiv.org/abs/0802.2198) 则在规定的构型与收敛条件下变形 OPE 本身，将一阶变形模场重定义放在二次上同调，高阶延拓障碍放在三次上同调。关于四维欧氏微扰标量模型的结合性，见 [Holland–Hollands](https://arxiv.org/abs/1507.07730)。

所以点源复形可以表示并测试局部的方程缺陷，构造场论还要指定分离点乘积、碰撞运算和下降。将乘积放到切口上时，另有一个涉及两侧插入的[相对缝合类](bv-contact-sewing.md)。一般情况下没有将这几个障碍群自动等同的典范映射。

---

[第 4 卷 · 反射正性怎样产生物理态](../proofs/04-positivity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[点源如何决定自由标量场的算符乘积](free-ope.md)
