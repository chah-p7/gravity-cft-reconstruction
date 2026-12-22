# 从万有迹到二维 Yang–Mills 的配边函子

[目录](../README.md) · [万有迹的泛性质](universal-trace.md) · [标量场的连续取值](scalar-trace.md)

要从算子代数得到量子场论，必须说明迹以外还用了哪些数据。本篇证明，紧群的光滑卷积代数给出圆周的规范投影。再给定 Haar 内积、中心代表元的卷积和 Casimir 热半群，可以重建整个有向二维面积依赖场论。最后用独立的面热核定义核对闭振幅。

## 1. 连续链级计算

固定紧连通李群 $G$ 和质量为一的 Haar 测度。令 $\mathcal A=C^\infty(G;\mathbb C)$，乘法为

$$
m(f\otimes h)(x)=(f*h)(x)=\int_G f(y)h(y^{-1}x)\,dy.
$$

使用完备投射张量积。核空间定理给出 $C_n=\mathcal A^{\widehat\otimes(n+1)}=C^\infty(G^{n+1})$。取标准 Hochschild 边界 $b$，末面带号 $(-1)^n$，把末因子乘到首因子左侧。精确说这是幺化 $\mathcal A^+$ 取系数 $\mathcal A$ 的归一化链。正维紧群上 $\delta_e$ 只作分布使用。下文的链收缩也直接适用于这个非幺模型。连续同调的背景见 [Lykova，例 6.1 和定理 6.8](https://arxiv.org/abs/0704.1019)。

**命题 1.** 该复形连续链同伦等价于集中在零次的光滑类函数。零链上的万有迹是

$$
Pf(x)=\int_G f(y^{-1}xy)\,dy.
$$

**证明。** 置 $\sigma f(x,y)=f(xy)$，$\tau$ 交换两个因子。直接代入积分得 $m\sigma=1$ 和 $m\tau\sigma=P$。左右平移换元给出

$$
\sigma(a*f*b)=a\cdot\sigma(f)\cdot b,
$$

其中左作用卷积第一变量，右作用卷积第二变量，左右单独的等式也成立。令 $s_n=\sigma\widehat\otimes 1^{\widehat\otimes n}$。则

$$
b_1s_0=1-P,\qquad b_{n+1}s_n+s_{n-1}b_n=1\quad(n\ge1).
$$

第二式中第零面给 $m\sigma$，下一面由右模性抵消，循环面由左模性抵消，内部各面两两反号。等式先在初等张量上成立，再由连续性延拓。由 $b_1b_2=0$ 和次数一等式得 $Pb_1=0$。又 $P$ 在类函数上为恒等，故得到所称收缩。特别地 $\operatorname{im}b_1=\ker P$ 已闭。证毕。

于是每个连续线性映射 $t:\mathcal A\to V$，若 $t(f*h)=t(h*f)$，则唯一地经 $P$ 分解。这里 $V$ 取 Hausdorff 完备局部凸空间。$P$ 选定唯一中心代表元，这一点对裤形乘法必要。一般不能把交换子商上的乘法写成任意代表元相乘。例如在二阶矩阵块内，$E_{12}$ 与 $E_{21}$ 的类都为零，乘积 $E_{11}$ 的类非零。

## 2. Gauss 约束与动力学

空间圆周剖分为 $n$ 条边，变量为 $U_i\in G$，规范变换为 $U_i\mapsto g_iU_i g_{i+1}^{-1}$，$g_{n+1}=g_1$。在连续函数上沿树依次令前 $n-1$ 个变量为单位元，剩下的总 holonomy $U_1\cdots U_n$ 只受共轭作用。Haar 不变性使总乘积的拉回保持范数。对连续函数作紧群平均再取稠密闭包，得到

$$
L^2(G^n)^{G^n}\simeq L^2(G)^{\rm Ad}
=\overline{HH_0^{\rm cont}(\mathcal A)}^{\,L^2}=:\mathcal H.
$$

这一步避免了在零测集上限制 $L^2$ 等价类。Hochschild 投影等于树约化后的剩余 Gauss 投影。

选定正定 Ad 不变内积、耦合 $g_{\rm YM}>0$ 以及非正 Laplacian。采用标准电场 Hamiltonian 作为动力学输入。空间边长为 $\ell_i$ 时

$$
H=-\frac{g_{\rm YM}^2}{2}\sum_i\ell_i\Delta_i.
$$

在光滑总乘积函数上，每一 $\Delta_i$ 都化为 $\Delta_G$，因为其余因子只给出左右平移。以特征标 $\chi_R$ 为 $\mathcal H$ 的标准正交基，取该对角算子的自伴闭包。记 $d_R=\dim R$，$-\Delta_G\chi_R=C_2(R)\chi_R$，$E_R=g_{\rm YM}^2 C_2(R)/2$。面积 $a=T\sum_i\ell_i$ 的圆柱为

$$
P_a\chi_R=e^{-aE_R}\chi_R.
$$

$P_a$ 是动力学，$P$ 是规范投影。两者对易。后者本身无法指定能谱。

## 3. 由圆盘和裤形算出配分函数

面积趋零时圆盘采用平凡 holonomy 的分布初值 $\delta_e$。Peter–Weyl 展开和 Schur 正交给出

$$
K_a=\sum_R d_Re^{-aE_R}\chi_R,\qquad
\chi_R*\chi_S=\delta_{RS}d_R^{-1}\chi_R.
$$

令 $|R\rangle=\chi_R$。圆盘 $\eta_a(1)=K_a$，裤形 $m_a=P_a m$ 限制在中心上，反向配边取伴随 $\varepsilon_a=\eta_a^\dagger$，$\Delta_a=m_a^\dagger$。因此

$$
m_b\Delta_a|R\rangle=d_R^{-2}e^{-(a+b)E_R}|R\rangle.
$$

在两个正面积圆盘间插入 $h$ 个把手并分配总面积 $A>0$，得到

$$
\boxed{Z(\Sigma_h,A)=\sum_{R\in\widehat G}d_R^{2-2h}
\exp\big(-A g_{\rm YM}^2C_2(R)/2\big).}
$$

若暂不盖上最后的圆盘，所得单出边界态为 $\sum_R d_R^{1-2h}e^{-aE_R}[\chi_R]$，正面积保证它是光滑迹类。最后一次闭合是以剩余面积的圆盘作配对。

**用规范场面权独立核对。** 采用归一 Haar、所有丛扇区合计且不加额外拓扑权重的热核约定，见 [Driver 等，第 2 节](https://arxiv.org/abs/1602.03905) 和 [Lévy](https://arxiv.org/abs/math/0101239)。每个面赋权 $K_a$，沿内部边作 Haar 积分。新边把面分为两片时 $K_a*K_b=K_{a+b}$，细分边则由 Haar 不变性消去。对标准单面多边形的边界字 $\prod_i [u_i,v_i]$，每个把手贡献

$$
\int R(uvu^{-1}v^{-1})\,du\,dv
=\frac1{d_R}\int\chi_R(v)R(v)^{-1}dv
=\frac{1}{d_R^2}1_{V_R}.
$$

第一步用 Schur 平均，第二步用矩阵元正交。对边界字取迹得 $d_R^{1-2h}$，乘上面权的 $d_R$ 即为上式。球面直接取 $K_A(e)$。此式不指定非单连通群的单独丛扇区。

## 4. 场论公理及其适用范围

采用 [Runkel–Szegedy 定义 3.5、定理 3.10、命题 5.8](https://arxiv.org/abs/1807.08196) 的面积配边范畴。每个连通分支带正面积，单入单出圆柱允许零面积。下面的判据同时适用于其他具有同类对角数据的迹空间。

**定理 2.** 设 Hilbert 空间有可数正交归一基 $e_i$，实权 $w_i\ge1$，$E_i\ge0$ 且对每个 $a>0$ 有 $\sum_i w_i^2 e^{-aE_i}<\infty$。给圆周赋此空间，给连通的亏格 $h$、$p$ 入 $q$ 出配边赋算子

$$
Z_{h,p,q}(a)=\sum_i w_i^{2-2h-p-q} e^{-aE_i}
|e_i^{\otimes q}\rangle\langle e_i^{\otimes p}|.
$$

零次张量取复数单位。入边界使用对偶配对，若写成边界 holonomy 则反向取逆。此赋值唯一延拓成由这些基本配边决定的连续 Hermitian 对称幺半函子。Yang–Mills 取 $w_i=d_R$，求和假设由紧群上正时间热核的有限迹保证。

**证明。**

1. 每项的迹范数为系数绝对值，由给定级数控制，故正面积时可绝对求和，在远离零的紧区间上一致收敛。闭分支取同样的标量级数。
2. 缝合沿每个圆周收缩得到 Kronecker 符号。因此结果的每个连通分支只留一个标签，面积相加，Euler 数也相加，因为圆周 Euler 数为零。自缝合使 $h$ 加一且边界数减二，指数保持不变。闭分支的自由标签求和。含恒等圆柱时直接消去恒等，避免对恒等算子取无限迹。
3. 零面积圆柱为恒等。由 $\sum_i|e^{-aE_i}-1|^2|\psi_i|^2\to0$ 得强连续性。有限个张量因子在零点附近一致有界，故不交并也强连续。定义空对象为 $\mathbb C$、不交并为 Hilbert 张量积、重标记为置换算子，得到对称幺半性。
4. 反向配边交换输入输出，系数为实数，故 $Z(M^\dagger)=Z(M)^\dagger$。对任何共同出边界的 $M_i:\varnothing\to Y$，

$$
\sum_{ij}\bar c_i c_j Z(M_i^\dagger\circ M_j)
=\left\|\sum_j c_j Z(M_j)1\right\|^2\ge0.
$$

5. 任一配边可分解为上述生成元及置换，正面积可在有限块间正分配。第 2 步说明结果与分解和分配无关，亦给出唯一性。证毕。

这证明了配边反射正性。正维紧群有 $\|\eta_a\|^2=\sum_R d_R^2e^{-2aE_R}\to\infty$，故不能把所有配边延拓到零面积。这里也没有从配边公理推出一般高维 Wightman 公理。

## 5. 开闭恒等式与 Wilson 插入

在 $L^2(G)$ 上，$\sigma$ 是等距嵌入，换元给出 $m=\sigma^\dagger$。若 $i:\mathcal H\hookrightarrow L^2(G)$ 为包含，则

$$
m\tau m^\dagger=ii^\dagger=P.
$$

这是有界算子间的 Cardy 型等式。插入两段正面积热演化后，左侧变成 $(P_a m)\tau(P_b m)^\dagger=iP_{a+b}i^\dagger$，其中左侧 $P_a$ 在整个 $L^2(G)$ 上作用。此等式没有断言全部开闭缺陷公理已得到验证。

归一化 Wilson 环 $W_S$ 作用为逐点乘以 $\chi_S/d_S$，由 $|\chi_S|\le d_S$ 得范数至多一。它与裤形中使用的卷积不同。选环方向使第一侧角色乘以 $\chi_S$，第二侧取共轭。两边亏格和面积为 $(h_1,a_1),(h_2,a_2)$，记 $N_{RS}^T$ 为张量积重数。缝合给出

$$
\langle W_S\rangle=\frac{\sum_{R,T}N_{RS}^T
d_R^{1-2h_1}d_T^{1-2h_2}e^{-a_1E_R-a_2E_T}}{d_S Z}.
$$

在球面令外侧 $a_2\to\infty$。连通性保证只剩平凡表示，正面积热迹控制极限，$N_{RS}^{\mathbf1}=\delta_{R,S^\vee}$，分母中的 $Z\to1$。故平面面积律为 $\exp(-a_1E_S)$。

**范围。** 此处计算的是先用 holonomy 约化后的连续 Hochschild 链。一般重整化推出、完整 Yang–Mills BV 复形与此模型之间的拟同构仍待证明。即使固定同一个 $P$，把 $E_R$ 换成 $E_R^2$ 仍可满足定理 2，却改变圆柱谱。动力学不能由裸万有迹唯一恢复。

---

[第 3 卷 · BV 积分何时是相对迹](../proofs/03-relative-trace.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[相对自由环上的线性 BV 推前与等变指标](elliptic-loop-bv.md)
