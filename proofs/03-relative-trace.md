# 3　BV 积分何时是相对迹

[总纲](../README.md) · [证明目录](README.md) · [原稿索引](../notes/README.md)

**问题。** 把涨落场积分掉得到残余场上的态，这一步究竟是哪一种迹？先独立构造几何积分，再让切口代数计算其定义域。第 4 节给出两条路线的比较。只想看具体计算，可先读第 5 节的圆周。

| 命题 | 输入 | 结论 |
|---|---|---|
| 3.1　对偶性 | 无边界光滑下沉映射，奇余切半密度，沿基底适当的支撑 | BV 零截面积分就是 Verdier 余单位 |
| 3.2　微分算子 | 光滑微分算子层及其左右模 | 带系数 Hochschild 链给出同一半密度复形 |
| 3.3　切口闭合 | 自由、正常不连续的离散换标架作用，保留 holonomy 标签 | 从端点双模得到相对 Hochschild 模型，积分等于显式迹 |
| 反例 | 不可逆的 $\hbar$ 或非平衡取值 | 两类失败机制，说明不能无条件推广 |

取 $k=\mathbb R$，也可复化。所有层均在普通光滑流形的拓扑空间上，流形 Hausdorff、第二可数、有限维。用上链分次。$\operatorname{or}_X$ 为定向局部系统，$\omega_X=a_X^!k$ 为 Verdier 对偶化复形，$a_X:X\to *$。为避免与 [Pro 余表示](../notes/derived-stack-bv-trace.md) 混淆，下文 $Rp_!$ 一律指层的有适当支撑直接像，与 $p^!$ 伴随。取 $\Delta$ 为微分，含 $\hbar$ 时见第 7 节。

## 1　先把积分写成链映射

设 $p:X^{m+r}\to S^m$ 是无边界流形间的光滑下沉映射。几何关系是

$$
T^*[-1]X\ \longleftarrow\ X\times_S T^*[-1]S
\ \longrightarrow\ T^*[-1]S .
$$

左箭头由余切拉回给出。用此对应把竖直反场置零，随后积分竖直偶变量。一般没有从总余切丛到基底余切丛的典范投影。

记 $n=\dim X$。在奇余切模型中以密度值多向量表示半密度，设

$$
\mathcal C_X^{-a}=\operatorname{Dens}_X\otimes\Lambda^a TX,
\qquad \Delta_X=\sum_i\partial_{x^i}\partial_{\xi_i},
\qquad |\xi_i|=-1 .
$$

用左奇导数。在有序坐标中将 $f\xi_{i_1}\cdots\xi_{i_a}|dx|$ 送到

$$
F_X(f\xi_{i_1}\cdots\xi_{i_a}|dx|)
=f\,\iota_{i_1}\cdots\iota_{i_a}
(dx^1\wedge\cdots\wedge dx^n)\otimes\mathrm{or}_{x}.
$$

收缩算子按写出的顺序复合。定向因子抵消坐标反转的符号。$q$ 形式放在 $q-n$ 次，微分用 $+d$。若使用移位微分 $(-1)^nd$，在 $q$ 形式乘 $(-1)^{n(q-n)}$ 即可换约定。由 $dx^j\wedge\iota_i+\iota_i(dx^j\wedge-)=\delta_i^j$，逐个移过收缩算子得到 $d F_X=F_X\Delta_X$。由 Poincaré 引理

$$
\mathcal C_X\simeq \operatorname{or}_X[n]\simeq\omega_X .
$$

定义 $T_p=F_S^{-1}\circ\int_{X/S}\circ F_X$。形式采用基底在前、竖直在后的次序。在适配坐标 $(x,y;\xi,\eta)$ 中，

$$
T_p\big(f(x,y;\xi,\eta)|dx\,dy|\big)
=\left(\int f(x,y;\xi,0)|dy|\right)|dx|.
$$

闭支撑到基底须为 proper，即在基底每个紧集上只涉及紧支撑。水平导数穿过积分，竖直散度由 Stokes 消失。因此 $\Delta_ST_p=T_p\Delta_X$。形式层是软层，适当支撑直接像可用这些形式计算。无边界及支撑条件用在这里。

## 2　定理 3.1　几何积分就是余单位

在上述识别下，

$$
\boxed{
Rp_!\mathcal C_X
\simeq Rp_!p^!\omega_S
\xrightarrow{\ \varepsilon_{p,\omega_S}\ }\omega_S
\simeq\mathcal C_S
}
$$

由 $T_p$ 表示。在每个连通分支固定局域积分归一化后，映射唯一到可缩选择。

**证明。** $a_X=a_Sp$ 给出 $p^!\omega_S\simeq\omega_X$。这只说明余单位与 $T_p$ 同型，仍要排除一个乘法常数。由伴随，

$$
\operatorname{Map}_S(Rp_!\omega_X,\omega_S)
\simeq\operatorname{Map}_X(\omega_X,\omega_X).
$$

右端内 Hom 层为 $k_X$。映射空间的 $\pi_0$ 是 $H^0(X;k)$，$\pi_i=H^{-i}(X;k)=0$ 对 $i>0$。因此每个分支只剩一个标量。

在每个分支取一张乘积坐标盒，基底和纤维各选积分为一的紧支撑顶次密度，乘积延零到 $X$。先施 $T_p$ 再取基底的紧支撑定向迹，由 Fubini 得一。先施余单位再取基底迹，由伴随复合得到 $X$ 的紧支撑定向迹，也得一。此处只用了经典局域定向生成元的归一化。故伴随像在每个分支都是恒等，证毕。

**三项推论。**

1. $X\xrightarrow p S\xrightarrow q B$ 时，$T_{qp}=T_q\circ Rq_!T_p$，使用 $R(qp)_!\simeq Rq_!Rp_!$。在乘积坐标中正是依次积分最后两组变量。多次复合由伴随的相干复合控制。
2. 在形式模型中，$\int_{X/S}p^*\alpha\wedge\beta=\alpha\wedge\int_{X/S}\beta$。沿基变换的比较使用**相对**定向 $\operatorname{or}_{X/S}[r]$。对光滑基变换，局部代入基底坐标即可证明拉回与竖直积分相容，再用单位分解粘合。总空间半密度不能在任意变基下忽略维数移位或定向线。
3. 设规范改变由竖直 Hamilton 同伦 $g_t$ 产生，支撑在整个同伦上仍适当。取符号 $\mathcal L_{X_{H_t}}=[\Delta_X,m_{H_t}]$，$H_t$ 次数为 $-1$。对 $T_t=T_p g_t^*$ 求导再积分，得

$$
T_1-T_0=\Delta_S K+K\Delta_X,\qquad
K=\int_0^1 T_p g_t^*m_{H_t}\,dt .
$$

这里 $g_t$ 是奇辛正则变换，因而保典范半密度算子。只比较可由这种同伦连接的积分循环。

**物理读法。** 若 $\rho$ 是闭半密度，$T_p\rho$ 仍闭。只有在选择参考半密度且所得比值允许取对数时，才能把它写为有效作用量。余单位没有指定这样的平凡化，也没有强制真空值为一。

## 3　定理 3.2　从微分算子独立算出闭合对象

令 $\mathscr D_X$ 为由光滑函数与向量场生成的有限阶微分算子层，$\mathcal O_X=C^\infty_X$ 为左模，$N_X=\operatorname{Dens}_X$ 为右模，$\mu\cdot V=-\mathcal L_V\mu$。双模 $P_X=\mathcal O_X\otimes_k N_X$ 的左右作用在各自因子上。以下张量在层中计算，Hochschild 基环为常值层 $k_X$。

$$
\boxed{
\mathbb{HH}_{k_X}(\mathscr D_X;P_X)
\simeq N_X\otimes_{\mathscr D_X}^{\mathbb L}\mathcal O_X
\simeq\mathcal C_X .
}
$$

**证明。** 长度 $q$ 的 Hochschild 链经循环置换成为 $N_X\otimes_k\mathscr D_X^{\otimes q}\otimes_k\mathcal O_X$。首尾面分别是右、左作用，中间面为乘法，恰为双侧 bar 消解。再用左 Spencer 消解 $\mathscr D_X\otimes_{\mathcal O_X}\Lambda^aTX$，放在 $-a$ 次。按算子阶数加 $a$ 过滤，关联分次在坐标盒上是多项式符号变量的 Koszul 消解，故逐茎正合。各项局部左自由。将通常 Spencer 边界整体取负（等价于第 $a$ 层乘 $(-1)^a$），张量右密度后，在对易的坐标标架中微分就是

$$
\sum_{j=1}^a(-1)^{j-1}\partial_{i_j} f\;
 \xi_{i_1}\cdots\widehat{\xi_{i_j}}\cdots\xi_{i_a}.
$$

这与第 1 节一致。非坐标标架中的括号项由 Spencer 微分保证，故局部计算粘合。证毕。参见[一般 Lie–Rinehart 版本 §3](../notes/bv-hochschild-comparison.md)。

于是 $T_p$ 的定义域可由 $Rp_!\mathbb{HH}_{k_X}(\mathscr D_X;P_X)$ 计算。这是**总空间的微分算子**模型。它本身不说明一个另行给出的物理边界代数就等于 $\mathscr D_X$。下面换成一个从切口直接给出的相对代数。

## 4　定理 3.3　用换标架双模实现相对 Hochschild 迹

**独立的切口输入。** 为简化支撑，取紧致定向基底 $S$，定向光滑下沉映射 $f:Y^{m+r}\to S^m$，$Y$ 可非紧。可数离散群 $\Gamma$ 在 $Y$ 上沿纤维自由、适当、保定向地作用。切开的区间有一条从右端到左端的传输标签 $g\in\Gamma$，以及用左端标架记录的场 $y$。端点换标架 $(a,b)$ 把它们送到 $(ay,agb^{-1})$。闭合只允许同时换标架，所以闭场空间是

$$
X=(Y\times\Gamma_{\rm conj})/\Gamma,\qquad p([y,g])=f(y).
$$

这是规定的区间模型，不要求 $gy=y$。它与 $[Y/\Gamma]$ 的惯性叠不同。积分使用商流形的密度，离散方向用计数。设 $\pi:Y\times\Gamma\to X$ 为覆盖。

**系数与次数。** 取 $R=\Omega^\bullet(S;k)$，$A=R[\Gamma]$，$E^j=\Omega_c^{j+r}(Y;k)$，微分 $+d$，通过 $f^*$ 左楔乘得到 dg $R$ 模。这是按相对维数重新编号。把源与目标次数同时再减 $m$，即第 1 节的总半密度分次。取

$$
P=E\otimes_k k[\Gamma],\qquad
a(v\otimes g)b=(av)\otimes agb,\quad av=(a^{-1})^*v .
$$

右边写的是双模的右乘，所以几何换标架 $b$ 对应右乘 $b^{-1}$。$R$ 以分次中心方式作用。令 $E_X^j=\Omega_c^{j+r}(X;k)$。

**结论。** 有自然的 $R$ 线性拟同构 $\Psi$，且下式两条从左到右的映射在链级相同：

$$
\begin{aligned}
\mathbb{HH}_R(A;P)&\xrightarrow[\sim]{\Psi}E_X
  \xrightarrow{\int_{X/S}} R,\\
\mathbb{HH}_R(A;P)&\xrightarrow{\mathbb{HH}(A;I)}
\mathbb{HH}_R(A;A)\xrightarrow{\tau_{\rm triv}} R,
\qquad I(v\otimes g)=\left(\int_{Y/S}v\right)g .
\end{aligned}
$$

$\tau_{\rm triv}$ 在长度零上为平凡表示的迹 $\sum_g a_g g\mapsto\sum_g a_g$，在正长度上为零。这里选用平凡表示，取单位元系数将只保留一个扇区。于是 BV 积分在导出范畴中确实经由相对 Hochschild 对象因子化，取 $\Psi^{-1}$ 作为第一个箭头。下述论证既不假设 $\Psi$ 存在，也不把切口代数定义为积分的自同态代数。

### 4.1　从切口关系到群同调

$A$ 是 $R$ 上的自由模，双侧 bar 给出 $A$ 的相对自由双模消解。Hochschild 长度 $q$ 的项是 $P\otimes_k k[\Gamma]^{\otimes q}$。在 $P$ 上用右作用 $v\triangleleft a=a^{-1}va$。按下式换坐标：

$$
v[a_1|\cdots|a_q]\longmapsto
(a_1\cdots a_q)v[a_1|\cdots|a_q].
$$

首面给 $(a_2\cdots a_q)va_1$，正是右作用 $\triangleleft a_1$；末面给 $(a_1\cdots a_{q-1})a_qv$，即删除末标签；中间面只作乘法。逆映射左乘乘积的逆元。这就把 Hochschild 复形化为计算对角作用导出余不变量的群链。内部微分与换坐标交换，合计次数取内部次数减 $q$。

### 4.2　为何此处能把导出余不变量化为普通余不变量？

在 $Y/\Gamma$ 取局部平凡化的从属单位分解，每项只提升到一张选定的片，延零求和，得到光滑截断函数 $\chi$，满足 $\sum_a a\chi=1$ 且各平移局部有限。商非紧时只需局部有限性。用等价的左对角作用，各内部次数的模都是投射模。自由模到该模的作用映射有等变截面

$$
v\longmapsto\sum_{a\in\Gamma}a\otimes\chi(a^{-1}v).
$$

式中括号表示先对角作用，再乘截断函数。紧支撑保证和有限。重新编号验证等变性，施作用映射后得到 $\sum_a(a\chi)v=v$。故群同调正次数逐行消失。内部次数有界，得到到普通余不变量的拟同构。截断只用于逐行证明，无须与 $d$ 交换。

### 4.3　下降并核对实际积分

在长度零把 $v$ 视为 $Y\times\Gamma$ 上紧支撑形式，令 $\pi^*\Psi(v)=\sum_a av$。正长度令 $\Psi=0$。平移和局部有限，支撑投影紧，且对角差被消去，故为链映射。它在余不变量上的逆为 $\beta\mapsto[\chi\pi^*\beta]$。覆盖的每个紧集只需有限张局部平凡化，所选提升在这些紧集上支撑适当。两种复合分别使用 $\sum_a a\chi=1$ 和

$$
[\chi\sum_a av]=[\sum_a(a^{-1}\chi)v]=[v].
$$

因此 $\Psi$ 为拟同构。对 $v=\sum_g v_g\otimes g$，在平凡化开集逐片换元，得

$$
\int_{X/S}\Psi(v)=\sum_g\int_{Y/S}v_g .
$$

因为群作用保纤维定向，$I$ 是双模链映射。上式即 $\tau_{\rm triv}I(v)$，两条路线在正长度均为零。紧基底上适当支撑即紧支撑，故由定理 3.1 左边就是取全局截面后的余单位。证毕。

<a id="circle"></a>

## 5　有残余场和高次类的算例

取 $Y=S\times\mathbb R$，$\Gamma=\mathbb Z$ 平移第二坐标，记生成元为 $u$。闭场空间是按 $n\in\mathbb Z$ 编号的 $S\times S^1$ 的不交并。写 $T\alpha(x)=\alpha(x-1)$。每个标签上都有正合列

$$
0\to E\xrightarrow{T-1}E\xrightarrow{\mathrm{Per}}
\Omega^{\bullet+1}(S\times S^1)\to0,\qquad
\mathrm{Per}(v)=\sum_{a\in\mathbb Z}T^av .
$$

第一箭头单射，因为紧支撑周期形式为零。若 $\mathrm{Per}(v)=0$，则 $w=-\sum_{a\ge0}T^av$ 满足 $(T-1)w=v$，两端尾项分别由紧支撑和周期和为零消失。满射由截断函数得到。

纤维紧支撑 Poincaré 引理给 $E\to R$ 为拟同构，故此例 $P\to A$ 也是拟同构。特别取 $S=*$，便有

$$
HH_j(k[u^{\pm1}])\cong
\bigoplus_{n\in\mathbb Z} H^{1-j}(S^1;k).
$$

每个扇区在 $j=0,1$ 各有一维。圆周上的积分只取一次形式，其余的零次形式给出真实的 $HH_1$。这说明丢掉标量振幅测不出的部分，会丢掉闭合对象的同调。

**实际残余参数。** 取非平凡紧基底，如 $S=S^1$。令 $\varphi$ 为积分一的紧支撑函数，$b_n$ 是光滑基底函数且仅有限项非零。输入 $v_n=b_n(s)\varphi(x)\,dx$，输出 $\sum_n b_n(s)$。若 $b_n$ 随 $s$ 改变，该输入一般不闭；链映射把 $db_n\wedge\varphi\,dx$ 送到 $db_n$。若要闭态，可改用 $b_n(s)\,ds\wedge\varphi(x)\,dx$，输出为 $\sum_n b_n(s)\,ds$。

## 6　如何检验别的物理切口

若有独立构造的开链复形 $P$、双模结构及闭合前的线性积分 $L:P\to R$，令 $i:P\to H=\mathbb{HH}_R(A;P)$ 为长度零包含，$Q=\operatorname{cofib}(i)$。则有判据

$
\boxed{
L\text{ 能延拓为 }H\to R
\quad\Longleftrightarrow\quad
[L\circ\partial]=0\in\operatorname{Hom}_{D(R)}(Q[-1],R),
}
$

其中 $\partial:Q[-1]\to P$ 是纤维序列的首箭头。对该序列施 $\mathbf R\operatorname{Hom}_R(-,R)$ 并取零次上同调，正合性即给出结论。指定一个延拓后，全部带相容同伦的延拓空间是 $\operatorname{Map}(Q,R)$ 的平移。即使延拓存在，它也只给出一个迹泛函。若另有闭场复形 $E_X$ 和比较 $H\to E_X$，还须检验其余纤维为零，才能恢复整个闭合对象。定理 3.3 同时验证了这两件事。

## 7　两条不能删掉的假设

**一，Ward 闭性不强制切口平衡。** 仍取 $S=*$，用非阿贝尔有限群 $\Gamma=S_3$ 在 $Y=\Gamma$ 上左平移。给定权重 $w_g$，令 $L(v\otimes g)=w_g\sum_{y\in Y}v(y)$。零维 BV 微分为零，所有 $L$ 均闭。但长度一的 Hochschild 边界要求 $L(av\otimes aga^{-1})=L(v\otimes g)$。取总和为一的 $v$ 即知，下降当且仅当 $w$ 是类函数。给 $(12)$ 和 $(23)$ 不同权重则无解，连链同伦也不能修复零次同调上的矛盾。故无切口相容性时，无条件的迹分解命题为假。

**二，形式参数不可逆时，不能把 $\hbar\Delta$ 与 $\Delta$ 互换。** 在实直线的小区间取 $\hbar d$ 的两项形式复形，系数 $k[[\hbar]]$。解原函数可逐阶进行，故其零次 BV 上同调层为 $\Omega^1[[\hbar]]/\hbar\Omega^1[[\hbar]]$，非零且被 $\hbar$ 杀死；普通对偶化复形只在 $-1$ 次有上同调。积分仍为链映射，但第 2 节的对偶化识别失效。若 $\hbar$ 可逆，第 $q$ 次形式乘 $\hbar^{-q}$ 可将 $\hbar d$ 化为 $d$，为保持顶次归一化改乘 $\hbar^{n-q}$。规范同伦算子相应需除以 $\hbar$。这不排除非零经典微分带来的收缩，如[多项式高斯模型 §5](../notes/derived-stack-bv-trace.md)。

**还有哪一步保留？** 在第 4 节把微分同时换成 $\hbar d$，基底也改为 $(\Omega^\bullet(S)[\hbar],\hbar d)$。对多项式系数扩标，群链的逐行投射性、周期化、积分等式仍然成立，因为证明无需除以 $\hbar$。改成形式幂级数时，在每个 $k[\hbar]/(\hbar^N)$ 上用相同证明，然后在相容截断塔中取导出逆极限，得到完成版本。此处并不声称普通未完成的 Hochschild 链与逆极限交换。因此**带系数的切口比较可以保留，而同一个复形的普通 Verdier 解释已经失效**。

**边界。** 任意导出叠上的 Pro 余表示、连续场重整化、非自由稳定子、真正的引力 BFV 边界代数均不能从上述证明自动得到。未经另证也没有圆周旋转等变性。这里证明的是有限维奇余切模型的对偶性，以及指定切口模型的相对迹比较。

## 文献与复核

- [Khudaverdian，Laplacians in Odd Symplectic Geometry](https://arxiv.org/abs/math/0212354)，§3，半密度与奇辛算子。
- [Cattaneo–Mnev–Reshetikhin](https://arxiv.org/pdf/1507.01221)，定理 2.9、推论 2.12，BV 推前及规范同伦。
- [Arapura，Verdier 双重性定理 1.2](https://www.math.purdue.edu/~arapura/preprints/duality.pdf) 及 [Mathew，§5](https://www.math.uchicago.edu/~amathew/verd.pdf)，层论伴随与定向线。
- [Huebschmann，Lie–Rinehart 与 BV](https://arxiv.org/abs/dg-ga/9704005)，及[本仓库的符号约定](../notes/bv-hochschild-comparison.md)。
- [有限检验](../tests/test_relative_bv_trace.py)核对符号、换标架、周期化、切口权重与形式挠元，不替代以上证明。

---

上篇 [2 · 从主方程到取值障碍](02-quantization.md)　｜　下篇 [4 · 反射正性怎样产生物理态](04-positivity.md)
