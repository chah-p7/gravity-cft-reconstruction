# 广义无穷拓扑斯上的万有迹与量子场论公理

**研究笔记 · 2026 年 12 月 22 日**  
接续 [内禀万有迹与相对 Čech 缝合](https://github.com/chah-p7/gravity-cft-reconstruction/blob/b6dd358c88737cb8a0a047481959ba2cd3590394/notes/intrinsic-sewing.md) 和 [从点源到自由标量场](https://github.com/chah-p7/gravity-cft-reconstruction/blob/b6dd358c88737cb8a0a047481959ba2cd3590394/notes/scalar-axioms.md)。

## 结论与量词

本篇把“广义 topos”取为 Grothendieck 无穷拓扑斯。它包括空间值预层、空间值层、切片与许多叠的环境。普通初等拓扑斯如果没有给出相应的高阶增强，不能直接使用以下同伦极限论证。

**无条件命题为假。** 即使给定全部拓扑缝合和归一化，反射正性仍可失败。第 6.2 节甚至给出所有闭曲面振幅严格为正却不能幺正实现的例子。可以证明以下更精确的结果。

| 层次 | 输入 | 得到的结论 |
|---|---|---|
| 任意无穷拓扑斯 | 与局部化相容的联合算符数据 | 延拓的存在与唯一性、全部映射空间、基变换后的呈现下降 |
| 固定局域理论 | 允许在任意局部限制后继续成立的余下降 | 最大 Grothendieck 覆盖拓扑，离壳多项式标量场上恰为 Weiss 拓扑 |
| 拓扑场论 | 有向配边几何与有限同伦型场 | 全部非扩展有向 Atiyah–Segal 公理、伴随、反射正性与扭转迹 |
| 连续场论 | 有限个互异正质量、线性方程和指定的中心对易子 | 正权重时的全部标量 Wightman 公理、欧氏高斯正性和局域网的基本公理 |
| 闭流形的逆问题 | 全部带参数化填充的缝合矩阵半正定，且闭振幅有单位、乘法性和共轭性 | 有向非扩展幺正 TQFT 的存在与幺正自然同构意义下的唯一性 |
| 相对论重构 | 带局域关系的插入代数和通过四项检验的 Ward 泛函 | 具有唯一真空的标量 Wightman 理论，允许非高斯矩 |
| 额外物理选择 | 任意缝合取值或任意因果网 | 一般没有正性或时间片定理 |

文中的“万有迹”指联合插入对相容取值的余表示。它没有预设算符乘积的循环不变性。定理 4 的闭合迹是在态空间上另外证明的普通线性迹。

这里“全部”始终相对于明列的一套公理。拓扑场论、洛伦兹场论和欧氏场论的输入范畴不同。例如，正宽圆柱在拓扑场论中代表恒等，在有非零能量的欧氏理论中产生非平凡半群。后文分别证明命题，不要求这两种圆柱同时由同一个态射代表。

下文给出推导与模型检验。文献编号指已有工具和比较结果，不把一般拓扑斯理论、有限路径积分或自由场的标准结论列为新发现。

## 1　从盘预层到任意无穷拓扑斯

设 $\mathcal C$ 为小无穷范畴，$\mathcal S$ 为空间范畴，取一个呈现

$$
L:\mathcal P(\mathcal C)=\operatorname{Fun}(\mathcal C^{op},\mathcal S)
\ \rightleftarrows\ \mathcal X:i,\qquad L\dashv i.
$$

$L$ 是可达左正合局部化，$i$ 全忠实。记 $y$ 为 Yoneda 嵌入，$j=Ly$。取可呈示目标 $\mathcal V$，所有极限、余极限和映射空间都按导出意义理解。局部算符为 $A:\mathcal C\to\mathcal V$。对预层 $F$ 定义

$$
\bar A(F)=\int^{c\in\mathcal C}F(c)\odot A(c),
\qquad P\odot V=\operatorname{colim}_P V .
$$

### 定理 1　下降与分类

设 $S$ 是一组生成 $L$ 作为普通可达局部化的箭头。则限制给出无穷范畴等价

$$
\boxed{
\operatorname{Fun}^L(\mathcal X,\mathcal V)
\simeq
\{A\in\operatorname{Fun}(\mathcal C,\mathcal V)
\mid \bar A(s)\text{ is an equivalence for every }s\in S\}.
}
$$

右边为满子范畴，左侧上标 $L$ 表示保小余极限。对应的万有迹及其右伴随由下式给出

$$
\begin{aligned}
\mathbb U_A(X)&=\bar A(iX)
=\int^{c}\operatorname{Map}_{\mathcal X}(jc,X)\odot A(c),\\
iR_A(V)(c)&=\operatorname{Map}_{\mathcal V}(A(c),V),\\
\operatorname{Map}_{\mathcal V}(\mathbb U_A(X),V)
&\simeq\operatorname{Map}_{\mathcal X}(X,R_A(V)).
\end{aligned}
$$

**证明。** 由预层自由余完备性，$\bar A$ 是沿 $y$ 的唯一保余极限延拓。若 $\bar A$ 反演 $S$，对所有 $V$，预层 $c\mapsto\operatorname{Map}(A(c),V)$ 在 $S$ 上局部，故来自 $R_A(V)\in\mathcal X$。由余端与映射的伴随得到第三式。因此 $\bar A i$ 有右伴随，保余极限，即使 $i$ 本身未必保余极限。再对任意 $F$ 映入 $V$，得 $\mathbb U_A L\simeq\bar A$。反向由 $L$ 反演 $S$ 立即成立。上述构造给出函子范畴的互逆等价 [1]。证毕。

因此给定局部识别后，延拓选择空间可缩。相容变换的高阶同伦与局部数据的相应同伦一致。稳定线性情形，取 $\operatorname{RHom}_{\mathcal V}(\mathbb U_A(X),V)$ 得 Ward 复形。没有指定 $V$ 和其中的取值类时还没有预期值。

**呈现下降与基变换。** 对有效满射 $U\to X$，有

$$
\mathbb U_A(X)\simeq
\left|[q]\mapsto \mathbb U_A(U^{\times_X(q+1)})\right|.
$$

在切片无穷拓扑斯中，沿 $X'\to X$ 的拉回保余极限和有限极限，故同一式在拉回后成立。若 $f:\mathcal Y\to\mathcal X$ 是几何态射，则 $\mathbb U_{\mathcal Y}f^*$ 可与 $\mathbb U_{\mathcal X}$ 比较。要给出等价，只需在全部 $jc$ 上给出相干等价，由定理 1 升到全局。这里没有断言迹保持任意拉回，也没有把 Čech 下降自动升级为超下降。

**左正合局部化的注意事项。** 若只给了生成左正合局部化的关系 $\Sigma$，仅反演 $\Sigma$ 可能不足。由 [2, 引理 4.3.2、定理 4.3.3]，需检验 $\Sigma$ 中每个映射连同各阶迭代对角沿可表对象的基变换。理由是定理 1 的右伴随预层必须对这整套映射局部。例如有理链函子把 $BC_2\to *$ 送到等价，但其对角沿基点对的拉回为 $C_2\to *$，零次同调维数从二变一。另须区分覆盖箭头 $U\to X$ 与其 Čech 增广 $|U_\bullet|\to X$。下降通常只反演后者。

### 1.1 幺半与领圈切除的额外条件

若直接用拓扑斯的余积表示物理不交并，保余极限的线性迹把初对象送到零复形，而强幺半场论要求空时空给出 $\mathbb C$。两者冲突。

一种兼容方案是在 $\mathcal C$ 上指定几何不交并，在预层上取 Day 卷积 $\star$。假设 $L$ 等价在与任意对象卷积后仍是 $L$ 等价。此条件可在普通局部化生成箭头与可表对象上检验。固定一个可表对象，把另一变量卷积后再施加 $L$，由定理 1 可知该复合反演所有局部化等价。然后利用卷积分别保余极限和可表对象的稠密性。于是局部化继承对称幺半结构 [3]。若 $A$ 强对称幺半且目标张量分别保余极限，则 $\mathbb U_A$ 强对称幺半。证明只需先在两个可表对象上用 $y(c)\star y(d)=y(c\sqcup d)$，再对两变量保余极限延拓。

在标架盘站点上，记有限标架盘并及标架嵌入构成的无穷范畴为 $\mathcal D_n$，令 $\mathcal E_M(D)=\operatorname{Emb}^{fr}(D,M)$。几何空对象为 $y(\varnothing)$，它是卷积单位。由 [4] 对 Yoneda 盘代数的领圈切除，标准有限型缝合 $M=M_-\cup_C M_+$ 满足

$$
L\mathcal E_M\simeq
\left|[q]\mapsto L\mathcal E_{M_-\sqcup C^{\sqcup q}\sqcup M_+}\right|.
$$

这是先在预层中得到等价，再应用 $L$。这里使用物理流形的几何领圈 $C=N\times\mathbb R$，其模结构可沿领圈方向压缩定义。应用下降后的 $\mathbb U_A$ 给出联合插入的切除。强幺半条件还给出两侧模在领圈代数上的导出张量积。多重相容领圈的缝合由共同多单纯图的迭代实现给出全部次序的相容性。新站点若没有这一几何等价，定理 1 不会单独产生它。

## 2　反过来由理论确定覆盖

什么样的拓扑足以描述给定理论？以下讨论由覆盖筛定义的 Grothendieck 拓扑，此处不主张所有左正合局部化均来自这种拓扑。

### 定理 2　算符允许的最细覆盖拓扑

对筛 $R\hookrightarrow y(c)$，规定 $R\in J_A(c)$ 当且仅当对每个 $d\to c$，

$$
\boxed{
\bar A(R\times_{y(c)}y(d))\longrightarrow A(d)
\ \text{is an equivalence}.
}
$$

则 $J_A$ 是使 $A$ 给出保余极限迹的最细 Grothendieck 拓扑。

**证明。** 最大筛满足条件，拉回稳定由拉回粘贴得到。设 $R$ 覆盖 $c$，$S$ 是另一筛，且 $S$ 在 $R$ 的每个可表成员上限制后均覆盖。比较

$$
R\longleftarrow R\times_{y(c)}S\longrightarrow S .
$$

将 $R$ 按其可表成员展开为余极限，预层拉回保余极限。由假设，左箭头经 $\bar A$ 成为等价。交换两筛，利用 $R$ 普遍覆盖，右箭头也成为等价。这两步在任意 $d\to c$ 后仍成立，由二取三得 $S$ 覆盖。这证明了传递性。对覆盖筛作层化即得到定理 1 的局部化条件。任何使迹下降的拓扑中的覆盖筛及其全部拉回都必须通过此检验，故它包含于 $J_A$。证毕。

对一族理论可取各 $J_A$ 的交，得到共同允许的最细拓扑。自同构若作用在站点上并自然保留局部理论，也保留这个拓扑。

### 定理 3　未施加场方程的多项式场恰好选出 Weiss 拓扑

设 $M$ 是第二可数光滑流形，站点为开集包含偏序。置 $\mathcal D(U)=C_c^\infty(U;\mathbb C)$，箭头为延零。取

$$
A_{\rm off}(U)=\bigoplus_{r\ge0}\operatorname{Sym}^r\mathcal D(U)
$$

作为集中在零次的复形，使用代数张量积。则 $J_{A_{\rm off}}$ 正好是 Weiss 拓扑。这里覆盖要求每个有限子集（包括空集）整体包含于某个成员。因此空开集上的覆盖族也要求非空，以保留单位。

**必要性。** 若筛的成员无一包含有限集 $\{x_1,\ldots,x_r\}$，在 $r$ 次齐次分量上用

$$
f_1\cdots f_r\longmapsto
\sum_{\sigma\in S_r}\prod_{j=1}^r f_j(x_{\sigma(j)})
$$

定义泛函，其他分量置零。它在全区域非零，在筛中每个成员上为零。零次同调上的余极限不能满射。空筛的情形直接用常数项检验。

**充分性。** 对 Weiss 覆盖 $\{U_i\}$，先考虑 $r$ 次张量幂的增广 Čech 链。有限交开集的可表预层正是相应拉回，故这个复形计算覆盖筛到全开集的比较。取一个有限链循环，把其中有限多个纯张量各因子的支撑并入一个紧集 $K$。当 $r>0$ 时，$K^r$ 被 $\{U_i^r\}$ 覆盖。选择 $K$ 附近有限个光滑截断函数 $\chi_a$，在 $K$ 附近和为一，支撑足够小，使每个与 $K$ 相交的 $r$ 重支撑乘积在 $K^r$ 上落在某个 $U_i^r$ 中。这可由紧度和乘积度量的 Lebesgue 数得到。

在每个张量槽分别乘 $\chi_{a_j}$。每个固定多指标给出的链映射与 Čech 边界交换，且分解所得的链的每一因子都支持在同一个指定 $U_i$ 中。因此在该链的索引前插入 $i$，得到一个以它为边界的链。把有限个原像相加即可。此论证也覆盖增广端的满射。空支撑项为零，$r=0$ 时是非空选择集的可缩单形。最后对有限群取余不变量在特征零下正合，再取直和。构造在任意开集限制后仍有效，故得到普遍余下降。证毕。

只保留 $r\le N$ 的分量时，同一证明给出“每组至多 $N$ 个点都被一个成员同时包含”的拓扑。这里没有预先把这个覆盖条件写进算符定义。

**一个危险的捷径。** 不能为了强制时间片公理就把每个 Cauchy 开嵌入当作左正合局部化的可逆箭头。取真时间带 $U\subset M$，取其外非空开球 $V$。若 $yU\to yM$ 被左正合地反演，拉回后 $y\varnothing\to yV$ 也会被反演，迫使球内所有观测量约为常数。时间片是因果子范畴中动力学映射的性质，不能直接当作全开集站点上的覆盖。

## 3　一般拓扑斯中能成立的完整拓扑场论

取 $n\ge1$。本节的公理是通常的有向、非扩展、有限维 Atiyah–Segal TQFT 公理，以及正定 Hilbert 配对与反向 bordism 取伴随 [5]。目标是从有向 bordism 无穷范畴到有限维复 Hilbert 空间和任意线性映射的对称幺半函子，目标的映射集视作离散空间。第 5 节另论正能量场。

### 3.1 必须先说明万有迹怎样进入物理取值

在定理 1 中选 $B\in\mathcal X$ 和 $V\in\mathcal V$，设

$$
K=\operatorname{Map}_{\mathcal V}(\mathbb U_A(B),V)
\simeq\operatorname{Map}_{\mathcal X}(B,R_A(V)).
$$

假设 $K$ 是 $\pi$ 有限空间，即有限多个分支，各点的高阶同伦群有限且在充分高次数消失。取 $M\odot B=\operatorname{colim}_{\Pi_\infty M}B$，定义由 Ward 取值组成的场空间

$$
\mathcal F(M)=\operatorname{Map}_{\mathcal V}
(\mathbb U_A(M\odot B),V)
\simeq\operatorname{Map}(\Pi_\infty M,K).
$$

最后的等价由保余极限和映射泛性质给出。$M\odot B$ 是载有参数的几何对象，不等同于第 1 节的盘嵌入预层。$\mathcal F$ 先取相容取值，再沿这些取值积分，所得物理振幅也不等于原复形的维数。

这个有限性假设在特征零线性映射空间中很强。一个复向量空间的加法群若有限就只能为零，因此未加限制的复线性映射空间若 $\pi$ 有限就可缩。非平凡例子可使用空间值迹，或有限域的模谱取值，随后量子态空间再取复数系数。例如 $\mathcal X=\mathcal V=\mathcal S$、$\mathbb U=\mathrm{id}$、$B=*$、$V=K(G,r)$，其中 $G$ 是有限阿贝尔群。另一种直接的盘迹实例在第 3.4 节给出。

### 定理 4　有限同伦取值产生幺正拓扑场论

对上述 $\mathcal F$，以及更一般的相干地把空流形送到点、不交并送到积、领圈缝合送到同伦拉回的 $\pi$ 有限场系统（还要求反向配边对应于反向的限制图，圆柱对应于恒等图，微分同胚自然作用，杯帽是圆柱限制图的重新分组），以下公式满足本节全部公理。这是有限同伦路径积分的形式 [6]。

对 $\pi$ 有限空间 $X$ 及其分支 $x$，令

$$
\mu_X(x)=\prod_{i\ge1}|\pi_i(X,x)|^{(-1)^i},
\qquad \int_X f=\sum_{[x]\in\pi_0 X}\mu_X(x)f(x).
$$

对紧有向 $(n-1)$ 维流形 $\Sigma$，置

$$
\mathcal H_\Sigma=\mathbb C^{\pi_0\mathcal F(\Sigma)},
\qquad \langle f,g\rangle_\Sigma
=\int_{\mathcal F(\Sigma)}\bar f g.
$$

对 $M:\Sigma_0\to\Sigma_1$ 写 $X_0\xleftarrow{l}X\xrightarrow{r}X_1$ 为限制图，定义

$$
Z(M)=r_!l^*,\qquad
(r_!h)(y)=\int_{\operatorname{hofib}_y r}h.
$$

**证明。**

**有限性和下降。** 紧光滑流形具有有限 CW 型。$\pi$ 有限空间对有限同伦极限封闭，这由拉回的纤维长正合列得到。按有限胞腔粘贴归纳，$\operatorname{Map}(M,K)$ 仍 $\pi$ 有限。领圈粘合计算空间的同伦推出，映入 $K$ 后成为同伦拉回，且多块的比较由同一有限图的极限给出。

**积分的复合。** 对任意 $f:X\to Y$ 有

$$
(f_!h)(y)=\frac{1}{\mu_Y(y)}
\sum_{[x]:[f x]=[y]}\mu_X(x)h(x).
$$

固定一个 $x$ 分支，同伦纤维在其上的分支数是 $\pi_1(Y,y)$ 中来自 $\pi_1(X,x)$ 的像的指数。对纤维长正合列其余部分取有限群阶数的交错积，乘上这一指数，正好给出 $\mu_X(x)/\mu_Y(y)$。分支越过指定路径时权重不变，故得公式。先后两次求和时中间权重抵消，故 $(gf)_!=g_!f_!$。在同伦拉回方块中，两条对应的同伦纤维等价，故拉回与沿另一边积分满足 Beck–Chevalley 等式。

**缝合和圆柱。** 把两个 bordism 沿中间边界缝合，由场下降得到同伦拉回。将复合中间的拉回和积分用刚证的等式交换，再合并两次积分，即得 $Z(M_2\circ M_1)=Z(M_2)Z(M_1)$。圆柱的两端限制相干等价于恒等，其同伦纤维可缩，故给出单位。微分同胚传送场，保持全部权重，映射圆柱给出幺正作用。

**不交并与对偶。** 空边界给出 $\mathbb C$，空 bordism 的值为一。积空间的分支为分支之积，权重相乘，所以不交并对应 Hilbert 张量积，交换与结合由笛卡尔积的相容性给出。反向边界用双线性配对 $\int fg$ 识别为线性对偶。在分支基 $\delta_x$ 下，评价矩阵为 $\operatorname{diag}(\mu_x)$，余评价为 $\sum_x\mu_x^{-1}\delta_x\otimes\delta_x$，这是将圆柱看成帽与杯的积分公式，立即满足两条三角恒等式。

**伴随与正性。** 由积分公式

$$
\langle Z(M)f,g\rangle_1
=\int_X\overline{f(lx)}g(rx)
=\langle f,Z(\bar M)g\rangle_0 .
$$

反向时输入输出互换。所有 $\mu_x$ 严格正，故内积正定。对任意 $M_i:\varnothing\to\Sigma$，

$$
\sum_{i,j}\bar a_i a_j Z(\overline M_i\circ M_j)
=\left\|\sum_j a_j Z(M_j)1\right\|^2\ge0.
$$

**闭合迹。** 杯帽与缝合给出 $Z(\operatorname{cl}_u M)=\operatorname{Tr}(U_u Z(M))$，$u$ 是输出回接输入的边界对称，$U_u$ 为其传播。闭流形的标量恰为 $\int_{\mathcal F(M)}1$。特别地 $Z(\Sigma\times S^1)=\dim\mathcal H_\Sigma$。

**同伦相干性。** 传送和积分只依赖对应的等价类。相容的多重粘合都给同一个对应的积分。等价地，以上构造给对称幺半的同伦范畴函子，再沿 $\mathrm{Bord}_n^{or}\to N(h\mathrm{Bord}_n^{or})$ 拉回。目标局部离散，这确实提供全部相干数据，但高阶单形在此表示中没有独立的非平凡像。证毕。

### 3.2 高阶群的权重可以测量

取 $K=K(\mathbb Z/p,2)$，$M$ 有限 CW 型。映射空间在次数 $i=0,1,2$ 对应 $H^{2-i}(M;\mathbb Z/p)$。故

$$
Z(M)=\frac{|H^2(M;\mathbb Z/p)|\,|H^0(M;\mathbb Z/p)|}
{|H^1(M;\mathbb Z/p)|}.
$$

例如在三维 $Z(S^3)=p$ 而 $Z(T^3)=p$。后者等于二维边界 $T^2$ 上的态空间维数 $|H^2(T^2;\mathbb Z/p)|=p$。若只数同构类，$T^3$ 会得到 $p^3$，与圆柱闭合恒等式冲突。这里的高阶规范稳定子直接进入可计算的振幅。

### 3.3 更高的扩展层次

若要保留角点、缺陷和更高对应，Haugseng 定理 1.4 [7] 给出具有有限极限的范畴中每个对象在迭代对应范畴 $\operatorname{Span}_n(\mathcal X)$ 中完全可对偶。由标架配边假说得到相应的全扩展标架对应值场论。它为经典场对应提供更高层次。定理 4 的复 Hilbert 空间积分只在余维一与零给出，不能由此宣称全扩展量子化已经完成。

### 3.4 和原有盘余端精确重合的实例

取非空有限集合 $S$，$A=\mathbb C^S$，令盘并的值为各盘 $A$ 的张量积，嵌套靠逐点乘法与单位。对有限型标架流形有

$$
\boxed{\mathcal E_M\otimes_{\mathcal D_n}^{\mathbb L} A
\simeq\mathbb C^{\operatorname{Map}(\pi_0 M,S)}.}
$$

右边按标签限制的拉回协变。它在盘上给出 $A$，在不交并上给出张量积。领圈粘合将标签集变为普通拉回，因为标签离散。对有限集合的函数代数，边界各正交幂等元恰好选出匹配标签，且半单性消去高阶 Tor。因此右边满足张量切除。由 [4] 的盘分类得到等价。用定理 4 的积分给出全部传播。此模型同时有盘余端和带取值的幺正拓扑场论。

这个例子也可在每个无穷拓扑斯中内部实现。取局部常值有限集合对象 $S$，在平凡化覆盖上作上述有限自由模计算。公式对标签置换等变，故态模、内积与全部缝合等式沿 Čech 神经下降。所得是内部的局部系统值模型。取全局截面未必强幺半。若 $S$ 为普通常数标签，可直接使用外部的有限维 Hilbert 模型。

**不要无条件推广该识别。** 例如 $K=BG$，$G$ 为非平凡有限群。用复系数取场空间的链，盘上只有 $\mathbb C$ 的同调，圆周上却有各共轭类的独立零次类。先把每个盘的规范信息压成一维再张量缝合，会错过这些类。

## 4　三条不能无条件推出的公理

### 4.1 全部拓扑缝合与球面归一化仍不能推出正性

取二维理论，圆周态空间为 $\mathbb C e_1\oplus\mathbb C e_2$。取非零实权重 $w_i$。对连通亏格 $g$、$p$ 个输入、$q$ 个输出的曲面，边界基标签不全相等则系数为零。全为 $i$ 时系数为 $w_i^{1-g-q}$。无边界时对 $i$ 求和。多分支取张量积。

指数等于 $(\chi+p-q)/2$，沿圆粘合时可加。求和只保留每个粘后连通分支上的同一标签。于是任意复合、自缝合、单位、置换及对偶成立，正如定理 4 可经同伦范畴给出全部相容同伦。其乘法始终是 $e_ie_j=\delta_{ij}e_i$，分离盘数据与权重无关。取 $w=(2,-1)$，

$$
Z(S^2)=1,\qquad Z(T^2)=2,\qquad Z(\Sigma_2)=2^{-1}+(-1)^{-1}=-\tfrac12.
$$

$\Sigma_2$ 是一个带孔环面与其镜像的双倍。若有正定伴随结构，最后一个数必须为范数平方，矛盾。取 $w=(1/2,1/2)$，同一乘法和球面归一化却允许正定配对 $\langle e_i,e_j\rangle=w_i\delta_{ij}$。这说明连完备的拓扑缝合加上盘数据都不足以强迫幺正性。

### 4.2 因果交换和正取值不能推出时间片

给每个时空点一个矩阵代数 $M_2(\mathbb C)$。对开集取所有有限点集上张量积的过滤并，包含用补单位实现。普通保结构嵌入通过点的重标记作用。不交区域逐元素交换，归一化矩阵迹的乘积给出正取值。按单位和三个 Pauli 矩阵展开，每个基字有有限支撑。Weiss 覆盖的 Čech 图对每个字都是所有容纳这份支撑的覆盖指标的非空单形，故满足导出余下降。真 Cauchy 时间带之外仍有独立矩阵，因而时间带代数不满射。这个例子以普通的几何嵌入范畴为源，不宣称对连续时空平移强连续。

### 4.3 不应把欧氏传播时间全部同伦掉

若反射重构后的正时间态稠密，且有时间聚类
$\langle v,T_t w\rangle\to\langle v,\Omega\rangle\langle\Omega,w\rangle$，那么把所有 $t>0$ 的传播都规定为恒等会使内积退化到真空上的秩一配对。归一化后的物理 Hilbert 空间至多一维。这说明在要求这种聚类的解析体系中，圆柱长度须作为物理数据保留。

## 5　一个具有真实时间演化的连续模型

本节给出与第 3 节相互独立的洛伦兹模型。选择标量 Wightman 公理的通常 Hilbert 空间版本 [8]。包括强连续幺正庞加莱对称、谱条件、唯一真空、共同稠密不变域上的厄米算符值温和分布、协变性、类空局域性和真空循环性。另验证空间聚类、局域可观测量网的同位性、可加性、因果交换与时间片，以及相应欧氏高斯场的正则性、对称性、反射正性和聚类。这里只取有限多个严格正质量，不将下文的唯一性结论外推到零质量的零动量扇区。

### 5.1 在 Weiss 无穷拓扑斯上构造带关系的迹

令 $M=\mathbb R^{1,d-1}$，$d\ge2$，$\Box=\partial_t^2-\Delta_{\mathbf x}$。取互异的 $m_1,\ldots,m_s>0$ 与非零实数 $c_j$。设

$$
P=\prod_j(\Box+m_j^2),\qquad
E(U)=\mathcal D(U)/P\mathcal D(U).
$$

取 Fourier 变换 $\widehat f(p)=\int e^{ip\cdot x}f(x)\,dx$，$p\cdot x=p^0t-\mathbf p\cdot\mathbf x$。置

$$
d\nu_j(p)=\frac{d^{d-1}\mathbf p}{(2\pi)^{d-1}2\omega_j},
\qquad
\omega_j=\sqrt{|\mathbf p|^2+m_j^2},\quad p^0=\omega_j,
\qquad
D_j^+(x)=\int e^{-ip\cdot x}d\nu_j(p).
$$

令 $C(x)=\sum_j c_j(D_j^+(x)-D_j^+(-x))$。它只用来指定对易子。取 $\hbar=1$。在每个开集上构造由线性生成元 $\phi(f)$ 张成的幺结合星代数

$$
\phi(P f)=0,\qquad
\phi(f)^*=\phi(\bar f),\qquad
[\phi(f),\phi(g)]=C(f,g)\mathbf1,
$$

其中 $C(f,g)$ 由 $C(x-y)$ 双线性涂抹。对易子在两变量上都被 $P$ 消灭，故关系良定义。以延零为结构映射，记其底层复形为 $A(U)$。场本身可以不交换，底层线性图仍可作万有迹。

**引理 5.1。** $A$ 在 Weiss 站点满足同伦余下降。故定理 1 给出

$$
\mathbb U_A:\operatorname{Shv}_\infty(\operatorname{Open}(M),J_{\rm Weiss})
\longrightarrow\operatorname{Mod}_{\mathbb C},
\qquad \mathbb U_A(jU)\simeq A(U).
$$

**证明。** 由 Heisenberg 李代数的 PBW 对称化，作为向量空间函子 $A(U)\simeq\operatorname{Sym}(E(U))$。这个等价对保持对易子配对的线性映射自然。$P$ 在紧支撑光滑函数上单射，因为延零后 Fourier 变换乘以非零多项式为零，在其非零的稠密开集上必为零。于是 $E(U)$ 由两项复形 $[\mathcal D(U)\xrightarrow P\mathcal D(U)]$ 在次数 $-1,0$ 消解。

固定张量次数 $r$，把此消解取 $r$ 次张量，每个复形次数是有限个 $\mathcal D(U)^{\otimes r}$ 的直和。定理 3 的局部分解逐项证明 Čech 增广为等价，有限复形取全复形后仍为等价。这里不要求截断函数与 $P$ 交换，因为先沿 Čech 方向计算。取对称幂及直和得证。

本引理不对任意开集包含承诺单射。可观测量网的同位性将在真空表示的局域代数上验证。星乘法和对易子需要作为额外联合操作保留，单独的底层复形不记录这些数据。这里使用代数张量积。温和性是接下来对取值的独立检验，不假定完成张量积自动保余极限。

### 5.2 从 Ward 取值强制得到 Wick 公式

定义 $\lambda:A(M)\to\mathbb C$ 的矩为
$W_n(f_1,\ldots,f_n)=\lambda(\phi(f_1)\cdots\phi(f_n))$。每个这样的线性取值经定理 1 对应一族相干的局域取值。它一般不满足任意乘积的循环性。“万有迹”在这里指相容插入的余表示，物理真空是其上的一个泛函。

### 定理 5　正能取值唯一性与正性判据

要求 $\lambda(\mathbf1)=1$，各 $W_n$ 延拓为温和分布，平移不变，并满足下列正能谱支撑条件

$$
\sum_i p_i=0,\qquad p_1+\cdots+p_a\in\overline V_+
\quad(1\le a<n)
$$

在其 Fourier 支撑上成立。则这样的取值存在且唯一，奇数矩为零，偶数矩为

$$
\boxed{
W_{2r}(x_1,\ldots,x_{2r})=
\sum_{\text{pairings }\pi}
\ \prod_{\{a,b\}\in\pi,\ a<b}
\left(\sum_j c_j D_j^+(x_a-x_b)\right).
}
$$

该取值为正的充要条件是每个 $c_j>0$。若起初允许零系数，则改为非负，并在物理表示中商掉零范数扇区。

**存在。** 对每项配对，不同因子用互不相交的变量，无须在同一点乘分布。每个质量壳测度为温和测度，故得到温和分布。相邻交换时，不与彼此配对的项成对抵消，剩下 $C(x_a-x_{a+1})W_{n-2}$。故这些矩满足中心对易关系，也逐变量满足场方程，从张量代数下降到 $A(M)$。每条配对弧从较早变量指向较晚变量，携带正能壳上的动量。每个前缀的总动量等于越过其末端的配对弧的正能动量之和，故满足谱条件。零次为一，平移不变显然。

**唯一性。** 假设两组矩在低于 $n$ 的次数上相同，记 $D_n$ 为第 $n$ 次的差。每次相邻换位的差只与已经相同的 $n-2$ 次矩有关，故 $D_n$ 完全对称。一次时对称性自动满足。由谱条件和置换对称性，支撑中每个 $p_i$ 都可以排到第一位，故每个 $p_i\in\overline V_+$。它们的和为零，只能全部为零。一次时由平移不变直接得到 $p_1=0$。然而

$$
P(0)=\prod_j m_j^2\ne0,
$$

所以 Fourier 空间的场方程消灭了这个可能支撑在原点的分布，包括所有可能的 $\delta$ 导数。归纳从 $W_0=1$ 开始，得到 $D_n=0$。这里没有预设 Wick 分解、正性、聚类或洛伦兹协变性。

**必要的正性。** 设

$$
Q_j(z)=\prod_{\ell\ne j}\frac{z+m_\ell^2}{m_\ell^2-m_j^2},
\qquad Q_j(-m_i^2)=\delta_{ij}.
$$

取 $f=Q_j(\Box)g$，其中 $g$ 的第 $j$ 个壳限制非零。则

$$
\lambda(\phi(f)^*\phi(f))=c_j\int|\widehat g(p)|^2d\nu_j(p).
$$

负权重在一次插入就违反正性。充分性由下一节的显式表示给出。证毕。

### 5.3 构造全部 Wightman 数据

令所有 $c_j>0$。取

$$
\mathcal H_1=\bigoplus_j L^2(H^+_{m_j},d\nu_j),
\quad Lf=(\sqrt{c_j}\,\widehat f|_{H^+_{m_j}})_j,
\quad \mathcal H=\Gamma_s(\mathcal H_1).
$$

在对称 Fock 空间上取真空 $\Omega$，内积第一变量共轭线性，$a$ 反线性。定义

$$
\Phi(f)=a^\dagger(Lf)+a(L\bar f).
$$

**共同域与正性。** 全部有限粒子向量构成稠密不变域。第 $r$ 粒子层上，产生和湮灭项的范数分别受 $\sqrt{r+1}\|Lf\|$、$\sqrt r\|L\bar f\|$ 控制。壳限制从 Schwartz 空间连续到单粒子空间。故矩阵元是温和分布，$\Phi(f)^*$ 在共同域限制为 $\Phi(\bar f)$，实涂抹的有限粒子向量由阶乘估计为解析向量，算符本质自伴。真空期望由对易关系逐项配对，正是定理 5 的矩，$\lambda(F^*F)=\|F\Omega\|^2\ge0$。这是全部多项式的正性。

**正能谱、协变性与真空。** 单粒子变换为 $(U_1(a,\Lambda)h)_j(p)=e^{ip\cdot a}h_j(\Lambda^{-1}p)$。不变壳测度给出幺正性，在紧支撑光滑稠密子空间上用支配收敛得强连续，再二次量子化。变量代换给出标量协变律 $U(g)\Phi(f)U(g)^{-1}=\Phi(f\circ g^{-1})$。有限和的正能动量仍在正锥中。每个非真空粒子层的能量至少为 $\min m_j$，所以平移不变向量恰为真空线。

**循环性与不可约性。** 在各个互不相交的正质量壳上，任意紧支撑光滑数据均可延拓为动量空间紧支撑光滑函数，同时在负能壳上取零。用这样的复测试函数，场只含产生部分。有限个场作用于真空的线性张成稠密。也可在负能壳上取共轭反射数据，得到实涂抹的 $L$ 像在底层实空间稠密。故有界 Weyl 算子的全局表示不可约。具体地，与所有这些单参数群交换的有界算子也与其生成元在相应域上交换。取单粒子向量 $h,ih$ 的实场组合，知它把真空送入所有湮灭算子的共同核，即真空线。由循环性它为标量。

**局域性。** 每一项对易子在空间 Fourier 变换下是 $-i\sin(\omega_j t)/\omega_j$，满足 Klein–Gordon 方程，其初值支撑在原点。有限传播速度使其支撑落在闭因果锥。故类空分离的涂抹场对易。Weyl 关系给出对应有界代数逐元素交换。

**聚类。** 把两组涂抹插入沿空间相对平移至无穷远。跨组收缩是可积动量函数的 Fourier 变换，趋于零。有限 Wick 和中只剩两组各自的内部配对。由洛伦兹协变性同样适用于任一固定类空方向。故有空间聚类。

至此，定义在共同域上的场、真空和庞加莱表示满足本节列出的全部标量 Wightman 公理。真空期望还由定理 5 在规定的取值类里唯一确定。谱支撑在唯一性命题中是筛选条件，在存在性证明中已独立验证。

### 5.4 时间片与可观测量网

令 $\mathfrak A(O)$ 为所有实 $f\in\mathcal D(O)$ 对应的 $\exp(i\overline{\Phi(f)})$ 生成的 von Neumann 代数。包含关系、协变性和类空交换已由构造给出。普通开覆盖上的可加性来自紧支撑分割单位和 Weyl 关系。支撑并不需要局限在一个普通覆盖成员里。

多质量场的每个单质量分量都能通过 $Q_j(\Box)$ 在原支撑内分离，因此可逐质量验证时间片。对单质量 $P_j=\Box+m_j^2$，设 $R_j,A_j$ 为推迟、超前 Green 算子。对给定紧支撑 $f$，选 $\chi$ 在 Cauchy 面邻域内由零过渡到一，零端在过去。只需在 $J(\operatorname{supp} f)$ 内保证过渡支撑在该邻域。令

$$
h=(1-\chi)R_j f+\chi A_j f,\qquad
g=f-P_j h=[P_j,\chi](R_j-A_j)f .
$$

在平直时间带，光锥支撑直接保证 $h$ 紧支撑且 $g$ 位于时间带。在一般光滑类空 Cauchy 面邻域，用两张上下 Cauchy 面夹住过渡。对固定紧源，因果影响区夹在这两面之间的部分紧，可缩小过渡使之落入给定邻域。于是 $\Phi_j(g)=\Phi_j(f)$。各分量重新相加得整个网的时间片。相同论证适用于全局双曲因果凸区域内部，所需 Green 算子与因果支撑性质见 [9]。

因此该模型具备同位性、庞加莱协变、Einstein 因果性、可加性、真空表示、谱条件与时间片。此处不把所有更强的结构条件如分裂性质或任意区域的 Haag 对偶都列为基本公理。

### 5.5 欧氏延拓与反射正性

在严格有序的虚时间上逐项延拓 Wick 配对，得到中心高斯 Schwinger 函数，其协方差为

$$
\widehat C_E(p_E)=\sum_j\frac{c_j}{|p_E|^2+m_j^2}.
$$

沿虚时间的二点延拓由正能谱的指数衰减直接得到。核是欧氏不变的，Wick 和对置换对称。正质量的热核表示给出每个位置空间核非负且 $L^1$ 范数为 $1/m_j^2$。于是 $C_E$ 为温和协方差。对 $2r$ 变量的 Schwartz 测试函数 $f$，选 $a>d$，得到一条直接增长界

$$
|S_{2r}(f)|\le(2r-1)!!\,
\left(\|C_E\|_1\int(1+|x|)^{-a}dx\right)^r
\sup_{x_1,\ldots,x_{2r}}
|f|\prod_i(1+|x_i|)^a.
$$

因为每一对变量可用一个平移变量的可积权和另一个差变量的 $L^1$ 核估计。高斯特征泛函在复涂抹方向整解析，模由 $\exp(\frac12\sum_j c_j m_j^{-2}\|f\|_2^2)$ 控制。

对正时间支撑的 $f$，反射 $\theta(t,\mathbf x)=(-t,\mathbf x)$ 给出

$$
C_E(\theta\bar f,f)=
\sum_j c_j\int
\left|\int_0^\infty e^{-\omega_j t}
\widehat f_{\mathbf x}(t,\mathbf p)\,dt\right|^2d\nu_j(p)\ge0.
$$

对多项式，先在正时间半空间内作真空 Wick 排序。两侧各自的内部配对已消去，余下配对在同次数上正是上述半正定型的对称张量幂乘相应阶乘，不同次数正交。由于 Wick 换基是三角可逆的，全部多项式反射正。对一般正时间测试核，由有限张量和的稠密性与上述连续性延拓。跨组收缩在大平移下消失，故聚类。反过来若有负权重，取 $Q_j(-\Delta_E)g$ 作正时间测试，分部积分只留下第 $j$ 个壳，即得负方向。此判据与 [10, 定理 3.7] 的实简单极点情形一致。

这直接验证了本模型的欧氏正则性、欧氏不变性、反射正性、对称性与聚类。没有借助将任意温和欧氏分布无条件延拓到实时间的假设。

## 6　从闭流形振幅反推整套幺正拓扑场论

现在只保留闭流形上的数。假设某个万有迹与 Ward 取值给出了每个闭有向 $n$ 维光滑流形上的复数 $z(M)$。所问为这些数能否同时来自一个幺正拓扑场论。第 4.1 节给出了一个不能提升的例子。下面给出该问题的精确判据。

### 定理 6　全部缝合矩阵的正性是充要条件

固定 $n\ge 1$。设 $z$ 在保向微分同胚下不变，且

$$
z(\varnothing)=1,\qquad
z(M\sqcup N)=z(M)z(N),\qquad
z(\bar M)=\overline{z(M)}.
$$

以下两条等价。

1. 存在一个满足第 3 节全部公理的有向幺正非扩展 TQFT，在闭流形上给出 $z$。
2. 对**每个**闭有向 $(n-1)$ 维边界 $\Sigma$，包括不连通情形，以及任一有限族带边界参数化的填充 $M_i:\varnothing\to\Sigma$，都有

$$
\boxed{\quad G_{ij}=z(M_i^\dagger\circ M_j),\qquad G\succeq0.\quad}
$$

这里 $\dagger$ 反转定向并交换输入和输出。实现若存在，在幺正幺半自然同构意义下唯一。具体的自然同构一般并不唯一。无需另假定有限秩或填充张成整个态空间。

以下论证把普遍构造 [11] 与对称张量范畴的 Doplicher–Roberts 重构 [12] 结合起来。

### 6.1 证明存在性

**必要性。** $G$ 是向量 $Z(M_i)1$ 的 Gram 矩阵。

**第一步，先重构态射。** 取有向 bordism 同伦范畴的小骨架，作复线性化，$\dagger$ 共轭线性延拓。以下所有态射空间和内积在取商前先按复线性或半双线性延拓。以 $\mathbf1$ 表示空边界，$\bar X$ 表示对偶边界。对 $a:X\to X$，以 $\operatorname{cl}_X(a)$ 表示沿恒等参数化闭合，定义

$$
t_X(a)=z(\operatorname{cl}_X(a)),\qquad
\langle f,g\rangle_{X,Y}=t_X(f^\dagger g).
$$

闭合给出循环性，张量积给出乘法性。把 $f:X\to Y$ 的输入弯到输出一侧，得到 $\widehat f:\mathbf1\to\bar X\sqcup Y$。有
$t_X(f^\dagger g)=z(\widehat f^\dagger\widehat g)$。因此假设 2 使每个态射空间的形式都半正定。这一步说明了为何要检验任意不连通边界。

按 Cauchy–Schwarz，不可见的态射恰为

$$
\mathcal N(X,Y)=
\{f:X\to Y\mid t_X(hf)=0\quad\forall h:Y\to X\}.
$$

这是伴随张量理想。左右复合由循环性给出，取伴随由 $t_X(a^\dagger)=\overline{t_X(a)}$ 给出。张量一个恒等时，把检验闭合中新增的因子先取偏迹即可，张量一般态射再由复合得到。取商后态射空间有正定内积，杯帽、对称性与刚性保留。空边界的自同态约为 $\mathbb C$，因为闭流形之间的配对是 $\overline{z(M)}z(N)$，且空流形的值为一。

**第二步，有限性从正性推出。** 设 $R_X:\mathbf1\to\bar X\otimes X$ 为杯，记

$$
d_X=t_X(1_X)=z(X\times S^1)=\|R_X\|^2,\qquad
r_X=\dim\operatorname{Hom}(\mathbf1,X)
$$

为商后的量。这里 $r_X$ 等于所有有限填充矩阵秩的上确界。取任意有限正交归一族 $f_1,\ldots,f_m:\mathbf1\to X$。记 $\bar f_i=(f_i^\dagger)^\vee$，其中 $\vee$ 为由杯帽给出的线性转置。则 $\bar f_i\otimes f_i$ 也是正交归一族。由三角恒等式，

$$
\langle\bar f_i\otimes f_i,R_X\rangle=f_i^\dagger f_i=1.
$$

Bessel 不等式给出 $m\le d_X$。因此

$$
r_X\le d_X<\infty,\qquad
\dim\operatorname{Hom}(X,Y)=r_{\bar X\otimes Y}\le d_Xd_Y.
$$

有限性完全在取商的态射层得到。还可直接验证整性。设 $P_\sigma$ 置换 $X^{\otimes m}$ 的因子。每个置换闭合产生与循环数相同的闭圆柱，故

$$
\left\|\sum_{\sigma\in S_m}\operatorname{sgn}(\sigma)P_\sigma\right\|^2
=m!\sum_{\sigma\in S_m}\operatorname{sgn}(\sigma)d_X^{\#\mathrm{cycles}(\sigma)}
=m!\prod_{a=0}^{m-1}(d_X-a).
$$

最后一步把新字母放成单独的循环或插入旧循环的一处，得到递推。若 $d_X$ 非整数，取 $m=\lfloor d_X\rfloor+2$ 就会出现负范数平方。因此 $d_X\in\mathbb Z_{\ge0}$。若 $d_X=0$，则 $1_X$ 已为零。

**第三步，恢复通常的 Hilbert 空间对称性。** 添加有限直和并分裂自伴投影，得到 $\mathcal C_z$。矩阵态射的迹取对角和，投影的子对象取相应角代数，迹仍忠实正定。每个有限维自同态代数在自身的迹内积上按左乘忠实表示，左乘 $a$ 的伴随就是左乘 $a^\dagger$。因此它是有限维 $C^*$ 代数。一般态射用直和的矩阵角赋范，角嵌入是等距的，给出相容的 $C^*$ 范数。单位简单，对称交换为幺正。杯帽在直和上取分块和，在投影 $p$ 上用 $p^\vee\otimes p$ 限制。转置保持自伴投影，三角恒等式限制为子对象的恒等式。因而满足 [12, 定义 A.33] 的全部假设。

还须排除交换中隐含的费米符号。令 $c$ 为交换，另一侧的杯为 $\bar R_X=c_{\bar X,X}R_X$。这条关系在上述直和与子对象中仍成立。对每个非零简单对象，两个杯等范数，故给出共轭方程的标准解。由 [12, 定义 A.43]，扭转为

$$
\begin{aligned}
\Theta_X
&=(R_X^\dagger\otimes 1_X)
(1_{\bar X}\otimes c_{X,X})(R_X\otimes 1_X)\\
&=(\bar R_X^\dagger\otimes 1_X)(1_X\otimes R_X)
=1_X .
\end{aligned}
$$

第二行用交换的自然性与三角恒等式。每个对象是有限个简单对象之和，由扭转的自然性得全范畴为偶。由 [12, 定理 B.11] 存在保伴随的对称幺半纤维函子 $E:\mathcal C_z\to\mathrm{FdHilb}$。复合

$$
h\mathrm{Bord}_n^{or}\longrightarrow\mathcal C_z
\xrightarrow{E}\mathrm{FdHilb}
$$

即所求理论。闭流形在单位上已约为 $z(M)1_{\mathbf1}$，故原数值逐一恢复。像第 3 节一样沿同伦范畴投影拉回即可得到离散映射空间目标下的相干函子。

### 6.2 唯一性、对称群与填充能看见的态

任一实现 $Z$ 都将上述闭合迹变为通常的矩阵迹。因此

$$
t_X(f^\dagger f)=\operatorname{Tr}(Z(f)^\dagger Z(f)).
$$

其线性延拓的核正好是 $\mathcal N$。故每个实现都在商上忠实，并通过 Hilbert 直和和投影像延拓为 $\mathcal C_z$ 的对称保伴随纤维函子。由 [12, 定理 B.2] 任意两个这样的函子幺正幺半自然同构。限制到原 bordism 即得唯一性。证毕。

进一步，取 $G=\operatorname{Aut}^{\otimes}_{u}(E)$。由 [12, 定理 B.6]，$G$ 是紧群，$\mathcal C_z\simeq\operatorname{Rep}_{\rm fd}(G)$。因此

$$
\boxed{
\operatorname{span}\{Z(M)1\mid M:\varnothing\to X\}
=\mathcal H_X^G,\qquad
r_X=\dim\mathcal H_X^G,\qquad d_X=\dim\mathcal H_X .
}
$$

例如第 3.4 节的二维有限标签模型，$|S|>1$。圆周上的每个连通单边界填充都给出全一向量，附加闭分支只乘以标量。因此 $r_{S^1}=1$，而 $d_{S^1}=Z(T^2)=|S|$。标签置换已经给出非平凡的理论自同构。直接取单个边界的填充商会漏掉态，保留全部边界之间的态射才能恢复它们。

**量词边界。** 定理 6 检验的是所有闭流形数值能否实现为幺正拓扑场论。它不保证实现带有预先指定的点算符、非平凡的高阶态射作用或原给定的 BV 复形。若要识别这些结构，必须比较带插入、缺陷和边界条件的对应数据。只检验每个双倍流形的数值非负也不够替代矩阵的半正定性。

**所有闭曲面都给出正数也可能失败。** 在第 4.1 节中改取
$w=(1/4,-1/2,5/4)$。则 $z(S^2)=1$。对 $g\ge1$，

$$
z(\Sigma_g)=4^{g-1}+(-2)^{g-1}+(4/5)^{g-1}>0.
$$

因乘法性，每个不连通闭曲面的振幅也严格正。取同一圆周的两个填充 $D$ 和 $T$，分别为圆盘和带一孔环面。它们的四次缝合给出

$$
G=\begin{pmatrix}
1&3\\3&14/5
\end{pmatrix},\qquad
\det G=-31/5.
$$

线性组合 $T-3D$ 的“范数平方”为 $-31/5$。这就是单个几何的正值和叠加原理所需的正性之间的差别。

## 7　任意万有迹上的相对论重构判据

前面第 5 节直接构造了场。一般模型中可以先验收 Ward 取值，再重构场。下述形式属于 Wightman 重构 [8]，把唯一真空的检验改写成对平移的平均，便于分开动力学与局部化。它不假定自由方程或高斯分解。

### 定理 7　取值何时给出标量 Wightman 理论

取任意第 1 节的线性迹和一个对象 $B$。记 $D=H^0\mathbb U_A(B)$，取一个次数零的 Ward 泛函诱导的 $\lambda:D\to\mathbb C$。以下是额外的时空输入。设 $D$ 上给定幺星代数结构，以及从 Minkowski 时空 Schwartz 测试函数生成的张量星代数到 $D$ 的满射

$$
\bigoplus_{r\ge0}\mathcal S(\mathbb R^{1,d-1})^{\otimes_{\rm alg} r}
\longrightarrow D,\qquad f\longmapsto\phi(f).
$$

星号共轭并倒序。假设关系理想在正时定向的庞加莱群下稳定，包含所有类空分离的交换关系。记诱导作用为 $\alpha$，时空维数 $d\ge2$。只要求重构的场实现这些关系，允许零范数商再引入关系。若原理论仅给出一个插入子代数，相同结论适用于该子代数的循环表示。

则 $\lambda$ 由满足第 5 节所列标量 Wightman 公理的循环真空表示实现，当且仅当通过以下四项检验。

1. **归一性与正性。** $\lambda(1)=1$，任意有限族的矩阵 $(\lambda(F_i^*F_j))_{ij}$ 半正定。
2. **协变性与连续性。** $\lambda\alpha_g=\lambda$，每阶矩都是 Schwartz 测试函数上的联合连续多线性泛函。
3. **能谱。** 对任意多项式 $F$，$h_F(a)=\lambda(F^*\alpha_aF)$ 的 Fourier 变换按 $\int e^{-ip\cdot a}h_F(a)da$ 的约定支撑在闭前锥。这一符号直接对应平移表示 $e^{ip\cdot a}$。
4. **真空扇区。** 对每个 $F$，取 $Q_R=[-R,R]^d$，有

$$
\lim_{R\to\infty}\frac{1}{|Q_R|}\int_{Q_R}h_F(a)\,da=|\lambda(F)|^2 .
$$

实现以保持真空并交织全部带标记场的幺正映射为等价，且这种映射唯一。

**证明。** 置 $N=\{F:\lambda(F^*F)=0\}$。第一项的 Cauchy–Schwarz 说明 $F\in N$ 等价于对所有 $G$ 有 $\lambda(G^*F)=0$。代入 $A^*G$ 可知 $AF\in N$。令

$$
\mathcal H=\overline{D/N},\quad
\langle[F],[G]\rangle=\lambda(F^*G),\quad
\Omega=[1],\quad
\Phi(f)[G]=[\phi(f)G].
$$

左理想性保证场良定义，共同稠密不变域为 $D/N$。星关系给出域上厄米性，商关系保证类空交换。满射保证真空循环。由第二项，$f\mapsto\Phi(f)[G]$ 的范数平方是连续半双线性形式在对角的取值，所以是向量值温和分布。Schwartz 空间可分，每阶有限乘积由连续性可用可数稠密集逼近，因此 Hilbert 空间可分。

定义 $U(g)[F]=[\alpha_gF]$。第二项给出幺正性、协变性与真空不变。群对每个测试函数的作用连续，有限矩连续使 $U$ 在稠密域上强连续，再由幺正性延拓。由平移谱定理，$h_F(a)=\int e^{ip\cdot a}d\mu_F(p)$，其中 $\mu_F$ 是 $[F]$ 的有限正谱测度。第三项等价于这些测度在闭前锥外消失。向量稠密使联合谱也满足此条件。

对立方体平均，每个特征函数 $e^{ip\cdot a}$ 的平均被一控制，极限为 $\mathbf1_{\{0\}}(p)$。支配收敛给出左端为 $\|E(\{0\})[F]\|^2$，$E$ 为平移谱测度。右端是投到真空线的范数平方。真空线包含在平移不变空间中，故第四项恰好将该空间限制为一维。反向从任一这种表示取矩，以上四项逐一成立。若有两个实现，将 $F\Omega_1$ 送到 $F\Omega_2$ 保持内积，并在两个稠密子空间之间满射，故唯一延拓为所需幺正映射。证毕。

**从平均到通常的空间聚类。** 取固定单位类空向量 $e$，以及任意向量 $v,w$，减去真空投影后考察 $\langle v,U(te)w\rangle$。以 Lorentz 变换令 $e$ 沿第一空间轴。在同一轴作快度为 $s$ 的 boost $\Lambda_s$，将 $e$ 改为 $\Lambda_s e$ 并用支撑在零附近的光滑概率密度平均。强连续性和幺正性使这个改动对所有 $t$ 一致地任意小。对每个非零前锥动量 $p$，相位 $p\cdot\Lambda_s e$ 的导数是 $p^0\cosh s-p^1\sinh s>0$。于是对 $s$ 的平均由换元和 Riemann–Lebesgue 引理趋零。再对无零动量原子的有限复谱测度用支配收敛，最后缩小快度支撑，即得

$$
\lim_{t\to\infty}\lambda(F^*\alpha_{te}G)=\overline{\lambda(F)}\lambda(G).
$$

在第 5 节的模型中，紧支撑涂抹通过截断逼近 Schwartz 涂抹，真空表示连续延拓。若从代数上使用本节的叙述，可直接将测试函数换成 Schwartz 函数并用同一组场方程与对易关系，再限制回紧支撑子代数。定理 5 给出了满足检验的具体取值和它的唯一性。一般情形下定理 7 只断言给定取值后的重构唯一。

## 8　对 BV 与引力–CFT 计划的含义

若 $B$ 表示背景或场模问题，定理 1 可以把链级 Ward 条件放在映射对象上。假设 $\mathbb U_A(B)$ 已经是选定量子 BV 可观测量复形，微分 $d_{\rm BV}$ 的平方为零。次数零的闭取值在代表元上满足 $\lambda(d_{\rm BV}F)=0$，故下降到上同调。若 $B$ 随背景变化，比较还须对背景箭头及其高阶同伦自然。

从这个等式到物理理论有两个不同的重构问题。

- 在拓扑情形，先产生全部闭流形取值，再用定理 6 检验它是否有幺正实现。若场空间满足第 3 节的有限性和下降，定理 4 已经构造出这样的实现。
- 在相对论情形，先构造带局域插入的物理代数及其星结构，再在定理 7 中检验同一 Ward 泛函的正性、连续性、对称性、谱与真空。量子 BV 微分通常含二阶项，需要单独给出能在物理上同调上使用的乘积。鬼场复形本身不必具有正定配对。

由此得到的可检验目标是先标明物理取值的定义域及其结构，再证明它落入相应重构定理的假设。一般相互作用的量子引力、任意导出叠上的量子测度、全扩展量子化以及引力与某一 CFT 的等价，都还需要额外证明。

### 有限算例复核

用有理数算术检查了第 4.1 节与第 6.2 节的两组带负权重模型在 2000 组亏格、缝合圆周数、剩余输出数与标签权重下的指数公式，复算了第 6 节二阶矩阵的行列式。另检验了 $p=2,3,5,7$ 的三环面权重、$m\le7$ 时排列交错和在若干整数及分数维数上的取值，以及两组互异质量的投影多项式。这些检查仅用于发现算术或符号错误，一般结论由正文证明。

## 参考文献与使用位置

1. Jacob Lurie, [Higher Topos Theory](https://www.math.ias.edu/~lurie/papers/HTT.pdf)，定理 5.1.5.6、命题 5.5.4.20、定理 6.1.0.6。预层自由余完备性、局部化与无穷拓扑斯。
2. Mathieu Anel, Georg Biedermann, Eric Finster, André Joyal, [Left-exact Localizations of ∞-Topoi I. Higher Sheaves](https://arxiv.org/pdf/2101.02791)，引理 4.3.2、定理 4.3.3。生成箭头的迭代对角与基变换检验。
3. Jacob Lurie, [Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)，命题 2.2.1.9。Saul Glasman, [Day convolution for ∞-categories](https://arxiv.org/pdf/1308.4940)。幺半局部化与卷积。
4. David Ayala, John Francis, [Factorization homology of topological manifolds](https://arxiv.org/pdf/1206.5522)，引理 3.18、定理 3.24、注 3.29。领圈切除、盘分类与光滑版本。
5. Michael F. Atiyah, [Topological quantum field theory](https://pages.uoregon.edu/vostrik/math607fall21/Atiyah.pdf)，有向拓扑场论公理。本文要求的正定配对与伴随结构在正文中单独列出。
6. Yu Leon Liu, [Abelian duality in topological field theory](https://arxiv.org/pdf/2112.02199)，第 2 节，特别是例 2.20 与注 2.21。有限同伦路径积分与高阶阿贝尔场。
7. Rune Haugseng, [Iterated spans and classical topological field theories](https://arxiv.org/pdf/1409.0837)，定理 1.4。迭代对应中的完全可对偶性。
8. Massimiliano Gubinelli, [A Constructive Introduction to Quantum Field Theory, Lecture 1](https://mgubi.org/docs/teaching/sissa-2026/cqft_slides_1.html)，Wightman 公理及重构定理。第 7 节给出本篇使用的具体证明。
9. Romeo Brunetti, Klaus Fredenhagen, Rainer Verch, [The Generally Covariant Locality Principle](https://arxiv.org/pdf/math-ph/0112041)，第 2 节。Christopher J. Fewster, Kasia Rejzner, [Algebraic Quantum Field Theory – an introduction](https://arxiv.org/pdf/1904.04051)。因果性、时间片与 Green 算子。
10. Francesca Arici 等，[Reflection positivity in higher derivative scalar theories](https://arxiv.org/pdf/1712.04308)，定理 3.7。有理协方差的反射正性判据。
11. Mee Seong Im, Mikhail Khovanov, Victor Ostrik, [Universal construction in monoidal and non-monoidal settings, the Brauer envelope, and pseudocharacters](https://arxiv.org/pdf/2303.02696)。从闭图取值到态射配对的普遍构造。
12. Hans Halvorson, [Algebraic Quantum Field Theory](https://arxiv.org/pdf/math-ph/0602036)，Michael Müger 的附录 A、B，特别是定义 A.33、A.43，引理 A.44，定理 B.2、B.6、B.11。第 6 节使用对称保伴随纤维函子的存在、唯一性与紧群重构。

---

[第 4 卷 · 反射正性怎样产生物理态](../proofs/04-positivity.md) · [详证索引](README.md) · [总纲](../README.md)

下一卷　[振幅究竟能恢复什么](../proofs/05-reconstruction.md)
