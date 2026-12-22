# 万有迹与量子场论

### 从圆周上的算符乘积到导出叠上的相容取值

数学物理讲义 · 2026 年 12 月

> 把三个算符沿圆周排列。我们可以从任意一点剪开圆周，依次读出三个算符，最后再把切口粘合。读出的乘积依赖切口的位置。那么，哪些量只依赖原来的圆周？

这是本章的出发点。我们将依次研究三个问题。局部算符放在一起产生什么对象？哪些线性泛函尊重这些算符的关系？知道这些泛函后，还能恢复多少原来的理论？

**阅读准备。** 前两节只需线性代数和链复形。第三节开始使用导出张量积与同伦余极限。第五节讨论导出叠，初读时可令所有背景都是点，直接读第六节的高斯模型。第七、八节分别说明抽象的重构问题与手征场论中的有限计算。

**约定。** $k$ 是特征零域，物理例子可取 $\mathbb C$。用上链分次，$C[a]^i=C^{i+a}$，记 $H_i(C)=H^{-i}(C)$。张量积、映射和极限一律取导出意义，除非正在计算普通代数。$\operatorname{Map}$ 表示映射空间，$\operatorname{RHom}$ 表示映射复形。把映射空间取连通分支，得到通常所说的同伦类。

## 1　剪开一个圆

### 1.1 迹从何而来

设 $A$ 为有单位结合代数。按圆周方向依次排放 $a,b,c\in A$。切口的三种选择给出

$$
abc,\qquad bca,\qquad cab.
$$

设我们要测量的是乘积的一个线性函数 $\tau:A\to V$。要求切口不影响测量，等价于要求

$$
\tau(xy)=\tau(yx)\qquad(x,y\in A).
$$

必要性取两个插入即可。充分性是把任意长的乘积按两个切口分成 $x$ 和 $y$ 两段。

**定义 1.1**　令 $[A,A]$ 为所有交换子 $xy-yx$ 张成的向量子空间。称商映射

$$
q:A\longrightarrow A/[A,A]
$$

为普通结合代数的万有迹。这里取向量空间的商，交换子子空间一般不是双边理想。

**命题 1.2**　对每个向量空间 $V$，预合成 $q$ 给出自然同构

$$
\operatorname{Hom}_k(A/[A,A],V)
\cong \{\tau:A\to V\text{ linear}\mid \tau(xy)=\tau(yx)\}.
$$

**证明。** 右边的每个 $\tau$ 都消灭 $[A,A]$，故可定义 $\bar\tau([a])=\tau(a)$。商映射满射，因而分解唯一。反过来，任何 $\bar\tau q$ 都满足循环性。证毕。

**例 1.3　矩阵代数。** 取 $A=M_r(k)$。矩阵单位满足

$$
E_{ij}=[E_{ii},E_{ij}]\quad(i\ne j),\qquad
E_{ii}-E_{jj}=[E_{ij},E_{ji}].
$$

故商空间至多一维。通常的矩阵迹消灭交换子且在 $E_{11}$ 上取一，故商空间恰为一维。若另要求 $\tau(1)=1$，便得到归一化迹 $\operatorname{Tr}/r$。

**例 1.4　交换代数。** 若 $A=k[x]$，则 $q$ 是恒等映射。此时分别取 $f(0)$、$f(1)$ 都是归一化迹。仅凭循环性无法决定如何对 $x$ 的取值加权。这个困难会在路径积分中再次出现。

### 1.2 为什么需要链复形

商空间告诉我们两个表达式何时相同。继续追问，若有两种方法证明它们相同，这两种证明之间有什么关系？

对普通代数取 Hochschild 链 $C_m(A)=A^{\otimes(m+1)}$，记张量为 $a_0|\cdots|a_m$。最低两阶边界是

$$
\begin{aligned}
b(x|y)&=xy-yx,\\
b(a|b|c)&=ab|c-a|bc+ca|b.
\end{aligned}
$$

这里左边的 $b$ 是边界算子。第二式再取一次边界给出

$$
(abc-cab)-(abc-bca)+(cab-bca)=0.
$$

结合律和切口移动使三组差异抵消。一般的边界由相邻相乘的交错和构成，最后一项将末因子绕过切口与首因子相乘。

**定义 1.5**　将上述链放在上链次数 $-m$，所得对象记为 $\mathbb{HH}(A)$。它有等价描述

$$
\mathbb{HH}(A)\simeq A\otimes^{\mathbb L}_{A^e} A,
\qquad A^e=A\otimes A^{op}.
$$

在两侧使用标准的左右双模结构。用双边 bar 自由消解计算这个导出张量积便得到上述链。特别地

$$
H_0(\mathbb{HH}(A))=A/[A,A].
$$

**算例 1.6　商空间看不见的一条链。** 取 $A=k[x]$。链 $1|x$ 的边界为零。定义 $\phi(a|b)=a\,b'(x)$。莱布尼茨公式给出

$$
\phi b(a|b|c)=ab c'-a(bc)'+ca b'=0.
$$

而 $\phi(1|x)=1$，故 $1|x$ 不可能是边界。已经在最简单的交换代数中，圆周就有普通迹所看不到的一次同调。这也是 Hochschild 链通向微分形式的第一步，$a|b$ 对应 $a\,db$。

### 1.3 切口与旋转

圆周整体还能连续旋转，因而 $\mathbb{HH}(A)$ 带相干 $S^1$ 作用。对带平凡作用的目标 $V$，

$$
\operatorname{Map}_{S^1}(C,V)
\simeq\operatorname{Map}(C_{hS^1},V).
$$

若要由一个平凡作用的源映入 $C$，则出现 $C^{hS^1}$。对 Hochschild 链，前者对应循环链，后者对应负循环链 [4]。在使用“等变迹”一词时，须先说清映射的方向。

## 2　局部算符怎样组成一个场论

### 2.1 从区间到开集

在一维中，两个不相交的小区间放进大区间，可以按先后次序相乘。在高维中，区域还可以绕行、交换或嵌套。我们把这些可能性组织成同一个定义。

**定义 2.1**　固定时空 $M$。预因子化代数 $\mathcal A$ 为每个开集 $U$ 指定一个复形 $\mathcal A(U)$，并为每个有限不交族 $U_i\subset V$ 指定运算

$$
\mu_{U_1,\ldots,U_r;V}:
\bigotimes_i\mathcal A(U_i)\longrightarrow\mathcal A(V).
$$

空族提供单位，单个开集提供包含诱导的映射，多个开集描述分离插入。要求运算与置换和嵌套相容。在无穷范畴里，先在小区域融合再合入大区域，与直接合入大区域之间有指定同伦。这些同伦在更深的嵌套上还要继续相容。

如果开覆盖 $\{U_i\}$ 满足每个有限点集整体落入某个 $U_i$，称它为 Weiss 覆盖。要求覆盖的 Čech 图的同伦余极限恢复 $\mathcal A(U)$，便得到本章使用的因子化下降条件 [6]。本文称满足此条件且对有限不交并强幺半的预因子化代数为乘法性因子化代数。

**为什么普通开覆盖不够？** 在一条线上用左右两个相交开集覆盖整个区间。最左端和最右端各放一个算符，可能没有任何一个覆盖成员同时包含它们。重构这对插入需要能同时容纳这一有限点集的覆盖成员。

### 2.2 一个常被忽略的区别

$\mu$ 的定义要求输入区域分离。把两点拉到一起时，相关函数可能发散。例如二维共形场论的应力张量满足

$$
T(z)T(w)\sim
\frac{c/2}{(z-w)^4}
+\frac{2T(w)}{(z-w)^2}
+\frac{\partial T(w)}{z-w}.
$$

符号 $\sim$ 在此只列奇异部分。要解释同点乘积，还需说明怎样提取正规项、怎样处理支撑在碰撞对角上的贡献。分离插入、OPE 的极点和分布意义的接触项应当分别定义。第六节将看到 BV 微分如何以代数方式记录二阶收缩。

### 2.3 两类几何

若盘之间的包含诱导等价，则称理论局部常值。此时可以只用标架盘嵌入的同伦类型计算全局对象。一般 CFT 还感知复结构、坐标与传播时间。对它可以使用固定几何上的因子化代数，或者在代数曲线上使用手征代数。后面的盘分类定理针对局部常值情形。

## 3　万有迹与 Ward 上同调

### 3.1 从相容方程到泛性质

设 $I_M$ 是允许的插入及其融合关系构成的无穷范畴，$E_M:I_M\to\mathcal C$ 是相干插入图，$\mathcal C$ 是具有小余极限的稳定 $k$ 线性无穷范畴。先取 $\mathcal C=\operatorname{Mod}_k$ 就足够。

若对每个插入 $i$ 给一张取值映射 $\lambda_i:E_M(i)\to V$，对一条融合箭头 $f:i\to j$ 应有

$$
\lambda_i\simeq\lambda_j\circ E_M(f).
$$

所有相容取值的空间是 $\lim_{i\in I_M^{op}}\operatorname{Map}(E_M(i),V)$。这个极限连同伦的相容条件一起计算。

**定义 3.1**　在背景内部定义迹对象及其插入映射

$$
W(M)=\operatorname*{colim}_{i\in I_M}E_M(i),
\qquad \iota_i:E_M(i)\longrightarrow W(M).
$$

本讲义把这族具有下述泛性质的映射称为万有迹。遇到只写对象 $W(M)$ 的地方，默认同时保留规范余极限锥。

**定理 3.2**　对任意 $V$ 有自然等价

$$
\boxed{\operatorname{Map}(W(M),V)
\simeq\lim_{i\in I_M^{op}}\operatorname{Map}(E_M(i),V).}
$$

**证明。** 常值图函子的左伴随是余极限。把伴随等价写在 $E_M$ 和常值图 $V$ 上便得结论。给定右边的一个点，其全部分解方式连同指定的相容同伦组成可缩空间。证毕。

这一步只证明了给定插入图的普遍性。选择哪些算符、哪些融合以及哪些 Ward 约束是场论的输入。例如把一个关系写成微分的边界，与简单地删去一个生成元，可能产生不同的高次同调。

### 3.2 到底是哪一种上同调

**定义 3.3**　本讲义采用名称“Ward 上同调”表示

$$
\mathbb H_{\mathrm{Ward}}(M;V)=
\operatorname{RHom}_{\mathcal C}(W(M),V),
\qquad H^a_{\mathrm{Ward}}=H^a(\mathbb H_{\mathrm{Ward}}).
$$

这是本研究采用的术语。它随插入图和目标改变。圆周例子中 $W=\mathbb{HH}(A)$，于是场论取值由 Hochschild 链的系数对偶描述。一般不能将其与控制代数变形的 $\operatorname{RHom}_{A^e}(A,A)$ 混用。

若 $V=k[0]$，零次闭代表满足 $\lambda D=0$。这正是“全微分项取值为零”的代数形式。取 $H^0$ 再除去链同伦。对嵌入 $L\hookrightarrow M$，定义相对复形为限制映射的纤维

$$
\mathbb H(M,L;V)=\operatorname{fib}
\big(\mathbb H(M;V)\longrightarrow\mathbb H(L;V)\big).
$$

稳定性立即给出相对上同调长正合列。第六节用同一构造判断归一化是否可能。

## 4　局部到整体的缝合定理

### 4.1 因子化同调

记 $\mathcal D_n$ 为有限个标架欧氏盘的不交并及其标架嵌入构成的无穷范畴，包含空并。记 $\mathcal M_n$ 为无边界、第二可数的光滑标架 $n$ 维流形及其标架嵌入构成的无穷范畴。设 $j:\mathcal D_n\hookrightarrow\mathcal M_n$ 为包含。

一套联合盘数据是一个函子 $\rho:\mathcal D_n\to\mathcal V$。定义

$$
\mathbb U_\rho(M)=(\operatorname{Lan}_j\rho)(M)
=\operatorname*{colim}_{D\hookrightarrow M}\rho(D).
$$

指标包含盘的嵌入、进一步嵌入和相容同伦。当 $\rho=A$ 是强对称幺半函子，且目标张量分别保余极限时，通常记为 $\int_M A$，称作因子化同调。它给出了第三节插入图的一种具体选择。

### 4.2 一条缝应当传递什么

设 $M=M_-\cup_C M_+$，两块在领圈 $C=N\times\mathbb R$ 相接。可以在左右之间插入任意多个薄领圈。相邻的两个可以合并，最外面的可以并入端点，还可以加入一个空槽。按这些操作得到双边 bar 构造。

**定理 4.1　联合盘数据的分类。** 取任意具有小余极限的无穷范畴 $\mathcal V$。在 $\mathcal M_n$ 上考虑满足下列条件的函子 $F$。

1. 对有限把手型的标准领圈缝合，含任意有限把手型不交背景，规范增广给出等价
   $$
   \left|[q]\longmapsto
   F(M_-\sqcup C^{\sqcup q}\sqcup M_+)\right|
   \simeq F(M).
   $$
2. 对递增开穷尽 $M=\bigcup M_i$，有 $\operatorname{colim}_i F(M_i)\simeq F(M)$。

则这类函子构成的满子范畴与 $\operatorname{Fun}(\mathcal D_n,\mathcal V)$ 等价，互逆运算是限制和左 Kan 延拓。因而指定全部盘数据后，全局延拓唯一到可缩选择，且相容自然变换也由盘上决定。

**证明。** 先证明左 Kan 延拓满足两条条件。取空间值预层范畴 $\mathcal P(\mathcal D_n)$，用不交并给出 Day 卷积。Yoneda 嵌入 $y$ 是强对称幺半函子 [3]。对盘代数 $y$ 应用 Ayala–Francis 切除定理 [2]，其因子化同调为

$$
Y(M)=\operatorname*{colim}_{D\hookrightarrow M}y(D)
\simeq\operatorname{Emb}^{\rm fr}(-,M)|_{\mathcal D_n}.
$$

第二个等价是预层的 Yoneda 稠密性。$Y$ 将不交并送到卷积，故张量切除的每个 bar 项正是相应联合区域的 $Y$ 值。将 $\rho$ 保余极限地延拓到预层范畴，再作用于此等价，就得到第一条。对有限盘系，标架嵌入空间由有限有序构型空间计算。紧参数族及其同伦落在穷尽的某一级，故第二条也成立。

反过来考察 $\operatorname{Lan}_j j^*F\to F$。在盘系上它已是等价。用把手数列 $(h_n,\ldots,h_1)$ 的字典序归纳，不计零把手。移去最后一个正指标 $a$ 的把手，其内部是一个盘，连接领圈为 $S^{a-1}\times\mathbb R^{n-a+1}$。后者只需低于 $a$ 的把手。每个 bar 项少一个指标 $a$ 的把手，虽可含许多领圈，仍可用归纳假设。实现得到原流形的等价。一般流形用有下界的固有 Morse 函数作有限把手型开穷尽。由第二条完成证明。限制和延拓的单位与余单位均为等价，故得到无穷范畴等价。证毕。

### 4.3 把圆周算回来

在强幺半情形设 $B=\int_C A$，$E_\pm=\int_{M_\pm}A$，切除变为

$$
\int_M A\simeq E_-\otimes_B^{\mathbb L}E_+.
$$

把圆分成两条加厚的半圆，交叠部分是两条小区间。在粘合时一条从左边作用，另一条从右边作用，这给出 $A$ 与 $A^{op}$。于是

$$
\boxed{\int_{S^1}A\simeq A\otimes_{A\otimes A^{op}}^{\mathbb L}A
=\mathbb{HH}(A).}
$$

第一节的交换子关系由这条缝合公式解释了。对一般系数目标取映射复形，bar 的几何实现变成余单纯全化。因此在上同调侧，缝合要求所有层次的匹配条件。

**无穷长时空。** 对可数开穷尽，取值复形满足 $\mathbb H(M;V)\simeq\lim_i\mathbb H(M_i;V)$。由塔的极限是乘积上恒等减移位的纤维，得到

$$
0\to\lim_i^1 H^{a-1}(M_i;V)\to H^a(M;V)
\to\lim_i H^a(M_i;V)\to0.
$$

只对每一级的上同调群取逆极限，有可能漏掉左端的项。

## 5　背景、规范对称性与相对万有迹

### 5.1 为何要引入背景叠

设 $X$ 参数化场的背景，$p:X\to S$ 表示我们最终只想保留的外部参数。记 $\mathcal Q_X=\operatorname{QCoh}(X)$。在 $X$ 上形成的 $W_X(M)$ 仍然记得背景怎样变化。若目标来自 $S$，相容取值的复形为

$$
\mathbb H_{\mathrm{Ward}}(M;V)
=\operatorname{RHom}_X(W_X(M),p^*V).
$$

这个公式决定了推前的方向。通常的全局截面 $p_*$ 使用 $\operatorname{Map}_X(p^*V,W)$，此处我们需要箭头反向的伴随。

**定义 5.1**　称余表示上述映射空间的对象为相对万有迹

$$
\mathbb U_{X/S}(M)=p_!^{\rm pro}W_X(M)
\in\operatorname{Pro}(\mathcal Q_S).
$$

它由以下等价刻画，其中 $V$ 视作常 Pro 对象，

$$
\boxed{
\operatorname{Map}_{\operatorname{Pro}(\mathcal Q_S)}
(\mathbb U_{X/S}(M),V)
\simeq\operatorname{Map}_X(W_X(M),p^*V).
}
$$

**存在性的理由。** 在所选宇宙内使用可呈示的准凝聚复形范畴。拉回 $p^*$ 正合并保余极限，映射出固定 $W$ 的函子可达且保极限。复合可达并保有限极限，依 Pro 范畴的刻画 [1] 得到所求对象。映入所有常目标即可检验等价，故这个推前保小余极限。

**例 5.2　多项式背景。** 取 $X=\operatorname{Spec}k[t]$，$S=*$，$W=\mathcal O_X$。此时要余表示的复形值函子为 $V\mapsto k[t]\otimes V$。令 $P_m=k[t]_{\le m}$。则

$$
\operatorname*{colim}_m\operatorname{RHom}_k(P_m^\vee,V)
\simeq k[t]\otimes V.
$$

故答案是逆系统 $\{P_m^\vee\}_m$。普通可表的映射函子保积，但 $(\prod k)[t]\to\prod k[t]$ 的像中没有 $(1,t,t^2,\ldots)$。这说明一般确需 Pro 对象。

### 5.2 为什么缝合必须保留联合数据

令 $X=B\mathbb Z_2$，$S=*$。在特征零下，推前取群余不变量，平均算子将它与不变量识别。取平方零代数 $A=k\oplus V$，群生成元在二维 $V$ 上作用为负号。于是

$$
A^{\mathbb Z_2}=k,\qquad
(A\otimes A)^{\mathbb Z_2}=k\oplus(V\otimes V).
$$

单盘只剩一个中性方向，双盘出现五个中性方向。两个各自带电的插入可以形成中性组合。若对每个盘独立平均，四个方向会提前丢失。

所以，背景上的盘代数 $A$ 给出的缝合公式是

$$
\mathbb U_{X/S}(M;A)\simeq
\left|[q]\longmapsto
p_!^{\rm pro}(E_-\otimes B^{\otimes q}\otimes E_+)\right|.
$$

理由是先在 $\mathcal Q_X$ 中使用张量切除，再用推前保余极限。定理 4.1 刻意把联合区域放在 $F$ 的括号内，正是为了容纳这个例子。

## 6　BV 积分与配分函数

### 6.1 同点乘积为什么会产生修正

在一个代数型 BV 模型中取带分次交换乘法的复形，令

$$
D=Q+\hbar\Delta,\qquad D^2=0,
$$

其中 $Q$ 为次数一的导子，$\Delta$ 为次数一、消灭单位的二阶算子。选定符号约定

$$
\{f,g\}=(-1)^{|f|}
\big(\Delta(fg)-(\Delta f)g-(-1)^{|f|}f\Delta g\big).
$$

于是

$$
D(fg)=(Df)g+(-1)^{|f|}fDg+
\hbar(-1)^{|f|}\{f,g\}.
$$

即使 $f,g$ 各自闭，它们的同点乘积也可能不闭。这是二阶收缩的代数表现。在局域模型中，若两者支撑分离且收缩核支撑在对角上，最后一项消失。对连续场的奇异核，需要另给正则化、重整化和相容性证明。仅从上式不能推出所有解析接触项。

### 6.2 一次完整的形式积分

取 $R=k[[\hbar]]$，$K=R[x]\otimes\Lambda(\xi)$，$|x|=0$，$|\xi|=-1$，令

$$
D_a(f(x)\xi)=\hbar f'(x)-ax f(x),\qquad D_a(f)=0.
$$

这里 $D_a^2=0$。取 $a=1$，寻找一个 $R$ 线性链映射 $\lambda:K\to R[0]$，约定 $\lambda(1)=1$。对 $x^m\xi$ 应用闭性得到

$$
\lambda(x)=0,\qquad
\lambda(x^{m+1})=\hbar m\,\lambda(x^{m-1})\quad(m\ge1).
$$

逐次计算便有 $\lambda(x^2)=\hbar$，$\lambda(x^4)=3\hbar^2$，$\lambda(x^6)=15\hbar^3$。一般地

$$
\boxed{\lambda(x^{2j})=(2j-1)!!\,\hbar^j,\qquad
\lambda(x^{2j+1})=0.}
$$

取 $(-1)!!=1$。这就是归一化高斯矩的递推。反过来给定这些值，闭性逐个单项式成立。由于 $D_1(f\xi)$ 的最高次项来自 $-xf$，反场项上没有核。递推表明零次余核由 $1$ 生成，$\lambda$ 提供分裂。因而 $R\to K$ 是拟同构。

若改成 $a=0$，则 $D_0(x\xi)=\hbar$。任何闭取值都满足 $\hbar\lambda(1)=0$，在 $R$ 中只能有 $\lambda(1)=0$。两个模型的二阶算子相同，归一化问题却有不同答案。

### 6.3 配分函数处于什么位置

给定闭时空及空插入 $\iota_\varnothing:k\to W(M)$，选定物理取值 $\lambda_M:W(M)\to k$ 后得到

$$
Z(M)=\lambda_M(\iota_\varnothing(1)),\qquad
Z(M;a_1,\ldots,a_r)=
\lambda_M\big(\iota_D(a_1\otimes\cdots\otimes a_r)\big).
$$

当 $Z(M)$ 可逆时，第二式除以第一式得到归一化关联函数。第 6.2 节已经把空插入的值规定为一，因此不能从该递推中再读出未归一化的高斯行列式因子。若存在反常线，答案还可能是线中的元素。

**命题 6.4　归一化障碍。** 设 $i:K_0\to\mathbb U$ 给出指定插入，要求取值在其上等于 $\nu:K_0\to V$。记 $C=\operatorname{cofib}(i)$，连接态射为 $\delta:C\to K_0[1]$。则提升存在当且仅当

$$
[\nu[1]\circ\delta]=0
\quad\text{in}\quad
\pi_0\operatorname{Map}(C,V[1]).
$$

**证明。** 对余纤维序列应用 $\operatorname{RHom}(-,V)$ 并取长正合列即可。选定一次提升后，所有提升组成的空间等价于 $\operatorname{Map}(C,V)$。证毕。

这个障碍控制线性延拓。量子主方程的反常、反射正性和解析收敛是另外需要验证的条件。

## 7　从取值反推理论

### 7.1 为什么探针的方向重要

回到仿射背景 $X=\operatorname{Spec}B$，令 $P$ 遍历完美 $B$ 模。以下两个问题十分相似。

$$
h_W(P)=\operatorname{RHom}_B(P,W),\qquad
t_W(P)=\operatorname{RHom}_B(W,P).
$$

前者把有限对象作为输入，后者用有限对象接收输出。记 $D_BW=\underline{\operatorname{Hom}}_B(W,B)$。

**定理 7.1**　用 $k$ 线性丰富的同伦相干自然变换，有

$$
\begin{aligned}
\operatorname{RNat}(h_U,h_W)&\simeq\operatorname{RHom}_B(U,W),\\
\operatorname{RNat}(t_W,t_U)&\simeq\operatorname{RHom}_B(U,D_B^2W).
\end{aligned}
$$

**证明。** 将 $U$ 写成完美 $U_i$ 的过滤余极限。完美对象紧，故 $h_U=\operatorname{colim}h_{U_i}$。逐层用 Yoneda 后取极限给出第一式。又因 $P$ 可对偶，$t_W(P)\simeq h_{D_BW}(P^\vee)$。应用第一式再用张量与内 Hom 的伴随，得到第二式。证毕。

第二式中的比较由 $W\to D_B^2W$ 诱导。若取 $B=k$，$W=\bigoplus_{n\ge1}k$，则 $D_BW=\prod_{n\ge1}k$。在通常的选择公理下，可以在这个积上选一个线性泛函，使它在有限支撑序列上全为零，在全一序列上为一。这个泛函不来自 $W$ 中的向量。故即使所有相容同伦都已保留，受限的目标也可能引入额外变换。

### 7.2 保留有限阶段的方法

若 $W=\operatorname{colim}_iP_i$，可以把有限阶段的对偶保留为一个整体

$$
D_B^cW=\{P_i^\vee\}_i\in\operatorname{Pro}(\operatorname{Perf}(B)).
$$

由 $\operatorname{Mod}_B=\operatorname{Ind}(\operatorname{Perf}(B))$ 和完美模对偶 [9] 得

$$
\operatorname{Mod}_B^{op}\simeq
\operatorname{Pro}(\operatorname{Perf}(B)).
$$

对前面的可数直和，连续对偶是有限维投影组成的逆系统。它向 $k$ 的每个 Pro 映射都经过某一级，故只依赖有限多个坐标。过早取普通逆极限才允许出现上节构造的额外泛函。

**两种 Pro 构造的区别。** 第五节的 $p_!^{\rm pro}$ 随 $W$ 协变，表示映向所选外部目标的取值。这里的 $D_B^c$ 随 $W$ 反变，记录整个内部对象的有限阶段。若 $p$ 是恒等映射，前者就是 $W$ 本身作为常 Pro 对象，后者仍然是连续对偶。记号中的 Pro 不能用来推断二者相等。

在任意导出叠上可逐个仿射探针 $U=\operatorname{Spec}B\to X$ 使用连续对偶。因为拉回保持完美对象、对偶和过滤余极限，得到

$$
\operatorname{QCoh}(X)^{op}
\simeq\lim_{U\to X}\operatorname{Pro}(\operatorname{Perf}(B)).
$$

极限按拉回方向组织。若还保留联合插入的全部运算，反等价把它们送到对应的余运算，把缝合送到全化。仅给一个对象的同构无法确定其乘法。

### 7.3 一个点能看见多大的邻域

取 $B=k[t]$，原点探针 $K=k$。使用二项消解 $B\xrightarrow{t}B$ 计算，得到 $E=\operatorname{REnd}_B(K)\simeq\Lambda(\epsilon)$，其中 $|\epsilon|=1$。探针在原点只看见 $t=0$，但它的自作用记录了原点的无穷小方向。

为计算 $\operatorname{REnd}_E(k)$，取半自由消解

$$
Q=\bigoplus_{j\ge0}Ee_j,\qquad
|e_j|=0,\quad de_0=0,\quad de_j=\epsilon e_{j-1}\ (j>0).
$$

直接检查只有 $e_0$ 给出同调。于是 $\operatorname{Hom}_E(Q,k)=\prod_{j\ge0}k$。令 $S(e_j)=e_{j-1}$，$S(e_0)=0$。每个级数 $\sum a_jS^j$ 对每个向量只需有限项，复合给出级数乘法。因此

$$
\operatorname{REnd}_E(k)\simeq k[[t]].
$$

这里 $S$ 对应坐标 $t$，见习题 5。完整的自作用恢复了形式邻域。$k[t]$ 与 $k[[t]]$ 在这个邻域相同。若要借此重构量子变形，必须单独检验所研究的对象是否对形式参数完备 [10]。

## 8　手征场论中的有限重构

### 8.1 从圆周改到复曲线

在复曲线上，两个插入可以沿不同方向接近对角。手征代数记录局部场、坐标变化以及奇异融合。对光滑连通完备曲线 $\Sigma$，采用 Francis–Gaitsgory 的非幺约定。若手征代数是某个 $\star$-Lie 代数 $L$ 的手征包络，则有比较定理 [7]

$$
\int_\Sigma^{\mathrm{ch}} U^{\mathrm{ch}}(L)
\simeq \widetilde C_*^{\mathrm{CE}}
\left(\Gamma_{\mathrm{dR}}(\operatorname{Ran}\Sigma,L)^{\mathrm{Lie}}\right).
$$

这里 $\operatorname{Ran}\Sigma$ 组织非空有限点集，波浪号表示去掉空插入。左边是全曲线上的手征同调。它的零次部分在通常适用的设定下对偶于共形块 [8]。下一个问题沿相反方向展开。若给出一些带插入的真空系数，我们能否恢复局部手征代数？

### 8.2 真空矩阵元包含的局部信息

设 $V=\bigoplus_{n\ge0}V_n$ 是普通玻色顶点算子代数，$V_0=\mathbb C\mathbf1$。取有限个带标签的齐次强生成元 $s$，权重 $1\le h_s\le H$。强生成指所有形如 $s^1_{(-a_1)}\cdots s^q_{(-a_q)}\mathbf1$ 的态张成 $V$，其中 $a_i\ge1$。采用

$$
Y(s,z)=\sum_{m\in\mathbb Z}s_{(m)}z^{-m-1},
\qquad \Delta(s,m)=h_s-m-1.
$$

$\Delta$ 是模式改变的权重。记 $\pi_0$ 为取真空系数的投影。

**定理 8.1　有限取值的唯一性。** 假设 $V$ 简单。以下有限组标量唯一决定带生成元标记的分次顶点代数。若共形向量也给定标记或表达式，则同构保持共形结构。

取 $0\le n\le2H-1$。令 $r$ 遍历把真空升至权重 $n$ 的负模字，$\ell$ 遍历每步严格降权、总降幅为 $n$ 的生成元模式字。记录

$$
M_n(\ell,r)=\pi_0(\ell r\mathbf1),\qquad
b_{s,t,j}(\ell)=\pi_0(\ell s_{(j)}t),
$$

其中第二式取 $j\ge0$ 且 $n=h_s+h_t-j-1$。权重零允许空字。每一升降步至少改变一个单位，各字集合有限。

**证明。** 首先注意所有奇异 OPE 的输出权重至多为 $2H-1$。用 Borcherds 交换子公式 [11]

$$
[s_{(m)},t_{(p)}]=
\sum_{j\ge0}\binom mj (s_{(j)}t)_{(m+p-j)}.
$$

以一个字中生成元权重之和度量其复杂度。将 $s_{(j)}t$ 写为强生成元的负模字，所需生成元的权重和至多为 $h_s+h_t-j-1$。用 Borcherds 迭代公式将复合态的模式展开为生成元模式，不增加这个和。具体公式为

$$
(a_{(r)}b)_{(q)}v=\sum_{i\ge0}(-1)^i\binom ri
\big(a_{(r-i)}b_{(q+i)}v-(-1)^r b_{(q+r-i)}a_{(i)}v\big).
$$

对固定齐次输入，足够大的 $i$ 使最右侧模式把权重降到零以下，故和有限。每次换序的交换子项严格降低复杂度，直接交换的项减少逆序数。按这两个数依次归纳即能终止。此处只需知道奇异项可以写成这样的字。

令 $J$ 为所有生成元模式字 $Q$ 的真空测试 $\pi_0 Q$ 的共同核。它是分次的，在所有生成元模式下稳定，故由迭代公式在全部模式下稳定。它也在平移下稳定，由斜对称性得到一个理想。因不含真空且理论简单，$J=0$。把 $Q$ 中所有非降权模式换到左侧。若最左侧还有这种模式，真空投影必为零，因为零增量的生成元模式也会消灭真空。因此严格降权测试已经能检测任意齐次态。

于是 $M_n$ 的核恰为权重 $n$ 的负模字关系。求解 $M_nx=b_{s,t,j}$ 就给出 $s_{(j)}t$ 的字表达式，任意两解之差都是关系。由此获得所有奇异项。

现在对任意真空模式字，将模数非负的模式换到右侧直至消灭真空。所有交换子项均已知且复杂度下降。只剩负模时，非空字的真空系数为零。这样递推得到全部高权重的 $M_n$，进而恢复每个权重的商空间。对任意模式作用后的态再作降权测试，便恢复该模式的全部矩阵元。迭代公式恢复其余顶点算符。保持标记的同构在全部生成字上已经确定，因此唯一。证毕。

若简单性缺失，上述 $J$ 包含每个真分次理想，因此是最大真分次理想。相同取值只能保证恢复简单商。另一个独立问题是所给的有限表能否由某个理论实现，以上证明以存在性为前提。

### 8.3 检验　从低权重推导出四级零向量

取 Virasoro 应力张量 $T$ 为唯一强生成元，$T_{(m)}=L_{m-1}$。此时 $H=2$。低权重的表给出第二节中的奇异 OPE。在权重四，以 $L_{-4}\mathbf1,L_{-2}^2\mathbf1$ 为序，用 $L_m$ 与 $L_{-m}$ 互为转置的归一化不变型计算 [12]，

$$
G_4=\begin{pmatrix}5c&3c\\3c&c(c+8)/2\end{pmatrix},
\qquad
\det G_4=\tfrac12 c^2(5c+22).
$$

例如 $[L_4,L_{-2}]=6L_2$ 给出非对角元 $3c$。当 $c=-22/5$ 时，核向量对应

$$
\left(L_{-2}^2-\frac35L_{-4}\right)\mathbf1.
$$

它在通用真空代数里非零，在简单商里为零。这正好展示了真空测量能够确定的范围。

## 9　怎样用这一章描述量子场论

回到开头的圆周。现在可以把计算一个场论的任务分为四步。

| 已知什么 | 要构造什么 | 应检验什么 |
|---|---|---|
| 几何、背景与场 | 局部复形 $\mathcal A(U)$ | 微分平方为零，对称性及局域性 |
| 分离插入与碰撞规则 | 联合插入图 $E_M$ | 融合、同伦相容、下降 |
| 相容插入图 | 内部迹 $W_X(M)$ 与相对迹 $\mathbb U_{X/S}(M)$ | 余表示、适用的切除和基变换 |
| 真空、积分或边界条件 | Ward 取值 $\lambda_M$ 及振幅 | 归一化、缝合相容和所需的物理公理 |

**本章的工作定义。** 在已经指定几何类别和允许操作的范围内，一套带取值的局域理论由局部算符系统、相干的联合插入与缝合结构、以及对这些操作相容的物理取值组成。万有迹是从前两项导出的对象。对每个 $M$ 分别选一个零次 Ward 类，还需检查这族选择是否能同时实现对称性、缝合和不交并乘法。

局部常值理论有第四节的精确分类。一般解析场论还要处理传播、收敛和适用的谱条件，幺正欧氏理论尤其需要反射正性。因此本章的工作定义描述了场论的代数部分。它并未给出所有物理量子场论的无条件分类。

**引力与 CFT 的比较。** 若体侧 BV–BFV 数据已经产生边界手征代数，且两侧满足定理 8.1，比较有限表即可决定带标记的边界手征同构。由边界同构返回体侧，需要另外证明体到边界的操作在所考察的理论类上有足够的重构能力。只知道配分函数相同，尚未提供定理 8.1 所需的插入数据。

## 习题与解答

**1　迹的目标。** 求 $A=M_r(k)\oplus M_s(k)$ 的全部归一化标量迹。

**解。** 两个直和分量独立取交换子，故万有迹的目标为 $k^2$。全部答案为 $\alpha\operatorname{Tr}_r/r+(1-\alpha)\operatorname{Tr}_s/s$，$\alpha\in k$。若在复数域再要求正性，分别测试两个中心投影得 $0\le\alpha\le1$。

**2　导出关系。** 对 $A=k[x]/(x^2)$，验证 $1|x$ 给出非零的一次 Hochschild 类，而 $x|x$ 是边界。

**解。** 令 $\varepsilon$ 取常数项，$d$ 取一次项。由 $d(ab)=\varepsilon(a)d(b)+d(a)\varepsilon(b)$ 知 $\varepsilon(a)d(b)$ 消灭二次边界，且它对 $1|x$ 取一。另一方面 $b(1|x|x)=2x|x$。

**3　规范平均。** 设 $\mathbb Z_2$ 在 $V=k^d$ 上按负号作用。求 $(k\oplus V)^{\otimes r}$ 的不变量维数。

**解。** 只保留偶数个 $V$ 因子，得 $\sum_{j\text{ even}}\binom rj d^j=((1+d)^r+(1-d)^r)/2$。当 $d=2,r=2$ 时为五。

**4　带源高斯模型。** 令 $G(J)=\lambda(\exp(Jx))$，把 $J$ 当作形式变量。用第六节的递推求 $G$。

**解。** 对 $\exp(Jx)\xi$ 逐个系数应用闭性得到 $G'(J)=\hbar JG(J)$，由 $G(0)=1$ 知 $G(J)=\exp(\hbar J^2/2)$。若不设归一化，仍有任意整体常数。

**5　找回形式参数。** 第 7.3 节中取 $P=(Bv\to B)$，$|v|=-1$，$dv=t$。令 $\epsilon v=1,\epsilon1=0$。取 $\alpha_i:Q\to P$ 将 $e_i$ 送到 $1$，其余生成元送到零。证明 $t\alpha_0$ 与 $\alpha_1$ 同伦。

**解。** 令次数 $-1$ 的分次 $E$ 线性映射 $h$ 满足 $h(e_0)=v$，其余为零。则 $d_Ph+h d_Q$ 在 $e_0$ 上取 $t$，在 $e_1$ 上取 $h(\epsilon e_0)=-1$，其余为零。故 $d_{\operatorname{Hom}}h=t\alpha_0-\alpha_1$。由于 $\alpha_1=\alpha_0S$，移位正是所求坐标。

**6　简单性的作用。** 为什么第 8.3 节中不能从全部真空系数判断四级零向量在通用代数里是否已经等于零？

**解。** 这个态属于最大真分次理想。对它施加任意模式字仍在该理想中，故真空投影始终为零。通过商映射到简单商前后，所有这些测量都不变。

## 延伸阅读

1. J. Lurie，[Spectral Algebraic Geometry](https://www.math.ias.edu/~lurie/papers/SAG-rootfile.pdf#page=1840)，定义 A.8.1.1，Pro 对象。
2. D. Ayala、J. Francis，[Factorization homology of topological manifolds](https://arxiv.org/pdf/1206.5522)，定义 3.15、引理 3.18、定理 3.19、命题 3.23、定理 3.24、注 3.29。本文将幺半切除应用于 Day 卷积下的 Yoneda 嵌入，随后转成不要求目标带幺半结构的公式。
3. J. Lurie，[Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)，定理 4.7.3.5、推论 4.8.1.12 与注 4.8.1.13。另见 S. Glasman，[Day convolution for infinity-categories](https://arxiv.org/pdf/1308.4940)，§§2–3。
4. M. Hoyois，[The homotopy fixed points of the circle action on Hochschild homology](https://arxiv.org/pdf/1506.07123)，定理 2.1 及推论 2.4。第 4 节的分块计算使用正规化循环模型。
5. O. Gwilliam、R. Haugseng，[Linear Batalin-Vilkovisky quantization as a functor of ∞-categories](https://arxiv.org/pdf/1608.01290)，引理 2.4.5 及 §2.5。
6. E. Karlsson、C. I. Scheimbauer、T. Walde，[Assembly of Constructible Factorization Algebras](https://arxiv.org/pdf/2403.19472)，命题 2.4.10 与注 2.4.11。
7. J. Francis、D. Gaitsgory，[Chiral Koszul duality](https://arxiv.org/pdf/1103.5803)，§§2.4、3.2.6、4.3.2、6.1–6.4。特别参见命题 6.1.2、命题 6.3.6、推论 6.4.3–6.4.4、注 6.4.5–6.4.7。
8. J. van Ekeren、R. Heluani，[Chiral Homology of Elliptic Curves and the Zhu Algebra](https://arxiv.org/pdf/1804.00017)，§1。
9. [Stacks Project，Characterizing perfect complexes](https://stacks.math.columbia.edu/tag/07LQ) 与 D. Ben-Zvi、J. Francis、D. Nadler，[Integral Transforms and Drinfeld Centers in Derived Algebraic Geometry](https://arxiv.org/pdf/0805.0157)，§3.1。
10. M. Porta、L. Shaul、A. Yekutieli，[Completion by Derived Double Centralizer](https://arxiv.org/pdf/1207.0612)，定理 0.2。
11. T. Arakawa、A. Moreau，[Arc spaces and vertex algebras](https://www.imo.universite-paris-saclay.fr/~anne.moreau/Arc_space-vertex_algebras-BOOK_version.pdf)，§2.8 定理 2.6，第 3 章。
12. S. Carpi、Y. Kawahigashi、R. Longo、M. Weiner，[From Vertex Operator Algebras to Conformal Nets and Back](https://arxiv.org/pdf/1503.01260)，§4 式 (78)–(80)。

**文献说明。** 第四节的联合盘分类是在 [2,3] 基础上的推导，第八节的有限重构是本系列研究稿根据 [11] 中的模式恒等式给出的论证。以上两条均在正文中写明了各自所需的假设。

---

[第 1 卷 · 局域操作怎样决定万有迹](../proofs/01-local.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[万有迹与 BV 积分的分解](universal-trace.md)
