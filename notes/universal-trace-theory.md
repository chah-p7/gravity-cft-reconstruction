# 万有迹的公理、切除与重构

**相对因子化同调、带系数的 Ward 取值与手征比较**  
研究稿 · 2026-12-22

本稿接续[任意导出叠上的 BV 结构与万有迹](https://github.com/chah-p7/gravity-cft-reconstruction/blob/4e11b838fee58176d485976ddf517854f80e73bc/notes/derived-stack-bv-trace.md)。本次的核心问题是，已知局部操作，怎样检验一个独立构造的全局复形确实是相同的万有迹？只规定一个映射空间的泛性质，还没有回答局部数据怎样决定全局对象。

## 结论与适用范围

| 问题 | 本稿给出的答案 | 必要的输入 |
|---|---|---|
| 线性取值由什么表示 | 定理 1，Pro 余表示与仿射完美系数的刻画 | 背景映射和相干的插入图 |
| 什么局部数据决定全局迹 | 定理 2，全部有限不交盘系上的函子，配合领圈切除及穷尽连续性 | 光滑标架流形，局部常值版本 |
| 推前破坏张量积时怎样缝合 | 定理 3，先保留不交区域的联合值，再作 bar 实现 | 无须假设 Pro 推前强幺半 |
| 能否从迹恢复局域代数 | 定理 4 与第 5.1–5.2 节，给出可重构的条件、失效的反例及扩大目标后的修复 | 原目标需对偶化条件，扩大目标后需仿射限制数据 |
| 非拓扑场论能使用什么 | 定理 5，固定时空的 Weiss 基底延拓。定理 6，手征包络与融合消解 | 选定几何、局部运算和下降 |
| 导出叠本身作时空时怎么办 | 第 8 节，有限配置叠上的余表示与图册下降 | 给出配置层和碰撞数据 |
| 线性 Ward 类能否给出物理取值 | 第 9 节，归一化与提升障碍 | 还需正性、解析性、反常及乘法条件 |

主要结论是一个**限制函子的无穷范畴等价**。证明利用 Ayala–Francis 的幺半切除、Day 卷积与把手归纳。手征部分以 Francis–Gaitsgory 的比较定理为基础。以下给出从这些已有结果到本稿命题的推导，不主张这些基础定理的首创性。

## 1. 定义　先说明万有性针对哪些取值

取特征零域 $k$。所有张量、余极限与映射均按导出意义。采用上链分次，$C[a]^i=C^{i+a}$，同调下标 $H_j=H^{-j}$。取足够大的宇宙以容纳所用的小图。记 $\mathcal Q_X=\operatorname{QCoh}(X)$，$\mathcal P_S=\operatorname{Pro}(\mathcal Q_S)$。导出叠指连通交换导出 $k$ 代数所对应的仿射站点上的空间值 étale 层。下文用到的下降均指所选站点上的 Čech 下降。

设 $p:X\to S$ 为背景映射。$I_M$ 的对象是时空 $M$ 上的允许插入，箭头与高阶单形记录指定的融合、缝合和 Ward 关系。取相干图 $E_M:I_M\to\mathcal Q_X$。多输入张量可构成一个新对象。自由增加箭头会改变理论，因而下文会具体说明 $I_M$ 的选取。定义

$$
W_X(M)=\operatorname*{colim}_{i\in I_M}E_M(i).
$$

称 $W_X$ 为推前之前的 Ward 对象。线性取值函子为

$$
\mathcal W(M;V)=
\lim_{i\in I_M^{op}}\operatorname{Map}_{\mathcal Q_X}(E_M(i),p^*V).
$$

若底层微分为 $D$，严格链代表的闭性为 $d_V\lambda=\lambda D$。同伦相容性由极限编码。定义万有迹与其系数上同调

$$
\begin{aligned}
\mathbb U_{X/S}(M)&=p_!^{\rm pro}W_X(M),\\
\mathbb H_{\rm Ward}(M;V)
&=\operatorname{RHom}_{\mathcal Q_X}(W_X(M),p^*V),\\
H^a_{\rm Ward}(M;V)&=\pi_0\operatorname{Map}_{\mathcal P_S}(\mathbb U_{X/S}(M),V[a]).
\end{aligned}
$$

$\operatorname{RHom}$ 在此为 $k$ 线性映射复形，$V$ 按常 Pro 对象嵌入。对于一般 Pro 对象不先取逆极限再对偶。若 $\mathbb U=\{\mathbb U_\alpha\}$，映入常目标时取各 $\operatorname{RHom}(\mathbb U_\alpha,V)$ 的过滤余极限。

### 定理 1　余表示、基变换和系数的唯一性

对任意 $p$，自然等价

$$
\boxed{
\operatorname{Map}_{\mathcal P_S}(\mathbb U_{X/S}(M),V)\simeq
\mathcal W(M;V)
}
$$

确定一个存在且唯一到可缩选择的余表示对象。$p_!^{\rm pro}$ 保小余极限，按复合相容，对叠的余极限满足带系数的切除，沿仿射基变换有基变换公式。

**证明。** 对固定 $W$，$V\mapsto\operatorname{Map}_X(W,p^*V)$ 可达且保有限极限，因为 $p^*$ 正合且保余极限，$W$ 在某个正则基数下紧。由 SAG 定义 A.8.1.1 [1]，它正是一个 Pro 对象的对偶函子。映入每个常目标均将 $W$ 的余极限变成极限，故推前保余极限。对 Pro 输入用预合成 $p^*$ 定义推前，得到 $(qp)_!^{\rm pro}\simeq q_!^{\rm pro}p_!^{\rm pro}$。

若 $X=\operatorname{colim}_j X_j$ 在 $S$ 上成立，令 $p_j:X_j\to S$，$W_j=W|_{X_j}$。准凝聚复形下降给

$$
p_!^{\rm pro}W\simeq\operatorname*{colim}_j (p_j)_!^{\rm pro} W_j.
$$

对 $g:S'\to S$ 仿射，写 $X'=X\times_S S'$，投影为 $u,p'$。逐仿射检查 $u_*p'^*V\simeq p^*g_*V$，再用两次伴随，得

$$
p'_!{}^{\rm pro}u^*W
\simeq\operatorname{Pro}(g^*)p_!^{\rm pro}W .
$$

对任意基变换，将各仿射探针 $U\to S$ 上的 $(p_U)_!^{\rm pro}W_U$ 组织成 $\lim_{U\to S}\operatorname{Pro}(\mathcal Q_U)$ 中的相容族，指标采用拉回方向。此族与任意基变换相容。这里没有交换 Pro 与范畴极限。证毕。

**从局部系数刻画推前。** 固定仿射基 $S=\operatorname{Spec}R$。在所有带系数的叠 $(X,W)$ 上取协变函子，箭头是 $f:X\to Y$ 连同 $W\to f^*W'$。以下三个要求唯一决定推前及其相容映射。

1. 在仿射 $U=\operatorname{Spec}B$ 和完美 $B$ 模 $P$ 上，值为 $(\operatorname{Res}_R P^\vee_B)^{\vee,\rm pro}$。此处对任意 $R$ 模 $K=\operatorname{colim}K_i$，$K_i$ 完美，记 $K^{\vee,\rm pro}=\{K_i^\vee\}$。在这些对象的**全部箭头**上使用拉回、对偶和限制标量所诱导的自然映射。
2. 固定仿射时保系数的过滤余极限。
3. 对 $X$ 上相容限制的系数，取所有仿射探针的余极限。

事实上，在第一项测试 $V$ 得 $\Omega^\infty(P_B^\vee\otimes_R V)$，即 $\operatorname{Map}_B(P,B\otimes_R V)$，故规范化对所有箭头自然。每个 $B$ 模均为完美模的过滤余极限，所以第二项决定仿射上的所有值。对仿射间的拉回比较，只需在目标系数的完美生成元上检验，因为拉回保过滤余极限且保完美对象。一般箭头分解为同纤维内的系数映射和拉回识别的箭头，第三项把这些比较传到所有叠。整个构造由函子性余极限给出，同样适用于变换与高阶同伦。对非仿射基，此刻画逐探针适用。

**Pro 不能随意去掉。** 取 $X=\operatorname{Spec}k[t]$，$S=*$，$W=\mathcal O_X$。余表示是 $\{(k[t]_{\le r})^\vee\}_r$。测试函子不保无限积，因为 $(\prod k)[t]\to\prod k[t]$ 的像不含 $(t^n)_n$。因此普通复形一般不足以表示所有取值。即使代表物是普通复形，也不自动保张量积，第 4 节给出有限反例。

## 2. 几何公理　联合插入的切除

固定 $n\ge1$，以光滑、无边界、第二可数的标架 $n$ 维流形为对象，以光滑标架嵌入的空间为态射，得到无穷范畴 $\mathcal M_n$。取其中由有限个 $\mathbb R^n$ 的不交并组成的满子范畴 $\mathcal D_n$，包括空流形，记嵌入为 $j$。取任意容许小余极限的目标无穷范畴 $\mathcal V$。这里允许 $\mathcal V=\mathcal P_S$，无须为它选择幺半结构。

**盘系数据。** 给出一个函子 $\rho:\mathcal D_n\to\mathcal V$。于是除单盘外，每个有限族的联合插入及它们如何融合都已经指定。$\rho$ 暂不要求把不交并送到张量积。

对 $F:\mathcal M_n\to\mathcal V$ 考虑三条公理。

* **局部归一化。** 指定函子等价 $j^*F\simeq\rho$，包含同位、嵌套、置换和全部高阶同伦。
* **领圈切除。** 在有限把手型流形中，对每个领圈缝合 $M=M_-\cup_C M_+$，$C=N\times\mathbb R$，要求规范增广
  $$
  \boxed{
  \left|[q]\longmapsto
  F(M_-\sqcup C^{\sqcup q}\sqcup M_+)\right|
  \xrightarrow{\ \sim\ }F(M).
  }
  $$
  要求适用于含任意有限把手型不交背景的缝合。领圈数据取带投影到区间的标准形式 [2]。内部面把相邻领圈压入一个领圈，首末面压入两端，退化插入空槽。用区间中有序小区间的操作给出相干 bar 图。$q=0$ 时取两端的不交并。
* **穷尽连续性。** 若 $M=\bigcup_{i\ge0}M_i$ 是递增开穷尽，则 $\operatorname{colim}_i F(M_i)\simeq F(M)$。

记只满足后两条的函子组成的满子范畴为 $\operatorname{Exc}_n(\mathcal V)$。所有嵌入同伦已编码在 $\mathcal M_n$ 中。

### 定理 2　存在唯一性和全部映射空间

$$
\boxed{
j^*:\operatorname{Exc}_n(\mathcal V)
\xrightarrow{\ \sim\ }
\operatorname{Fun}(\mathcal D_n,\mathcal V).
}
$$

逆函子由下式给出

$$
\mathbb U_\rho(M)=
\operatorname*{colim}_{(U\hookrightarrow M)\in(\mathcal D_n)_{/M}}\rho(U).
$$

所以固定盘系上的识别后，满足三条公理的延拓空间可缩。对两套数据，限制诱导自然变换空间的等价

$$
\operatorname{Map}_{\operatorname{Fun}(\mathcal M_n,\mathcal V)}
(\mathbb U_\rho,\mathbb U_\sigma)
\simeq
\operatorname{Map}_{\operatorname{Fun}(\mathcal D_n,\mathcal V)}
(\rho,\sigma).
$$

**证明，存在性。** 记 $\mathcal P(\mathcal D_n)$ 为空间值预层范畴，$y$ 为 Yoneda 嵌入。它带不交并诱导的 Day 卷积，$y$ 强对称幺半且卷积分别保余极限 [3]。因此可将 Ayala–Francis 的因子化同调切除定理用于盘代数 $y$ [2]。得到

$$
Y(M)=\operatorname*{colim}_{U\hookrightarrow M}y(U)
\simeq\operatorname{Emb}^{\rm fr}(-,M)|_{\mathcal D_n}.
$$

第二个识别来自预层的元素范畴与 Yoneda 稠密性。$Y$ 是强幺半函子。故其张量切除中的双边 bar 第 $q$ 项恰好为 $Y(M_-\sqcup C^{\sqcup q}\sqcup M_+)$。因预层的自由余完备性，$\rho$ 唯一延拓为保余极限的 $\bar\rho:\mathcal P(\mathcal D_n)\to\mathcal V$。对上式作用 $\bar\rho$，它保几何实现。于是 $\mathbb U_\rho=\bar\rho Y$ 满足领圈切除。这里没有假定 $\bar\rho$ 保卷积。

对穷尽，在一个 $r$ 盘系上检验 $Y$ 即可。标架盘嵌入空间由有序构型空间计算，取中心和标架导数，缩小源盘得到等价的芽模型，标架使线性标架选择的同伦纤维可缩。任意紧参数族的有限构型都落在某个 $M_i$ 中，同伦也一样。因此 $\operatorname{colim}_iY(M_i)\simeq Y(M)$，再作用 $\bar\rho$。局部归一化由 $j$ 全忠实得到。

**证明，唯一性。** 令 $F$ 满足切除与连续性。只需证明余单位 $\operatorname{Lan}_j j^*F\to F$ 逐物等价。它在全部有限盘系上已成立。对有限把手呈现，按 $(h_n,h_{n-1},\dots,h_1)$ 的字典序归纳，$h_i$ 是指标为 $i$ 的把手数。不计零把手。

移去最后一个正指标 $a$ 把手，后续零把手可并入不交背景。把手的内部为一个盘，连接领圈为 $S^{a-1}\times\mathbb R^{n-a+1}$，两端与领圈均取继承的标架。领圈可用零把手和一个指标 $a-1$ 的把手表示。$a=1$ 时为两个盘。每个 bar 项是剩余部分、不交的 $q$ 个领圈以及一个盘。它严格减少了一个指标 $a$ 的把手，增加的把手指标全较低。因此即使 $q$ 任意大，每个单纯层的归纳假设仍成立。两端取几何实现并用切除，得原流形上的比较。对一般流形用适当的有下界的固有 Morse 函数的正则子水平开集穷尽，再用连续性。单位和余单位都为等价，命题成立。证毕。

这个定理允许同时检验任意相容多盘操作，不能由“只有一个盘值的同构”代替。它也没有要求一个解析 CFT 在改变模参数或传播时间时保持不变。

## 3. 相对因子化同调与缝合

### 定理 3　相对万有迹

设 $A:\mathcal D_n\to\mathcal Q_X$ 是盘代数，即强对称幺半函子。$\mathcal Q_X$ 的张量积分别保余极限。取

$$
\rho_A(U)=p_!^{\rm pro}(A(U)),\qquad
\mathbb U_{X/S}(M;A)=p_!^{\rm pro}\left(\int_M A\right).
$$

于是

$$
\boxed{
\mathbb U_{X/S}(M;A)
\simeq\operatorname*{colim}_{U\hookrightarrow M} \rho_A(U)
\simeq\mathbb U_{\rho_A}(M).
}
$$

因此定理 2 给出存在唯一性，且计算所有常目标的 Ward 取值。若 $M=M_-\cup_C M_+$，记 $B=\int_C A$，$E_\pm=\int_{M_\pm} A$，则

$$
\boxed{
\mathbb U_{X/S}(M;A)
\simeq
\left|[q]\mapsto
p_!^{\rm pro}\left(E_-\otimes B^{\otimes q}\otimes E_+\right)
\right|.
}
$$

**证明。** 第一式用定理 1 的保余极限性质。对切除，推前之前的函子为对称幺半，联合不交并的值即括号内的张量积。应用定理 2。对两次带不交领圈的切割，可以先在推前之前用张量切除，得到共同的双单纯 bar，交换实现次序得到同一个余极限。任意有限批可同时取相容领圈的切割同理，余极限的泛性给出高阶相容性。证毕。

**由局部计算相对迹的统一公式。** 当 $S=\operatorname{Spec}R$ 时，记 $U=\operatorname{Spec}B\to X$ 为背景探针，$D\hookrightarrow M$ 为时空盘系。把两种指标明确区分。令 $P$ 变化于映向 $A(D)|_U$ 的完美 $B$ 模组成的切片范畴。则

$$
\boxed{
\mathbb U_{X/S}(M;A)\simeq
\operatorname*{colim}_{D\hookrightarrow M}
\operatorname*{colim}_{U\to X}
\operatorname*{colim}_{P\to A(D)|_U}
\left(\operatorname{Res}_R P_B^\vee\right)^{\vee,\rm pro}.
}
$$

最内层是完美对象生成模范畴的过滤余极限。改变背景时把 $P$ 一同拉回，改变盘系时把 $P$ 的结构映射后合成。先用定理 1 在每个盘系上计算，再用定理 2，得到公式。由此可在两个方向检验独立的构造。若一个构造对每个盘系通过同一带系数的推前规则取值，且该规则满足定理 1 的三项刻画，再有领圈切除与连续性，则仿射完美系数上的相干识别唯一延拓到全局。只要求固定某个代数的盘值时，不需要加入系数变量的公理。

**万有迹中真正的迹映射。** 对每个盘嵌入 $e:D\hookrightarrow M$，余极限锥给出

$$
\iota_e:A(D)\longrightarrow \int_M A,\qquad
j_e:\rho_A(D)\longrightarrow\mathbb U_{X/S}(M;A).
$$

任意相容的 $V$ 值线性取值都唯一到可缩选择地分解为 $j_e$ 后接同一个 $\lambda:\mathbb U_{X/S}(M;A)\to V$，这里相容性要求作用在全部盘系上。对 $S=X=*$ 上集中在零次的普通结合代数和标准标架圆周，单区间的 $\iota_e$ 就是 $a\mapsto a\in C_0(A)$。一条将两个有序插入绕过切口的链给出

$$
b(a_0\otimes a_1)=a_0a_1-a_1a_0,
\qquad H_0(\mathbb U(S^1;A))=A/[A,A].
$$

因此普通迹来自零次商，高次链记录这些关系的相容同伦。圆周闭合的普遍性属于整族插入映射。附加旋转等变性后才出现下文的循环版本。

**三条推论。**

1. 若 $A$ 为 $E_1$ 代数，采用标准标架圆周 [2, 定理 3.19]，则 $\mathbb U_{X/S}(S^1;A)\simeq p_!^{\rm pro}\mathbb{HH}_X(A)$。给切口单独指定双模 $N$ 时，闭合的系数模型为 $p_!^{\rm pro}(N\otimes_{A^e}^{\mathbb L} A)$。后一式要求真的有这个双模，普通带系数的链未必有旋转作用。
2. 对带给定圆周作用的 $C$ 及平凡目标，$\operatorname{Map}_{S^1}(C,\operatorname{triv}V)\simeq\operatorname{Map}(C_{hS^1},V)$。反向的等变映射满足 $\operatorname{Map}_{S^1}(\operatorname{triv}V,C)\simeq\operatorname{Map}(V,C^{hS^1})$。普通 Hochschild 链上的这两种构造分别给循环链和负循环链 [4]。轨道可在 Pro 推前前后交换，不动点一般不能这样交换。
3. 对满足标准乘积推前假设的有限型标架乘积 $M\times N$，令 $A_N(U)=\int_{U\times N} A$。则 $\mathbb U_{X/S}(M\times N;A)\simeq p_!^{\rm pro}\int_M A_N$。这是 [2] 命题 3.23 的应用。它不同于把两个独立计算的万有迹直接相乘。

**接入 BV。** 若给定盘系上的 $BD_0$ 代数图 $\mathcal B$，其底层量子复形由不交运算组成盘代数 $A$，则把 $p$ 取在 $k[\hbar]$ 上，在严格代数性模型下还可写成

$$
\mathbb U_{X/S}(M;\mathcal B)
\simeq
\left|[q]\mapsto
\operatorname*{colim}_{U\hookrightarrow M}
p_!^{\rm pro}\,\mathrm{ob}\big(F T^q G\mathcal B(U)\big)
\right|.
$$

这里 $F\dashv G$ 为 $BD_0$ 包络与遗忘到次数 $1$ 的 Lie 代数之间的伴随，$T=GF$，$\mathrm{ob}$ 忘到底层复形。$G$ 保守并保几何实现，仿射上由操作子代数的筛余极限（sifted colimits）计算，沿背景下降仍成立。标准增广消解在 $G$ 后有额外退化，故实现回原对象。与盘指标交换余极限即得上式。此处要求系数图中的箭头是 $BD_0$ 态射。在仅给定线性推前时须另行给出相干比较。

以 $k[\hbar]$ 为基，包络微分中两槽收缩带 $\hbar$ [5]。在平坦胞腔模型中，每一层忘到底层复形后等于相应次数 $1$ 的 Lie 代数 $\mathfrak l$ 经退移后所得普通 dg Lie 代数 $\mathfrak l[-1]$ 按 $\hbar$ 缩放括号的 CE 链，亦等于其普通包络代数带双侧增广系数的 Hochschild 链。外层面仍由伴随给出，包含同点乘法。不能直接把不满足 Leibniz 公式的量子同点乘法当作 $E_1$ 链乘法。形式完成可以在各 $\hbar^r$ 截断上先实现，再组成相容塔。一般不交换无限乘积与实现。

### 3.1 对偶的 Ward 上同调公理及计算

对任意 $\rho:\mathcal D_n\to\mathcal P_S$ 定义
$\mathbb H_\rho(M;V)=\operatorname{RHom}_{\mathcal P_S}(\mathbb U_\rho(M),V)$。对常目标按第 1 节的过滤余极限取值。该理论有以下性质。

1. **系数正合性。** 对 $V$ 的余纤维序列得到上同调长正合列。对联合盘系函子的逐点余纤维序列也得到长正合列，方向反转。这后一项针对线性盘系数据，对代数范畴中的推出图需另行检验底层线性图是否正合。
2. **相对上同调。** 对标架嵌入 $L\hookrightarrow M$，定义 $\mathbb H_\rho(M,L;V)=\operatorname{fib}(\mathbb H_\rho(M;V)\to\mathbb H_\rho(L;V))$。对 $J\hookrightarrow L\hookrightarrow M$，依次得到 $\mathbb H_\rho(M,L;V)\to\mathbb H_\rho(M,J;V)\to\mathbb H_\rho(L,J;V)$ 的纤维序列。
3. **连续性。** 若 $M=\bigcup_i M_i$ 是递增开穷尽，则 $\mathbb H_\rho(M;V)\simeq\lim_i\mathbb H_\rho(M_i;V)$。对可数塔，取第 $a$ 次上同调得到
   $$
   0\to\lim_i^1 H_\rho^{a-1}(M_i;V)
   \to H_\rho^a(M;V)\to\lim_i H_\rho^a(M_i;V)\to0 .
   $$
   这给出了从有限区域延拓到无穷时空时，过早取上同调群可能遗漏的项。
4. **缝合。** 令 $K^p=\mathbb H_\rho(M_-\sqcup C^{\sqcup p}\sqcup M_+;V)$，则
   $$
   \mathbb H_\rho(M;V)\simeq\operatorname{Tot}(K^\bullet).
   $$
   若所有 $K^p$ 的上同调有统一下界，按余单纯次数过滤给出收敛谱序列
   $$
   E_1^{p,q}=N^p H^q(K^\bullet)\ \Longrightarrow\ H^{p+q}_\rho(M;V).
   $$
   这里 $N^p$ 是所有余退化的核之交。第一微分是各余面映射的交错和，因而直接由缝合操作计算。

**证明。** 左 Kan 延拓逐点保余极限，稳定目标的映射复形在第一变量上将余极限变成极限，在第二变量上保有限极限。前两项随即来自稳定性和复合态射的纤维序列。第三项把可数塔的极限写成乘积上恒等减移位的纤维，取上同调即得。最后一项对定理 2 的切除取映射复形。部分全化塔第 $p$ 层到前一层的纤维为规范化项 $(N^p K^\bullet)[-p]$，可由余退化分裂和单形模边界为 $p$ 维球面得到。统一下界使纤维的上同调下界随 $p$ 趋于正无穷，所以每个固定总次数的塔最终稳定。没有此条件时保留全化公式，谱序列的强收敛需另作检验。证毕。

## 4. 一个完整算例　同一单盘数据，不同的圆周同调

令 $p:BG\to *$，其中 $G=C_2$。特征零下取群余不变量是正合的，平均算子将它自然识别为不变量。在这个例子中 Pro 推前就是取同伦轨道，落在普通复形中。设 $V=k^d$，生成元在 $V$ 上按负号作用。取交换代数

$$
A=k\oplus V,\qquad V^2=0.
$$

它与常数盘代数 $k$ 的投影后真空和单盘数据完全相同，均为 $k$。但

$$
\rho_A(D\sqcup D)=k\oplus(V\otimes V),\qquad
\rho_A(D)\otimes\rho_A(D)=k.
$$

两个带电插入可形成中性组合。这里的群只在共享背景上同时作用一次。若对每盘单独平均，就先删掉了组成该组合的向量。

### 4.1 全部次数的计算

用正规化 Hochschild 链。单位部分贡献一个零次 $k$。其余按非单位因子总数 $m\ge1$ 分块。每块只有两个次数

$$
\underbrace{k\otimes V^{\otimes m}}_{\text{degree }m}
\xrightarrow{\ b\ }
\underbrace{V\otimes V^{\otimes(m-1)}}_{\text{degree }m-1}.
$$

把两侧识别为 $V^{\otimes m}$，令 $\tau$ 把末因子移到最前。中间面因 $V^2=0$ 消失，两端面给出

$$
b=1+(-1)^m\tau.
$$

群作用为 $(-1)^m$，故取相容取值后只剩偶数 $m$。令 $W_m=\ker(1+\tau)$，$m$ 为正偶数。由于 $\tau^m=1$，有限阶投影

$$
e_m=\frac1m\sum_{j=0}^{m-1}(-1)^j\tau^j
$$

将余核也规范识别为 $W_m$。所以

$$
\boxed{
\mathbb U_{BG/k}(S^1;A)
\simeq k\oplus
\bigoplus_{r\ge1}
\left(W_{2r}[2r-1]\oplus W_{2r}[2r]\right).
}
$$

这是由 $e_m$ 给出的分裂。补空间上 $1+\tau$ 可逆。每个 $\tau^j$ 固定的基字数是 $d^{\gcd(m,j)}$，故

$$
\dim W_m=\frac1m\sum_{j=0}^{m-1}(-1)^j d^{\gcd(m,j)} .
$$

$d=2$ 时得到如下各阶维数。

| 同调次数 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 常数模型 $k$ | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| $A=k\oplus k^2$ 的联合模型 | 1 | 1 | 1 | 4 | 4 | 10 | 10 | 34 | 34 |

特别地 $H_1\cong\Lambda^2 V$，用两个在群生成元作用下变号的基向量 $x,y$ 可写出代表 $x|y-y|x$。$x,y$ 的上链次数均为零，群的符号和 Koszul 符号彼此独立。

### 4.2 旋转后发生了什么

在上述偶数权重块的低次项，Connes 算子在正规化链上为

$$
B=\sum_{j=0}^{m-1}(-1)^j\tau^j=m e_m.
$$

高次项以单位开头，$B$ 为零。故分裂为混合复形的分裂。在 $W_m$ 上，$B$ 从低次到高次为同构。用上链 $|u|=2$，循环模型取 $C[u^{-1}]$ 和 $b+uB$，乘 $u$ 在常数槽为零。每个正偶数权重的高次副本全被相邻低次副本配对，只有常数槽的低次副本保留。因此

$$
\boxed{
\mathbb U_{BG/k}(S^1;A)_{hS^1}
\simeq
\bigoplus_{j\ge0}k[2j]\oplus
\bigoplus_{r\ge1}W_{2r}[2r-1].
}
$$

这里计算的是 $BG$ 上同一背景下的圆周迹及其旋转轨道，没有对 $LBG$ 的所有扭转扇区求和。若另行引入群单值变换并计入全部扭转扇区，将出现交叉积代数的 Hochschild 链，见[前稿第 6 节](https://github.com/chah-p7/gravity-cft-reconstruction/blob/4e11b838fee58176d485976ddf517854f80e73bc/notes/derived-stack-bv-trace.md)。

## 5. 怎样从迹恢复系数与多输入操作

在额外的对偶性条件下，带探针的取值可以恢复被投影掩盖的信息。令 $p:X\to\operatorname{Spec}k$。假设

1. $\mathcal Q_X\simeq\operatorname{Ind}(\mathcal K)$，其中 $\mathcal K=\operatorname{Perf}(X)$ 为紧的、可对偶的生成对象组成的小稳定幂等完备范畴。
2. $p_*$ 有右伴随 $p^!$，给定 $p^!V\simeq\omega_p\otimes p^*V$，其中 $\omega_p$ 可逆。

### 定理 4　探针重构

对 $W\in\mathcal Q_X$，把全部完美探针 $P$ 的带系数迹组成反变函子

$$
\mathcal Y_W(P)=p_!^{\rm pro}
(W\otimes P^\vee\otimes\omega_p^{-1}).
$$

则这些值都由普通复形表示，且

$$
\mathcal Y_W(P)\simeq p_*(W\otimes P^\vee)
\simeq\operatorname{RHom}_X(P,W).
$$

因而 $W\mapsto\mathcal Y_W$ 全忠实。在由可表函子的过滤余极限组成的本质像上，张量积由 $k$ 线性 Day 卷积恢复。

**证明。** 向 $V$ 作映射，用 $\omega_p$ 的可逆性将右端目标改写为 $p^!V$，移去 $\omega_p^{-1}$ 后用伴随。这给出第一式。第二式来自对偶性。若 $W\simeq\operatorname{colim} P_i$ 是完美对象的过滤余极限，由紧性得 $\mathcal Y_W\simeq\operatorname{colim} y(P_i)$。由丰富 Yoneda 引理

$$
\operatorname{Map}(\mathcal Y_W,\mathcal Y_{W'})
\simeq
\lim_i\operatorname{Map}_X(P_i,W')
\simeq\operatorname{Map}_X(W,W').
$$

这里取 $k$ 线性丰富的自然变换。卷积在两个可表对象上给 $y(P\otimes Q)$，再按两变量分别延拓到过滤余极限。因此自然多输入映射

$$
\mathcal Y_{W_1}\star\cdots\star\mathcal Y_{W_s}\longrightarrow
\mathcal Y_{W_0}
$$

与 $W_1\otimes\cdots\otimes W_s\to W_0$ 的映射空间等价，复合与置换也相容。证毕。

举例，对特征零下的有限群 $G$，$\omega_p=\mathbf1$，取全部不可约表示及相应的线性结构即可得到重数空间 $(W\otimes P^\vee)^G$。第 4 节中取符号表示作探针就恢复 $V$。一般理论还须保留探针间的自然性与融合，光有一张重数表无法恢复 OPE。该定理重构可观测量及已探测到的运算。若要重构 BV 作用量，仍需局域源和接触结构满足相应的识别条件。

### 5.1 即便允许任意张量探针，也可能有非零对象完全不可见

先固定允许的目标为 $p^*V$。令 $S=\operatorname{Spec}k$，

$$
B=k[t_1,t_2,\ldots],\quad X=\operatorname{Spec}B,\quad
Z=B/(t_1,t_2,\ldots)\cong k .
$$

则 $Z\ne0$，但对所有 $P\in\operatorname{Mod}_B$ 都有

$$
\boxed{p_!^{\rm pro}(Z\otimes_B^{\mathbb L}P)=0.}
$$

**证明。** 令 $Z_n=B/(t_1,\ldots,t_n)$。前 $n$ 个变量形成正则序列，有限 Koszul 消解及对偶给出 $Z_n^\vee\simeq Z_n[-n]$，其中选用变量的给定顺序平凡化行列式线。又 $Z\simeq\operatorname{colim}_n Z_n$。对任意甚至无界的 $k$ 复形 $V$，有

$$
\operatorname{RHom}_B(Z,B\otimes_k V)
\simeq\lim_n\big(Z_n^\vee\otimes_k V\big).
$$

忘到 $k$ 复形时，每个 $Z_{n+1}^\vee\to Z_n^\vee$ 都零伦，因为两侧集中在不同次数且 $k$ 为域。张量 $V$ 后仍然零伦。塔的同伦极限由乘积上恒等减移位的纤维计算，移位零伦，故极限消失。忘却 $B$ 作用保极限且保守，所以内 Hom 也为零。再用张量与内 Hom 的伴随，对所有 $V$ 测试就得结论。这里没有把无限张量移入逆极限。证毕。

**两个局部代数也会不可区分。** 取交换平方零扩张 $A=B\oplus Z$，同常数代数 $B$ 作比较。对每个有限盘系，增广 $A^{\otimes_B r}\to B$ 的纤维是含至少一个 $Z$ 的有限直和。全部张量都取导出意义，故证明也涵盖高阶 Tor。每项同任意固定 $P$ 张量后再推前均消失。增广自然地与所有盘运算交换，故定理 2 给出对一切 $M,P$ 的等价

$$
p_!^{\rm pro}\left(\left(\int_M A\right)\otimes_B P\right)
\simeq
p_!^{\rm pro}\left(\left(\int_M B\right)\otimes_B P\right).
$$

可是在单盘上 $A\to B$ 的纤维就是非零的 $Z$。这个反例还满足 $\mathcal Q_X=\operatorname{Ind}(\operatorname{Perf}(X))$。单独要求完美对象紧生成，不能保证定理 4 的结论。它与第 4 节不同，丢失在此发生于允许的目标族本身，增加盘数无法修复。

**一般判据。** 对任意 $p$，定义

$$
\mathcal I_p=
\{W\in\mathcal Q_X\mid
p_!^{\rm pro}(W\otimes P)=0\ \text{for all }P\in\mathcal Q_X\}.
$$

这是闭于小余极限的稳定张量理想。它又恰为所有对每个 $V$ 都满足
$\underline{\operatorname{Hom}}_X(W,p^*V)=0$ 的对象。前一条由张量分别保余极限和推前正合得到。后一条来自对 $P$ 的张量与内 Hom 伴随，以及 Yoneda 引理。于是给定比较 $f:W\to W'$，其全部探针迹都是等价，当且仅当 $\operatorname{cofib}(f)\in\mathcal I_p$。这也说明 $\mathcal I_p=0$ 等价于所有探针联合保守。全忠实要求进一步控制映射空间，第 5 节的对偶性假设正是一个充分条件。

### 5.2 改变目标后怎样恢复全部系数

对任意导出叠 $X$ 和每个仿射探针 $u:U=\operatorname{Spec}B\to X$，记 $q:U\to\operatorname{Spec}k$。保留附加的取值

$$
V\longmapsto
\operatorname{Map}_X(W,u_*q^!V),
\qquad q^!V=\operatorname{RHom}_k(B,V),
$$

右边的复形带由 $B$ 在自身上的乘法诱导的作用。$u_*$ 是 $u^*$ 的右伴随，此处无须 $u$ 本身仿射。$q^!$ 是限制标量的右伴随。由两次伴随

$$
\operatorname{Map}_X(W,u_*q^!V)
\simeq \operatorname{Map}_k(q_*u^*W,V).
$$

**恢复命题。** 保留这些取值的 $k$ 线性丰富结构、$B$ 作用以及仿射间的相干限制数据，即可全忠实地恢复 $W$。具体地，对每个 $u$ 用 Yoneda 得到 $q_*u^*W$。在目标 $q^!V$ 上用乘法预合成并保留全部高阶相干性，恢复代表物上的 $B$ 模结构。对 $v:\operatorname{Spec}B'\to U$，由 $u^*W\to v_*v^*u^*W$ 诱导限制，伴随后得到 $B'\otimes_B u^*W\simeq(uv)^*W$。最后用 $\mathcal Q_X\simeq\lim_{U\to X}\operatorname{Mod}_B$，在对象和映射空间上同时下降。逐仿射保留多输入自然变换，便由各 $\operatorname{Mod}_B$ 上的张量积和拉回的强幺半性恢复相应运算。证毕。

在上例取 $u=\mathrm{id}_X$，$W=Z$，新取值由 $k$ 表示，能检测到丢失的原点模。这项修复扩大了允许取值的目标。它没有从先前已经消失的迹中反演出信息。这里的 $U\to X$ 改变被考察的背景区域，与只对 $S$ 作基变换是两种操作。原始万有迹仍然只分类目标为 $p^*V$ 的相容线性取值。

## 6. 随位置和尺度变化的场论

普通的解析 CFT 会感知领圈宽度和复结构。若只用标架嵌入的同伦类型作指标，这些变化可能已经消失。因此在固定几何 $M$ 上保留开集、包含和实际的传播映射。

称 $\{U_i\}$ 为 $U$ 的 Weiss 覆盖，若 $U$ 的每个有限子集整体落在某个 $U_i$ 中。取一个开集基 $\mathcal B$，含空集，闭于有限交，且每个 $U$ 由其中的 $\mathcal B$ 元素作 Weiss 覆盖。比如在 $\mathbb R^n$ 中用有限不交开凸集的并。对一般流形可直接使用全体开集，或选定满足条件的局部基。

### 定理 5　Weiss 版本的唯一延拓

$\mathcal V$ 值 Weiss 余层由在 $\mathcal B$ 上的限制唯一决定。逆构造为

$$
F(U)=\operatorname*{colim}_{V\in\mathcal B,\ V\subseteq U}\rho(V),
$$

其中 $\rho$ 在基底内已满足 Weiss 下降。此处采用 Čech 下降，包含高阶同伦。可对照 [6] 命题 2.4.10。

**证明。** 记 $\mathcal B(U)$ 为上式的指标偏序。对给定 Weiss 覆盖 $\{U_i\}$，令 $\mathcal B_0\subset\mathcal B(U)$ 为包含在某个 $U_i$ 中的基开集。将左 Kan 延拓公式代入 Čech 图，其实现为 $\operatorname{colim}_{\mathcal B_0}\rho$。为见此，先用基底的 Yoneda 预层。逐个 $V$ 检验，出现的指标是所有满足 $V\subseteq U_i$ 的 $i$ 的非空有限列表构成的 Čech 单形。若 $V\in\mathcal B_0$，该单形可缩。其余为空。随后沿 $\rho$ 作保余极限延拓即可。

对每个 $W\in\mathcal B(U)$，$\mathcal B_0\cap\mathcal B(W)$ 是 $W$ 的 Weiss 覆盖，且闭于有限交。用基底下降及同一 Čech 计算，得 $\rho(W)\simeq\operatorname{colim}_{V\in\mathcal B_0\cap\mathcal B(W)}\rho(V)$。由 Kan 延拓的传递性得到 $F(U)$，故延拓满足下降。反向对给定余层取全部基开集的覆盖，同理即得公式。证毕。

若另给不交乘法，必须检验它们也可延拓。例如在基底闭于有限不交并、目标张量分别保余极限时，可按每个互不相交的输入开集分别延拓，结合与置换逐个基对象验证。在只有 Pro 取值的情况下，继续保留联合不交数据。Weiss 下降本身不保证反射正性、迹类收敛或解析领圈切除。

## 7. 从手征代数出发的全部次数比较

本节用另一种几何。取特征零域上光滑连通完备代数曲线 $\Sigma$，采用 Francis–Gaitsgory [7] 的右微分模、非幺手征 Lie 代数和约化 CE 约定。记 $\operatorname{Ran}\Sigma$ 为非空有限配置所用的 Ran 对象。$\star$ 和 $\mathrm{ch}$ 是其微分模范畴上的两种张量结构。手征运算含不交配置向碰撞对角的延拓信息。以下不把一般 CFT 直接当作局部常值盘代数。

### 7.1 包络情形

令 $L$ 为 $\Sigma$ 上的 $\star$-Lie 代数，即 [7] 定义 2.4.2 中支撑在主对角上的对象。置

$$
\mathfrak g_L=\Gamma_{\rm dR}(\operatorname{Ran}\Sigma,L)^{\rm Lie},
\qquad F(L)=U^{\rm ch}(L).
$$

若底层主对角对象来自 $L_\Sigma$，则 $\mathfrak g_L$ 的底层复形是 $\mathrm R\Gamma_{\rm dR}(\Sigma,L_\Sigma)$。独立地定义平凡系数的约化 Ward 同调

$$
R_\Sigma(L)=
\operatorname{fib}\left(k\otimes_{U(\mathfrak g_L)}^{\mathbb L}k\longrightarrow k\right).
$$

这是去掉空槽的导出余不变量。由 CE 消解，它等价于 $\widetilde C_*^{\rm CE}(\mathfrak g_L)$，也等价于双侧增广系数 Hochschild 链的约化部分。

**已有比较定理。** Francis–Gaitsgory 的推论 6.4.4 给出

$$
\boxed{\int_\Sigma^{\rm ch}F(L)\simeq R_\Sigma(L).}
$$

关键在于其命题 6.1.2 先在 Ran 微分模层面识别包络的手征 Chevalley 对象和 $L$ 的 $\star$-Chevalley 对象。然后用引理 6.3.2 的 $\star$ 幺半性及命题 6.3.6 得到上述比较。这一步是实际的几何输入，单靠零次共形块的维数不能推出。

### 7.2 定理 6　由手征包络消解一般手征代数

写 $F\dashv G$ 为手征包络和遗忘到 $\star$-Lie 代数的伴随，$T=GF$。对上述约定下任意非幺手征 Lie 代数 $A$，令

$$
\mathfrak g_q=
\Gamma_{\rm dR}(\operatorname{Ran}\Sigma,T^q GA)^{\rm Lie}.
$$

则有自然的全次数公式

$$
\boxed{
\int_\Sigma^{\rm ch}A
\simeq
\left|[q]\longmapsto\widetilde C_*^{\rm CE}(\mathfrak g_q)\right|.
}
$$

**必须给出右侧的全部面。** 记 $K_{\rm ch}$、$K_\star$ 为取相应 Chevalley 对象后忘到 Ran 微分模的函子。用 [7] 命题 6.1.2 的自然等价 $e_L:K_{\rm ch}(FL)\simeq K_\star(L)$ 定义

$$
K_\star(TL)\xrightarrow{e_{TL}^{-1}}K_{\rm ch}(FTL)
\xrightarrow{K_{\rm ch}(\epsilon_{FL})}K_{\rm ch}(FL)
\xrightarrow{e_L}K_\star(L).
$$

这里 $\epsilon$ 为余单位。此式把 $K_{\rm ch}F$ 的右 $T$ 作用连同全部相容同伦传给 $K_\star$。取 de Rham 全局化后，得到 $R_\Sigma T\to R_\Sigma$。右侧于是成为双边 bar
$\operatorname{Bar}(R_\Sigma,T,GA)$。首面为这个作用，中间面为单子乘法，末面为 $GA$ 的代数结构，退化为单子单位。因此先有局域融合面，再取全局 CE 实现。把每个 $\mathfrak g_q$ 单独列出来还不够。

**证明。** [7] 第 6.1.1 节、定理 6.4.2 与推论 6.4.3 给出上述伴随。$G$ 保持底层 Ran 微分模，因而保守。两侧遗忘到底层都计算筛余极限 [7, §3.2.6]。主对角上的支撑条件在这些余极限下封闭，因为主对角推前全忠实且保余极限。于是 $G$ 保几何实现。把 $[q]\mapsto FT^q GA$ 增广到 $A$，施加 $G$ 后由伴随单位给出额外退化，故实现回 $A$。

在 [7] 的连续范畴约定下，手征同调保几何实现。具体地，约化 Chevalley 链的长度过滤各分次由有限个张量槽、移位及对称群余不变量给出。张量分别保余极限，单纯指标的对角同尾，故这些分次保几何实现。有限过滤段由稳定性归纳，再取过滤余极限。Ran 上的 de Rham 推前是连续函子 [7, §§1.3–1.4、6.3]。将手征同调作用于上述增广消解，逐层用第 7.1 节的比较，并按指定右作用识别各面，得到公式。证毕。

**唯一性。** 在保几何实现的函子中，只要给出在全部包络对象构成的满子范畴上的相干识别，便唯一决定其余值及自然变换。理由是每个输入有上述函子性包络消解，任意自然变换可逐层作用再实现。在包络输入上，原变换对增广也自然，故恢复原变换。同一论证适用于任意参数单形。这里要求包含包络对象间的全部箭头，尤其是外层余单位。若只给 $L$ 的普通态射上的 CE 函子，这条唯一性不适用。

这给出一种保留局域碰撞数据的 Ward 消解。其外层面使用已有的手征运算，故不能从无插入的普通 Lie 代数同调直接重构未知 OPE。

### 7.3 一个高阶类

取 $\Sigma=\mathbb P^1$，$L_\Sigma=\mathfrak{sl}_2\otimes\mathcal D_\Sigma$ 的无中心流代数，参见 [7, 注 6.4.7]。在右微分模约定中，诱导模的 de Rham 复形由 $\mathcal D_\Sigma\otimes_{\mathcal D_\Sigma}^{\mathbb L}\mathcal O_\Sigma$ 计算。因而

$$
\mathfrak g_L\simeq\mathfrak{sl}_2\otimes\mathrm R\Gamma(\mathbb P^1,\mathcal O)
\simeq\mathfrak{sl}_2.
$$

常数流的括号仍为 $\mathfrak{sl}_2$ 的括号。在基 $h,e,f$ 下，$\Lambda^2\mathfrak g_L\to\mathfrak g_L$ 将 $h\wedge e,h\wedge f,e\wedge f$ 分别送到 $2e,-2f,h$，是同构。故上一微分 $\Lambda^3\to\Lambda^2$ 由平方为零而消失。于是

$$
\int_{\mathbb P^1}^{\rm ch}U^{\rm ch}(L)\simeq k[3].
$$

在连通情形补回空插入，按 [7, 注 6.4.6] 的约定得到 $k\oplus k[3]$。普通零次对偶只看到 $k$，导出对偶还含 $k[-3]$。这个计算只针对未取商的包络。正整数能级的简单 WZW 商需要另外计算。带点模插入、中心特征的专门化、左右手征配对、结点曲线退化及反射正性都需进一步数据。通常共形块与零次手征同调的对偶关系参见 [8]。

## 8. 让导出叠自身承载插入

第 3 节的 $X$ 是参数叠，$M$ 是光滑时空。对于任意导出叠 $Y\to S$，还可直接组织 $Y$ 上有限个插入的碰撞。下文在导出叠的切片无穷拓扑斯内工作，不预设每个 $Y$ 都有欧氏盘或领圈。

取有限集与满射的范畴 $\mathrm{Fin}_{\rm surj}$，含孤立的空集。定义

$$
\mathcal R_S(Y)=
\operatorname*{colim}_{I\in\mathrm{Fin}_{\rm surj}^{op}}Y_S^I,\qquad
Y_S^\varnothing=S .
$$

每个满射 $I\to J$ 给出重复坐标的对角 $Y_S^J\to Y_S^I$。此处采用叠化的配置对象，含空配置。记 $r:\mathcal R_S(Y)\to S$。取一个准凝聚系数 $K$，等价地取各 $K_I$ 及沿重复坐标的相干拉回等价。若要乘法，再要求在不交配置上给定与外张量的相容识别，以及结合、置换和单位。仅有对角限制还不能描述所有带极点的 OPE。

### 定理 7　配置对象的迹和图册下降

$$
\boxed{
\mathbb U^{\rm conf}_{Y/S}(K)=r_!^{\rm pro}K
\simeq
\operatorname*{colim}_{I\in\mathrm{Fin}_{\rm surj}^{op}}
(r_I)_!^{\rm pro}K_I ,
}
$$

其中 $r_I:Y_S^I\to S$。若 $U_\bullet$ 是 $Y$ 的有效满射图册的 Čech 神经，则

$$
\mathbb U^{\rm conf}_{Y/S}(K)
\simeq
\left|[q]\mapsto
\mathbb U^{\rm conf}_{U_q/S}
\big(K|_{\mathcal R_S(U_q)}\big)\right|.
$$

**证明。** 第一式是定理 1 的带系数下降。切片无穷拓扑斯中有限积分别保余极限，$\Delta^{op}$ 为筛范畴（sifted category）。因此有限次幂与几何实现交换，$|(U_\bullet)_S^I|\simeq Y_S^I$。再交换两个余极限，得 $|\mathcal R_S(U_\bullet)|\simeq\mathcal R_S(Y)$。第二次用定理 1 即得结论。无需断言作用 $\mathcal R_S$ 后的图仍是某个映射的 Čech 神经。证毕。

配置对象本身与任意基变换交换，取迹后使用定理 1 的分图版本，可继续作任意基变换。如果插入系数也只按图册给出，必须给出整套相容下降数据才能得到 $K$。

**能比较到哪一步。** 第 7 节用 Ran 上的微分模、手征张量与 de Rham 推前。本节只用准凝聚系数、重复点的拉回和相对 Pro 余表示。它们的相同之处是能用所有配置组织融合。要证明二者对某个模型相同，须给出比较系数、变分方向和推前的自然变换。不能只凭都使用了 Ran 对象就作等同。若 $Y$ 是带指定作用和标架类型的有限群全局商，可在 Weelinck [9] 所规定的几何范畴中使用全部稳定子类型的盘代数和等变切除。它也不自动提供任意导出叠的领圈几何。

## 9. 如何核验一个候选量子场论

### 9.1 两种独立的障碍

**全局迹的比较。** 给定独立的全局候选 $F$ 和全部盘系上的变换 $\rho\to j^*F$，由伴随得到 $\alpha:\mathbb U_\rho\to F$。在稳定目标里定义

$$
\mathbb O(M)=\operatorname{cofib}(\alpha_M).
$$

若两侧都满足定理 2 的切除和连续性，则 $\mathbb O$ 也满足它们，因为几何实现和穷尽余极限在稳定范畴中保持余纤维。只要在所有有限盘系上障碍消失，便在所有流形上消失。对 Weiss 模型可将盘系换成第 6 节的基底。若模型不满足切除，余纤维仍能检验给定比较，但不再能仅从盘上检验推断全局。

**特定物理态的存在。** 固定目标 $V$ 和一个归一化条件。把单位插入或其他已知取值写为 $i:K\to\mathbb U$ 与 $\nu:K\to V$。在背景存在时，$K$ 可取投影后的空配置值，它不必等于 $k$。令 $C=\operatorname{cofib}(i)$。则全体满足条件的取值形成空间

$$
\mathcal N_\nu=\operatorname{hofib}_\nu
\left(
\operatorname{Map}(\mathbb U,V)\to\operatorname{Map}(K,V)
\right).
$$

由纤维序列 $K\to\mathbb U\to C\xrightarrow{\delta} K[1]$，

$$
\boxed{
\mathcal N_\nu\ne\varnothing
\iff
[\nu[1]\circ\delta]=0\in
\pi_0\operatorname{Map}(C,V[1]).
}
$$

选定一个提升后，$\mathcal N_\nu\simeq\operatorname{Map}(C,V)$。因此归一化取值的同伦类差异由相对零次 Ward 上同调测量，高阶自同伦由相对负次上同调测量。归一化提升的这一障碍来自稳定范畴的线性延拓问题。它不自动计算局域量子主方程的反常。反常线若非平凡，应将目标本身换成相应的线或扭曲系数。

### 9.2 同一形式体系中，归一化既可能存在也可能失败

在 $R=k[\hbar]$ 上，令 $K_a=R[x]\otimes\Lambda(\xi)$，$|\xi|=-1$，$D_a=(\hbar\partial_x-a x)\partial_\xi$。两种模型都满足 $D_a^2=0$，二阶接触关系相同。

* 当 $a=0$，$D_0(x\xi)=\hbar$。每个到 $R[0]$ 的线性闭取值都满足 $\hbar\lambda(1)=0$，因而无法归一化。上述相对一次障碍不为零。
* 当 $a=1$，经典约化对应一个非退化临界点。$D_1$ 在反场项上单射，因其最高次项来自 $-x$。在余核中 $x^{m+1}=\hbar m x^{m-1}$，故 $1$ 生成。映射 $\lambda(x^{2j})=(2j-1)!!\,\hbar^j$、$\lambda(x^{2j+1})=0$ 且消灭反场，给出归一化分裂。$R\to K_1$ 为拟同构，$C$ 可缩。归一化取值空间也可缩。

这说明恢复接触项未必决定动力学或保证积分存在。若还要求对不交并相乘，需在带幺半结构的自然变换空间中再作检验。在幺正场论中还要验证反射正性、谱和所用解析完成。

### 9.3 适用于体边研究的比较次序

1. 固定共同背景、源标记和反常线，说明哪些操作应当随量子化相容。优先在背景上比较，避免先消去带电态。
2. 分别从体侧 BV–BFV 数据和边界局域算符构造联合插入。构造比较时保留实际的融合面。出现非平凡规范环时明确选择扭转扇区。
3. 在各自确有的几何条件下验证切除或 Weiss 下降。用第 9.1 节把全局比较约化到生成对象。
4. 独立比较归一化取值、乘法性、反射和解析性。若要从迹返回完整理论，检查第 5 节的探针假设以及源算符重构条件。

### 9.4 有限次数的独立核验

对第 4 节的正偶数权重，以长度 $m$ 的字为基，按 Hochschild 的首末面构造 $b$，按向左循环插入单位的正规化公式构造 $B$。对每个字逐一验证 $bB=Bb=0$，并用有理数消元独立计算秩。下表每项为 $(\operatorname{rank} b,\operatorname{rank} B)$。

| $d$ | $m=2$ | $m=4$ | $m=6$ | $m=8$ |
|---|---:|---:|---:|---:|
| 1 | $(1,0)$ | $(1,0)$ | $(1,0)$ | $(1,0)$ |
| 2 | $(3,1)$ | $(12,4)$ | $(54,10)$ | $(222,34)$ |
| 3 | $(6,3)$ | $(60,21)$ | $(610,119)$ | 未算 |

秩和在各格均为 $d^m$，第二个秩等于第 4 节的投影维数。另用 $2\times 2$ 矩阵的交换子核验 $\mathfrak{sl}_2$ 的二次 CE 微分满秩，并将第 9.2 节的矩递推核对到 $x^{101}$。这些有限计算用于检查分次、符号和系数。任意次数的结论来自正文的证明。

**结论。** 由联合盘系、领圈切除和穷尽连续性决定的迹理论已有存在唯一性定理。相对 Pro 迹是它的重要实例。固定几何时有 Weiss 版本。在手征微分模范畴内有带真实融合面的全次数消解。在任意导出叠上可组织有限配置和下降。把最后三种几何无条件地识别为同一种同调，或仅从一个闭振幅恢复全部场论，均超出这些定理。

## 参考文献和证明定位

1. J. Lurie，[Spectral Algebraic Geometry](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf#page=1840)，定义 A.8.1.1，Pro 对象。
2. D. Ayala、J. Francis，[Factorization homology of topological manifolds](https://arxiv.org/pdf/1206.5522)，定义 3.15、引理 3.18、定理 3.19、命题 3.23、定理 3.24、注 3.29。本文将幺半切除应用于 Day 卷积下的 Yoneda 嵌入，随后转成不要求目标带幺半结构的公式。
3. J. Lurie，[Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)，定理 4.7.3.5、推论 4.8.1.12 与注 4.8.1.13。另见 S. Glasman，[Day convolution for infinity-categories](https://arxiv.org/pdf/1308.4940)，§§2–3。
4. M. Hoyois，[The homotopy fixed points of the circle action on Hochschild homology](https://arxiv.org/pdf/1506.07123)，定理 2.1 及推论 2.4。第 4 节的分块计算使用正规化循环模型。
5. O. Gwilliam、R. Haugseng，[Linear Batalin-Vilkovisky quantization as a functor of ∞-categories](https://arxiv.org/pdf/1608.01290)，引理 2.4.5 及 §2.5。
6. E. Karlsson、C. I. Scheimbauer、T. Walde，[Assembly of Constructible Factorization Algebras](https://arxiv.org/pdf/2403.19472)，命题 2.4.10 与注 2.4.11。
7. J. Francis、D. Gaitsgory，[Chiral Koszul duality](https://arxiv.org/pdf/1103.5803)，§§2.4、3.2.6、4.3.2、6.1–6.4。特别参见命题 6.1.2、命题 6.3.6、推论 6.4.3–6.4.4、注 6.4.5–6.4.7。
8. J. van Ekeren、R. Heluani，[Chiral Homology of Elliptic Curves and the Zhu Algebra](https://arxiv.org/pdf/1804.00017)，§1。
9. T. A. N. Weelinck，[Equivariant factorization homology of global quotient orbifolds](https://arxiv.org/pdf/1810.12021)，定理 4.26、定义 4.29 及定理 4.33。

---

[第 1 卷 · 局域操作怎样决定万有迹](../proofs/01-local.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[内禀万有迹与相对 Čech 缝合](intrinsic-sewing.md)
