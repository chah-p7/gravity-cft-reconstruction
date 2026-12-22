# 内禀万有迹与相对 Čech 缝合

**研究笔记 · 2026-12-22**　[总纲](infinity-framework.md) · [相对 BV 与 Pro 迹](derived-stack-bv-trace.md) · [目录](../README.md)

在圆周上任选一点剪开，可以用区间计算圆周迹。若把所有切口的计算结果沿切口空间取同伦余极限，即使每个结果都相干地等于同一个复形 $W$，也会得到 $W\oplus W[1]$。多出来的一份到底来自物理上的绕行，还是来自我们移动剪刀的自由？

本文先在没有切口的时空上定义万有迹，再把每种切法看成对同一个构型预层的呈现。核心结论是第 3 节的单切口下降与第 4 节的多切口相容性。第 6 节说明这套计算何时可进一步化成只使用两侧区域及领圈的公式。

## 1　先分开两个参数空间

设 $k$ 为特征零域。取上链分次 $C[1]^i=C^{i+1}$，奇异链的同调次数取负后作为上链次数。所有极限、余极限、拉回及余端均取同伦意义。

若辅助选择组成无穷范畴 $J$，并已给出相干等价 $D\simeq\operatorname{const}_J W$，则

$$
\operatorname{colim}_J D\simeq C_*(|J|;k)\otimes W.
$$

遗忘选择的映射由链增广诱导，其纤维为 $\widetilde C_*(|J|;k)\otimes W$。特别地，$|J|=S^1$ 时出现开头的移位项。若只有逐点同构而无相干平凡化，还须计入单值作用，不能直接使用这个常值公式。

相反，对非空空间 $P$，呈现一个点的 Čech 神经为 $[q]\mapsto P^{q+1}$。任选 $p\in P$，在最前方插入 $p$ 给出额外退化，所以其实现可缩。即使 $P=S^1$ 也一样。这里有两种不同的几何操作。

| 问题 | 指标 | 结果 |
|---|---|---|
| 将移动的标记当作物理自由度 | 空间 $P$ | 取常值时得到 $C_*(P;k)\otimes W$ |
| 用许多选择呈现同一个对象 | $P\to *$ 的 Čech 神经 | 下降后得到 $W$ |

第二行要求把不同呈现间的比较也包括在内。若理论有真实旋转作用或映射类群扭转，不能擅自把它替换为辅助选择。

## 2　由时空直接定义迹

令 $\mathcal D_n$ 为有限个标架欧氏 $n$ 盘的不交并及光滑标架嵌入组成的无穷范畴，包含空并。取无边界、第二可数的光滑标架流形 $M$。在预层无穷拓扑斯

$$
\mathcal X_n=\operatorname{Fun}(\mathcal D_n^{op},\mathcal S)
$$

中定义 $\mathcal E_M(D)=\operatorname{Emb}^{fr}(D,M)$，预层结构为嵌入的预合成。对有 $r$ 个已编号分支的 $D$，取中心给出

$$
\mathcal E_M(D)\simeq\operatorname{Conf}_r(M).
$$

这是标架盘嵌入的标准描述 [1]。缩小源盘后可以用中心及导数的芽计算，标架条件消去额外线性标架选择。此式用于逐对象检验，全部嵌套操作仍用嵌入预层保留。

设 $\mathcal V$ 为可呈示无穷范畴，$A:\mathcal D_n\to\mathcal V$ 为联合盘数据。记 $P\odot V=\operatorname{colim}_P V$ 为空间对 $\mathcal V$ 的作用。定义

$$
\boxed{
\overline A(F)=\int^{D\in\mathcal D_n} F(D)\odot A(D),
\qquad \mathbb U_A(M)=\overline A(\mathcal E_M).
}
$$

在复形中 $P\odot V=C_*(P;k)\otimes V$。在下文只用到小余极限时，也可在选好宇宙的余完备目标中逐式构造。

**命题 2.1　万有性质。** $\overline A$ 是沿 Yoneda 嵌入 $y$ 的保余极限延拓，唯一到可缩选择。特别地

$$
\begin{aligned}
\mathbb U_A(M)&\simeq\operatorname*{colim}_{(D\hookrightarrow M)}A(D),\\
\operatorname{Map}(\mathbb U_A(M),V)
&\simeq\operatorname{Map}_{\mathcal X_n}
(\mathcal E_M,\,D\mapsto\operatorname{Map}_{\mathcal V}(A(D),V)).
\end{aligned}
$$

**证明。** 余 Yoneda 给出 $\overline A(yD)=A(D)$。任一预层是其元素无穷范畴索引的可表预层的余极限。用此表示展开 $\mathcal E_M$ 得到第一式和唯一性。映入 $V$ 将余极限变为极限，再用 Yoneda 得第二式。证毕。

若 $A$ 是盘代数，通常写 $\int_M A$。若 $A(D)$ 已是背景推前后的联合盘值，公式仍适用，不必把多个盘的取值拆成单盘值的张量。对 $p:X\to S$，前稿的 $p_!^{\rm pro}$ 保余极限，因此在适当宇宙下可在构型配对之前或之后作此推前。不能据此推出它保张量积。

## 3　相对 Čech 下降与一条切口

令 $f:U\to\mathcal E_M$ 为预层箭头。记

$$
C_q(f)=\underbrace{U\times^h_{\mathcal E_M}\cdots
\times^h_{\mathcal E_M} U}_{q+1}.
$$

例如 $C_1(f)(D)$ 记录两个呈现和它们在原时空的盘嵌入之间的一条路径。高阶项记录多重比较。这里的拉回在预层中逐对象计算。

**定理 3.1　呈现无关性。** 若每个 $f(D)$ 在 $\pi_0$ 上满射，则对任何联合盘数据都有规范等价

$$
\boxed{\left|[q]\mapsto\overline A(C_q(f))\right|
\xrightarrow{\sim}\mathbb U_A(M).}
$$

相应的 Ward 取值空间由右侧各层的映射空间作余单纯全化得到，即

$$
\operatorname{Map}(\mathbb U_A(M),V)
\simeq\operatorname{Tot}_{[q]\in\Delta}
\operatorname{Map}(\overline A(C_q(f)),V).
$$

**证明。** 空间的有效满射恰为在连通分支上满射的映射 [2]。预层的拉回与几何实现均逐对象计算，故 $|C_\bullet(f)|\simeq\mathcal E_M$。套用保余极限函子 $\overline A$，再映入 $V$ 即得。证毕。

**推论 3.2　单切口。** 取闭的双侧光滑超曲面 $\Sigma\subset M$，令 $M^\circ=M\setminus\Sigma$。则 $f_\Sigma:\mathcal E_{M^\circ}\to\mathcal E_M$ 满足定理 3.1 的条件。

**证明。** 对有限盘系，先用第 2 节的等价改为有限有序点。每个落在 $\Sigma$ 上的点均可在互不相交的小坐标球内沿法向移开。路径中不发生碰撞，编号保持不变，故每个构型分支都有避开 $\Sigma$ 的代表。空构型自动满足。证毕。

同一论证适用于有限条闭超曲面的并，只需其补集稠密。对带缺陷的分层几何，若要求某种盘心落在被删去的层上，满射条件立即失败。此时需加入该层的局部模型。对非局部常值 CFT，也不能把移动插入自动视作等价。

## 4　不同切口如何相干比较

设 $U,V\to E=\mathcal E_M$ 为两个有效满射。构造双单纯预层

$$
B_{p,q}=C_p(U/E)\times_E^h C_q(V/E).
$$

固定 $p$ 时，它是 $C_p(U/E)\times_E^h V\to C_p(U/E)$ 的 Čech 神经。有效满射在基变换下稳定，故沿 $q$ 实现得 $C_p(U/E)$。交换两个指标同理。于是

$$
|\overline A(C_\bullet(U/E))|
\xleftarrow{\sim}
\left|\left|\overline A(B_{\bullet,\bullet})\right|\right|
\xrightarrow{\sim}
|\overline A(C_\bullet(V/E))|.
$$

两端到 $\overline A(E)$ 的增广与此比较相容。对任意有限族取相对多重乘积，沿任一指标实现均删除对应因子。多重实现的 Fubini 等价给出全部次序的相容性。

还有更直接的描述。所有增广都位于 $\mathcal V_{/\overline A(E)}$，在这个切片范畴中它们都等价于终对象。因此保留增广的比较空间可缩。若忘掉增广，$\overline A(E)$ 自身可能有许多自同构。这里没有把物理自同构群判为可缩。

## 5　圆周的两种绕行

取 $M=S^1$，$\Sigma=\{p\}$。在一个盘上 $f_\Sigma$ 等价于 $*\to S^1$，故

$$
C_q(f_\Sigma)(\mathbb R)\simeq(\Omega S^1)^q\simeq\mathbb Z^q.
$$

选择基点后，面映射删除首末元素或将相邻整数相加，退化映射插入零。因此几何实现是 $B\mathbb Z\simeq S^1$。此处整数来自同一嵌入在原圆周上比较时的绕数。若用普通开集交替代同伦拉回，单切口反复自交永远只是切开的区间，无法恢复绕数。

这还只是一个盘上的计算。取平凡盘代数 $A(D)=k$，包含空盘且所有箭头为恒等。盘系到 $S^1$ 的切片中空盘是始对象，故指标的分类空间可缩。于是

$$
\mathbb U_k(S^1)\simeq k.
$$

单盘上的 $S^1$ 并不要求最终结果含 $k[1]$。对一般结合代数，整个配对给出 $\mathbb{HH}(A)$ [1]。若还要对真实旋转取同伦轨道，须另行指定这个等变问题。

## 6　下降与物理切除的逻辑关系

**相对 Čech 公式仍使用 $\mathcal E_M$。** 它说明切口怎样呈现已有的几何，以及换切口时如何比较。若只给两块区域和边界代数，要求从这些数据算出全局值，还须证明局部切除。

对标准领圈分解 $M=M_-\cup_C M_+$，$C=N\times\mathbb R$，可在预层范畴本身做这件事。赋予 $\mathcal X_n$ 由不交并诱导的 Day 卷积，使 $y$ 强对称幺半 [3]。由命题 2.1，$\int_M y\simeq\mathcal E_M$。对盘代数 $y$ 应用 Ayala–Francis 的领圈切除定理 [1]。在该定理的有限型几何条件下，双边 bar 的第 $q$ 项因幺半性就是 $\mathcal E_{M_-\sqcup C^{\sqcup q}\sqcup M_+}$。故

$$
\begin{aligned}
\mathcal E_M
&\simeq\left|[q]\mapsto
\mathcal E_{M_-\sqcup C^{\sqcup q}\sqcup M_+}\right|,\\
\mathbb U_A(M)
&\simeq\left|[q]\mapsto
\mathbb U_A(M_-\sqcup C^{\sqcup q}\sqcup M_+)\right|.
\end{aligned}
$$

第二式只使用 $\overline A$ 保实现。若 $A$ 强幺半且目标张量分别保余极限，便进一步得到

$$
\mathbb U_A(M)\simeq
\mathbb U_A(M_-)\otimes^{\mathbb L}_{\mathbb U_A(C)}\mathbb U_A(M_+).
$$

两种单纯图分别增广到同一个全局对象。这里证明的是实现后的比较，未断言两个图逐层等价。

**物理扭转仍需保留。** 若以边界自同构 $\varphi$ 粘合，须在几何或模作用里记录它。以 $G=\mathbb Z/3$ 的有限规范场为例，将 $T^2\times[0,1]$ 两端按 $I$ 或 $-I$ 粘合。边界 holonomy 为 $G^2$。恒等映射固定九对，负恒等只固定零对。对每个固定对，时间方向另有三个 holonomy，闭合场各有三个自同构，按群胚体积积分这两个因子相消。两个振幅分别为 $9$ 和 $1$。改变辅助切割呈现不会把这两个不同的几何输入等同。

## 7　可以复现的检验与适用范围

[检验程序](../tests/test_intrinsic_sewing.py)使用 Python 标准库，运行方式为

~~~sh
python -B -m unittest discover -s tests -p 'test_intrinsic_sewing.py' -v
~~~

- 对有限非空选择集，检查增广 Čech 链的额外退化满足收缩恒等式。
- 对整数绕数的有界样本，检查相邻路径相加给出的面关系及绕数一次余循环。样本界只限制输入，计算中从不对整数取模。
- 对有限规范场枚举闭合表示，将群胚体积与边界置换迹比较。

这些检验用于核对符号和实例。无穷范畴的等价由正文证明。任意预层都可以与 $A$ 配对，但这不保证任意导出叠都由标架盘充分探测，也不保证一般量子 BV 推前具有领圈切除。换用新的局部模型时，应分别验证几何呈现的有效满射条件、操作的相容性及可由局部数据计算的切除公式。

## 参考文献

1. D. Ayala、J. Francis，[Factorization homology of topological manifolds](https://arxiv.org/pdf/1206.5522)，§2.2、引理 3.18、定理 3.19、注 3.29。盘嵌入、领圈切除、圆周计算与光滑版本。
2. J. Lurie，[Kerodon，命题 10.2.4.17](https://kerodon.net/tag/04XV)，空间的商映射与连通分支满射。
3. S. Glasman，[Day convolution for infinity-categories](https://arxiv.org/pdf/1308.4940)，命题 2.14 与 §3，对称幺半 Yoneda 嵌入。

---

[第 1 卷 · 局域操作怎样决定万有迹](../proofs/01-local.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[任意导出叠上的 BV 结构与万有迹](derived-stack-bv-trace.md)
