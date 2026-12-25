# 二阶导出对角、相对对偶化与 BV 生成元

[冗余方向可缩性](BV_Redundancy_zh.md) · [单向包含的原命题](BV_Inclusion_zh.md) · [∞ 范畴统一稿](Infinity_zh.md) · [几何主稿](../QUANTUM_THEORY_zh.md)

**要检验的强化。** 忘掉量子操作，只留下相对形式提升族、切片的结构拉回、几何相对对偶化对象。甚至允许保留经典奇辛形式和作用量。能否从这些数据自然取回每一个 BV 理论的函数复形？答案是否定的。下面先给出同一输入对应不同上同调的例子，再构造导出二阶主部和可行的几何恢复。这里区分对偶化对象、选定的体积截面与平坦联络。三者的遗忘函子不同。

约定特征零、上同调分次。$\omega$ 表示由几何映射决定的对偶化对象，若讨论光滑底上的最高次形式线，另记 $K$，相差的维数移位显式忽略。不假定一般场叠已有可逆的 $\omega$。全文所称 BV 生成元杀单位、次数为一、阶至多二、平方为零，由二阶偏差生成给定括号。

## 1　同一形式晶体上的两个不等价 BV 理论

取 $Y=\mathbb G_m$，$X=T^*[-1]Y$。用全局标架 $E=x\partial_x$，写
$$
A=\mathcal O(X)=k[x,x^{-1}]\otimes\Lambda(\xi),\quad
|\xi|=-1,\quad \xi\leftrightarrow E.
$$
取标准奇辛结构，令背景微分 $Q$ 与作用量 $S$ 均为零。对 $a\in k$ 定义
$$
\Delta_a=(E+a)\partial_\xi.
$$

**验证。** $\partial_\xi$ 平方为零且与 $E$ 交换，故 $\Delta_a^2=0$。它杀单位，阶至多二。差 $\Delta_a-\Delta_0=a\partial_\xi$ 是导子，二阶偏差完全相同。具体地 $\Delta_a(f\xi)-f\Delta_a(\xi)=E(f)$，给出标准奇辛括号（整体符号随括号约定）。零作用量满足主方程。此处既没有改变场的经典微分，也没有改变符号。

取 $a=0,1/2$。每个 Laurent 模给出两项复形
$$
k x^n\xi\xrightarrow{\ n+a\ } kx^n,\qquad n\in\mathbb Z .
$$
第一种仅 $n=0$ 留下两个类，第二种每一箭头均可逆。因此
$$
(H^{-1},H^0)(A,\Delta_0)=(k,k),\qquad
(H^{-1},H^0)(A,\Delta_{1/2})=(0,0).
$$
若用 $D=\hbar\Delta$ 在 $A[[\hbar]]$ 上工作，则前者 $H^{-1}=k[[\hbar]]\xi$，后者 $H^{-1}=0$，不必反演 $\hbar$。后者此时的零次同调有挠元，不能称整个形式复形无环。

**两者的几何输入严格相同。** 对每个测试族 $T\to X_{\mathrm{dR}}$，提升、拉回、切片、相对对偶化对象及几何规定的迹映射都只依赖同一几何图。标准奇辛结构与零作用量也相同。不同的是在 $Y$ 上使用的线联络，差为 $\tfrac12\,dx/x$（按 §3 的联络线约定）。若要求连平坦线或积分权也固定，就已经增加了输入。这个反例在单区域成立，也可将各独立点的理论作张量积扩张到有限离散区域，按点分配，每个分割自动相容。

**结论。** 令 $U$ 表示上述遗忘。若有 $\mathcal R U\simeq\mathrm{id}$，两个输入同构便迫使两个 BV 复形拟同构，与计算矛盾。故这样的恢复函子甚至在对象等价类上都不存在。它排除的是指定遗忘后的普遍左逆，不排除用额外几何数据构造别的嵌入。

## 2　由形式族构造二阶主部

### 2.1　仿射导出模型

由相对切片的 $p^*$ 和终对象恢复 $p_!1$，再沿所有测试族重组场叠，见[原命题 §2](BV_Inclusion_zh.md)。现在设 $X=\operatorname{Spec} A$ 相对 $\operatorname{Spec}R$，取导出张量 $B=A\otimes_R^{\mathbf L}A$。对乘法 $B\to A$ 定义

$$
P^r_{A/R}=\mathrm{dR}_{A/B}/F^{r+1},\qquad 0\le r\le2 .
$$

这里用相对导出 de Rham 的 Hodge 截断，保留来自 $B$ 的两个作用。只用有限层，完成不影响这些商。它是对角的导出主部模型。不能在 $\pi_0 B$ 上取普通理想幂再期望恢复高阶方向。

**纤维列。** $P^0=A$，且在第一因子的模范畴有
$$
\operatorname{Sym}^r_A L_{A/R}\longrightarrow P^r
\longrightarrow P^{r-1}\qquad (r=1,2).
$$
证明如下。自由分解上按形式次数过滤，单次分次为 $\wedge^r L_{A/B}[-r]$，导出外幂由同一自由分解计算。传递三角中第一箭头是 $L_{A/R}\oplus L_{A/R}\to L_{A/R}$ 的加法，故 $L_{A/B}\simeq L_{A/R}[1]$。特征零下移位将外幂变成对称幂，得到公式。这里没有断言过滤有自然分裂。

**与普通二阶邻域相符。** 多项式坐标下，对角差为 $z_i$，以 $d\epsilon_i=z_i$ 的 Koszul 代数解出 $A$。相对 de Rham 总复形中加入 $t_i=d_{\mathrm{dR}}\epsilon_i$，使总微分 $\epsilon_i\mapsto z_i+t_i$，并截去 $(t)^3$。在 $B[t]/(t)^3$ 中以 $z_i+t_i$ 作新坐标可见它们构成正则列。消去后得到 $B/(z)^3$。光滑情形按 étale 坐标局部作此计算。相对导出构造在导出基变换下由自由分解相容。

### 2.2　场叠上的范围

对特征零、具有仿射相对对角的导出 Artin 叠 $X/S$，在 $W=X\times_S X$ 上取代数 $\mathcal A=\Delta_*\mathcal O_X$。在每个仿射测试 $U\to W$ 上对仿射映射 $X\times_W U\to U$ 做上述相对 de Rham 截断。导出基变换使这些对象下降为 $W$ 上的核 $\mathcal P^r$。这里的基变换针对同一条对角映射，不能用图册 $U$ 自己的绝对对角替换拉回的对角。

逐层有 $\operatorname{gr}^r\mathcal P\simeq\Delta_*\operatorname{Sym}^r L_{X/S}$，因为相对余切复形的基变换与对角传递三角仍成立。设所用准凝聚推前存在且可复合，令 $P^r=(p_1)_*\mathcal P^r$。推前保纤维且 $p_1\Delta=1$，得到 §2.1 的相同纤维列。这里允许非光滑交，未假设 $L$ 集中在零次。

**更一般的场叠。** 若无仿射对角但每个仿射测试 $U\to W$ 上的 $X_U=X\times_W U$ 仍有可用的相对 de Rham 理论，可先记录预层 $U\mapsto\Gamma(X_U,\mathrm{dR}_{X_U/U}/F^3)$（按相对 de Rham 超上同调理解）。其准凝聚性、基变换及主部表示性需另证。对只有空间值形式提升族而未指定结构层与导出微分学的场对象，不声称存在这个模核。反例 §1 已在仿射光滑底的奇余切上成立，扩大叠的范围无法消除它。

### 2.3　精确定位未定项

在上述可用的主部模型中，用增广 $P^r\to\mathcal O_X$ 的纤维 $\bar P^r$ 去掉常数部分。第一因子的单位给出分裂。于是有
$$
\operatorname{Sym}^2 L\to\bar P^2\to L,\qquad L=L_{X/S}.
$$
把杀单位的次数一算子定义为该主部模型中的映射 $\bar P^2\to\mathcal O_X[1]$。给定二阶符号 $\pi:\operatorname{Sym}^2 L\to\mathcal O_X[1]$ 后，提升空间为
$$
\operatorname{fib}_{\pi}\left(
\operatorname{Map}(\bar P^2,\mathcal O_X[1])
\to\operatorname{Map}(\operatorname{Sym}^2 L,\mathcal O_X[1])
\right).
$$
由映射谱正合列，存在障碍是连接类
$[\partial\pi]\in\pi_0\operatorname{Map}(L,\mathcal O_X[2])$。
若有一解，平移将提升空间识别为 $\operatorname{Map}(L,\mathcal O_X[1])$。这一步还没有要求平方为零。严格算子模型中若 $\Delta$ 平方为零，修正 $v$ 还须满足 $[\Delta,v]+v^2=0$。§1 的 $v=a\partial_\xi$ 正好全部满足，故平方零条件也不保证唯一。对同伦 Poisson 数据，单独一个二阶符号不代表全部高阶运算。

## 3　在光滑奇余切上，不标记 BV 操作的完整恢复

令 $Y/S$ 光滑纯相对维数 $n$，$K=\Omega^n_{Y/S}$。考虑相对多向量层 $\operatorname{PV}^p=\wedge^p\mathbb T_{Y/S}$，次数 $-p$，只讨论严格的层算子及标准 Schouten 符号。给 $K^\vee$ 选一个相对平坦联络 $\nabla$。这是对偶线在形式对角群胚上的输运数据，可用下述局部公式直接理解。

**定理。** 在上述光滑模型中，$K^\vee$ 上的平坦联络与生成标准括号的严格 BV 生成元一一对应。该对应与同构和相容基变换自然。它是经典生成元与联络对应的几何写法，见 [Huebschmann](https://arxiv.org/abs/dg-ga/9704005)。

**由输运到算子。** 不选全局体积，取典范同构
$$
\mathcal F:\operatorname{PV}^p\longrightarrow
\Omega^{n-p}_{Y/S}\otimes K^\vee,\qquad
v_1\wedge\cdots\wedge v_p\longmapsto
(\iota_{v_1}\cdots\iota_{v_p}\mu)\otimes\mu^\vee .
$$
局部标架 $\mu$ 的变化在两因子抵消。令
$$
\boxed{\Delta_\nabla=\mathcal F^{-1}d_\nabla\mathcal F.}
$$
写 $\nabla\mu^\vee=\alpha\otimes\mu^\vee$，则局部 $\Delta_\nabla=\Delta_\mu+\iota_\alpha$，因为 $\alpha\wedge$ 与各收缩的分次交换子为 $\alpha(v_i)$。换标架 $\mu'=u\mu$ 时，$\alpha'=\alpha-d\log u$，而 $\Delta_{\mu'}=\Delta_\mu+\iota_{d\log u}$，故各图上严格粘合。坐标体积下 $\Delta_\mu=\sum_i\partial_{x_i}\partial_{\xi_i}$，其二阶偏差给标准括号。一次修正不改变符号。平方经 $\mathcal F$ 对应于曲率 $d\alpha\wedge$，平坦即平方零。

**由生成元到输运。** 给定同一括号的 $\Delta$，差 $\Delta-\Delta_\mu$ 为次数一导子。次数迫使它在函数上为零，在向量场上为函数线性，故恰为唯一的 $\iota_\alpha$。变标架公式使局部 $\alpha$ 定义 $K^\vee$ 上的联络，平方零迫使 $d\alpha=0$，因为楔乘曲率可以在零形式上检验。两构造逐图互逆。特别地，给定无零点体积 $\mu$ 可直接令 $\mu^\vee$ 平行，不要求先构造高斯测度。

**在形式提升族上如何读出联络。** 若给定对角形式邻域上从第二端到第一端的线输运 $\tau$，且对角上为恒等、三端满足余循环，取
$$
\nabla s=(\tau p_2^*s-p_1^*s)\bmod I^2
$$
并按 $1\otimes f-f\otimes1\mapsto df$ 识别 $I/I^2$。乘积展开给 Leibniz 律。光滑坐标下将输运写成 $1+\sum\alpha_i h_i+O(h^2)$，比较两次移动次序的混合二阶项得 $\partial_i\alpha_j-\partial_j\alpha_i=0$。反过来，对平坦联络，在局部坐标以从第二端回到第一端的平行移动定义 $\tau$。线框架中系数为 $\exp(\int_0^1\sum_i h_i\alpha_i(x+th)\,dt)$，逐次对形式变量积分，特征零保证分母可用。闭性使形式原函数存在（逐齐次 Euler 收缩），故路径选择消失，三端余循环成立，换标架给同一输运。这里用到的是线本身的相干输运。切片沿约化底的拉回只输运整族提升，并未给出任意两个提升之间的线识别。

**回看反例。** 取 $\mu=dx/x$，$\alpha=a\,dx/x$，即得到 §1。若 $a=1/2$，方程 $d\log u=\alpha$ 无全局代数单位解，因为 $k[x,x^{-1}]^\times=k^\times x^{\mathbb Z}$。两种平坦结构甚至不能通过全局换标架互换。

## 4　能推出的包含与不能推出的包含

对带标准奇余切图、相容的平坦对偶线输运以及原有经典作用量的严格模型，取相对切片晶体并保留辛几何与该线输运。由 §3 恢复 $\Delta$，再用原有 $Q,S$ 构造 $Q+\{S,-\}+\hbar\Delta$。若原数据满足量子主方程和 $Q$ 的相容关系，就恢复原量子微分。区域间是保持这些资料的坐标同构时，重构自然。对一般边界推前还要检查 BV–Stokes 与反常，不能从换坐标自然性推断积分相容。

若只允许题设的裸几何数据，§1 已否定对所有理论的恢复。若允许线输运，§3 覆盖标准光滑奇余切上的全部严格生成元，不需要把 $\Delta$ 或二阶主部泛函作为独立标记。一般奇辛半密度上的典范算子与函数上的算子有不同定义域。从半密度转回函数需要平凡化或相应系数资料。一般导出叠还要处理高阶量子化、取向和下降。算子存在、选取算子、积分读出是三个独立问题。

### 文献定位

- [Khudaverdian, Laplacians in Odd Symplectic Geometry](https://arxiv.org/abs/math/0212354) 讨论半密度与体积选择。
- [Bhatt, p-adic derived de Rham cohomology](https://arxiv.org/abs/1204.6560) 提供导出 de Rham 的背景。本文 §2 仅用特征零下有限 Hodge 截断。
- [Pridham, Deformation quantisation for (−1)-shifted symplectic structures and vanishing cycles](https://arxiv.org/abs/1508.07936) 讨论导出 Artin 叠上的量子化。本文没有把其一般量子化等同于单个严格二阶算子。
