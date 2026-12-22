# 万有 BV 取值何时由 Hochschild 链表示？

**研究笔记 · 2026-12-22**

设还没有选定取值泛函。我们希望从全部允许的局域插入、Ward 恒等式和缝合关系出发，决定容纳这些取值的万有对象。若只对上同调群作逐维比较，容易漏掉高阶相容性。下文比较的是复形及其到任意允许目标的导出映射空间。

有三种不同强度的结论。

| 输入 | 得到的比较 | 条件 |
|---|---|---|
| 任意严格 BV 代数 | 万有线性 Ward 对象等价于一列带系数 Hochschild 链的单纯实现 | 保留同一点插入的乘法关系，特征零 |
| 投射 Lie–Rinehart 模的外代数 | 可用一个包络代数的带系数 Hochschild 链 | 反场沿指定模自由生成 |
| 有标记的相互作用圆柱 | 完成的多切口 Hochschild 链与周期 BV 密度复形等价 | 指定边界作用、正宽分段、实密度图完成与投影张量积 |

普通 Hochschild 链、负循环链、要求旋转相干不变的取值分别代表不同问题。第 6 节给出强制旋转相容时，普通 Hochschild 表示猜想的反例。本文不主张下列基础工具的首创性。

为明确原猜想

$$
\widehat{\mathbb{HH}}_{\rm loc}\simeq\mathbb U_{\rm BV}
$$

的含义，第 2 节从已有 BV 数据构造带同点合并关系的消解，第 4、5 节则以切口代数和区段双模为输入。后者把右端独立定义为周期路径上的 Ward 复形，把左端定义为切口 bar 图的导出余极限。两项结论的输入不同。若已指定其他局域 Hochschild 模型，须逐一比较，第 6.3 节给出判据。全文 $\mathbb{HH}$ 指 Hochschild 链对象，用上链分次书写。控制结合乘法变形的 Hochschild 上链是另一个对象。

[无穷范畴总纲](infinity-framework.md) · [研究索引](../README.md)

## 1. 从物理取值定义万有对象

取特征零域 $k$，采用上链分次，$C[n]^i=C^{i+n}$。令 $B$ 是带单位分次交换代数，$Q$ 为次数 $+1$ 的算子，$Q^2=0$、$Q1=0$，相对于乘法的阶数至多二。写

$$
\{a,b\}=(-1)^{|a|}
\big(Q(ab)-(Qa)b-(-1)^{|a|}a Qb\big).
$$

此处把全部量子微分记为 $Q$，这个括号包括已吸收的量子参数。带有独立经典括号的形式量子化须另外记录参数。$Q$ 对乘积的偏差是二元接触项。由于阶数至多二，它在多项乘积上没有新的三元偏差。

固定一个外部几何和规范选择。对目标复形 $R$，线性链级 Ward 取值为线性映射 $I:B\to R$，满足 $d_R I=I Q$，取值间的同伦及其高阶同伦也计入。它们构成的空间是 $\operatorname{Map}_{D(k)}((B,Q),R)$。只对闭零次态作普通线性取值时，相应对象退化为 $H^0(B,Q)$。

若多种几何、切口或规范选择组成一个小的相干图 $i\mapsto C_i$，其中箭头给出真正的链级关系，则线性相容取值是这族映射空间的同伦极限。由余极限的定义，

$$
\begin{aligned}
\operatorname{Traces}(R)
&=\lim_{i\in\mathcal I^{op}}\operatorname{Map}(C_i,R),\\
\mathbb U_{\rm BV}
&=\operatorname*{colim}_{i\in\mathcal I} C_i .
\end{aligned}
$$

这里的余极限均为导出余极限。多输入的线性关系可把输入的张量积另当一个对象。归一化、反射正性和对每个不交并强制取值相乘是额外条件。归一化可以取评价映射的同伦纤维。乘法性宜用幺半自然变换，正性不能由对任意线性后复合封闭的普通表示函子直接表达。

下面在另一个方向上构造 Hochschild 对象。比较的内容是给出自然链映射并证明所有次数上的等价。

## 2. 一般严格 BV 代数的 Hochschild 表达

### 2.1. 先允许独立插入

给 $B$ 关联一个 dg Lie 代数 $G B=B[-1]$。以 $ta$ 表示 $a$ 在其中的像，$|ta|=|a|+1$，取

$$
d(ta)=-tQa,\qquad [ta,tb]=t\{a,b\}.
$$

二阶性和 $Q^2=0$ 分别给出括号的双导子性质、Jacobi 恒等式与微分的相容性。例如三重交换子 $[[[Q,L_a],L_b],L_c]=0$，其中 $L$ 为左乘。把 $[Q,Q]=0$ 与左右乘法作分次交换并代入这个三重交换子恒等式，便得到上述关系。这也是通常的 BV 生成括号定理。

反过来，对 dg Lie 代数 $\mathfrak g$，取

$$
F\mathfrak g=\operatorname{Sym}(\mathfrak g[1]).
$$

记 $sx\in\mathfrak g[1]$。给它唯一的消灭单位的二阶微分，使得

$$
\begin{aligned}
D(sx)&=-s(dx),\\
D(sx\odot sy)-D(sx)\odot sy-(-1)^{|sx|}sx\odot D(sy)
&=(-1)^{|x|-1}s[x,y].
\end{aligned}
$$

在高次对称幂上，对所有单槽及无序槽对求和，带 Koszul 符号。平方中的单槽项由 $d^2=0$ 消失，二槽项由 $d$ 的导子性质消失，三槽项由 Jacobi 消失，独立作用在不交槽上的项两两抵消。所以 $F\mathfrak g$ 是严格 BV 代数。

这个构造有两个描述。

1. $F$ 左伴随于 $G$。一个保持乘法的映射 $F\mathfrak g\to B$ 由生成元上的值决定。与微分在一次、二次单项式上相容，恰好要求对应的 $\mathfrak g\to GB$ 保持微分与 Lie 括号。二阶性把相容性推广到所有乘积。
2. 忘掉乘法后，$F\mathfrak g$ 是 Chevalley–Eilenberg 链，因而
   $$
   F\mathfrak g\simeq
   k\otimes_{U\mathfrak g}^{\mathbb L} k
   \simeq\mathbb{HH}_k(U\mathfrak g;k_\epsilon).
   $$
   $U\mathfrak g$ 是普通 dg 包络代数，$k_\epsilon$ 的两侧作用都是增广。右端正规化 Hochschild 链的两个端面就是两边的增广作用。第一个等价用 CE 自由消解；按包络阶数加 CE 长度过滤，其伴随分次是对称代数的 Koszul 消解。特征零下正总次数用 Euler 收缩，消解按有限长度逐步过滤。不同 CE 符号约定可由逐长度变号统一。

关于这个伴随和 CE 描述，参见 [Gwilliam–Haugseng，引理 2.4.4、命题 2.5.2](https://arxiv.org/pdf/1608.01290) 和 [Lurie，DAG X §2.2](https://www.math.ias.edu/~lurie/papers/DAG-X.pdf)。这里使用严格模型，证明只比较底层复形。

对 $B$ 令 $C=FG$。在底层分次向量空间中 $CB=\operatorname{Sym}(B)$。用 $[a]$ 表示一个独立插入槽，$\odot$ 表示保留槽的乘法。存在两条自然链映射

$$
B\xrightarrow{\ \sigma\ }CB\xrightarrow{\ \epsilon\ }B,\qquad
\sigma(a)=[a],\qquad
\epsilon([a_1]\odot\cdots\odot[a_n])=a_1\cdots a_n.
$$

$\epsilon$ 把空乘积送到 $1_B$。它是链映射的关键是

$$
D([a]\odot[b])=[Qa]\odot[b]+(-1)^{|a|}[a]\odot[Qb]
+(-1)^{|a|}[\{a,b\}].
$$

右边经 $\epsilon$ 恰好成为 $Q(ab)$，缺掉最后一项就会失败。多槽情形由同一二阶公式得到。特别地 $\epsilon\sigma=1$。

**第一层结论。** 每个严格 BV 代数上的链级线性取值 $I$ 已经具有自然分解 $I=(I\epsilon)\sigma$，中间经过带增广系数的 Hochschild 链的 CE 模型。它对所有目标成立，但经过这个较大对象的分解未必唯一。举例取 $B=k,Q=0$。此时 $CB=k[w]$，$w=[1_B]$，而 $\epsilon$ 是在 $w=1$ 求值。$w-1$ 是多出来的非零类。

### 2.2. 加回同一点乘积和所有相容同伦

使用伴随给出的余单子 $C=FG$。余单位是刚才的 $\epsilon$，余乘 $\delta:C\to C^2$ 把每个生成元 $[a]$ 送到 $[[a]]$ 并按独立槽的乘法延拓。定义增广单纯复形

$$
P_n(B)=C^{n+1}B,\qquad
d_i=C^i\epsilon C^{n-i},\qquad
s_i=C^i\delta C^{n-i},\qquad 0\le i\le n .
$$

各层有独立的带系数 Hochschild 描述

$$
P_n(B)\simeq
\mathbb{HH}_k\left(U\big((GF)^nGB\big);k_\epsilon\right).
$$

**面映射的选择很重要。** 在 $P_1$ 中，元素 $[[a]\odot[b]]$ 的两个面分别为 $[a]\odot[b]$ 和 $[ab]$。对 $[1_{CB}]$ 的两个面则是 $1_{CB}$ 和 $[1_B]$。因此单纯方向同时施加乘法和单位关系。更高层记录不同合并顺序的相容性。这里在指定 CE 模型上定义整张图，不能只知道逐层 Hochschild 同调群就自行推断各面。尤其最外面的合并一般不由一个普通结合代数同态诱导。

**定理 A。** 对每个上述严格 BV 代数，自然增广是等价

$$
\boxed{
\left| [n]\longmapsto C^{n+1}B\right|
\xrightarrow{\ \sim\ }(B,Q).
}
$$

因此对所有目标复形 $R$，

$$
\operatorname{Map}((B,Q),R)\simeq
\operatorname*{Tot}_{[n]\in\Delta}
\operatorname{Map}(P_n(B),R).
$$

**证明。** 忘掉乘法，把 $P_{-1}=B$ 也计入。定义额外退化 $h_n:P_n\to P_{n+1}$，$h_n(x)=[x]$，$n\ge-1$。它是内部微分的链映射，且

$$
d_0h_n=1,\qquad d_{i+1}h_n=h_{n-1}d_i .
$$

第一式是单槽乘法，第二式是把一次合并移入外层单槽。对退化也有相应的交换式。故单纯交错边界 $\partial$ 满足 $\partial h+h\partial=1$ 于增广复形。用总微分 $\partial+(-1)^n Q_{\rm int}$ 时，额外退化与内部项反对易。采用直和总化的几何实现，不需要无界双复形的谱序列收敛。增广锥可缩，得第一式。第二式由映射出余极限得到。证毕。

这个定理覆盖任意分次和鬼场，但使用了完整的 $B,Q$ 及其乘法。它是一种自然的 Hochschild 消解，不能据此宣称纯粹由边界算子就能重建任意 BV 场内容。下文第 4、5 节在一个连续模型中独立给出边界算子并做比较。

### 2.3. 局域图、推前与完成

若 $\mathcal I$ 上的图由严格 BV 态射组成，上述消解逐点自然，故

$$
\operatorname*{colim}_{i\in\mathcal I}|P_\bullet(B_i)|
\simeq\operatorname*{colim}_{i\in\mathcal I}(B_i,Q_i).
$$

一般 BV 推前只保微分。已经有链映射 $f:B\to B'$ 时，可经增广等价在导出范畴中传输。代表式为 $\sigma_{B'} f\epsilon_B$，其中在实现层 $\sigma$ 取单纯零层的单槽，$\epsilon$ 是总增广。复合严格消去中间 $\epsilon\sigma$，单位由收缩给出同伦。在无穷范畴中可沿对象等价传输整张已给定的相干图。这只重现已知推前，不能代替从局域边界数据独立构造推前。

对 $\hbar$ 进对象，可先对每个 $B/\hbar^j$ 作兼容的 $k$ 线性消解，再对实现后的增广取导出逆极限。每层等价故极限等价。这样定义的完成有特定顺序，不涉及将任意乘积总化与实现交换。若要求相对 $k[[\hbar]]$ 的 Hochschild 模型，还需相对平坦性或导出消解。下面的 Banach 完成是另一种构造。

## 3. 何时可以用一个独立的算子代数

### 3.1. 无须反复合并的情形

取 $O=B^0$、$L=B^{-1}$，假设 $Q|_O=0$，$L$ 在 $O$ 上投射。约定

$$
[X,Y]=-\{X,Y\},\qquad \rho(X)f=-\{X,f\}.
$$

则 $L$ 是 Lie–Rinehart 代数，即带锚 $\rho:L\to\operatorname{Der}_k(O)$ 的 $O$-模，满足 $[X,fY]=f[X,Y]+\rho(X)(f)Y$。这些等式来自 BV 括号的 Jacobi 和 Leibniz 性质。令 $U=U_O(L)$。取左模 $O$，令 $X$ 作用为 $\rho(X)$，取右模 $O_Q$，令 $f\cdot X=-Q(fX)$。

右模相容性由 $Q(fX)=fQX+\rho(X)f$ 得到。对下面的恒等式再作用一次 $Q$，即可检验平坦性。

$$
Q(fXY)=Q(fX)Y-Q(fY)X+f[X,Y].
$$

所得等式为 $(f\cdot X)\cdot Y-(f\cdot Y)\cdot X=f\cdot[X,Y]$。

**定理 B。** 若普通乘法给出分次代数同构 $\Lambda_O L\cong B$，则有

$$
\boxed{
\mathbb{HH}_k(U;O\otimes_k O_Q)
\simeq O_Q\otimes_U^{\mathbb L} O
\simeq (B,Q).
}
$$

**证明。** 第一个等价通过循环置换把长度 $n$ 的 Hochschild 链改写成 $O_Q\otimes U^{\otimes n}\otimes O$。第二个用左 Spencer 消解 $U\otimes_O\Lambda^p L$。按微分算子阶数加 $p$ 过滤，PBW 给出 $\operatorname{Sym}_O L$ 上的 Koszul 消解。由投射性，各项左 $U$-投射。取通常 CE 边界的整体负号，张量 $O_Q$ 后，微分为

$$
\begin{aligned}
d(f X_1\wedge\cdots\wedge X_p)
={}&\sum_i(-1)^{i-1}Q(fX_i)\,X_{\widehat i}\\
&+\sum_{i<j}(-1)^{i+j+1}f[X_i,X_j]\wedge X_{\widehat i\widehat j}.
\end{aligned}
$$

省略指标后的其余因子按原顺序外乘。二阶公式表明这恰好是 $B$ 中的 $Q$。这一步是 [Huebschmann 定理 1、2](https://arxiv.org/pdf/dg-ga/9704005) 的上链符号版本。证毕。

若乘法映射 $\mu:\Lambda_O L\to B$ 不一定是同构，它仍为链映射。此时该比较对所有目标成立的充要条件是 $\operatorname{cofib}(\mu)\simeq0$。这个检验把缺失的高阶生成元暴露出来。

### 3.2. 一个鬼场足以使截断失效

取奇辛坐标 $b,c$，置 $|b|=-2, |c|=1$，令

$$
B=k[b]\otimes\Lambda(c),\qquad Q=\partial_b\partial_c .
$$

$Q(cb^n)=n b^{n-1}$，故 $H^1(B)=k c$，其他上同调为零。若仅读 $O=k$ 和 $L=k\,cb$，则 $Q(cb)=1$，第 3.1 节所得两项复形为 $k\xrightarrow{1}k$，已经可缩。这个普通度数截断漏掉了全部物理复形的非零上同调。

这里可直接修复。取 $A=\Lambda(\tau)$，$|\tau|=-1$，右模 $k$ 取增广，左模 $\Lambda(c)$ 让 $\tau$ 作用为 $\partial_c$。右半自由消解为 $k[b]\otimes A$、$db=\tau$，由 $d(b^n)=n b^{n-1}\tau$ 验证正合性。与左模张量后得到原来的 $Q$。因此完整的带分次方向代数给出

$$
\mathbb{HH}_k(A;\Lambda(c)\otimes k_\epsilon)\simeq (B,Q).
$$

障碍在于选取的方向过少，不在于 Hochschild 链无法处理鬼场。

## 4. 从连续圆柱的真实切口直接构造比较

此处不采用第 2 节把整个 BV 代数放入 Lie 代数的做法。切口代数只从已重构的边界 Hilbert 空间及允许的线性操作取得。Hochschild 链在每一长度取 Banach 投影张量积 $\widehat\otimes_\pi$，全部总复形按上链非正分次。等价取 Banach 复形按严格拟同构局部化的意义。以下将实际证明核与像相等且像闭合。没有假设一般的投影张量积保正合。

### 4.1. 物理一侧

固定 $\beta>0$，令 $X=S^1_\beta\times S^1_L$。取前篇圆上 $P(\phi)_2$ 实标量模型，$m>0$，下有界实多项式，空间圆上的自由高斯测度 $\nu$ 和同一个 Wick 减除，取 $\hbar=1$。设

$$
\mathcal H=L^2(\nu),\qquad H=H_0+V,\qquad
B=H-\inf\sigma(H),\qquad
Z_\beta=\operatorname{Tr}e^{-\beta B}>0.
$$

这里 $B$ 表示归一化 Hamiltonian。自由热迹 $Z_\beta^0=\operatorname{Tr} e^{-\beta H_0}$。解析输入见 [Gérard–Jäkel §5.2](https://arxiv.org/pdf/math-ph/0403048)；一般曲面的缝合可参照 [Lin，推论 6.7、6.8](https://arxiv.org/pdf/2403.12804)。

为使比较自足，列出所用 BV 模型及其收缩。周期路径自由律为 $\gamma_{\rm per}$。记 $I=\int(V-\inf\sigma(H))\,dt$，$W=e^{-I}$。周期密度复形 $\mathcal C_{\rm per}$ 先在每一反场次数上取范数 $\|WF\|_{L^2(\gamma_{\rm per})}$，再对 $Q=W^{-1}(-d^*)W$ 取闭算子的图域及图范数。$d$ 是高斯外微分。微分不作用于不含反场的函数；内部单反场给出 $\partial_hF-(Y_h+\partial_h I)F$，有标准接触项。取值

$$
\mathcal I(F)=Z_\beta^0\,\mathbb E_{\gamma_{\rm per}}(W F^{(0)})
$$

是链映射。物理线性取值的表示对象先独立取为 $\mathcal C_{\rm per}$。这里允许任意目标复形及指定密度拓扑下的导出线性取值。

对宽度 $\ell>0$ 的开段，内部反场方向改为时间端点迹为零的 Cameron–Martin 方向。令 $p^0_\ell$ 为自由两端联合律相对 $\nu^2$ 的密度，$\gamma_\ell$ 为自由平稳路径律，$W_\ell$ 为区段作用权重。取范数 $\|\sqrt{p_\ell^0} W_\ell F\|_{L^2(\gamma_\ell)}$ 与相同的图域约定，得 $\mathcal C_\ell$。定义

$$
\Pi_\ell(F)=p_\ell^0\,
\mathbb E_0[W_\ell F^{(0)}\mid X_0,X_\ell].
$$

每一频率的端点为标准化相关高斯对，相关系数 $r_j=e^{-\ell\sqrt{m^2+(2\pi j/L)^2}}$。$\sum_j r_j^2<\infty$，$\sup_j r_j<1$。单模密度的 $a$ 次矩为 $(1-r^2)^{-(a-1)/2}(1-(a-1)^2r^2)^{-1/2}$，当 $(a-1)r<1$ 有限。乘积密度鞅因而在某个 $L^{2+\epsilon}(\nu^2)$ 中有界，且对数各模的均值绝对值和方差可求和，故极限 $p_\ell^0>0$ 几乎处处。FKN 权重的所有有限矩由 Wick 势负指数估计和 Jensen 不等式得到。周期律的单时刻边缘相对 $\nu$ 有密度 $p_\beta^0(x,x)/Z_\beta^0$。单模归一化后是方差 $(1+r_j)/(1-r_j)$ 的高斯相对标准高斯的密度，这里 $r_j$ 用 $\ell=\beta$。取 $1<a<(1+r_0)/(2r_0)$，单模密度的 $a$ 次矩有限且在 $r_j\to0$ 时为 $1+O(r_j^2)$，乘积密度属 $L^a$。所以同一负指数估计经 Hölder 也适用于周期律。上文所需光滑插入可取有界光滑柱函数和涂抹多项式，配上有限个紧支内部反场方向。上述估计与高斯矩保证它们在图域中。

**自由收缩。** 分解成端点与独立高斯桥后，乘以 $p^0_\ell W_\ell$ 把复形等距送到 $\nu^2$ 与自由桥的乘积模型上。其逆在可测密度意义下取商。令 $N$ 为内部混沌次数，$r$ 为反场数，则 $d(-d^*)+(-d^*)d=-(N+r)$。在 $N+r>0$ 上取 $h_0=-d/(N+r)$，其余取零，得到有界收缩。先在有限总阶验证，再按图范数取极限；$Qh+hQ=1-i\Pi$ 保证 $h$ 保持图域。关于高斯 Hodge 分解见 [Yang，式 (1) 及定理 2.1](https://arxiv.org/pdf/1111.1295)。因而

$$
\begin{gathered}
\mathcal C_\ell\ \underset{i_\ell}{\overset{\Pi_\ell}{\rightleftarrows}}\
\mathfrak S_2(\mathcal H)[0],\qquad
i_\ell(K)=K/(p^0_\ell W_\ell),\\
\Pi_\ell i_\ell=1,\qquad
Qh_\ell+h_\ell Q=1-i_\ell\Pi_\ell,\qquad
h_\ell i_\ell=\Pi_\ell h_\ell=0 .
\end{gathered}
$$

周期情形用全部方向，得到 $\mathcal I:\mathcal C_{\rm per}\simeq\mathbb C[0]$。可取截面 $j(1)=1/Z_\beta$。若原同伦配合另一个截面 $j_0$，右乘 $1-j\mathcal I$ 就得到配合 $j$ 的同伦。

**物理检验。** $\Pi_\ell(1)=e^{-\ell B}$。按路径顺序切成 $n\ge2$ 段，令 $X_i=\Pi_{\ell_i}(F_i)$。下文核的两个变量按（终点，起点）排列，算子从右向左复合。若采用前篇的（起点，终点）记法，须同时转置各核并反转书写顺序，闭合迹相同。对光滑插入，周期积分满足

$$
\mathcal I(F_1\#_{\rm per}\cdots\#_{\rm per}F_n)
=\operatorname{Tr}(X_n\cdots X_1).
$$

原因是周期自由端点的联合律为 $(Z_\beta^0)^{-1}\prod_i p^0_{\ell_i}(x_{i+1},x_i)\prod_i d\nu(x_i)$，条件桥独立，$x_{n+1}=x_1$。将每段权重和插入先对桥积分，概率归一化与 $\mathcal I$ 的常数抵消。正外次项按零延拓、外积和 Koszul 符号拼接，两边取零反场分量。内部方向不作用于其他段，故在共同光滑域上几何拼接是链映射。这里始终保留至少两段，避免对任意 Hilbert–Schmidt 核取对角迹。

### 4.2. 从切口定义另一侧

对一个至少两段的循环分割 $\mathcal P$，在每个切口 $i$ 放非零可分 Hilbert 空间 $\mathcal H_i$，在每个区段放

$$
M_i=\mathfrak S_2(\mathcal H_i,\mathcal H_{i+1}),\qquad
\mathcal H_{n+1}=\mathcal H_1 .
$$

实际圆柱中各 $\mathcal H_i=\mathcal H$。先取允许的切口代数 $\mathcal K_i=\mathcal K(\mathcal H_i)$，带算子范数，作外幺化 $A_i=\mathcal K_i^+$。左右作用是算子复合。第 5.3 节说明怎样包括有界时间零插入。在物理例子中，紧算子闭包有具体来由。两端的指数源产生 $\chi_f(x)\Pi_\ell(1)(x,y)\chi_g(y)$，且空插入核由严格正的条件积分得到，几乎处处非零。若一个 Hilbert–Schmidt 核与全部这些核正交，则二者相乘（第一项取共轭）给出的有限复测度有零柱 Fourier 变换，故该核为零。于是这些核的线性包在 $\mathfrak S_2$ 稠密，在算子范数下闭包是紧算子。将这种闭包允许为切口操作是这里明定的测试类别。

每个切口放置任意长度的边界算子串。对多重长度 $(p_i)$，相应项是

$$
\left(\widehat\bigotimes_{\pi,i} M_i\right)
\widehat\otimes_\pi
\left(\widehat\bigotimes_{\pi,i}\mathcal K_i^{\widehat\otimes_\pi p_i}\right)
$$

放在次数 $-\sum_i p_i$。沿每个方向的面是相邻乘法及把最外算子移到两侧模块，取交错和。各方向加总时带通常符号。令总复形为 $D_{\mathcal P}$。这就是每个切口上的正规化双边 bar。对合成代数与系数

$$
A=\widehat\bigotimes_{\pi,i} A_i,\qquad
M=\widehat\bigotimes_{\pi,i} M_i,\qquad
a\cdot X\cdot b=\bigotimes_i (a_{i+1}X_i b_i)
$$

（最后一式写在简单张量上），有

$$
D_{\mathcal P}\simeq \widehat{\mathbb{HH}}_\pi(A;M).
$$

事实上，多单纯对象的对角就是未正规化 Hochschild 对象。再用 Eilenberg–Zilber 和正规化。标准 shuffle、Alexander–Whitney 及其同伦在每个次数均为有限个有界面的复合之和，故适用于这里的完成。[Weibel §8.5](https://math.mit.edu/~hrm/palestine/weibel/08-simplicial_methods_in_homological_algebra.pdf) 给出所用的单纯同伦等价。

若保留区段的 BV 链，用 $\mathcal C_{\ell_i}$ 代替 $M_i$。这时还可以给出在端点上直接作用的模型。记 $U_\ell$ 为先减去条件均值以分离自由桥、再乘 $p_\ell^0 W_\ell$ 的等距变换。其像为

$$
\mathfrak S_2(\mathcal H)\widehat\otimes_2\mathcal G_D ,
\qquad
U_\ell Q_\ell U_\ell^{-1}=1\otimes(-d_D^*).
$$

这里 $\mathcal G_D$ 是内部自由桥的高斯图复形，$\widehat\otimes_2$ 为 Hilbert 张量积。图范数分解可在端点正交基上逐分量验证。对有界端点算子 $a,b$，在此表示中取 $(K\otimes v)\mapsto aKb\otimes v$，再用 $U_\ell^{-1}$ 送回。这样定义的左右作用有界、结合、彼此交换且保持微分。若 $a,b$ 是时间零的有界乘法算子，就恰好是原路径上终点和起点的逐点乘法，因为它们与分离自由桥和密度乘法交换。

$\Pi_\ell,i_\ell,h_\ell$ 只在自由桥因子上取期望、嵌入常数或作收缩，故均为双模映射。于是有限个显式收缩可逐个投影张量并与所有 bar 面交换，总复形收缩到 $D_{\mathcal P}$。这里固定了密度表示中的端点作用，未推断任意原生的 BFV 作用都自动与它相同。

## 5. 连续多切口 Hochschild 比较的证明

**定理 C。** 对第 4 节的任意有限分割 $\mathcal P$，$n\ge2$，有严格拟同构

$$
\boxed{
\widehat{\mathbb{HH}}_\pi(A;M)
\ \simeq\ D_{\mathcal P}
\xrightarrow{\ \tau_{\mathcal P}\ }
\mathbb C[0]
\xleftarrow{\ \mathcal I\ }
\mathcal C_{\rm per}.
}
$$

$\tau_{\mathcal P}$ 在长度零取 $\operatorname{Tr}(X_n\cdots X_1)$，在正长度取零。等价与切口细分相容，并且在几何插入上重现实际闭合至链同伦。作为线性取值的表示对象，两个端点对所有允许目标给出等价映射空间。

### 5.1. 长度零及更高长度

在第 4.2 节的对角正规化模型上计算。记 $\bar A=\ker(A\to\mathbb C)$，$C_q=M\widehat\otimes_\pi\bar A^{\widehat\otimes_\pi q}$。$\tau$ 有界，因为

$$
|\operatorname{Tr}(X_n\cdots X_1)|
\le \|X_n\cdots X_1\|_1\le\prod_{i=1}^n\|X_i\|_2 .
$$

最初两个 Hilbert–Schmidt 因子相乘给迹类，其余因子的算子范数不超过 Hilbert–Schmidt 范数。循环性给 $\tau(ma)=\tau(am)$，所以 $\tau b=0$。沿每个切口取单位向量 $e_i$，令 $X_i=|e_{i+1}\rangle\langle e_i|$，即得 $\tau=1$。所用算子理想性质可见 [Bell，定理 18、23](https://jordanbell.info/LaTeX/mathematics/traceclass/traceclass.pdf)。

下面要证明全部增广核正合。每个 $\mathcal H_i$ 选递增有限秩正交投影 $P_{i,j}\to1$ 强收敛，秩 $d_{i,j}\ge1$。在有限角上取独立 Haar 酉矩阵 $u_i$，向正交补按零延拓。令

$$
u=\bigotimes_i u_i,\qquad
P_j=\bigotimes_i P_{i,j},\qquad
D_j=\int u\otimes u^*\,du=\sum_\alpha x_\alpha\otimes y_\alpha.
$$

这是有限维张量，$x_\alpha,y_\alpha\in\bar A$。它满足

$$
\|D_j\|_\pi\le1,\qquad
\sum_\alpha x_\alpha y_\alpha=P_j,\qquad
\|(a\otimes1)D_j-D_j(1\otimes a)\|_\pi\longrightarrow0.
$$

前两式来自 Haar 平均。第三式在每个有限角里由酉不变性严格成立，形式单位也满足。先对各槽均为有限角矩阵或单位的简单张量用此结论，再由稠密性和统一范数界推广到任意 $a\in A$。

定义 $s_j:C_q\to C_{q+1}$ 为

$$
s_j(m|a_1|\cdots|a_q)=
\sum_\alpha m x_\alpha|y_\alpha|a_1|\cdots|a_q.
$$

$\|s_j\|\le1$。当 $q\ge1$ 时，展开 $b s_j+s_j b$，首项是 $mP_j|a_1|\cdots|a_q$，其次是

$$
\sum_\alpha
(m a_1 x_\alpha|y_\alpha-mx_\alpha|y_\alpha a_1)
|a_2|\cdots|a_q .
$$

其余项包括循环末面逐项抵消。首项趋向原链，因为 $X_iP_{i,j}\to X_i$ 在 Hilbert–Schmidt 范数下成立。第二项由近中心性趋零。统一有界性把结论从简单张量推广到所有完成链。

在 $q=0$ 时，

$$
b s_j(m)=mP_j-\Phi_j(m),\qquad
\Phi_j(m)=\int u^*\cdot m\cdot u\,du .
$$

写 $P_j m P_j$ 表示双模作用。每个接口只遇到一个 $u_i$ 与一个 $u_i^*$，由一阶矩阵元正交关系得

$$
\Phi_j(m)=\tau(P_jmP_j)\,E_j,\qquad
E_j=\frac{1}{\prod_i d_{i,j}}
\sum_{a_1,\ldots,a_n}\bigotimes_i
|e_{i+1,a_{i+1}}\rangle\langle e_{i,a_i}| .
$$

指标按圆周读取，$e_{i,a_i}$ 是相应有限角的正交基。具体地，$\int\bar u_{ab}u_{cd}\,du=\delta_{ac}\delta_{bd}/d$ 把相邻两个核的内部指标收缩成矩阵乘法，把外部指标连成 $E_j$。每个简单项投影范数为一，故 $\|E_j\|_\pi\le1$，且 $\tau(E_j)=1$。于是对 $m\in\ker\tau$ 有 $b s_j(m)\to m$。

**不能停在逼近。** 对任意增广闭链 $z_0$，上面的收敛给出某个 $j_0$ 使

$$
z_1=z_0-b s_{j_0}z_0,\qquad
\|z_1\|\le\tfrac12\|z_0\|.
$$

$z_1$ 仍为闭链。递归选取 $j_r$，有 $w=\sum_{r\ge0}s_{j_r}z_r$ 绝对收敛，$\|w\|\le2\|z_0\|$，且 $bw=z_0$。因此所有正长度同调消失，长度零恰为 $\mathbb C$。像等于闭核，故是 Banach 意义的严格正合。这里的选择依赖于 $z_r$，证明不宣称得到了有界线性收缩。

### 5.2. 几何相容性及全部有限细分

在多重 bar 模型中删去一个切口。若该方向的 bar 长度为正，映射为零；长度零时把两侧核按顺序复合，并保留其他所有槽。它有界，因为 $\|XY\|_2\le\|X\|_2\|Y\|_2$。删除方向的长度一边界给出 $(Xa)Y-X(aY)=0$，其余方向由结合性相容。这些链映射满足删切口的复合关系。对图复形用 $i(\Pi X\,\Pi Y)$ 实现同一复合。

只保留合并后仍有至少两段的分割。所有增广 $\tau_{\mathcal P}$ 与合并严格交换。故此图自然等价于常值 $\mathbb C[0]$。令 $\mathcal R_\beta$ 为固定参数化圆上至少有两个切口的有限切口集合构成的偏序范畴，箭头从细分指向粗分。任意有限批都有共同细分（取并集），所以其神经可缩。因此对任意目标 $R$，

$$
\boxed{
\operatorname{Map}(\mathcal C_{\rm per},R)
\simeq
\lim_{\mathcal P\in\mathcal R_\beta^{op}}\operatorname{Map}(D_{\mathcal P},R).
}
$$

右侧含全部合并相容同伦。等价地，可在允许导出余极限的环境中写成

$$
\widehat{\mathbb{HH}}_{\rm loc}(\beta)
:=\operatorname*{colim}_{\mathcal P\in\mathcal R_\beta}D_{\mathcal P}
\xrightarrow{\ \sim\ }\mathcal C_{\rm per}
=:\mathbb U_{\rm BV}(\beta).
$$

比较由各层的 $j\tau_{\mathcal P}$ 诱导。即使不假设任意 Banach 图都有余极限，本图的这一余极限也存在，因为上式之前的映射空间等价已验证它的泛性质。比较只针对固定参数化圆，尚未对整个圆周旋转群取同伦商。

还须核对这条等价给出的是几何缝合。令 $m$ 为在共同光滑定义域上的周期拼接，$h_{\rm per}$ 取第 4 节的周期收缩。由第 4.1 节的桥积分公式，

$$
\mathcal I m=\tau_{\mathcal P}\big(\otimes_i\Pi_{\ell_i}\big)
$$

在长度零输入成立。因此

$$
m-j\,\tau_{\mathcal P}(\otimes_i\Pi_{\ell_i})
=Q_{\rm per}h_{\rm per}m+h_{\rm per}m\,d_\otimes .
$$

这给出实际光滑拼接和比较所选代表之间的链同伦。多分割的取值相容性来自增广的严格交换。没有假定几何上逐点相乘的操作在整个裸 $L^2$ 张量积上有界。

### 5.3. 包含全部有界时间零乘法算子

可把第 4.2 节各切口的 $\mathcal K$ 扩大为任意含 $\mathcal K$ 的算子范数闭子代数 $\mathcal A\subseteq\mathcal B(\mathcal H)$，包括由紧算子和全部有界时间零乘子生成的代数。仍用外幺化和正规化 bar。下面给出保持定理 C 的理由。

固定一个切口，两边相邻模块记作右模 $N$ 和左模 $L$，均为相应的 Hilbert–Schmidt 空间。写 $\mathrm{Bar}(N,A,L)$ 时，中间槽为 $A$，即外幺化的增广理想。考虑第一象限双复形

$$
N\widehat\otimes_\pi\mathcal K^{\widehat\otimes_\pi p}
\widehat\otimes_\pi\mathcal K
\widehat\otimes_\pi\mathcal A^{\widehat\otimes_\pi q}
\widehat\otimes_\pi L.
$$

中间单独的 $\mathcal K$ 用作 $(\mathcal K,\mathcal A)$ 双模。先沿 $p$ 方向，$\mathrm{Bar}(N,\mathcal K,\mathcal K)\to N$ 是严格拟同构。在最右边添 $P_j$ 并乘 $(-1)^{p+1}$ 就给出近收缩，剩余项只是最末因子右乘 $P_j$，增广层则为 $nP_j$。先沿 $q$ 方向，$\mathrm{Bar}(\mathcal K,\mathcal A,L)\to L$ 也是严格拟同构。在最左边添 $P_j$，把原 $\mathcal K$ 因子看成 $\mathcal A$ 的第一个槽，剩余项为 $P_jk$，增广层为 $P_jl$。所有这些项在各自范数下收敛。

近收缩统一有界，故即使再投影张量任意固定 Banach 系数，也可先在简单张量上验证收敛，再作第 5.1 节的余量折半，严格正合仍成立。因各总次数只有有限项，双复形的两个增广都给出拟同构，分别落到 $\mathrm{Bar}(N,\mathcal A,L)$ 和 $\mathrm{Bar}(N,\mathcal K,L)$。对 $\mathcal A=\mathcal K$ 的同一图应用自然包含，得两种 bar 的直接包含也是拟同构。逐个切口替换即可。这样不需要一般 Banach 模的平坦性假设。

### 5.4. 为什么单段裸 Hilbert–Schmidt 链不行

若直接在 $\mathfrak S_2(\mathcal H)$ 上要求连续循环迹，而 $\mathcal H$ 无限维，则这样的标量迹只有零。矩阵单位满足 $E_{ii}-E_{jj}=[E_{ij},E_{ji}]$，所以任意循环迹在所有 $E_{ii}$ 上取同一个值。可

$$
\left\|\frac1N\sum_{i=1}^N E_{ii}\right\|_2=N^{-1/2}\longrightarrow0 .
$$

由连续性这个共同值只能为零。非对角矩阵单位本身是交换子，再由有限秩稠密得到结论。两段正宽的物理实现避开了这个问题，因为两个 Hilbert–Schmidt 核的乘积属于迹类。

## 6. 从带标记的局域比较到全局万有性

### 6.1. 局部常值的独立几何定理

还有一种无需热核假设的实现。把量子可观测量沿 $\Sigma\times S^1\to S^1$ 推前。假设在有向弧上给出带相干平凡化的局部常值、可乘的盘代数，值于张量积分别保余极限的稳定对称幺半范畴。单弧的值为 $E_1$ 代数 $A$。只用有限不交弧上的插入、细化与融合定义线性相容取值。这个取值问题由下式左端的几何余极限表示。

$$
\operatorname*{colim}_{U\in\mathrm{Disk}^{\rm or}_1/S^1}
\mathrm{Obs}(U)
\simeq\int_{S^1} A
\simeq A\otimes^{\mathbb L}_{A\otimes A^{op}} A
\simeq \mathbb{HH}(A).
$$

第二个等价由沿两条领圈切开圆得到。交叠处一条领圈的方向反转，给出 $A^{op}$。这是 [Ayala–Francis，引理 3.18、定理 3.19](https://arxiv.org/pdf/1206.5522) 的直接应用。若另有独立定义的全局 BV 复形，几何增强到全局复形还需满足此圆上的盘下降。正宽热核传播不能无依据地认作局部常值模型。

### 6.2. 旋转相容性给出的反例

前面保留了一个参数化圆。改变有限分割与要求对整个 $S^1$ 的作用保持相干不变是不同的问题。若 $C=\mathbb{HH}(A)$ 带标准圆周作用，目标 $R$ 带平凡作用，则

$$
\operatorname{Map}_{\operatorname{Fun}(BS^1,D(k))}(C,\operatorname{triv}R)
\simeq\operatorname{Map}_{D(k)}(C_{hS^1},R).
$$

因此表示这种取值的是同伦轨道 $C_{hS^1}$，即循环链。方向反过来的等变态 $k\to C$ 用同伦不动点 $C^{hS^1}$，即负循环链。见 [Hoyois，定理 2.1](https://arxiv.org/pdf/1506.07123) 和 [Brav–Dyckerhoff，§2](https://arxiv.org/pdf/1606.00619)。任意带双模系数的 Hochschild 链还要另给循环结构，不能默认它有这种圆周作用。

取无场理论 $A=k$，则

$$
\mathbb{HH}(k)\simeq k,\qquad
\mathbb{HH}(k)_{hS^1}\simeq C_*(BS^1;k)
\simeq\bigoplus_{j\ge0}k[2j].
$$

两者在上链次数 $-2$ 已经不同。取目标 $k[2]$ 就能在映射的同伦类上区分它们。只看普通标量取值看不出这个反例。

更强地，标准混合复形的循环链模型为 $CC=C[u^{-1}]$，$|u|=2$，微分 $b+uB_{\rm Connes}$，$u$ 乘常数槽为零。于是有短正合列

$$
0\longrightarrow C\xrightarrow{\eta}CC
\xrightarrow{u}CC[2]\longrightarrow0.
$$

这说明若标准比较 $\eta$ 是等价，则 $CC[2]\simeq0$，从而 $CC$ 和 $C$ 都可缩。若仅要求一个给定的链映射 $\lambda:C\to R$ 等变下降，则只需它与连接映射 $CC[1]\to C$ 的复合可零伦。这个条件比所有目标上的表示对象等价弱得多。

### 6.3. 规范选择及比较的充要条件

设已有两张在同一小指标范畴 $\mathcal I$ 上定义的相干图，$F_i$ 为独立局域 BV 对象，$H_i$ 为候选 Hochschild 对象。给定相干比较 $\alpha_i:H_i\to F_i$。由稳定范畴中余极限保持余纤维列，

$$
\boxed{
\operatorname{cofib}\left(\operatorname*{colim} H_i
\longrightarrow\operatorname*{colim} F_i\right)
\simeq
\operatorname*{colim}_{i\in\mathcal I}\operatorname{cofib}(\alpha_i).
}
$$

因此这条全局比较对所有目标产生取值空间等价，当且仅当右边为零。逐点等价足够。逐点同构但没有相容的比较映射，不能应用此定理。若考虑一个形式逆极限，在每个截断层有相容等价便足够。

若 $\mathcal I=BG$，则余极限为同伦轨道。取 $G=\mathbb Z$ 平凡作用在 $k$ 上，得到 $k\oplus k[1]$，仍与单个局部对象不同。此外，把已有插入按群取相干不变，与加入全部非平凡 holonomy 扇区也不同。例如在特征零上 $k_{h(\mathbb Z/2)}\simeq k$，而 $HH_0(k[\mathbb Z/2])\cong k^2$。

## 7. 结论

最初问的等价可以在两种意义下严格实现。

1. 对任意严格 BV 代数，独立插入形成的带系数 Hochschild 对象有一个自然的乘法合并映射。用第 2 节的单纯消解加入所有合并关系后，正好恢复线性 Ward 表示对象。只保留第零层一般过大。
2. 对已建立的连续相互作用圆柱，在指定的边界算子作用和完成下，第 5 节直接从局域切口计算得到同一周期 BV 对象。这里比较的不只是一个配分函数，也包括所有次数的链及对任意允许目标的取值。

第 2.1、3.2、5.4、6.2 节分别说明删掉同点融合关系、截断鬼场、选错解析完成、忽略旋转相容性会怎样破坏具体比较。这些例子没有排除其他带有额外结构的算子代数模型。把该问题推广到规范引力时，仍需从真实 BFV 边界作用构造比较，证明其与几何推前和反常线相容，并检验第 6.3 节的余纤维。

---

[第 3 卷 · BV 积分何时是相对迹](../proofs/03-relative-trace.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从最小边界表示到相互作用标量场的 BV 积分](cylinder-bv.md)
