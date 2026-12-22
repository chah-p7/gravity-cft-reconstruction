# BV 量子化的两种迹

**从移位辛导出叠到带系数的万有迹、相对积分与惯性扇区**

研究笔记 · 2026 年 12 月 22 日

## 先读结论

取一个量子化后的场叠 $X$。切开一条闭线，边界一端能插入函数，另一端能插入作用在半密度上的微分算子。移动切口要求两端作用平衡。下面证明，在这组切口数据下，**把切口重新闭合恰好得到 BV 半密度复形**。要沿 $p:X\to S$ 积掉场，还要选从这一复形到基底的取值。取值可以是留给下一次积分的态。

| 问题 | 已证明的范围 | 精确结论 |
|---|---|---|
| 量子 BV 复形是否有迹的泛性质 | §1–2，带定向、正合的 $(-1)$-移位辛导出 DM 叠，使用 Pridham 的量子化 | 带系数 Hochschild 链在每个形式阶等价于 BV 复形，并表示相干平衡取值 |
| 如何积分 | §3，具有支撑推前和右伴随的层范畴 | 所有积分由右微分算子模之间的态射分类，振幅由余单位计算 |
| 是否能独立构造一个几何积分 | §4–5，光滑真 DM 叠与光滑真相对族，另含临界支撑为真的开放模型 | 从最高次 Serre 迹得到完美配对和伴随，保留不可逆的 $\hbar$ |
| 换临界图时保留了什么 | §6，正交二次稳定化与一类保势同伦 | 逐阶 Gaussian 消元，行列式定向线，整系数链同伦 |
| 能否去掉系数 | §7–8，满足叠上 HKR 定理的 Landau–Ginzburg 模型 | 全部惯性扇区给出矩阵分解范畴的循环迹，改变有限群的推前可在混合复形上算出 |

[此前的相对迹证明](https://github.com/chah-p7/gravity-cft-reconstruction/blob/6310f48beba54223caaaa36ae5086798ff20fb3f/proofs/03-relative-trace.md)从实流形上的奇余切丛出发。这里同时改变了两项输入。场空间允许有导出方向与稳定子，量子参数也保留到每一阶。以下结果是证明与已知定理的组合，不主张文献中已有的量子化、对偶或 HKR 定理为原创。

**阅读路线。** 关心导出几何可先读 §1–3。关心实际积分可先读 §4–6。要看普通 BV 究竟漏了哪一项，可直接读 §7、§8.1 和 §8.3 的四次势。

## 1　把场、切口和量子微分分别给出

取 $k=\mathbb C$，用上链分次，$C[1]^i=C^{i+1}$。记

$$
R_n=k[\hbar]/(\hbar^{n+1}),\qquad R=k[[\hbar]],\qquad |\hbar|=0.
$$

形式对象由相容的导出约化塔给出，带帽的张量、Hochschild 链和 Hom 在各阶作导出运算再取同伦逆极限。下文所有 Hochschild 对象默认是**链**。$\mathbb U$ 表示万有迹，$\mathbb T$ 留给切复形。$\operatorname{Map}$ 取映射空间，故保留同伦。

设 $X$ 是局部有限表示的导出 Deligne–Mumford 叠，带正合的 $(-1)$-移位辛结构。这里的正合性指附带所用的 exact symplectic 数据。取定向

$$
L^{\otimes 2}\simeq K_X,\qquad K_X=\det\mathbb L_X .
$$

未选定向时，应保留平方根 gerbe 上的 $\mu_2$ 扭曲。我们在小 étale 站点上工作，以半自由的局部 dg 模型计算导出微分算子。$\mathscr D_X$ 取 [Pridham，§4](https://arxiv.org/abs/2511.07602) 的微分算子代数。特别地，$\mathscr D_X$ 在这里作用于含有经典微分的 $\mathcal O_X$，不能直接替换成约化空间的普通微分算子。

**采用的存在性定理。** Pridham 引理 4.25、推论 4.26–4.27 给出了上述情形的自对偶量子化及其右微分算子模。用定向消去扭曲后，局部可写成

$$
\begin{aligned}
\mathcal B_n&=(L\otimes R_n,\ d_L+\Delta_{\hbar}),\\
\Delta_{\hbar}&=\sum_{j=1}^n\hbar^j\Delta_{j+1},
\qquad \operatorname{ord}\Delta_{j+1}\le j+1,\qquad
(d_L+\Delta_{\hbar})^2=0 .
\end{aligned}
$$

$\Delta_{\hbar}$ 的次数为 $1$。经典 BRST 或 Koszul 微分已计入 $d_L$。这是半密度上的量子复形。若要获得函数上的乘法和由二阶偏差产生的括号，还要说明怎样处理半密度线及算子阶数过滤。

令 $D_n=\mathscr D_X\otimes R_n$，$A_n=\mathcal O_X\otimes R_n$ 为左 $D_n$ 模。给出另一端的右模

$$
E_n=\big(\operatorname{Diff}(\mathcal O_X,L)\otimes R_n,\ 
\partial_E P=(d_L+\Delta_{\hbar})P-(-1)^{|P|}P d_{\mathcal O_X}\big).
$$

右作用是算子的预合成。由主方程有 $\partial_E^2=0$。展开复合即可得
$\partial_E(Pu)=(\partial_E P)u+(-1)^{|P|}P\,\partial_Du$。因此 $E_n$ 是右 dg 模，哪怕 $d_L+\Delta_{\hbar}$ 不是函数乘法的导子。这正是把作用量放到切口一端的理由。

## 2　定理 A　导出场叠上的万有迹

用外张量作双模 $P_n=A_n\otimes^{\mathbf L}_{R_n}E_n$，左作用在第一因子，右作用在第二因子。令

$$
\mathbb U_n=\mathbb{HH}_{R_n}(D_n;P_n)
= P_n\otimes^{\mathbf L}_{D_n\otimes_{R_n}^{\mathbf L}D_n^{\mathrm{op}}}D_n .
$$

采用双模对应右包络代数模的标准交换约定。这里是站点上的层化运算。存在自然等价

$$
\boxed{\quad
\mathbb U_n\simeq E_n\otimes^{\mathbf L}_{D_n}A_n
\xrightarrow[\ \mathrm{ev}\ ]{\ \sim\ }\mathcal B_n,\qquad
P\otimes f\longmapsto P(f).
\quad} \tag{1}
$$

各阶相容，故 $\widehat{\mathbb U}\simeq\mathcal B_\hbar$。对任意 $R_n$-复形层 $V$，

$$
\operatorname{Map}(\mathcal B_n,V)
\simeq
\operatorname{Tot}_{q\ge0}\operatorname{Map}
\left(E_n\otimes_{R_n}^{\mathbf L}D_n^{\otimes_{R_n}^{\mathbf L}q}
\otimes_{R_n}^{\mathbf L}A_n,V\right). \tag{2}
$$

**证明。** 第一步，把长度 $q$ 的循环 bar 项中的 $A_n$ 移到末尾，使用 Koszul 交换符号。首尾面恰好变为 $E_n$ 的右作用和 $A_n$ 的左作用，中间的面为算子乘法，退化为插入单位。这给出两侧 bar 与循环 bar 的同构，做几何实现即得第一个等价。

第二步，求值严格平衡，因为 $(Pu)(f)=P(u f)$。微分满足

$$
(d_L+\Delta_\hbar)P(f)=(\partial_E P)(f)+(-1)^{|P|}P(d_{\mathcal O_X}f).
$$

故有从导出张量到独立定义的 BV 复形的自然映射。关键在于它是拟同构。模 $\hbar$ 后局部平凡化 dg 线 $L$，于是

$$
E_0\simeq L\otimes_{\mathcal O_X}\mathscr D_X,\qquad
E_0\otimes^{\mathbf L}_{\mathscr D_X}\mathcal O_X\simeq L.
$$

在一张平凡化图上，第二个映射就是正则右模与左模的求值。此识别对线丛换标架自然。

第三步，$E_n$ 是 $E_0$ 的相容导出形式变形，$A_n,D_n$ 是扩标，$\mathcal B_n$ 由逐阶微分扰动构成。更具体地，在局部 dg 模型中，$\hbar$ 的正次项严格提高有限过滤，关联分次的各层分别是经典对象；对 $\mathcal B_n$ 也可选有界的局部 Koszul 模型计算导出约化。导出张量与扩标相容，所以求值的锥 $C_n$ 满足 $C_n\otimes^{\mathbf L}_{R_n} k=0$。把 $R_n$ 以 $\hbar$ 的幂过滤，商全为 $k$，逐次取三角立即得 $C_n=0$。此处无须对无界 bar 复形假设谱序列收敛。

第四步，算子复合和求值对 étale 限制自然。用不同的局部量子化代表时，交织算子在 $E_n$ 上以后合成作用，在 $\mathcal B_n$ 上直接作用，两条路作用到 $P(f)$ 相同。该构造对参数化的交织及其同伦也成立，等价地可以对 Maurer–Cartan 单形逐一做求值。因而求值尊重同一套下降数据。最后把几何实现映到 $V$ 得到式 (2)。证毕。

式 (2) 的零阶项给出双线性取值，一阶项给出把算子从右移到左的同伦，高阶项给出这些移动之间的相容性。由此得到的是**固定切口数据后**的表示对象唯一性。取系数层为 $R_n$，通过包络代数上的张量–Hom 伴随，同一取值还给出 $\mathbf R\mathcal Hom_{R_n}(P_n,R_n)$ 为系数的 Hochschild 上同调类。这里是对偶系数，不能随意换成 $D_n$ 本身。没有声称物理公理唯一决定 $D_n$、$\Delta_\hbar$ 或一个数值振幅。

**全局解释。** 可取 $\mathbf R\Gamma(X,\mathbb U_n)\simeq\mathbf R\Gamma(X,\mathcal B_n)$。式 (1) 既没有交换全局截面与无限余极限，也不等于把局部代数换成 $\Gamma(X,D_n)$。第 7 节讨论另一种真正的全局范畴迹。

### 2.1　反向命题　哪些迹数据足以恢复 BV 算子

只知道一个等价类 $\mathbb U_n$ 会忘记切口。现在保留 $A_n,D_n$，并将右模的**底层分次模**标记为 $\operatorname{Diff}(\mathcal O_X,L)\otimes R_n$，固定其经典微分 $\partial_0$。在严格局部模型内，以下两类数据一一对应。

1. $L$ 上满足量子主方程的形式微分扰动 $\Delta_\hbar$，第 $j$ 阶为阶数至多 $j+1$ 的微分算子。
2. 标记右模上的 dg 微分 $\partial_E=\partial_0+\sum_{j\ge1}\hbar^j T_j$，其中 $T_j$ 对左乘函数的任意 $j+2$ 重分次交换子为零。

**证明。** 后合成给出分次代数同构

$$
\operatorname{Diff}(L,L)
\xrightarrow{\;\sim\;}
\underline{\operatorname{End}}_{\mathscr D_X^{\mathrm{op}}}
\big(\operatorname{Diff}(\mathcal O_X,L)\big).
$$

局部取 $L$ 的标架 $\ell$，令 $m_\ell(f)=f\ell$。右模由 $m_\ell$ 自由生成，故任意右线性 $T$ 由 $T(m_\ell)$ 唯一确定，所对应的算子为 $T(m_\ell)m_\ell^{-1}$。换标架时 $m_\ell$ 右合成一个可逆乘法算子，前后两个因子正好相消。这也证明了无标架的同构。

两个模微分的差是右线性的，故每个 $T_j$ 唯一来自后合成某个 $\Delta_{j+1}$。同构保持左乘函数及其交换子，因此迭代交换子条件恰为算子阶数条件。$\partial_E^2$ 是后合成 $(d_L+\Delta_\hbar)^2$，后合成表示忠实，所以两个平方零条件等价。带标记且与微分相容的换标架同样对应。证毕。

特别地，在标架中，首个二阶项的主符号由

$$
[[T_1,m_a],m_b]\quad\longleftrightarrow\quad
[[\Delta_2,m_a],m_b]
$$

恢复。右侧是零阶乘法算子，取其系数并乘约定符号 $(-1)^{|a|}$ 即得相应的奇括号。指定它等于原移位辛结构的逆双向量，并按需要加入自对偶与形式联络条件，才能选出相应的几何量子化。这一逆向论证在有标记的切口上成立，没有从数值配分函数恢复全部场论的结论。

## 3　定理 B　积分的相对泛性质

固定截断阶 $n$。令 $p:X\to S$ 在所用 $R_n$-线性层范畴中具有带支撑推前 $Rp_!$ 及右伴随 $p^!$，且该范畴包含上述对象。一个具体选择是复解析模型上有限群商的等变层，底空间取有限维、局部紧的 Hausdorff 空间，先做带支撑推前再做有限群余不变量。这里的 $p^!$ 作用于系数层，不要求 BV 微分为 $\mathcal O_X$-线性。

对右 $D_n$ 模 $E$ 和基底上的复形 $V$，构造

$$
\begin{aligned}
\mathcal I_p(E)&=Rp_!(E\otimes^{\mathbf L}_{D_n} A_n),\\
\mathcal W_p(V)&=\mathbf R\mathcal Hom_{R_n}(A_n,p^!V).
\end{aligned}
$$

第二行以预合成带右 $D_n$ 作用。则 $\mathcal I_p\dashv\mathcal W_p$，特别有

$$
\boxed{\quad
\operatorname{Map}_S(Rp_!\mathcal B_n,V)
\simeq\operatorname{Map}_{D_n^{\mathrm{op}}}
(E_n,\mathcal W_p(V)).
\quad} \tag{3}
$$

**证明。** 先用 $Rp_!\dashv p^!$ 把左侧改写为 $\operatorname{Map}_X(E_n\otimes^{\mathbf L}_{D_n}A_n,p^!V)$，随后用张量–Hom 伴随。对一般 $E$ 做同样计算就是所述伴随。给定右模态射 $\lambda:E_n\to\mathcal W_p(V)$，对应的积分为

$$
Rp_!\mathcal B_n
\xrightarrow{\mathcal I_p(\lambda)}
Rp_!(\mathcal W_p(V)\otimes^{\mathbf L}_{D_n}A_n)
\xrightarrow{Rp_!\mathrm{ev}}
Rp_!p^!V\xrightarrow{\varepsilon_p}V . \tag{4}
$$

后两箭头合成是 $\mathcal I_p\dashv\mathcal W_p$ 的余单位。所有相对积分都由这个公式给出。当 $X\xrightarrow p S\xrightarrow q T$ 可复合且带支撑推前相容时，两个态射 $\mathcal B_X\to p^!\mathcal B_S$ 和 $\mathcal B_S\to q^!V$ 复合为 $\mathcal B_X\to (qp)^!V$。取伴随像得到先积 $p$ 再积 $q$ 的公式，这正是两次余单位的复合。证毕。

这里的分类含有一个物理限制。若只给出主方程，并未指定 $\lambda$，就只得到了可积分的对象和积分空间。给定切口插入 $P,f$ 时，$\lambda(Pu)(f)=\lambda(P)(u f)$ 是 Ward 关系的算子形式。它将来自每个算子的关系及其相干同伦同时纳入。取形式极限时对各阶相容的取值使用式 (3)，不交换任意 $Rp_!$ 与无限逆极限。

## 4　从作用量直接计算万有迹

以下回到代数几何。令 $p:Y\to S$ 光滑，相对纯维数 $d$。先取 $S$ 为概形、$Y$ 为光滑相对 DM 叠。写 $\omega=\Omega^d_{Y/S}$，$\mathrm d=\mathrm d_{Y/S}$。为简洁省去各阶扩标，基环层是 $R_{S,n}=\mathcal O_S\otimes R_n$，在 $Y$ 上用其逆像。

给定相对闭一形式 $\alpha$，可取 $\alpha=-\mathrm dW$。取

$$
\mathcal B_\alpha^{-j}=\omega\otimes\Lambda^j T_{Y/S}\otimes R_n,\qquad
Q_\alpha=\sum_i(\hbar\partial_{x_i}+\alpha_i)\partial_{\xi_i},
\qquad |\xi_i|=-1.
$$

局部表达用坐标体积元和左奇导数。定义收缩

$$
F(\mu\,\xi_{i_1}\cdots\xi_{i_j})=
\iota_{\partial_{i_1}}\cdots\iota_{\partial_{i_j}}\mu .
$$

由 $\mathrm dx_i\wedge\iota_j+\iota_j(\mathrm dx_i\wedge-)=\delta_{ij}$，直接得到

$$
F Q_\alpha=(\hbar\mathrm d+\alpha\wedge)F,\qquad
(\hbar\mathrm d+\alpha\wedge)^2=\hbar\,\mathrm d\alpha\wedge=0.
$$

右侧形式次数 $q$ 暂放在 $q-d$ 次，不改微分。若用标准移位 $[d]$ 的微分，则在源的 $-j$ 次把 $F$ 乘 $(-1)^{dj}$。这是坐标无关的定义。取 $\alpha=-\mathrm dW$ 并模 $\hbar$，去掉顶形式线后恰为 $\mathrm dW$ 的 Koszul 复形，计算导出临界轨迹的函数，负号由反场取负消去。此处允许临界轨迹奇异。

**命题 C。** 令 $\mathcal D_\hbar$ 为相对微分算子的 Rees 代数先构造后约化模 $\hbar^{n+1}$。其生成元 $e_v$ 及关系为

$$
e_{fv}=f e_v,\qquad [e_v,f]=\hbar v(f),\qquad
[e_v,e_w]=\hbar e_{[v,w]} .
$$

取左模 $M_\alpha$ 为平凡线，$e_v$ 作用为 $\hbar v+\alpha(v)$，取右模 $\omega$ 的作用为 $\mu e_v=-\hbar\mathcal L_v\mu$。则

$$
\mathbb{HH}_{p^{-1}R_{S,n}}
(\mathcal D_\hbar; M_\alpha\otimes_{p^{-1}R_{S,n}}^{\mathbf L}\omega)
\simeq\omega\otimes_{\mathcal D_\hbar}^{\mathbf L}M_\alpha
\simeq\mathcal B_\alpha . \tag{5}
$$

**证明。** 闭性正是左作用满足括号关系的条件。右作用满足函数关系是因为 $\mathcal L_{fv}\mu=f\mathcal L_v\mu+v(f)\mu$。第一个等价由式 (1) 的 bar 旋转给出。用左 Spencer 复形分解 $M_\alpha$，第 $-j$ 项为

$$
\mathcal D_\hbar\otimes_{\mathcal O_Y[\hbar]/(\hbar^{n+1})}
(\Lambda^j T_{Y/S}\otimes M_\alpha).
$$

微分逐个取出 $v_i$，以符号 $(-1)^{i-1}$ 对应 $P e_{v_i}\otimes m-P\otimes\nabla_{v_i}m$，并加上符号 $(-1)^{i+j}$ 的 $\hbar[v_i,v_j]$ 放到余下外积最前的项。以算子阶数加外次数过滤，关联分次是多项式符号代数对零截面的 Koszul 分解。在坐标中有序单项式构成基，所以截断 $\hbar$ 也保持此分解。特别是 $e_v$ 模 $\hbar$ 是符号变量，不能先将它作为零算子再取代数。

与 $\omega$ 张量后，在可交换坐标标架中微分为 $-Q_\alpha$。在 $-j$ 次乘 $(-1)^j$ 即得式 (5)。Spencer 复形、顶形式和收缩均随 étale 限制相容，局部证明遂在叠上成立。证毕。

同一证明对任意带平坦 $\hbar$-联络的向量丛 $M$ 成立，右端用 $\mathrm{DR}_\hbar(M)[d]$。式 (1) 在导出场叠内部使用普通 dg 微分算子及其形式变形，式 (5) 在光滑环境空间使用 Rees 代数。两者为不同切口模型。若选定量子化在临界图上由上述 $Q_{-\mathrm dW}$ 给出，两条路在 BV 复形处会合。单凭复形的同构，不能推出两个算子代数的 Morita 等价或带有全部结构的量子化唯一性。

## 5　定理 D　由 Serre 迹构造相对积分

### 5.1　适用的几何

下述三种情形分别给出真正的积分。稳定子允许非平凡。

1. $Y$ 为任意光滑、纯 $d$ 维的真 DM 叠，底为 $\operatorname{Spec}\mathbb C$。不要求全局商表示。
2. $f:U\to S$ 为光滑真态射，纤维非空且纯 $d$ 维，$S$ 为光滑有限型概形。允许 $Y=[U/H]\to S$，其中 $H$ 为在 $S$ 上作用的有限群。
3. 对同样的光滑真 $f:U\to S$，取光滑仿射代数群 $G$ 的等变族，得到 $[U/G]\to[S/G]$。这里积分只沿相对方向进行。例如 $[U/G]\to BG$ 允许正维稳定子，保留基底上的规范对称性。

令 $\mathbf1$ 表示平凡 $\hbar$-联络 $(\mathcal O,\hbar\mathrm d)$，记

$$
K(M)=Rp_*\mathrm{DR}_\hbar(M),\qquad
\mathbf U(M)=K(M)[d],\qquad
p^{\mathrm{BV}}_!M=K(M)[2d].
$$

在情形 3 这些记号表示在基底图册上作相对构造再下降。记 $R_S$ 为该阶的基环层。设 $M$ 是带平坦 $\hbar$-联络的向量丛，$M^\vee$ 取对偶联络。则有几何迹和完美配对

$$
\begin{aligned}
t_p &: K(\mathbf1)\longrightarrow R_S[-2d],\\
K(M)\otimes^{\mathbf L}_{R_S} K(M^\vee)
&\xrightarrow{\ \wedge,\mathrm{ev}\ } K(\mathbf1)
  \xrightarrow{\ t_p\ } R_S[-2d],\\
\mathbf U(M)^\vee&\simeq \mathbf U(M^\vee).
\end{aligned} \tag{6}
$$

特别地，$M_\alpha^\vee=M_{-\alpha}$。非零势一般需要配对一个对偶态才有标量。未移位形式复形的积分次数是 $-2d$，所以 $\mathbf U(\mathbf1)\to R_S[-d]$。这与实流形上普通顶次形式的次数有别。

### 5.2　独立构造与非退化性证明

从形式次数的有限递降过滤出发。对于 $\mathbf1$，谱序列最高角为 $R^dp_*\omega\otimes R_n$。唯一可能打入它的箭头是 $\hbar R^dp_*\mathrm d$，源为 $(d-1,d)$。情形 1 由 [Satriano 推论 1.7](https://math.uwaterloo.ca/~msatrian/papers/deRham-tame.pdf) 的 Hodge–de Rham 退化，此箭头为零。相对概形情形由 [Stacks Project，50.24.3–4](https://stacks.math.columbia.edu/tag/0G8F) 得到相同结论。取最高次截断再作 Serre 迹便得 $t_p$。此构造用的是原有的最高次积分，不使用式 (5)。

对 $M$，过滤的第 $j$ 个分次为 $Rp_*(\Omega^j\otimes M)[-j]$，其中各项视为该阶系数上的向量丛。各阶为完美复形。对偶联络保证楔积求值为链映射。两因子的过滤指标之和大于 $d$ 时楔积为零，故配对诱导的态射尊重互补对偶过滤。第 $j$ 个分次与第 $d-j$ 个分次之间的配对是

$$
Rp_*(\Omega^j\otimes M)\otimes^{\mathbf L}
Rp_*(\Omega^{d-j}\otimes M^\vee)
\longrightarrow Rp_*\omega\xrightarrow{\operatorname{Tr}} R_S[-d].
$$

这是完美 Serre 配对。绝对 DM 情形使用 [Nironi 定理 2.22](https://arxiv.org/pdf/0811.1955)，即对偶化复形是 $\omega[d]$。这里可先对从原空间扩标的向量丛作证明；一般截断阶向量丛的结论也由模 $\hbar$ 约化得到，因为完美直接像与导出基变换相容，且有限幂零过滤检测等价。逐层取有限过滤的三角得式 (6)，无须扭曲复形的 Hodge 谱序列退化。

对情形 2，取 $H$ 不变量是由平均算子给出的直和项。若一个不变向量与所有不变向量配对为零，将任意测试向量平均即知它与所有向量的配对都为零。同一论证以平均幂等元和对偶幂等元作用于完美复形。取满足有限 étale 转移公式的归一化

$$
t_{[U/H]}(\eta)=\frac{1}{|H|}\,t_U(\eta|_U).
$$

两张有限商图册可用它们在叠上的纤维积共同细化，两个投影为有限 étale，次数分别为另一图册的群阶。拉回后再取迹乘以该次数，故归一化一致。例如 $\int_{BH}1=1/|H|$。

对情形 3，用 $S\to[S/G]$ 的 Čech 图。第 $m$ 层族是 $U\times G^m\to S\times G^m$。相对微分只沿 $U/S$，楔积、相对形式、完美直接像及 Serre 迹均与此处的基变换相容。于是前述映射逐层相容，沿该图下降。等价性可在图册上检测。此处没有对正维 $G$ 做计数平均，也没有把 $BG\to *$ 当作光滑真概形态射。

### 5.3　为什么积分真的是余单位

在相对 $\mathcal D_\hbar$ 左模的导出范畴里，取由上述平坦 $\hbar$-联络向量丛经有限锥、移位与直和因子生成的满子范畴 $\mathcal C_p$。对 $V\in\operatorname{Perf}(R_S)$ 置 $p_{\mathrm{BV}}^!V=\mathbf1\otimes_{p^{-1}R_S}^{\mathbf L}p^{-1}V$。若基底不仿射，$\mathcal C_p$ 亦按基底局部取上述条件。则

$$
\boxed{
\operatorname{Map}_{R_S}(p^{\mathrm{BV}}_! M,V)
\simeq
\operatorname{Map}_{\mathcal C_p}(M,p_{\mathrm{BV}}^!V),
\qquad \varepsilon_{R_S}=t_p[2d].
} \tag{7}
$$

**证明。** 从右到左的变换由先施 $p^{\mathrm{BV}}_!$、再施投影公式和 $t_p[2d]\otimes 1_V$ 给出。用 Spencer 分解计算从 $M$ 到 $\mathbf1$ 的相对导出 Hom，得到 $K(M^\vee)$。更明确地，将第 $-j$ 项映到 $\mathbf1$ 就得到 $\Omega^j\otimes M^\vee$，其微分是对偶联络。外代数对角把一列向量场拆成两条子列，对所有保序拆法取带符号和；此时 Hom 的复合成为形式楔积和系数求值。因此上述变换在向量丛上是

$$
K(M^\vee)\otimes V\ \longrightarrow\
\mathbf R\mathcal Hom_{R_S}\big(K(M)[2d],V\big).
$$

由式 (6) 它是等价。取基底全局映射空间，并对锥、移位和直和因子封闭就得整个 $\mathcal C_p$ 的伴随。令 $M=\mathbf1,V=R_S$，恒等态射对应的正是 $t_p[2d]$。证毕。

这里的 $p^{\mathrm{BV}}_!$ 是在指定联络范畴内用相对 de Rham 复形实现的函子。式 (7) 独立证明了伴随，不要求它与第 3 节的层论支撑推前在所有输入上相同。

### 5.4　非真场空间与真临界支撑

设 $Y$ 是光滑真 DM 叠 $\bar Y$ 的开子叠，$W$ 只需在 $Y$ 上正则，$Z=V(\mathrm dW)$ 在 $\bar Y$ 中闭且为真。则即使 $Y$ 不真，也有

$$
K(M_{-\mathrm dW})^\vee\simeq K(M_{\mathrm dW})[2d]. \tag{8}
$$

**证明。** 在 $Y\setminus Z$ 上，模 $\hbar$ 的 Koszul 复形由满足 $\mathrm dW(v)=1$ 的局部向量场收缩。按有限过滤提升可知每一截断阶的限制都无上同调。因此忘支撑映射 $R\Gamma_Z\mathrm{DR}_\hbar(M_{\pm\mathrm dW})\to K(M_{\pm\mathrm dW})$ 为等价。将一因子提升为带支撑截面，取楔积，扭曲消去，得到

$$
R\Gamma_Z(Y,\mathrm{DR}_\hbar(\mathbf1))
\simeq R\Gamma_Z(\bar Y,\mathrm{DR}_\hbar(\mathbf1))
\longrightarrow K_{\bar Y}(\mathbf1)
\xrightarrow{t_{\bar Y}}R_n[-2d].
$$

第一步是支撑切除。整个过程中无需把 $W$ 延拓到紧化的边界。

模 $\hbar$ 后两个 Koszul 复形互为到 $\omega[d]$ 的对偶再作相应移位。在 $\bar Y$ 上可将它们与 $\bar Y\setminus Z$ 上的零复形粘合为完美复形，因为交集上它们已无上同调。所得配对正是 $\bar Y$ 上的 Serre 配对。各截断阶的全局复形与模 $\hbar$ 基变换相容，可由有限仿射覆盖的 Čech 计算，或用形式度过滤逐项对准凝聚向量丛作基变换。在 DM 情形用特征零有限稳定子下的精确粗空间推前和有限上同调维数。全局复形导出模 $\hbar$ 有界且有限维，故在局部 Artin 环 $R_n$ 上完美。具体地，幂零过滤先给出有界有限上同调，再用最小自由分解模极大理想有界推出分解有限。最后对配对诱导态射的锥用第 2 节的幂零论证，即得式 (8)。取相容完美塔得形式版本。证毕。

式 (8) 给出有支撑的双线性振幅。它本身不为非紧场空间选定唯一的单边积分轮廓，也没有将式 (7) 的整个范畴搬到非真情形。

**检验不可逆的参数。** 在椭圆曲线 $C$ 上取无零点微分 $\eta$ 和 $\alpha=\hbar\eta$。形式度谱序列的两行都是 $R\xrightarrow{\hbar}R$，因为 $\mathrm d$ 在这两行的上同调上为零，而 $\eta$ 给出 $\mathcal O_C\simeq\Omega_C^1$。没有高阶微分，故在形式极限

$$
H^0K(M_\alpha)=0,\qquad H^1K(M_\alpha)\simeq H^2K(M_\alpha)\simeq R/(\hbar).
$$

若只作普通线性对偶，两项都消失；导出对偶有 $\operatorname{Ext}^1_R(R/(\hbar),R)=R/(\hbar)$，正好恢复式 (6) 所需的两项。

## 6　换图测试　消去二次场与保势同伦

### 6.1　定理 E　正交向量丛上的形式 Gaussian 积分

设 $\pi:V\to Y$ 是秩 $r$ 的向量丛，带非退化对称型 $q$。写 $\widetilde W=\pi^*W+q(y,y)/2$，记 $\mathfrak o_q$ 为正交标架行列式给出的符号局部系统。采用第 4 节把形式次数 $a$ 放在 $a-\dim Y$ 次的约定，并用 $\mathcal B(Y,W)$ 表示 $\alpha=-\mathrm dW$ 的复形。则有相容于每个形式阶的等价

$$
\boxed{
R\pi_*\mathcal B(V,\widetilde W)
\simeq \mathcal B(Y,W)\otimes\mathfrak o_q .
} \tag{9}
$$

**证明。** étale 局部取正交标架，令 $q(y,y)=\sum y_i^2$。先投影到含全部竖直微分的项，水平微分放在左边。其余项映为零。对该项定义

$$
a(x,y)\wedge \mathrm dy_1\wedge\cdots\wedge\mathrm dy_r
\ \longmapsto\
\left.\exp\left(\frac{\hbar}{2}\sum_i\partial_{y_i}^2\right)a(x,y)\right|_{y=0}
\otimes \mathrm{vol}_q .
$$

$\mathrm{vol}_q$ 表示本标架中的符号线生成元。记右侧的系数运算为 $G$。由 $[\sum_i\partial_{y_i}^2,y_j]=2\partial_{y_j}$ 得

$$
G(y_j a)=\hbar G(\partial_{y_j}a).
$$

故来自竖直次数 $r-1$ 的所有边界被杀掉。顶竖直次数上的水平微分与 $G$ 交换，因而上式给出链映射。换正交标架时 $\mathrm dy$ 的附加水平项不能贡献顶竖直次数，Laplacian 保持不变，体积元仅变换一个行列式符号。这证明了下降。

投影为仿射，逐项直接像可计算所需导出直接像。模 $\hbar$ 时竖直部分为正则列 $(y_1,\dots,y_r)$ 的 Koszul 复形，仅在顶形式处存活，映射正是限制到零截面。总维数移位抵消了这 $r$ 次差。幂零过滤遂给出各阶等价。对正交直和，两个 Laplacian 交换，指数分解，按固定次序迭代消元得到相同映射及行列式线的张量积。证毕。

这也是相对积分的一个显式代表。改成余维一的坐标时，$G(1)=1$，$G(y^{2m+1})=0$，$G(y^{2m})=(2m-1)!!\hbar^m$。递推由 Ward 关系唯一决定，不涉及选择 $\sqrt{\hbar}$。

**定向线不能省。** 取 $Y=B\mu_2$，$V$ 为符号表示的直线丛，$W=0$。加上 $y^2/2$ 后，导出临界轨迹仍是 $B\mu_2$。然而消元留下符号表示，取不变量得零，而原平凡线的不变量是 $R$。这两个临界描述若要给出同一个有定向的理论，就必须连同定向一起比较。

### 6.2　保势同伦为何有时无需除以 $\hbar$

取 $D=\hbar\mathrm d-\mathrm dW\wedge$。设代数同伦 $\phi_t$ 保持 $W$，生成向量场为 $v_t$，且有随 $t$ 代数变化的双向量 $\beta_t$ 满足

$$
v_t=\iota_{\mathrm dW}\beta_t .
$$

这要求向量场在临界 Koszul 复形中已经是边界。约定 $\iota_{a\wedge b}=\iota_b\iota_a$，括号为分次交换子。则

$$
[D,\iota_{\beta_t}]=\hbar[\mathrm d,\iota_{\beta_t}]+\iota_{v_t},
\qquad
[D,-[\mathrm d,\iota_{\beta_t}]]=\mathcal L_{v_t}.
$$

第一个等式在可分解双向量上直接展开；第二个等式用 $[D,\mathrm d]=0$、$\mathrm d^2=0$ 与 Cartan 公式。于是

$$
H=-\int_0^1\phi_t^*[\mathrm d,\iota_{\beta_t}]\,\mathrm dt,\qquad
DH+HD=\phi_1^*-\phi_0^* .
$$

对多项式参数逐项积分即可。例子是 $W=x^2/2$，$\phi_t(x,y)=(x,y+tx)$，$\beta=\partial_x\wedge\partial_y$。仅用一般的保势条件，Cartan 公式先给出的是 $[D,\iota_v]=\hbar\mathcal L_v$，无法直接约去 $\hbar$。这里额外的 Koszul 原像正好补上了这一步。

式 (9) 和上述同伦处理了两类具体换图。对于任意 Darboux 图间比较，还要检验所有高阶重叠上的相容性。参见 [Hennion–Holstein–Robalo I](https://arxiv.org/abs/2407.08471) 与 [II](https://arxiv.org/abs/2503.15198)。第 2 节的全局证明沿用已给出的量子化下降数据，没有借这两个局部计算推断一般换图已解决。

## 7　恒等函子的迹为什么需要惯性叠

先取有限群 $H$。在 $BH$ 上，普通切方向为零，取平凡系数的 BV 复形只有一个全局生成元。另一方面

$$
HH_0(\operatorname{Perf}(BH))
\simeq k[H]/[k[H],k[H]]\simeq
\bigoplus_{[g]\subset H} k .
$$

最后一步可直接验证。交换子在每个共轭类上的系数总和为零，而 $hgh^{-1}-g=[h,gh^{-1}]$ 生成同一类内部的全部差。故只要 $H$ 非平凡，无条件的“原场叠 BV 等于恒等函子迹”就已失败。

几何上应使用惯性叠 $IY$。在有限群商上

$$
I[U/H]\simeq\bigsqcup_{[g]}[U^g/C_H(g)] .
$$

它记录闭线的 holonomy。常值权重在 $BH$ 上积分为 $1/|H|$，在 $IBH$ 上则为
$\sum_{[g]}1/|C_H(g)|=1$。惯性叠在这里是经典惯性，微分形式另外编码 HKR 方向。

**定理 F（由叠上 HKR 推出）。** 设 $Y$ 为光滑、分离、有限型且具有分解性质的复 DM 叠，$W$ 是没有非零临界值的正则函数。按 [Choa–Kim–Sreedhar，定理 1.1](https://doi.org/10.1017/fms.2022.99) 取矩阵分解的 dg 范畴 $\mathcal F=\operatorname{MF}_{dg}(Y,W)$。对非零势使用 $\mathbb Z/2$ 分次。记 $J$ 遍历 $IY$ 的连通分支，$d_J=\dim J$，$W_J=W|_J$。则在逐分支撤销密度移位后，

$$
\boxed{
\bigoplus_J R\Gamma(J,\mathcal B(J,W_J))[-d_J]
\simeq CC^-(\mathcal F).
} \tag{10}
$$

这里 $CC^-$ 是导出完成的负循环链，$\hbar$ 作为偶变量。模 $\hbar$ 后得到 $HH(\mathcal F)$，即 dg 范畴的对角双模之迹。在整数分次的混合复形记号下，要配合 Connes 算子的次数采用标准循环参数分次，式 (10) 统一按奇偶分次阅读。

**证明。** 上引定理将 $(C_\bullet(\mathcal F),b,B)$ 识别为

$$
R\Gamma(IY,(\Omega_{IY}^{\bullet},-\mathrm dW_I\wedge,\mathrm d)).
$$

逐分支应用第 4 节的收缩，经典 BV 微分对应 $b$，二阶散度对应 Connes 算子 $B$。对每个截断阶施加 $b+\hbar B$，有限过滤保证混合复形的拟同构仍是拟同构。对该塔取导出逆极限即得式 (10)。证毕。

这给出了额外的结构信息。量子参数在此承担圆周等变参数的作用。取全体扇区才有完整的恒等函子迹；单个分支的收缩只给出该扇区。上述比较在混合复形层次进行，不能直接从中读出 Hochschild 上同调杯积或全部 BV 操作的同构。

**相对推前。** 对该文 §6 中满足条件的 proper LG 模型间的真态射 $f$，$W=f^*V$，正式出版版定理 6.10 在 Hochschild 同调上把 $HH(Rf_*)$ 对应到沿 $If$ 的积分，带有相对维数符号及源、靶的修正类之比。其修正类为

$$
\widetilde{\mathrm{td}}_Y=
\frac{\mathrm{td}(T_{IY})}
{\mathrm{ch}_{\mathrm{tw}}(\lambda_{-1}N_{IY/Y}^\vee)} .
$$

这里的条件包括商叠、真临界轨迹，并按文中的二周期情形要求势函数平坦。修正项表明从几何楔积迹到范畴推前需要比较归一化。引用的推前公式只在其同调层次使用。下面给出一类能在所有形式阶直接核对的推前。

## 8　两个能算到底的模型

### 8.1　相互作用与非自由作用同时出现

取 $Y=[\mathbb A^1/\mu_2]$，$x\mapsto-x$，$W=x^4/4$。这是非紧模型，临界轨迹是支撑于原点的三重零点取商。可取紧化 $[\mathbb P^1/\mu_2]$。恒等扇区的形式复形在取不变量前为

$$
k[x][[\hbar]]\xrightarrow{\ \hbar\partial_x-x^3\ } k[x][[\hbar]]\,\mathrm dx.
$$

模 $\hbar$ 算子单射，余核基为 $\mathrm dx,x\,\mathrm dx,x^2\,\mathrm dx$。将任一形式按 $\hbar$ 逐阶除以 $x^3$ 消去高次项，得到同样的三元自由基。若这三项的线性组合是边界，模 $\hbar$ 后三个系数和原像同时被迫为零，再逐阶重复，故无额外关系。商中的递推是

$$
[x^{m+3}\mathrm dx]=m\hbar[x^{m-1}\mathrm dx]\quad(m\ge 1),
\qquad[x^3\mathrm dx]=0 .
$$

$\mathrm dx$ 也随反射变号，故只剩 $x\,\mathrm dx$ 为不变量。在非恒等扇区，固定点为零，得到 $B\mu_2$ 上的常数生成元 $1$。按式 (10) 的形式奇偶度，完整负循环迹为一条奇线加一条偶线，均在 $R$ 上自由。这里可以看清两种迹的差别。式 (5) 在 $Y$ 上得到一项，式 (10) 还保留固定点那一项。

### 8.2　全 $\hbar$ 的有限群相对积分

设 $\mathcal F$ 是 $k$-线性、幂等完备的可加 dg 范畴，取其稳定版本。有限群 $H$ 在原模型上平凡作用，可把带标签的范畴写成 $\mathcal F_H=\mathcal F\otimes\operatorname{Perf}(BH)$。对群同态 $\varphi:H\to G$，沿 $BH\to BG$ 的推前是限制函子的右伴随 $\operatorname{Coind}_\varphi$，对 $\mathcal F$ 因子取恒等。

**命题 G。** 用特征标作扇区坐标，$CC^-(\mathcal F_H)$ 可写成取值于 $CC^-(\mathcal F)$ 的类函数复形。推前在导出范畴中由下式逐阶表示

$$
(\varphi_!a)(g)=\frac1{|H|}
\sum_{\substack{u\in G,\ h\in H\\ u^{-1}gu=\varphi(h)}}a(h). \tag{11}
$$

**证明。** 特征零有限群表示范畴半单，按不可约表示分块，$\mathcal F_H$ 是有限个 $\mathcal F$ 的直和。在混合链上，直和对应直和。这也可通过只取各块中生成元的满 dg 子范畴看出，跨块的 Hom 为零，不产生混合的闭链。取负循环完成仍保留有限直和。推前在这些坐标中是常系数矩阵，其 $\sigma,\rho$ 项为

$$
\dim\operatorname{Hom}_H(\operatorname{Res}_\varphi\sigma,\rho)
=\frac1{|H|}\sum_{h\in H}\chi_\sigma(\varphi(h)^{-1})\chi_\rho(h).
$$

有限个恒等函子的直和在混合链加性不变量上正是乘以上述重数。将基向量换成不可约特征标，利用列正交关系

$$
\sum_\sigma\chi_\sigma(g)\chi_\sigma(z^{-1})
=\#\{u\in G:u^{-1}gu=z\}
$$

立即得到式 (11)。整个矩阵与 $b,B$ 及 $\hbar$ 相容。证毕。

当 $G=1$ 时，

$$
\varphi_!a=\frac1{|H|}\sum_{h\in H}a(h)
=\sum_{[h]}\frac{a(h)}{|C_H(h)|}.
$$

这是惯性叠积分。仅支撑在恒等元的函数积分为 $a(1)/|H|$，常数 $1$ 的积分为 $1$。若再接 $\psi:G\to K$，限制函子复合，右伴随也复合，故 $(\psi\varphi)_!=\psi_!\varphi_!$。这在具有非平凡相互作用的 $\mathcal F$ 上同样成立。它验证了平凡群作用因子的全阶缝合，不能直接推广到任意移动场坐标的群作用。

### 8.3　定理 H　群实际作用在场上时的逐阶推前

令 $U$ 为光滑有限型复仿射概形，有限群 $G$ 保持势函数 $W$，满足定理 F 的条件。给定有限群同态 $\varphi:H\to G$，让 $H$ 通过 $\varphi$ 作用在同一 $U$ 上。考虑

$$
f_\varphi:[U/H]\longrightarrow[U/G].
$$

对每个 $g\in G$，置 $C_g=(\Omega^\bullet(U^g),-\mathrm dW_g\wedge,\mathrm d)$。用满足共轭相容性的族 $a=(a_h)_{h\in H}$ 表示源的扇区，$a_h$ 属于 $U^h$ 的混合复形。约定 $u_*$ 是由 $u^{-1}$ 诱导的拉回。则沿 $f_\varphi$ 的推前在这些坐标中为

$$
\boxed{
(T_\varphi a)_g=
\frac1{|H|}\sum_{\substack{u\in G,\ h\in H\\u^{-1}gu=\varphi(h)}}
u_* a_h .
} \tag{12}
$$

这是混合复形的映射。在定理 F 的特征值加权 HKR 坐标中，它与范畴推前诱导的映射在混合复形导出范畴中相等，因而适用于每个 $\hbar$ 截断和负循环完成。

**证明。**

**第一步，确定比较映射。** 条件 $u^{-1}gu=\varphi(h)$ 保证 $u:U^h\to U^g$ 是保势同构。故右侧逐项保持两个微分，并满足共轭相容性。关键是证明它确实计算推前。按 [Choa–Kim–Sreedhar，§4.7，命题 4.17 与定理 4.19](https://doi.org/10.1017/fms.2022.99)，投到 $g$ 分支时可以先限制到 $U^g$，按规范自同构的特征值 $\lambda$ 分解，忘掉群作用后将各特征函子在混合链上的映射乘以 $\lambda$ 再求和，最后作普通的扭曲 HKR。取规范自同构为稳定子在纤维上的作用。此处用的是分解后的混合映射，单纯把自同构插入 Hochschild 链一般不能与 $B$ 交换。普通仿射 HKR 对保势同构自然。

**第二步，子群包含。** 先设 $H\subset G$。有限指数时推前为余诱导，与诱导典范同构。限制到 $U^g$ 后，直和项按左陪集 $uH$ 标记，$g$ 置换这些项。考虑一条长度为 $m$ 的轨道，在其中一项上将 $g^m$ 按特征值 $\lambda$ 分解。对每个 $\zeta^m=\lambda$，这一轨道的 $\zeta$-特征对象在忘掉群作用后与原项的 $\lambda$-特征对象自然同构，投影到原项给出同构，逆映射由 $\sum_{i=0}^{m-1}\zeta^{-i}g^i$ 给出。因此该轨道对混合链映射的总权重为 $\sum_{\zeta^m=\lambda}\zeta$。当 $m>1$ 时它严格为零。这里相消的是自然同构函子诱导的映射，故结论对所有链类成立，并不限于 Chern 特征标。

只剩固定陪集。对这样的 $uH$，$h=u^{-1}gu\in H$，权重恰为 $u_*a_h$。把陪集求和改写为群元素求和，正好除以 $|H|$。

**第三步，满射。** 设 $\varphi$ 满射，核为 $N$。推前是取 $N$ 不变量。固定 $g$，选择提升 $h_0$。群 $L=\varphi^{-1}(\langle g\rangle)$ 在 $U^g$ 上逐点平凡。按 $L$ 的不可约表示 $\rho$ 把限制函子分块，在每个重数对象上用

$$
\operatorname{Tr}(g\mid\rho^N)
=\operatorname{Tr}\left(\rho(h_0)\frac1{|N|}\sum_{z\in N}\rho(z)\right)
=\frac1{|N|}\sum_{\varphi(h)=g}\chi_\rho(h).
$$

重数对象给出的混合链映射是同一个，故所求分支为 $|N|^{-1}\sum_{\varphi(h)=g}a_h$。按共轭相容性，这正是式 (12)。

**第四步，复合。** 对 $H\xrightarrow{\varphi}G\xrightarrow{\psi}K$，令各群在 $U$ 上的作用从 $K$ 拉回。展开两重求和，条件为 $v^{-1}kv=\psi(g)$ 与 $u^{-1}gu=\varphi(h)$。置 $w=v\psi(u)$，就有 $w^{-1}kw=\psi\varphi(h)$。固定 $w,h$ 后，每个 $u\in G$ 唯一决定 $v,g$，而运输复合均为 $w_*$。$|G|$ 个相同项抵消分母中的 $|G|$，故

$$
T_\psi T_\varphi=T_{\psi\varphi}.
$$

一般同态分解为满射及子群包含，至此证明完毕。

**回到四次势。** 对 $[\mathbb A^1/1]\to[\mathbb A^1/\mu_2]$，式 (12) 在恒等扇区给出 $a+s_*a$，在反射扇区给出零。于是 $\mathrm dx$ 和 $x^2\mathrm dx$ 消失，$x\mathrm dx$ 变为 $2x\mathrm dx$。这与 §8.1 的第二个生成元相容，那个固定点态无法从无扭曲覆盖的推前生成。


## 9　纲领中的位置

| 物理操作 | 本文的识别 | 尚须另证的部分 |
|---|---|---|
| 解量子主方程 | 式 (1) 中量子微分使算子端成为右 dg 模 | 从抽象物理公理重建该端点数据 |
| 移动切口，要求 Ward 相容 | 式 (2) 表示全部相干平衡取值 | 具体时空切割得到的 BFV 代数与这里切口的比较 |
| 积掉涨落，得到残余态 | 式 (3)–(4) 分类，式 (6)–(9) 给出几何实现 | 一般边界条件、无穷维重整化与积分轮廓 |
| 让闭线携带规范 holonomy | 式 (10) 的惯性分支与式 (11)–(12) 的相对权重 | 任意导出 Artin 叠上全阶、与几何推前相容的比较 |

**下一个可证伪的猜想。** 对具有真临界支撑、允许底空间发生变化的真 LG 映射，在选定相容的定向及 HKR 归一化后，能否把定理 F 的混合复形比较做成与推前相容的比较？具体应构造从源的惯性 BV 复形到靶的积分链映射 $T_f$，证明

$$
I_Y^- CC^-(Rf_*)\simeq T_f I_X^- ,
\qquad
T_{gf}\simeq T_g T_f .
$$

这里 $I_X^-,I_Y^-$ 表示式 (10) 从范畴到形式的方向。要求 $T_f$ 从几何侧独立构造，模 $\hbar$ 恢复带修正的 Riemann–Roch 图，群同态诱导的商叠映射恢复式 (12)。把范畴推前直接沿同构搬运只给出候选，无法验证它就是几何 BV 积分。

若写 $D_X=b_X+\hbar B_X$、$D_Y=b_Y+\hbar B_Y$，先选模 $\hbar$ 的次数零链映射 $T_0$，第一项必须满足

$$
b_Y T_1-T_1 b_X=T_0 B_X-B_YT_0 .
$$

因 $bB+Bb=0$，右边是 Hom 复形中的闭元。它的类是给定 $T_0$ 的第一提升障碍。若在全部线性映射中工作，已有混合复形的范畴推前可提供抽象提升，故对其模参数代表不应预言非零障碍。真正要检验的是支撑、局域性和指定几何操作所允许的映射子复形中的类，以及各次复合的相容同伦。式 (12) 中两个微分分别与推前交换，因此所有正阶修正都可以取零。

## 文献与归属

- [J. P. Pridham, Deformation quantisation of exact shifted symplectic structures, with an application to vanishing cycles](https://arxiv.org/abs/2511.07602)，引理 4.25、推论 4.26–4.27、定理 4.33。本文用前三者作定理 A 的输入。定理 4.33 的局部微分算子比较涉及反演参数，不用它替代本文的整阶求值证明。
- [J. Huebschmann, Lie-Rinehart algebras, Gerstenhaber algebras, and B-V algebras](https://arxiv.org/abs/dg-ga/9704005) 与 [H. Khudaverdian, Laplacians in Odd Symplectic Geometry](https://arxiv.org/abs/math/0212354)，右模、BV 算子与半密度的背景。
- [F. Nironi, Grothendieck Duality for Deligne-Mumford Stacks](https://arxiv.org/abs/0811.1955)，定理 2.22。[M. Satriano, de Rham theory for tame stacks and schemes with linearly reductive singularities](https://math.uwaterloo.ca/~msatrian/papers/deRham-tame.pdf)，推论 1.7。[Stacks Project, §50.24](https://stacks.math.columbia.edu/tag/0G8F)，相对版本。
- [D. Choa, B. Kim, B. Sreedhar, Riemann–Roch for stacky matrix factorizations](https://doi.org/10.1017/fms.2022.99)，正式版定理 1.1、6.9、6.10。式 (10) 是混合 HKR 的直接推论。
- B. Hennion, J. Holstein, M. Robalo，[The Darboux stack](https://arxiv.org/abs/2407.08471) 与 [Matrix factorizations](https://arxiv.org/abs/2503.15198)，局部临界图的同伦、稳定化与下降。
