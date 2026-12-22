# 3A　分两次取迹，第一次应该留下什么？

[总纲](../README.md) · [第 3 篇的 BV 约定](03-relative-trace.md) · [量子化与取值](02-quantization.md)

在积分 $\int dy\int dx\, f(x,y)e^{-S(x,y)}$ 中，先积掉 $x$。对于每个插入 $f$，我们希望之后仍能对 $y$ 微分、再积分，或者改变积分轮廓。先问哪些插入由分部积分联系起来，再选一个积分给它们赋值。这两步能否合并，取决于第一次积分留下的复形。

以下在特征零域 $k$ 的稳定无穷范畴 $\mathbf{Mod}_k$ 中计算。采用上链分次，$HH_i=H^{-i}$。无标记张量在 $k$ 上，模间张量均取导出版本。下文的路径积分等式在收敛且没有边界项时作通常解释，其余地方只说明待比较的物理操作。

## 1　固定观测量代数，改变相对基底

**命题 1。** 设 $B$ 是交换 $k$ 代数，$A$ 为中心带 $B$ 作用的结合代数。置

$$
R=A\otimes_k A^{op},\qquad S=A\otimes_B^{\mathbb L}A^{op}.
$$

对右 $R$ 模 $D$，令 $D'=D\otimes_R^{\mathbb L}S$。则

$$
HH_k(A;D)\simeq HH_B(A;D').
$$

**证明。** 右边为 $(D\otimes_R^{\mathbb L}S)\otimes_S^{\mathbb L}A\simeq D\otimes_R^{\mathbb L}A$。对 $R\to S\to T$，连续两次扩标同样等于一次扩标。多重 bar 构造同时实现这些结合等价和高阶相容性。若忘掉到 $k$ 上比较，等价不需平坦性。

**路径积分解读。** 想把 $\int dx\,dy\,K(x,y)$ 改写为 $\int dy\,K_{\rm eff}(y)$，可以把部分关系移进系数。此命题仍固定 $A$，没有产生从 $A$ 到剩余代数 $B$ 的物理推前。

### 分歧覆盖的完整计算

取 $B=k[t]\to A=k[x]$，$t\mapsto x^2$，$D=A$。因 $A$ 在 $B$ 上自由，

$$
R=k[x,y],\quad S=R/((x-y)(x+y)).
$$

写 $u=x-y,v=x+y$。在 $S$ 中 $\operatorname{ann}(u)=(v)$，反之亦然，由多项式环中的消去律可见。因此 $S/(u)$ 有交替乘 $u,v$ 的周期自由消解，最右边微分为 $u$。张量 $A$ 后交替变成 $0,2x$，从而

$$
HH_0(A/B)=A,\quad HH_{2j+1}(A/B)=k,\quad HH_{2j+2}(A/B)=0\quad(j\ge0).
$$

改用 $R$ 上对角的两项自由消解得到

$$
D'=[S\xrightarrow{u}S],\qquad HH_B(A;D')=[A\xrightarrow{0}A]
$$

在 $-1,0$ 次，正好恢复绝对迹。这里有一个更强的检验。$D'$ 的两个上同调模都同构于 $A$，但若它在 $S$ 上分裂为 $A[1]\oplus A$，再与 $A$ 导出张量便会出现任意高次同调，与两项计算矛盾。可见真正起作用的是系数的扩张数据。

**路径积分解读。** 对应于保留有效权重中的关联项。分歧覆盖本身只检验代数机制，没有给出物理测度。

## 2　改变观测量代数，保留尚未闭合的作用

**命题 2（循环换切口）。** 给定双模 $ {}_A D_B,{}_B E_A$，有

$$
HH(A;D\otimes_B^{\mathbb L}E)\simeq
HH(B;E\otimes_A^{\mathbb L}D).
$$

**证明。** 同时实现双单纯对象 $D\otimes B^{\otimes p}\otimes E\otimes A^{\otimes q}$。先沿 $p$ 或 $q$ 实现分别得到两边，循环置换用底层对称结构，分次时含 Koszul 符号。双模作用的相容性保证两个方向的面相互交换。

**路径积分解读。** $\int da\,db\,K_1(a,b)K_2(b,a)$ 可从两处闭合。该结论适用于给出的核分解，未断言所有时空切口都已有这种表示。

**定理 3（部分 Hochschild 迹）。** 设 $A=B\otimes W$，$D$ 为 $A$ 双模。沿 $W$ 闭合两端，保留两个独立的 $B$ 作用，定义

$$
\mathcal R_W(D)=D\otimes_{W^e}^{\mathbb L}W
\quad\in\mathbf{Bimod}_{B,B}.
$$

则自然地

$$
HH(A;D)\simeq HH(B;\mathcal R_W(D)),\qquad
\mathcal R_V\mathcal R_W(D)\simeq\mathcal R_{V\otimes W}(D)
$$

第二式中 $B=C\otimes V$。系数 $D$ 无需按自由度分解。

**证明。** $A^e\simeq B^e\otimes W^e$，对角模为两个对角模的外张量。用各自的双侧 bar 消解取外张量，按两个方向先后实现即得第一式。三个及更多因子同理，所有迭代实现均由同一乘积索引范畴的余极限给出，故相容。这里需要独立可交换的代数作用。在一般代数塔上没有自动得到这种分解。

**路径积分解读。** $\int dy\,[\int dx\,K(x,y)]$ 的方括号现在有一个保留左右端点的复形模型。它与实际积分的比较还需指定作用量与积分轮廓。
