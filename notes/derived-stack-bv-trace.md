# 任意导出叠上的 BV 结构与万有迹

**研究报告 · 2026-12-22**　[总纲](infinity-framework.md) · [证明与检验索引](../README.md)

如果 $X$ 同时允许有奇点、非平凡稳定子和无穷多个分支，哪些构造仍能保留？本报告的答案分为三个层次。先让背景参数在 $X$ 中变化，再让 $X$ 自己成为场空间，最后问哪些相容取值能由同一个对象表示。各层的函子性不同。

| 结论 | 对象 | 范围 |
|---|---|---|
| A. 相对 BV 的单子性和下降 | $\mathbf{BV}(X)$ | 任意导出叠，可逐阶完成 |
| B. 场方向的量子化模空间 | $\mathrm{Quant}_X$ | 任意导出叠，非退化提升可能不存在 |
| C. 线性万有迹 | $\mathbb U_{X/S}(B)\in\operatorname{Pro}(\operatorname{QCoh}(S))$ | 任意 $X\to S$，任意相干 Ward 图 |
| D. 缝合和基变换 | 仿射图上的相容 Pro 系统 | 全局 Pro 对象有仿射基变换，分图系统有任意基变换 |
| E. 相对积分 | 高斯对的收缩与 Fubini 公式 | 任意背景，指定二次模型 |
| F. 环上闭合 | 带单值变换的 Hochschild 链 | 任意叠上的含系数构造，离散群商上与交叉积比较 |

第 1 节与第 3 节使用标准的操作子单子性与 Pro 表示理论。第 2 节提出一种具体的场方向模型。第 4 至 6 节给出检验、比较和反例。文末列出所用文献，以下定理编号只供本文引用。

## 0. 约定和三个容易混淆的函子

固定特征零域 $k$。采用上链分次 $C[n]^i=C^{i+n}$。导出叠指在连通交换导出 $k$ 代数的仿射站点上满足 étale 下降的空间值层。选定宇宙，换到更大宇宙计算所需的极限。这里不要求 Artin 表示性、准紧性、完美性、余切复形存在或有限维。所有积、拉回、余极限、张量和映射空间均取导出意义。下降指所选拓扑的层下降，使用超覆盖时需另行验证超下降。

设 $p:X\to S$，$E\in\operatorname{QCoh}(X)$。有三个不同的问题。

1. **全局态。** $V\mapsto\operatorname{Map}_X(p^*V,E)$ 在有右伴随时由 $p_*E$ 表示。
2. **相容线性取值。** $V\mapsto\operatorname{Map}_X(E,p^*V)$ 总有 Pro 余表示。这是下文的相对万有迹。
3. **对全局观测量作积分。** $V\mapsto\operatorname{Map}_S(p_*E,V)$ 已经由 $p_*E$ 余表示。要从几何给出具体的积分，通常还需密度、支撑、取向或对偶化数据。

同一理论可同时提出这三个问题。固定要表示的函子才有唯一性。下文 $\operatorname{Map}_X$ 指准凝聚复形的映射空间，换用其他范畴时会显式注明。

## 1. 任意背景上的 BV 理论

### 1.1 定义

令 $R=k[\hbar]$，$R_n=R/(\hbar^n)$。在 $S=\operatorname{Spec}A$ 上，取 $A\otimes_k R$ 模中的幺正 $BD_0$ 代数。严格呈现中，$D$ 是总微分，乘法分次交换，奇 Poisson 括号次数为 $1$，约定

$$
D(ac)=(Da)c+(-1)^{|a|}aDc+\hbar(-1)^{|a|}\{a,c\}.
$$

我们用相应导出操作子代数的无穷范畴。括号是结构的一部分，在有 $\hbar$ 扭结时不能把除以 $\hbar$ 当作定义。沿仿射映射采用导出扩标。定义

$$
\mathbf{BV}_R(X)=
\lim_{(\operatorname{Spec}A\to X)\in(\mathrm{dAff}/X)^{op}}
\operatorname{Alg}_{BD_0}(\operatorname{Mod}_{A\otimes_k R}).
$$

同样定义 $\mathbf L_R(X)$，用次数 $1$ 的移位 Lie 代数代替 $BD_0$ 代数。底层模范畴就是 $\operatorname{QCoh}(X_R)$，其中 $X_R=X\times\operatorname{Spec}R$。一个对象在全部仿射探针上给出模型，各次扩标有相干等价。这正是任意预叠上的准凝聚族的定义 [1]。

在仿射上，忘掉交换乘法并保留移位 Lie 结构的函子 $G$ 有左伴随 $F$。用合适的余纤维模型，底层分次模为 $\operatorname{Sym}(\mathfrak g)$，微分在单槽上是内部微分，在槽对上有 $\hbar$ 倍的括号收缩，参见 [2]。$F$ 将直和变为张量积。相对系数情形使用相同操作子的导出扩标。

### 1.2 定理 A

下列结构对 $X$ 自然。

* 对任意 $Y\to X$ 有拉回，复合有全套相容同伦。若 $X\simeq\operatorname{colim}_i X_i$ 为叠的余极限，则 $\mathbf{BV}_R(X)\simeq\lim_{i\in I^{op}}\mathbf{BV}_R(X_i)$。
* 有伴随 $F_X\dashv G_X$，置 $T_X=G_XF_X$。则
  $$
  \boxed{\mathbf{BV}_R(X)\simeq\operatorname{Alg}_{T_X}(\mathbf L_R(X)).}
  $$
* 对任意 $B,B'$，有对象和映射空间的公式
  $$
  \begin{aligned}
  B &\simeq |[q]\mapsto F_X T_X^q G_XB|,\\
  \operatorname{Map}_{\mathbf{BV}_R(X)}(B,B')
  &\simeq\operatorname*{Tot}_{[q]\in\Delta}
  \operatorname{Map}_{\mathbf L_R(X)}(T_X^qG_XB,G_XB').
  \end{aligned}
  $$

**证明。** 准凝聚模在仿射上满足 étale 下降，张量积按图计算。给定操作子代数等于给定底层模、指定的多输入操作及其相容性，这些数据随对称幺半范畴的极限一起作下降。因此上面的右 Kan 延拓在层化等价上取等价。它在预叠上将余极限送到极限，故在叠上也成立。特别地，若图来自覆盖，右侧是完整的 Čech 全化。

$G$ 与扩标交换，$F$ 与扩标的相容性来自操作子扩张的泛性质，也可直接用派生自由对象的公式。逐图单位、余单位与三角恒等式因此给出全局伴随。$G_X$ 在底层逐图检测等价。对筛余极限，仿射上的张量积分别保余极限，有限张量幂保筛余极限，因此代数上的几何实现由底层计算。仿射扩标也保这些余极限，所以相容族逐图实现后仍是相容族。$G_X$ 保几何实现，特别保 $G_X$ 分裂的实现。应用无穷范畴 Barr–Beck 定理 [3]，得到单子性。标准增广 bar 消解在施加 $G_X$ 后具有额外退化，故实现回 $B$。映射出该实现并用伴随，得最后一式。证毕。

单子结构必须保留。若只保存各层的线性复形及面、退化，可能无法恢复哪些向量代表张量槽的乘积，见[线性单纯反例](bv-reconstruction.md)。关于包络代数，带参数的公式用 [2] 引理 2.4.5。忽略参数会把经典极限与量子纤维混在一起。

### 1.3 完成

定义

$$
\widehat{\mathbf{BV}}(X)=\lim_{n\ge1}\mathbf{BV}_{R_n}(X),
\qquad
\widehat{\mathbf L}(X)=\lim_{n\ge1}\mathbf L_{R_n}(X).
$$

这里 $BD_0$ 操作子也按 $R\to R_n$ 扩标。对象需有 $B_{n+1}\otimes^{\mathbb L}_{R_{n+1}}R_n\simeq B_n$ 及相干相容性。各层的伴随与扩标相容，几何实现按层计算，所以定理 A 的证明在这个极限范畴内逐字成立。经典极限取第一层，产生 $\mathbb P_0$ 结构。

**底层完成引理。** 写 $\widehat R=k[[\hbar]]$。对一列如上相容的底层模 $M_n$，有

$$
\left(\lim_n M_n\right)\otimes^{\mathbb L}_{\widehat R} R_m\simeq M_m.
$$

证明时固定 $m$，在 $n>m$ 的尾部工作。$R_m$ 在 $\widehat R$ 上完美，可把张量移入极限。用 $\hbar^m$ 的两项消解计算 $R_n\otimes_{\widehat R}^{\mathbb L}R_m\to R_m$，纤维是 $(\hbar^{n-m}R_n)[1]\cong R_m[1]$，相邻过渡在这个识别下为乘 $\hbar$。再在 $R_n$ 上张量 $M_n$，纤维塔对应于 $M_m[1]$ 上乘 $\hbar$ 的塔，任意连续 $m$ 步的复合为零，其导出极限为零。故得结论。这个证明没有把一般逆极限与单纯实现交换。

## 2. 当叠本身是场空间

### 2.1 一个无法绕开的反例

相对 $X$ 的算符把背景函数看作系数。若将 $\mathcal O_X$ 当作自己的系数模，$\mathcal O_X$ 线性双导括号由 $\{1,1\}=0$ 强制为零。要微分场坐标，必须另外指定哪些方向是场。

更强地，取 $A=k[x,\xi]$，$|x|=0,\ |\xi|=-1$，微分为零，$\{x,\xi\}=1$。若原点取值 $i^*:A\to k$ 保持奇括号，就会有

$$
1=i^*\{x,\xi\}=\{i^*x,i^*\xi\}=0 .
$$

这个矛盾已出现在上同调上。故不能要求所有绝对 BV 场结构沿所有叠态射按普通函数拉回。即使只问非退化结构的存在，普通光滑直线的切复形和 $L[-1]$ 所在次数也不同。

### 2.2 定义场方向的函数层

先对任意映射 $p:Z\to Y$ 工作。在大 étale 站点 $\mathrm{dAff}/Y$ 上定义

$$
\mathcal J_{Z/Y}(S)=\mathrm R\Gamma(Z\times_Y S,\mathcal O),
\qquad S=\operatorname{Spec} A\longrightarrow Y .
$$

它是以 $A$ 为系数的交换代数。对 $S'\to S$ 有自然过渡

$$
A'\otimes_A^{\mathbb L}\mathcal J_{Z/Y}(S)\longrightarrow
\mathcal J_{Z/Y}(S').
$$

不要求它可逆。故此处使用大站点上的 $\mathcal O_Y$ 模层，记为 $\mathcal M_Y$，而非强制使用准凝聚对象。其张量积是层化的相对张量积。若 $Z\to Y$ 是仿射映射，过渡可逆，恢复通常的相对函数代数。

对任意导出叠 $X$，取

$$
X_{\rm dR}(\operatorname{Spec} A)=X(\operatorname{Spec}(\pi_0 A)_{\rm red}),
\qquad
\mathcal J_X=\mathcal J_{X/X_{\rm dR}} .
$$

需要时先作所用拓扑的层化。$X\to X_{\rm dR}$ 记住一个场在固定约化背景上的无穷小方向。相对 $X_{\rm dR}$ 线性的运算现在可以微分这些方向。这里的函数层是本文选择的模型。它没有默认等于 CPTVV 的分次混合主部代数，后者的形式局部化和移位辛比较需要额外几何假设 [5]。

### 2.3 定理 B：场方向量子化空间

用 $\mathcal M_Y$ 的 $R_n$ 系数版本取 $BD_0$ 代数并按第 1.3 节作极限，记为 $\mathcal B_Y$。给定 $\mathcal J_{Z/Y}$ 的 $\mathbb P_0$ 提升 $\pi$，定义

$$
\mathrm{Quant}_{Z/Y}(\pi)=
\operatorname{hofib}_{(\mathcal J_{Z/Y},\pi)}
\left[
\mathcal B_Y^\simeq
\xrightarrow{\bmod\,\hbar}
\operatorname{Alg}_{\mathbb P_0}(\mathcal M_Y)^\simeq
\right].
$$

只给定底层交换代数时，把目标再忘却到交换代数的核心，得到同时参数化所有经典括号和量子提升的空间。对 $Z=X,\ Y=X_{\rm dR}$ 记为 $\mathrm{Quant}_X$。

该构造有以下性质。

1. $\mathcal J_{Z/Y}$ 是层，且
   $$
   \mathrm R\Gamma(Y,\mathcal J_{Z/Y})\simeq\mathrm R\Gamma(Z,\mathcal O).
   $$
2. 作为 $Y$ 上的相对问题，沿任意 $Y'\to Y$ 限制，得到 $Z\times_Y Y'\to Y'$ 的同一构造。量子化空间在 $Y$ 的覆盖上满足下降。
3. 不固定 $\pi$ 时，总有零括号的平凡提升。固定 $\pi$ 后，存在性等价于同伦纤维非空。固定识别下的同伦唯一性等价于该纤维可缩。不能由定义推出这两条。

**证明。** 在叠的无穷拓扑斯中，拉回保余极限。因而 $S$ 的覆盖表示经 $Z\times_Y-$ 后仍为覆盖表示。取函数将其变成极限，得层性。所有仿射探针的余极限是 $Y$，所以

$$
\operatorname*{colim}_{S\to Y}(Z\times_Y S)\simeq Z.
$$

再取函数得第一式。对 $S\to Y'$，两次拉回与直接拉回由纤维积的结合律识别。大站点上的限制仅改变探针的标记，故层、运算和相容同伦均可限制。层的下降也应用于模、操作子代数和相容的截断塔。取核心与同伦纤维均保极限，故提升空间满足下降。零括号时将原交换代数扩标到每个 $R_n$ 并保留原微分即可。证毕。

这一定理对任意 $X$ 给出可检验的量子化问题，并不宣称每个 $X$ 有天然非退化量子化。当 $\mathbb L_X$ 存在且可对偶时，可另行要求经典结构诱导 $\mathbb T_X\simeq \mathbb L_X[-1]$，并验证闭性及与该模型的比较。若只有 Pro 余切复形，须先规定连续对偶范畴。关于带线丛与右微分模数据的另一种量子化问题，见 [6]。

### 2.4 非平凡的形式叠和归一化障碍

取

$$
D=\operatorname*{colim}_{r\ge1}
\operatorname{Spec}\left(k[x]/(x^r)\otimes\Lambda(\xi)\right),
\qquad |x|=0,\quad |\xi|=-1 .
$$

$D_{\rm dR}=*$，对任意仿射 $S=\operatorname{Spec}A$ 有 $\mathcal J_D(S)=A[[x]]\otimes\Lambda(\xi)$，因为对截断商取函数得到满射逆系统。求导在 $x$ 进极限后定义，不在固定的截断商上定义。取

$$
D_q=d_A+\hbar\partial_x\partial_\xi .
$$

按张量符号取总微分。两个分量反对易且各自平方为零，二阶偏差给 $\{x,\xi\}=1$。该公式与探针限制相容，在每个 $R_n$ 上给出定理 B 的非零括号提升。在 $A=k$ 的完成后，

$$
H^{-1}=k[[\hbar]]\xi,\qquad H^0=k[[x]],\qquad \hbar H^0=0 .
$$

这是因为 $\partial_x$ 在特征零形式幂级数上满射且核为常数。取 $g(x)\xi\mapsto g(0)$、纯场取零，得到到 $\widehat R[1]$ 的非零取值。然而 $D_q(x\xi)=\hbar$ 强制每个到 $\widehat R[0]$ 的链取值满足 $\hbar I(1)=0$，故不存在 $I(1)=1$ 的标量积分。量子主方程与归一化积分的存在是两项独立要求。

## 3. 线性万有迹的 Pro 余表示

### 3.1 从 Ward 图定义问题

设 $p:X\to S$，$I$ 为小无穷范畴，$E:I\to\operatorname{QCoh}(X)$ 给出允许的插入复形与链级关系。量子系数时将 $X,S$ 同时换成相应的 $R$ 或 $R_n$ 基变换。$E_i$ 可以是 BV 对象忘掉操作后的复形，也可以是带切口的 bar 图。令

$$
W_X(E)=\operatorname*{colim}_{i\in I}E_i,
\qquad
\mathcal W_{X/S}(E;V)=
\lim_{i\in I^{op}}\operatorname{Map}_X(E_i,p^*V).
$$

当取严格链代表时，闭性就是 $d_V\lambda=\lambda D$。余极限同时记录相容同伦。二元张量输入可作为图中的对象。这里的泛性只针对线性取值。要求 $\lambda(1)=v$ 可对单位评价取同伦纤维。反射正性、支撑条件和不交并乘法性不由线性泛性自动给出。

### 3.2 定理 C

存在自然的对象 $\mathbb U_{X/S}(E)$，由以下等价唯一刻画到可缩选择：

$$
\boxed{
\operatorname{Map}_{\operatorname{Pro}(\operatorname{QCoh}(S))}
   (\mathbb U_{X/S}(E),V)
\simeq\mathcal W_{X/S}(E;V).
}
$$

右侧 $V$ 在左边按常 Pro 对象理解。记单对象情形的构造为 $p_!^{\rm pro}$。于是

$$
\mathbb U_{X/S}(E)=p_!^{\rm pro}W_X(E).
$$

定义中的万有性是一个表示同构。在代表物是严格逆系统时，映入常目标给出过滤余极限，不能用逆系统的普通逆极限替换。

**证明。** $\operatorname{QCoh}(X)$ 是仿射上的稳定可呈现模范畴沿保余极限拉回的极限，仍稳定可呈现，$p^*$ 保余极限，因而正合且可达。固定 $W=W_X(E)$，有

$$
\mathcal W_{X/S}(E;V)\simeq \operatorname{Map}_X(W,p^*V).
$$

这作为 $V$ 的函子保有限极限且可达。后一条可取足够大的正则基数，使 $W$ 为该基数下的紧对象。用 [4] 对可达范畴的 Pro 描述，

$$
\operatorname{Pro}(\mathcal C)
\simeq\operatorname{Fun}^{\rm lex,acc}(\mathcal C,\mathcal S)^{op},
$$

其中 $\mathcal S$ 是空间范畴。得到存在性及唯一性。若 $p$ 为恒等，则得到常对象 $W_X(E)$。证毕。

**何时可以去掉 Pro。** 由可呈现范畴的伴随函子判据，上述可达函子由普通对象余表示当且仅当它保所有小极限。例如 $W$ 可对偶，$K=p_*W^\vee$ 可对偶，且 $p_*W^\vee\otimes V\to p_*(W^\vee\otimes p^*V)$ 对任意 $V$ 为等价时，代表物就是 $K^\vee$。直接将 $W$ 移至映射右端再用伴随即可验证。若另有 $p_*\dashv p^!$，并给定 $p^!V\simeq\omega_p\otimes p^*V$ 且 $\omega_p$ 可逆，则

$$
p_!^{\rm pro}W\simeq p_*(W\otimes\omega_p).
$$

这是带对偶化假设的结果。积分来自余单位 $p_*p^!\to\mathrm{id}$，故带这类几何数据的情形才有相应的指定积分。

**必要性反例。** 令 $X=\mathbb A^1_k,\ S=*$，$W=\mathcal O_X$。测试函子是 $\Omega^\infty(k[t]\otimes V)$，这里 $\Omega^\infty$ 表示底层映射空间 $\operatorname{Map}_k(k,-)$。对无限乘积的比较在零次为

$$
\left(\prod_{n\ge0}k\right)[t]\longrightarrow \prod_{n\ge0}k[t].
$$

右侧的 $(t^n)_n$ 不在像中。故不存在普通余表示。显式的 Pro 对象为

$$
\{(k[t]_{\le d})^\vee\}_{d\ge0},
$$

过渡是限制对偶泛函。由有限维对偶和映射出 $k$ 保过滤余极限即得所求泛性。连仿射直线都已需要这一步。

### 3.3 与场方向模型的接口

第 2 节的场方向量子化 $B$ 位于模层范畴 $\mathcal M_Y$。这里有两种直接的应用。

* 令 $b:Y\to S$，用 $\operatorname{QCoh}(S)\to\mathcal M_Y$ 将 $b^*V$ 看成大站点上的模层。该函子可达且保有限极限，原因是逐仿射的拉回正合，准凝聚族到模层的包含保有限极限和足够大的过滤余极限。后者可选大于站点及覆盖图大小的正则基数，以逐图交换过滤余极限和下降极限。于是同一 Pro 证明给出 $V\mapsto\operatorname{Map}_{\mathcal M_Y}(B,b^*V)$ 的余表示。它检验在全部背景探针上相容的取值。
* 若先对一个实际量子复形取全局观测量，再求 $k$ 线性取值，代表物直接为 $\mathrm R\Gamma(Y,B)$。有多种插入时，按所选物理问题明确使用 $\operatorname{colim}_i\mathrm R\Gamma(Y,B_i)$ 或 $\mathrm R\Gamma(Y,\operatorname{colim}_iB_i)$。一般只有从前者到后者的比较。

两种问题可以相差很大。取 $X=\coprod_{n\ge0}*$，$W=\mathcal O_X$。相容族的余表示是 $\bigoplus_n k$，而全局观测量是 $\prod_n k$。对背景无限并作线性取值和对已经取完乘积的复形作线性取值是两个不同的泛问题。

### 3.4 把先前的 BV–Hochschild 消解推广到任意叠

固定 $p:X\to S$，用同一系数 $R$ 或 $R_n$ 作基变换，简写为 $p$。令 $\mathcal C=\operatorname{QCoh}(X_R)$（截断时改相应系数），$\mathbf 1$ 为其单位。用 $\mathrm{ob}$ 表示忘到量子复形的函子。对移位 Lie 代数 $\mathfrak g$，记 $\mathfrak g_\hbar$ 为普通 dg Lie 代数，其底层为 $\mathfrak g[-1]$，括号在移位后乘以 $\hbar$。具体地 $|ta|=|a|+1$，$d(ta)=-t(da)$，$[ta,tb]=\hbar\,t\{a,b\}$。对严格呈现采用第 1.1 节的符号。

由相对 Chevalley–Eilenberg 消解，有自然等价

$$
\mathrm{ob}(F_X\mathfrak g)
\simeq
\mathbf 1\otimes^{\mathbb L}_{U(\mathfrak g_\hbar)}\mathbf 1
\simeq
\mathbb{HH}_{\mathcal C}(U(\mathfrak g_\hbar);\mathbf 1_\epsilon).
$$

$U$ 是普通派生 Lie 包络代数，两侧系数取增广。为验证第一式，在仿射上选底层分次投射、同伦平坦的胞腔模型。乘 $\hbar$ 只改变括号，不改变底层模。CE 左模消解按包络阶数加 CE 长度过滤。相对 PBW 给出伴随分次为对称代数的 Koszul 消解，正总长度有 Euler 收缩，特征零保证可以除以长度。有限过滤段归纳再取过滤余极限，得到增广拟同构。按 CE 长度的各商为自由诱导的同伦平坦模，所以可以用它计算导出张量。张量后只余内部微分和 $\hbar$ 倍的括号收缩，即 $F_X$ 的微分。第二式是两个端面均为增广的同一 bar 复形。所有识别对导出扩标自然，故按仿射下降成立。

设 $B\in\mathbf{BV}_R(X)$，取 $\mathfrak g_q=T_X^qG_XB$，把上式的末项记为 $H_q(B)$。用 CE 模型传输第 1 节消解的面和退化，得到

$$
\boxed{
p_!^{\rm pro}\mathrm{ob}(B)
\simeq
\left|[q]\mapsto p_!^{\rm pro} H_q(B)\right| .
}
$$

这就是任意背景上的线性 Ward 万有迹消解。证明只用定理 A、底层函子保实现，以及将两边映到任意常目标后，映射出实现等于全化。如果输入是 $I$ 指标的 $BD_0$ 态射图，可再对 $I$ 取余极限。对于一般的线性 BV 推前，要独立给出比较或沿增广等价传输已知的相干图。这里的最外面映射把独立槽相乘，不必由普通结合代数同态诱导。故公式没有从单个未知的边界代数重构所有 BV 场，也没有把额外的融合映射丢掉。

### 3.5 时空局域性

固定时空 $M$。在非空开集和不交嵌入的有色操作子上，取值于 $\mathbf{BV}_R(X)$，并要求底层量子复形满足 Weiss 下降。这样得到一类参数化局域理论。对 $X$ 拉回保持这项条件，因为底层拉回保余极限，因子化操作由对称幺半性传输。对 $X$ 作覆盖下降也保持这项条件，因为全局 Čech 比较可在每个背景探针上检测。因而局域模型仍组成背景叠。

还可直接在 Pro 对象层面表述时空下降。若 $\{U_a\}$ 是 $U$ 的 Weiss 覆盖，写 $B(V)$ 为相应开集的量子复形。则 $p_!^{\rm pro} B(U)$ 是各个 $p_!^{\rm pro} B(U_{a_0}\cap\cdots\cap U_{a_q})$ 的增广 Čech 实现的目标，且该增广是等价。原因是底层复形满足 Weiss 下降，万有迹保这些余极限。这没有断言 Pro 推前自动保不交并的强张量结构。

## 4. 定理 D：复合、下降、切除与基变换

下述各式先在准凝聚版本中证明。记 $P$ 为 Pro 对象，$P(V)$ 指它所余表示的函子值。

**复合。** 将 $p_!^{\rm pro}$ 延拓到 Pro 对象，只需令 $(p_!^{\rm pro}P)(V)=P(p^*V)$。可达左正合函子的复合仍可达左正合。因此对 $X\xrightarrow{p}S\xrightarrow{q}T$ 有

$$
(qp)_!^{\rm pro}\simeq q_!^{\rm pro}p_!^{\rm pro}.
$$

相容性由拉回的相干复合给出，适用于任意长的复合。小余极限也被这个延拓保持，因为在对偶函子描述中它们逐目标算作极限，可达性可统一增大基数。

**下降。** 设 $X=\operatorname{colim}_{a\in J} X_a$ 在 $S$ 上成立，$W_a$ 为 $W$ 的限制，$p_a:X_a\to S$。则

$$
\boxed{p_!^{\rm pro}W\simeq
\operatorname*{colim}_{a\in J}(p_a)_!^{\rm pro}W_a .}
$$

对 $X_a\to X_b$，取值由 $X_b$ 限到 $X_a$，故余表示箭头从 $a$ 到 $b$。测试任意 $V$，右侧给出 $\lim_{J^{op}}\operatorname{Map}_{X_a}(W_a,p_a^*V)$。准凝聚范畴下降与映射空间按极限计算，将它识别为左端的测试函子。取 Čech 神经得到几何实现。取推出 $X=X_1\amalg_{X_0} X_2$，得到稳定范畴的切除列

$$
\mathbb U_0\xrightarrow{(i_1,-i_2)}
\mathbb U_1\oplus\mathbb U_2\longrightarrow\mathbb U_X .
$$

此处各 $\mathbb U$ 用同一 $S$ 和相容限制。只有实际的叠推出才能这样计算。物理切割若给出的是场叠的拉回，需另外给出相对张量积或核的比较，不可直接套用此式。

**投影公式。** 若 $K$ 在 $\operatorname{QCoh}(S)$ 中可对偶，则

$$
p_!^{\rm pro}(W\otimes p^*K)
\simeq (p_!^{\rm pro}W)\otimes K
$$

右侧逐 Pro 层张量。测试 $V$ 后，两端都是 $\operatorname{Map}_X(W,p^*(K^\vee\otimes V))$。无需假设 $W$ 完美。若 $K$ 不可对偶，逐层公式一般失败。例如上节仿射直线取 $K=\bigoplus_n k$，测试 $k$，两端相差的仍是多项式次数能否无界。

**仿射基变换。** 设 $g:S'\to S$ 为仿射映射，$X'=X\times_S S'$，$u:X'\to X$，$p':X'\to S'$。设 $\operatorname{Pro}(g^*)$ 表示逐层拉回。则

$$
\boxed{
(p')_!^{\rm pro}u^*W
\simeq\operatorname{Pro}(g^*)p_!^{\rm pro}W .
}
$$

事实上，$u$ 也仿射，故 $u_*p'^*V\simeq p^*g_*V$。此式逐仿射图归结为限制标量与导出张量积的结合律。于是

$$
\begin{aligned}
\operatorname{Map}_{X'}(u^*W,p'^*V)
&\simeq\operatorname{Map}_X(W,u_*p'^*V)\\
&\simeq\operatorname{Map}_X(W,p^*g_*V)\\
&\simeq\operatorname{Map}_{\operatorname{Pro}(\operatorname{QCoh}(S'))}
(\operatorname{Pro}(g^*)p_!^{\rm pro}W,V).
\end{aligned}
$$

最后一行用 $g^*\dashv g_*$ 逐层计算。故结论成立。特别地，对量子系数 $R_n\to R_m$ 取导出基变换时，万有迹形成相容的 Pro 塔。这里没有承诺 $\operatorname{Pro}$ 与完成的逆极限可任意交换。

**任意基变换应当怎样表述。** 令

$$
\mathcal P(S)=
\lim_{(\operatorname{Spec}A\to S)\in(\mathrm{dAff}/S)^{op}}
\operatorname{Pro}(\operatorname{Mod}_A).
$$

在每个仿射 $U\to S$ 上取 $\mathbb U_{X_U/U}=(p_U)_!^{\rm pro}W_U$。探针之间的映射均仿射，上一式使这些 $\mathbb U_{X_U/U}$ 构成 $\mathcal P(S)$ 的对象 $\mathbb U^{\rm aff}$。每次 $S'\to S$ 只需限制探针，故该分图系统与任意基变换相容。对真正的准凝聚目标 $V$ 仍有

$$
\operatorname{Map}_{\mathcal P(S)}(\mathbb U^{\rm aff},V)
\simeq \lim_U\operatorname{Map}_{X_U}(W_U,p_U^*V_U)
\simeq\operatorname{Map}_X(W,p^*V).
$$

最后用 $X\simeq\operatorname{colim}_{U\to S}X_U$。这一构造既保留原泛性，又明确了任意基变换发生的范畴。

切勿将 $\mathcal P(S)$ 默认为 $\operatorname{Pro}(\operatorname{QCoh}(S))$。例如对仿射直线的例子，将基点换成 $S'=\coprod_n *$。对目标 $\mathcal O_{S'}$，先取全局 Pro 再逐层拉回给出 $(\prod k)[t]$，直接在新基上余表示给出 $\prod k[t]$。两者的规范比较遗漏 $(t^n)_n$。这也表明上一段的区别有实际内容。

## 5. 定理 E：任意背景上的高斯 BV 推前

本节给出一个有指定归一化积分的非平凡模型。它同时检验此前的接触项、Ward 关系、Hochschild 消解和多次积分。先取多项式 $R=k[\hbar]$。考虑

$$
K=R[x]\otimes\Lambda(\xi),\qquad
D_K=(\hbar\partial_x-x)\partial_\xi,\qquad
|x|=0,\quad |\xi|=-1 .
$$

这里作用量为 $-x^2/2$，经典微分 $\xi\mapsto-x$，与第 2.4 节的无势例子不同。$D_K^2=0$，并且 $D_K(x\xi)-xD_K(\xi)=\hbar$。取任意背景叠 $X$ 及任意 $B\in\mathbf{BV}_R(X)$，将 $K$ 沿基拉回并张量。记 $B^+=B\otimes K$，其总微分取张量符号。

**定理。** 常数嵌入 $i:B\to B^+$ 为 $BD_0$ 等价。底层复形上存在明确的归一化 BV 推前 $\Pi:B^+\to B$ 及同伦 $H$，满足

$$
\Pi i=1,\qquad D H+H D=1-i\Pi .
$$

它们与背景拉回相容，任意有限个独立高斯对的推前可交换顺序。对相容插入图逐点作这种稳定化不改变第 3 节的万有迹。

**证明。** 足以在 $K$ 上计算。定义

$$
\Pi(f+g\xi)=\sum_{j\ge0}(2j-1)!!\,\hbar^j f_{2j},
\quad f=\sum_a f_a x^a,\quad (-1)!!=1 .
$$

写 $r f=(f-f_0)/x$，$T=\partial_x r$，$P_0 f=f_0$，$L=\hbar\partial_x-x$。在多项式上每个输入只有有限项。由 $\Pi Lg=0$ 得 $\Pi$ 是链映射。也可反过来，归一化与 $\Pi L(x^a)=0$ 强制

$$
\Pi(x^{a+1})=\hbar a\Pi(x^{a-1}),\quad \Pi(x)=0,\quad \Pi(1)=1,
$$

所以这就是唯一的归一化 $R$ 线性零次链取值。令

$$
H(f)=-r\sum_{j\ge0}(\hbar T)^j f\,\xi,\qquad H(g\xi)=0.
$$

由 $-Lr=1-P_0-\hbar T$ 和 $P_0T^j f=(2j-1)!! f_{2j}$ 得 $D_KH(f)=f-\Pi(f)$。对奇分量，$L$ 在多项式上单射，因最高次项来自 $-xg$。将前式用于 $Lg$ 并用 $\Pi L=0$，得 $HD_K(g\xi)=g\xi$。将收缩张量 $B$，其中 $H(b\otimes z)=(-1)^{|b|}b\otimes H(z)$，即得断言。

嵌入 $i$ 保单位、乘法、括号和微分，底层等价已证，故本身是 $BD_0$ 等价。显式 $\Pi$ 通常不保乘法，例如 $\Pi(x^2)=\hbar$ 而 $\Pi(x)=0$。这说明为何量子推前应先作为线性操作处理。各个独立因子的零次取值严格交换，复合相容性来自对称张量积。任意相干图若以 $i$ 得到逐点比较，取余极限与 Pro 推前后仍为等价。证毕。

**完成和无穷级数。** 多项式模型可逐个 $R_n$ 扩标，再取第 1.3 节的完成。若另选 $x$ 形式幂级数，在 $R_n$ 上把两式截到 $j<n$，每个输出系数只涉及有限个输入系数。此时 $L$ 的单射性由模 $\hbar$ 后的 $-x$ 单射及按阶提升得到。故结论也适用于这个形式模型。幂级数模型的底层乘积不必与任意拉回交换，跨图比较时可通过两侧的常数嵌入和二取三验证等价，不能假设逐系数张量等于原始无穷乘积。

**独立的 Hochschild 检验。** 取结合代数 $A=R[u]$，右模 $R_\epsilon$ 令 $u$ 为零，左模 $N=R[x]$ 令 $u$ 作用为 $L$。由两项自由消解

$$
A\xrightarrow{u}A
$$

得到

$$
\mathbb{HH}_R(A;N\otimes_R R_\epsilon)
\simeq R_\epsilon\otimes_A^{\mathbb L}N
\simeq [N\xrightarrow{L}N]\simeq K .
$$

第一式把 Hochschild 长度 $q$ 的两端系数移成双边 bar 的两个端点。此处 $N$ 为 $R$ 自由模。上述等价把高斯 Ward 取值实现为带系数迹上的取值。由于所有构造都可从 $R$ 扩标，结论也给出任意背景上的模型。不能把一般 $BD_0$ 代数的同点乘法直接当作链复形中的 $E_1$ 乘法，其微分偏差正是接触项。

## 6. 定理 F：自由环叠、扭转迹和规范商

### 6.1 任意叠上的闭合操作

给定 $p:X\to S$，取相对自由环

$$
L_S X=X\times_{X\times_S X} X
$$

其中两条映射都是相对对角。它是切开一次闭曲线后识别两个端点的导出解空间。此构造与任意基变换交换，因为只用有限极限。记 $e:L_SX\to X$ 为求值。相对环赋予每个 $e^*A$ 以规范的单值变换 $\alpha$，即对探针上的对象及其自同构施加拉回相容性。

设 $A\in\operatorname{Alg}_{E_1}(\operatorname{QCoh}(X))$ 是独立指定的边界代数。记 $C=e^*A$，$C_\alpha$ 为右作用按 $\alpha$ 扭转的双模，$m\cdot a=m\alpha(a)$。固定圆的方向，定义

$$
\begin{aligned}
\mathcal H_X(A)&=\mathbb{HH}_{L_SX}(C;C_\alpha)
=C_\alpha\otimes^{\mathbb L}_{C^e} C,\\
\mathbb U^{\rm loop}_{X/S}(A)&=(pe)_!^{\rm pro}\mathcal H_X(A).
\end{aligned}
$$

这里 $C^e=C\otimes C^{op}$，第一因子按通常的反向双模约定作右 $C^e$ 模。其泛性由定理 C 给出，参数化的是每个环上与扭转平衡关系和全部 bar 同伦相容的取值。

**性质。**

1. $\mathcal H_X(A)$ 作为环叠上的复形随拉回自然。因为拉回保张量和几何实现，普遍单值变换也与拉回相容。沿常值环截面限制，得到相对 $\mathbb{HH}_X(A;A)$。若 $A=\mathcal O_X$，则 $\mathcal H_X(A)\simeq\mathcal O_{L_S X}$。
2. 改变切口数对应多重双边 bar 的不同实现次序。对 $A_1,A_2$ 和沿圆排列的相容双模 $M,N$，有
   $$
   \mathbb{HH}(A_1;M\otimes_{A_2}^{\mathbb L} N)
   \simeq\mathbb{HH}(A_2;N\otimes_{A_1}^{\mathbb L} M).
   $$
   两侧都由双单纯项 $M\otimes A_2^{\otimes q}\otimes N\otimes A_1^{\otimes r}$ 实现。交换实现的次序并循环置换给出等价。多个切口同理，由同一多重余极限的泛性提供不同括号化之间的相容同伦。若有扭转，把它留在一个双模的作用里。几何 BFV 推前是否恰由此双模描述是另一条比较定理。
3. 若另有完整的旋转作用，向平凡目标的相干不变映射由同伦轨道表示，反向的等变态用同伦不动点。普通循环 bar 的这两个对象分别对应循环与负循环理论 [7]。任意双模系数并不自动带循环结构。上述切割公式本身没有假设这种作用。
4. 若 $E$ 是 $X$ 上的完美复形，可取单值变换的对偶迹，得到 $\operatorname{tr}(\alpha_E)\in H^0\mathrm R\Gamma(L_S X,\mathcal O)$。这是一个具体的环函数。另一个层次上，对 [8] 所要求的完美叠，$\operatorname{QCoh}(X)$ 作为幺半代数的范畴值迹可识别为 $\operatorname{QCoh}(LX)$。这两个结果的目标分别是函数与范畴，均不能直接代替出射线性取值的 Pro 对象。

### 6.2 一个真正的比较定理

令 $G$ 为任意小离散群，视为常值群叠，$A$ 为带严格 $G$ 作用的普通幺正 $k$ 代数。取 $X=BG,\ S=*$。则

$$
\boxed{
\mathbb U^{\rm loop}_{BG/k}(A)
\simeq
\left(\bigoplus_{g\in G}\mathbb{HH}_k(A;A_g)\right)_{hG}
\simeq\mathbb{HH}_k(A\rtimes G).
}
$$

左端在本例由普通复形表示。第一式来自叠上的取值泛性，第二式是交叉积 Hochschild 分解的链级形式，可与 Lorenz 的结果对照 [9]。这里给出证明。

**第一步。** $LBG\simeq[G/G]$，群按共轭作用。这可由一个主丛连同一个自同构的局部平凡化得到。沿点的作用群胚下降，$\operatorname{QCoh}([G/G])$ 就是共轭群胚上的复形值函子。第 $g$ 个对象上的扭转双模由 $m\cdot a=m g(a)$ 定义。对每个 $V$，从这张图到常值 $V$ 的相容映射由群胚余极限余表示。该余极限即先对所有 $g$ 取直和再取同伦轨道。这也给出按共轭类分解的公式

$$
\bigoplus_{[g]} \mathbb{HH}_k(A;A_g)_{h Z_G(g)} .
$$

**第二步。** 置 $B=A\rtimes G$，记群元为 $u_g$。令 $D=A^e\rtimes G$，$G$ 对 $A^e$ 取对角作用。通过 $A^e\subset B^e$ 及

$$
g\longmapsto u_g\otimes(u_g^{-1})^{op}
$$

嵌入 $D\subset B^e$。令 $A$ 为左 $D$ 模，$A^e$ 按左右乘法作用，$G$ 按给定作用。则

$$
B^e\otimes_D A\longrightarrow B,\qquad
(b\otimes c^{op})\otimes a\longmapsto bac
$$

是左 $B^e$ 模同构。事实上 $B^e$ 作为右 $D$ 模自由，陪集代表可取 $u_g\otimes1$。因为 $u_s\otimes u_t^{op}$ 的右对角轨道由 $st$ 标记，每个代表作用于 $A$ 给出相应的 $u_g A$。故无须再对这个诱导作高阶修正。

**第三步。** 令 $P_\bullet\to A$ 为自由左 $D$ 消解。限制到 $A^e$ 后仍是自由消解。令 $B$ 作右 $B^e$ 模，$m\cdot(b\otimes c^{op})=cmb$。由第二步

$$
\mathbb{HH}_k(B)\simeq B\otimes_D P_\bullet
\cong (B\otimes_{A^e}P_\bullet)_G .
$$

这里 $G$ 同时共轭 $B$ 并左乘 $P_\bullet$。每个 $B\otimes_{A^e}D$ 在此作用下同构于自由群模，具体地把 $m\otimes u_g$ 的坐标换为 $u_g^{-1}mu_g\otimes u_g$。因此这个有下界的同调消解上，普通余不变量已计算同伦轨道。内层按 $B=\bigoplus_g Au_g$ 分解，右作用恰由 $g$ 扭转。得到第二式，证毕。

**一个可测的差别。** 对 $A=k$ 和 $G=\mathbb Z/2$，只在 $BG$ 上取单位族的余表示给 $k$。在 $LBG$ 上闭合得到 $k^2$，因为还要计入非平凡环路。对 $G=\mathbb Z$，

$$
\begin{aligned}
\mathbb U^{\rm loop}_{B\mathbb Z/k}(k)&\simeq
\bigoplus_{m\in\mathbb Z}\big(k\oplus k[1]\big),\\
\mathrm R\Gamma(LB\mathbb Z,\mathcal O)&\simeq
\prod_{m\in\mathbb Z}\big(k\oplus k[-1]\big).
\end{aligned}
$$

由共轭平凡及 $k[t,t^{-1}]$ 上 $t-1$ 的两项自由消解可直接算出。前者取群同调，后者取群上同调。在上链次数 $-1$ 已经不同。因此即使环叠存在，也不能对任意叠把这两个公式互换。

### 6.3 完整的 BV 积分何时经由环迹

设在 $Y=L_S X$ 上独立构造了物理切口图 $E$，并给出链级相容比较 $\alpha:\mathcal H_X(A)\to W_Y(E)$。写 $q=pe$。定义

$$
\mathbb O(\alpha)=q_!^{\rm pro}\operatorname{cofib}(\alpha).
$$

由推前保余极限，$\mathbb O(\alpha)$ 是两种万有对象之间的余纤维。故比较对所有背景目标的取值空间为等价，当且仅当 $\mathbb O(\alpha)=0$。若直接给出相反方向 $W_Y(E)\to\mathcal H_X(A)$，则使用相反方向的余纤维。给定单个取值时，沿比较的延拓空间由对应映射空间的同伦纤维计算，不能从某个单一配分函数一致推出所有目标的等价。

若物理对象最初住在 $X$ 而非 $L_S X$，则还要先说明如何进入环扇区，或直接在共同的 Pro 目标中构造比较。第 5 节和第 6.2 节分别验证了高斯积分的带系数模型、离散规范商的闭合公式。对于任意非线性带规范场论，独立构造物理 BFV 比较仍是开放步骤。

## 7. 与现有研究的接口

| 已有输入 | 本文给出的推广 | 下一项需要验证的内容 |
|---|---|---|
| [带源重构](bv-reconstruction.md) | 源与操作按仿射探针组织，带参数的包络单子消解 | 无限维源的拓扑、连续对偶和重整化 |
| [圆柱 BV 积分](cylinder-bv.md) | 指定背景上的显式高斯收缩，线性取值与乘法分离 | 一般相互作用和残余场的解析推前 |
| [多切口比较](bv-hochschild-comparison.md) | 扭转双模的循环缝合及比较余纤维 | 物理边界作用及反常线的相容性 |
| [引力与环迹](sewing-loop-trace.md) | 全环扇区与单纯同伦商的区别 | 由引力场的独立 BV–BFV 数据构造比较 |

**可以主张的结论。** 任意导出叠上有相对 BV 无穷范畴和场方向量子化问题。任何给定的线性 Ward 图都有自然的 Pro 万有迹。局域下降、复合、仿射基变换、分图后的任意基变换、高斯推前及离散群的扭转闭合已在相应假设下证明。没有给任意叠指定唯一的非退化奇辛结构、积分轮廓或绝对配分函数。

## 文献与复核

1. [Gaitsgory，Sheaves of categories and the notion of 1-affineness，§0.2.1 与 §1.5](https://arxiv.org/pdf/1306.4304)。准凝聚族与下降。这里未假定所有叠均为 1-affine。
2. [Gwilliam–Haugseng，Linear Batalin-Vilkovisky Quantization as a Functor of ∞-Categories，§§2.4–2.5](https://arxiv.org/pdf/1608.01290)。尤其是引理 2.4.5 的带参数包络构造。
3. [Lurie，Higher Algebra，命题 3.2.3.1、定理 4.7.3.5](https://www.math.ias.edu/~lurie/papers/HA.pdf)。筛余极限和 Barr–Beck 判据。
4. [Lurie，Spectral Algebraic Geometry，定义 A.8.1.1](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf#page=1840)。Pro 对象的可达左正合函子描述。
5. [Calaque–Pantev–Toën–Vaquié–Vezzosi，Shifted Poisson Structures and Deformation Quantization，§§2–3](https://arxiv.org/pdf/1506.03699)。形式局部化及移位 Poisson 几何。
6. [Pridham，Deformation quantisation for (−1)-shifted symplectic structures and vanishing cycles，命题 4.6](https://arxiv.org/pdf/1508.07936)。带额外线丛数据的非退化量子化。
7. [Hoyois，The homotopy fixed points of the circle action on Hochschild homology，定理 2.1](https://arxiv.org/pdf/1506.07123)。循环对象的轨道与不动点。
8. [Ben-Zvi–Francis–Nadler，Integral Transforms and Drinfeld Centers in Derived Algebraic Geometry，推论 5.2](https://arxiv.org/pdf/0805.0157)。完美叠的范畴值迹。
9. [Ara–Cortiñas，Tensor products of Leavitt path algebras，定理 3.1 与注 3.2](https://arxiv.org/pdf/1108.0352)。Lorenz 的交叉积 Hochschild 分解。

[精确算例](../tests/test_stack_bv.py)对截断塔、高斯收缩、扭转闭合和群商作有限检验。它们检验符号、方向和系数，不替代上述一般证明。

---

[第 1 卷 · 局域操作怎样决定万有迹](../proofs/01-local.md) · [详证索引](README.md) · [总纲](../README.md)

下一卷　[从主方程到取值障碍](../proofs/02-quantization.md)
