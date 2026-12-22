# 万有迹的缝合与 BV 接触项

[目录](../README.md) · [万有迹与 BV 积分](universal-trace.md) · [算子乘积的奇性](ope-singularities.md)

将同一个圆沿两个位置切开，Hochschild 链复形给出的结果自然等价。若已经独立构造了整个时空的 BV 复形，能否把两侧的插入缝进这个复形？这还需要检验一条链映射。纯四次势给出一个反例，经典缝合是等价，量子主方程也成立，缝合却在 $\hbar$ 一阶受阻。

本文用上链次数，$C[1]^i=C^{i+1}$。底环 $R$ 为特征零域 $k$ 或 $k[[\hbar]]$。前四节在 $D(R)$ 中计算，未标底环的张量积均在 $R$ 上导出。$\mathbb{HH}$ 表示 Hochschild 链对象，保留全部次数。涉及形式完备化时另行指明。

## 1. 闭合与切口移动

设 $A,B$ 为幺 $E_1$ 代数，$M$ 为左 $A$ 右 $B$ 双模，$N$ 为左 $B$ 右 $A$ 双模。记 $\mathbb{HH}(A,X)$ 为带系数 $X$ 的 Hochschild 单纯对象 $[q]\mapsto X\otimes A^{\otimes q}$ 的几何实现。首尾两个面使用 $X$ 上的两个作用。

**定理 1.** 存在自然等价

$$
\mathbb{HH}(A,M\otimes_B^{\mathbb L}N)
\simeq
\mathbb{HH}(B,N\otimes_A^{\mathbb L}M).
$$

**证明。** 取双单纯对象

$$
C_{p,q}=M\otimes B^{\otimes p}\otimes N\otimes A^{\otimes q}.
$$

$p$ 方向是双边 bar 构造。$q$ 方向的最后一个面把最右端的 $A$ 移到最左端，作用在 $M$ 上。两个方向在接缝处的相容性来自双模作用的相容性。先实现 $p$ 方向得到 $(M\otimes_B^{\mathbb L}N)\otimes A^{\otimes q}$，再实现 $q$ 方向即得左端。将两个张量块循环交换，带上 Koszul 符号，交换实现次序即得右端。两次实现都计算对乘积指标范畴的同一个余极限。任意多个切口同理，从同一个多重 bar 对象得到所有分组及其高阶相容性。证毕。

取 $B=R$，把 $M$ 写成左模 $L$，另一侧为右模 $N$，得到

$$
\mathbb U_A(N,L)=N\otimes_A^{\mathbb L} L
\simeq\mathbb{HH}(A,L\otimes N).
$$

其万有性可直接读出。对任意目标复形 $T$，

$$
\operatorname{Map}(\mathbb U_A(N,L),T)
\simeq
\lim_{[p]\in\Delta}
\operatorname{Map}(N\otimes A^{\otimes p}\otimes L,T).
$$

右端记录一个配对、将切口作用从一侧移到另一侧的同伦，以及这些同伦的全部相容性。比如对于零次闭元，长度一的 bar 边界为 $na\otimes l-n\otimes al$。选定标记态 $R\to N$ 与 $R\to L$，分别记为 $n_0,l_0$，插入算子 $a$ 得到长度零链 $n_0\otimes al_0$。此式定义 $A\to\mathbb U_A(N,L)$ 的链映射。它对一般边界态未必消灭 $A$ 的交换子。圆的循环性指带全部标签移动切口的等价。

例如 $A=k[x]$，$N=L=k$ 由 $x\mapsto0$ 给出。用乘 $x$ 的两项自由消解可算出 $\mathbb U_A(k,k)\simeq k\oplus k[1]$。只保留普通平衡商就丢掉了负一次上同调。

## 2. 对应哪一种场论公理？

在对称幺半 Morita $\infty$-范畴中，对象是幺代数，$A\to B$ 的态射是左 $A$ 右 $B$ 双模，保留双模之间的等价及其高阶同伦。复合为相对导出张量积，单位态射是正则双模。

**定理 2.** 每个 $A$ 都确定一个有向一维拓扑场论

$$
Z_A:\operatorname{Bord}^{\mathrm{or}}_1\longrightarrow
\operatorname{Mor}_1(D(R)),
\qquad
Z_A(+)=A,\quad Z_A(-)=A^{op}.
$$

圆周的值是单位对象的自态射，对应复形 $\mathbb{HH}(A,A)$。

**证明。** 余评价 $R\to A\otimes A^{op}$ 和评价 $A^{op}\otimes A\to R$ 都取底层为 $A$ 的双模。忽略由分次交换给出的符号，前者的右作用是 $x\cdot(a\otimes b^{op})=bxa$，后者的左作用是 $(b^{op}\otimes a)\cdot x=axb$。利用相对张量积的结合与单位等价，两条蛇形复合分别收缩为 $A$ 和 $A^{op}$ 的正则双模。这里 $M\otimes_A^{\mathbb L}A\simeq M$ 及 $A\otimes_A^{\mathbb L}L\simeq L$ 由增广 bar 构造中插入单位的额外退化给出。因此 $A$ 有对偶。应用 [Harpaz 的一维配边定理](https://arxiv.org/abs/1210.0229) 即得对称幺半函子。将余评价与交换后的评价复合得到

$$
Z_A(S^1)\simeq
A\otimes_{A\otimes A^{op}}^{\mathbb L}A
\simeq\mathbb{HH}(A,A).
$$

这也直接检验了柱体、结合律和闭合。对不交并，两个 bar 构造的逐层张量积是双单纯张量对象的对角线。对角线的实现等价于两次实现，张量积分别保持余极限，故不交并对应张量积。证毕。

在[带标记双模的版本](https://arxiv.org/abs/1804.10924)中，两个正则双模都由单位元标记。上述收缩保标记，圆周带有 $R\to\mathbb{HH}(A,A)$，其类为 $[1_A]$。获得标量还要给出取值映射。Morita 对偶性没有证明底层无穷维模的恒等算子具有通常的有限迹。

**维数范围。** 若另有带相容切结构的圆盘代数 $\mathcal A$，可在 [Ayala–Francis 的切除定理](https://arxiv.org/abs/1206.5522) 的假设下给出高维结论。令 $A_Y=\int_{Y\times\mathbb R}\mathcal A$，沿领圈切分 $M$ 得

$$
\int_M\mathcal A\simeq
\left(\int_{M_-}\mathcal A\right)
\otimes_{A_Y}^{\mathbb L}
\left(\int_{M_+}\mathcal A\right).
$$

在乘积切结构下沿圆周方向做推前，$\int_{Y\times S^1}\mathcal A\simeq\mathbb{HH}(A_Y,A_Y)$。这需要几何上的局域数据。定理 1 单独处理的是已给双模的组合。

## 3. 扩张两侧时缺少的混合项

固定切口代数 $A$。设两侧反项由下列同伦推出描述，左式在右模范畴、右式在左模范畴中计算，

$$
N'=N\coprod^h_{K_-}I_-,
\qquad
L'=L\coprod^h_{K_+}I_+.
$$

令 $J_-=\operatorname{cofib}(K_-\to I_-)\simeq\operatorname{cofib}(N\to N')$，$J_+$ 同理。本节简写 $U\star V=U\otimes_A^{\mathbb L}V$。设

$$
P_1=(N'\star L)\coprod^h_{N\star L}(N\star L'),
\qquad P_2=N'\star L',
\qquad C=J_-\star J_+.
$$

**命题 3.** 有自然正合三角

$$
P_1\longrightarrow P_2\xrightarrow{q}C
\xrightarrow{\partial}P_1[1].
$$

**证明。** 相对张量积分别保持余极限。在由 $N\to N'$ 与 $L\to L'$ 张量得到的方块中，先沿第一方向取余纤维得到 $J_-\star L\to J_-\star L'$，再取余纤维得到 $C$。同一方块的总余纤维也是 $\operatorname{cofib}(P_1\to P_2)$。证毕。

若 $A=N=L=I_-=I_+=k$ 且 $K_\pm=0$，则 $P_1=k^3$，$P_2=k^4$。第四个分量对应两侧同时插入。即使单侧比较全都正确，也须检验这个分量。

令 $T$ 为独立给出的全局复形，并固定单侧链映射及其在交叠上的相容同伦，合写为 $f:P_1\to T$。定义

$$
\mathfrak o(f)=f[1]\partial\in
\operatorname{Ext}^1_R(C,T)
=H^1\mathbb{RHom}_R(C,T).
$$

应用 $\mathbb{RHom}_R(-,T)$ 得到以下两个判据。

1. $f$ 存在延拓 $g:P_2\to T$ 当且仅当 $\mathfrak o(f)=0$。保留指定同伦的延拓空间是 $\operatorname{Map}(P_2,T)\to\operatorname{Map}(P_1,T)$ 在 $f$ 上的同伦纤维。
2. 选定一个延拓后，它是等价当且仅当诱导的 $C\to\operatorname{cofib}(f)$ 是等价。这来自比较两个首项同为 $P_1$ 的正合三角。

## 4. 量子主方程给出了哪个类？

在分次交换 BV 代数 $\mathcal B$ 中设 $\Delta$ 为次数 $+1$、平方为零、消灭单位的二阶 BV 算子。采用

$$
\{u,v\}=(-1)^{|u|}
\left(\Delta(uv)-(\Delta u)v-(-1)^{|u|}u\Delta v\right).
$$

取零次 $S$，设 $D=\{S,-\}+\hbar\Delta$。由分次 Jacobi 恒等式和 $\Delta$ 对括号的相容性，

$$
D^2=\left\{\tfrac12\{S,S\}+\hbar\Delta S,-\right\}.
$$

所以量子主方程 $\tfrac12\{S,S\}+\hbar\Delta S=0$ 保证 $D^2=0$。与此同时，

$$
D(uv)-(Du)v-(-1)^{|u|}uDv
=\hbar(-1)^{|u|}\{u,v\}.
$$

**命题 4.** 取以下严格链模型。

- 两侧有底层复形的链映射 $i_-:N'\to\mathcal B$ 与 $i_+:L'\to\mathcal B$，且 $\pi:(\mathcal B,D)\to(T,d_T)$ 为链映射，可取恒等映射。用 BV 积分作 $\pi$ 时需单独验证 Stokes 公式。
- 分次配对 $\mu_0(n,l)=\pi(i_-(n)i_+(l))$ 严格 $A$-平衡。取双边 bar 模型，将它在所有正 bar 长度上置零，记所得零次分次映射为 $\mu:P_2\to T$。其在 $P_1$ 上的限制恰为给定的链映射 $f$。
- 以相容的余纤维模型计算，$P_1\to P_2$ 是分次分裂的包含，商代表 $C$，且源复形取同伦投射模型以计算导出 Hom。上述链级假设在这些模型上检验。

则 $\delta\mu=d_T\mu-\mu d_{P_2}$ 下降到 $C$ 上的闭一次映射 $\alpha$，在长度零处为

$$
\alpha q(n\otimes l)=
\hbar(-1)^{|n|}\pi\{i_-(n),i_+(l)\}.
$$

其类等于 $\mathfrak o(f)$，至多相差连接态射约定的整体符号。

**证明。** 长度一的 bar 边界给出的两项由严格平衡性抵消，更高长度不贡献。长度零用乘积公式。因 $f$ 是链映射，$\delta\mu$ 在 $P_1$ 为零，故下降，且 $\delta^2=0$ 给出闭性。按分次分裂写

$$
d_{P_2}=\begin{pmatrix}d_1&\tau\\0&d_C\end{pmatrix},
\qquad \mu=(f,m).
$$

则 $\alpha=\delta m-f\tau$，其中 $\tau$ 代表连接态射，故结论成立。证毕。

若两侧分别只使用不相交的 BV 正则坐标对，则混合括号恒为零，$\mu$ 已是延拓。连续模型中，若括号核支撑在对角线上，且配对良定义，互不相交的支集也给出同一结论。若仅有 $\alpha=\delta H$，则 $\mu-Hq$ 是保持 $f$ 的链延拓。若还要求 $H$ 局域，须在允许的局域映射复形中找原像。边界作用只在同伦意义下平衡时，应保留正 bar 长度的校正项，长度零公式不再给出全部障碍。

这解释了接触项与反常的区别。比如传播子方程右边的单位点源承担着归一化作用。这里测量的是指定单侧数据与缝合之间的不相容性。参见 [Cattaneo–Mnev–Reshetikhin 的 BV–BFV 方案](https://arxiv.org/abs/1507.01221)，其中边界态与 BV 推前另有几何输入。

## 5. 四次势的反例与修正

令 $R=k[[\hbar]]$，取 [纯四次势](universal-trace.md) 的上链模型

$$
T^{-1}=k[x][[\hbar]]\xi,\qquad
T^0=k[x][[\hbar]],\qquad
D(p\xi)=\hbar p'-x^3p.
$$

这来自 $S=-x^4/4$ 与 $\Delta=\partial_x\partial_\xi$，量子主方程的两项分别为零。模 $\hbar$ 后微分为乘 $-x^3$，单射且余核基为 $1,x,x^2$。逐阶把多项式除以 $x^3$ 并用 $D$ 消去商项，完备性给出每个类的三项代表。若某个三项代表是边界，模 $\hbar$ 后代表及其原像都为零，反复约去 $\hbar$ 即得唯一性。相同论证给出 $H^{-1}=0$。因此

$$
H^0(T)=R\cdot[1]\oplus R\cdot[x]\oplus R\cdot[x^2],
\qquad [x^4]=\hbar[1]\neq0.
$$

等式来自 $D(x\xi)=\hbar-x^4$。取 $A=R$ 以及有限自由子复形

$$
N=R\{1,x^3\}\subset N'=N\oplus R\xi,\quad d\xi=-x^3,
\qquad L=R\{1\}\subset L'=R\{1,y,y^2\}.
$$

花括号表示线性张成，未标出的微分均为零。这些包含分次分裂，普通张量积和并子复形即可计算 $P_2,P_1$。取 $f$ 为代入 $y=x$ 后的普通乘法。它在 $N'\otimes 1$ 上与 $D$ 相容，在 $N\otimes L'$ 上全在零次，故为链映射。

在 $P_2$ 中，$d(\xi\otimes y)=-x^3\otimes y$。若有保持 $f$ 的延拓，$-x^4$ 必为 $T$ 的边界，与上式矛盾。更精确地，

$$
\alpha(\overline{\xi\otimes y})=\hbar,\qquad
\alpha(\overline{\xi\otimes y^2})=2\hbar x.
$$

两者在 $H^0(T)$ 中都非零。模 $\hbar$ 后普通乘法却给出拟同构，因为 $N'$ 收缩到 $R1$，而 $1,y,y^2$ 分别映到三个上同调基向量。

**改变量子切口作用。** 对 $p\in R\{1,y,y^2\}$，右端均代入 $y=x$，令

$$
\begin{aligned}
g(1\otimes p)&=p,\\
g(\xi\otimes p)&=\xi p,\\
g(x^3\otimes p)&=x^3p-\hbar p'.
\end{aligned}
$$

则 $Dg(\xi\otimes p)=-g(x^3\otimes p)$，且 $g$ 在上同调基上给出同构。这次修正改变了 $f$ 在 $x^3\otimes y$ 和 $x^3\otimes y^2$ 上的值，因而不与非零障碍矛盾。这个零维模型检验共用一个变量的接触情形，不涉及支集分离。

## 6. 多变量势的万有迹模型

取 $W\in k[x_1,\ldots,x_n]$，$S=-W$。令 $A=R[t_1,\ldots,t_n]$，取右模 $R$ 的作用为增广 $t_i\mapsto0$，左模 $L_W=R[x_1,\ldots,x_n]$ 上令

$$
t_i\cdot p=T_i p=(\partial_i W)p-\hbar\partial_i p.
$$

**定理 5.** 有自然等价

$$
\mathbb U_A(R,L_W)
\simeq
\left(L_W\otimes\Lambda(\xi_1,\ldots,\xi_n),
\sum_i(\hbar\partial_i-\partial_iW)\partial_{\xi_i}\right),
\qquad |\xi_i|=-1.
$$

**证明。** $[T_i,T_j]=\hbar(\partial_j\partial_iW-\partial_i\partial_jW)=0$，故给出了左模。正则序列 $t_1,\ldots,t_n$ 的右 Koszul 消解为 $A\otimes\Lambda(\xi_1,\ldots,\xi_n)$，微分 $-\sum_i t_i\partial_{\xi_i}$。与 $L_W$ 张量后微分变为 $-\sum_i T_i\partial_{\xi_i}$，直接得到所示复形。结合定理 1，这也是左作用为 $T_i$、右作用为增广的系数双模的 Hochschild 链。证毕。

同时作导出 $\hbar$-完备化得到形式版本。具体地，逐阶模 $\hbar^m$ 后取导出逆极限。上述各项对 $R$ 平坦，且模幂次的过渡映射逐项满射，故右侧可写为系数 $k[x_1,\ldots,x_n][[\hbar]]$ 的复形。这里只给出线性复形的比较。$D$ 的二阶性仍然阻止把普通多项式乘法直接下推到 Ward 商。

## 7. 从链映射到缝合等价

**命题 6.** 设已构造 $g:P_2\to T$，两端导出 $\hbar$-完备，且 $g\otimes_R^{\mathbb L}k$ 是等价，则 $g$ 是等价。

**证明。** $K=\operatorname{cofib}(g)$ 仍导出完备，且 $K\otimes_R^{\mathbb L}k=0$。由

$$
0\to k\xrightarrow{\hbar^{m-1}}R/(\hbar^m)
\to R/(\hbar^{m-1})\to0
$$

归纳得 $K\otimes_R^{\mathbb L}R/(\hbar^m)=0$。取导出逆极限即得 $K=0$。这也是[导出 Nakayama 引理](https://stacks.math.columbia.edu/tag/0G1U)的特例。证毕。

所以，一条切口上的量子缝合可以分三步检验。先确定切口模与单侧插入，再验证混合障碍消失并选定保持经典比较的延拓，最后检验导出完备性和经典等价。四次势例子解释了为什么不能跳过中间一步。多切口几何场论还要为整族延拓构造相容同伦，标量振幅还需另验正性与收敛性。

---

[第 2 卷 · 从主方程到取值障碍](../proofs/02-quantization.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[二维四次标量场的 Ward 商与物理取值](scalar-trace.md)
