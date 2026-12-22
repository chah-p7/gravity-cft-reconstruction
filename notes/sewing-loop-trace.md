# 从量子 BV 缝合到相对自由环的范畴迹

[上次的环相消](elliptic-loop-bv.md)先选定环，再计算高斯因子。本篇倒过来，从普通两片缝合出发，证明何时可以得到自由环。最强的正面结论是第 3 节的形式圆柱定理。它只在经典阶检查可逆性，随后用缝合控制所有形式量子阶。

记 $J$ 为外部源，$Y$ 为切口的场或态的几何参数，$X_M$ 为整个填充的相对场叠。这三者不能互换。以下定理的系数、迹对象与最终振幅也处于不同层次。

## 1. 不预设迹的量子缝合

令 $M$ 沿内部双侧闭超曲面 $\Sigma$ 切开并取出一段领圈。余下配边 $W$ 可以不连通，有两条互为对偶的切口。取匹配的边界极化和反常线配对。先在一个外源图上工作。设切口 BFV 态为完美复形 $(H,\Omega)$，计算时取有界有限射影模型。记 $R_W$ 为其余外边界复形与残余场半密度的张量积，微分为 $d_R$。在常用约定下它包含 $\Omega_{\rm ext}+\hbar^2\Delta_{\rm res}$。$R_W$ 只需是复形。

切开态与领圈态用对偶化写为

$$
K_W\in R_W\otimes\operatorname{End}(H),\qquad U\in\operatorname{End}(H).
$$

先将领圈可能有的残余系数也并入 $R_W$，式中写出无额外残余时的记号。设二者总次数为零，满足修正量子主方程

$$
(d_R+[\Omega,-])K_W=0,\qquad [\Omega,U]=0 .
$$

假设普通两片缝合按边界配对后作残余 BV 推前 $P_!:R_W\to R_M$，且该推前满足 BV–Stokes，因而是链映射。无限维时需要额外的迹类条件，特别是下列循环重排涉及的乘积和同伦插入可取迹。

**定理 1。** 有

$$
\boxed{[Z_M]=[P_!\operatorname{Str}_H(U K_W)]\in H^0(R_M).}
$$

**证明。** 将独立的领圈看成第二片，同时沿两条切口配对。把 $H^\vee\otimes H$ 识别为端同态。一次配对作矩阵乘法，另一次配对把输出收回输入。分次对称交换带入 $(-1)^{|e_i|}$，故齐次对偶基下收缩为 $\sum_i(-1)^{|e_i|}(UK_W)^i{}_i$。这从普通两片配对导出了超迹。超迹消去分次交换子，故 $\operatorname{Str}_H$ 是到 $R_W$ 的链映射。再用 $P_!$ 的链性质，得到闭性与代表元无关性。$\square$

更具体地，若切口复形收缩到 $H'$，有链映射 $i,p$ 和同伦 $h$ 满足 $pi=1$、$[\Omega,h]=1-ip$。置 $T=UK_W$，总微分为 $D$。由 $DT=0$ 得 $D(hT)=(1-ip)T$，故

$$
\operatorname{Str}_H(T)-\operatorname{Str}_{H'}(pTi)
=d_R\operatorname{Str}_H(hT).
$$

这里 $h$ 在系数张量积上按 Koszul 规则作用。即使 $T$ 只对总微分闭，结论仍成立。取域上有限模型时 $H'$ 可取 BFV 上同调。

若有 $i\hbar\partial_tU_t=[\Omega,G_t]U_t$、$U_0=1$，且 $(i\hbar)^{-1}\int_0^tG_s U_s\,ds$ 在所用系数和算子类中有定义，则由演化方程先得 $[\Omega,U_t]=0$，再积分得到 $U_t-1$ 是交换子。此时可在上式的上同调类中去掉 $U_t$。单有 $[\Omega,U_t]=0$ 并不够。若外源固定了传播时长或带边界物理荷，则应保留实际领圈。

缝合和主方程的原型见 [Cattaneo–Mnev–Reshetikhin，定理 2.15、式 (2.36) 及备注 2.37–2.39](https://arxiv.org/pdf/1507.01221)。这里并未假定他们已为任意维 Einstein 引力构造出这样的量子态。

## 2. 从态空间的迹到范畴的迹

令 $J=\operatorname{Spec}R$，使用 $R$ 上的 dg 代数 $A$ 表示切口可插入的标签，使用 $A$ 双模 $K$ 表示已将领圈合入的切开核。要求在保留开切口标签时也满足缝合。严格链模型中，这意味着 $H$ 上有 $A$ 的作用，且有相容的双模链映射

$$
\rho:K\longrightarrow R_W\otimes\operatorname{End}_R(H).
$$

左右作用分别来自在输出和输入端插入标签。设切开态对应闭元 $k_W$，$\rho(k_W)=UK_W$。有扭转时把扭转包含在 $K$ 的一侧作用中。只知一个无插入配分函数不足以得到这样的带标签数据。

**定理 2。** 量子推前在带插入的模型中自然经由以下范畴迹分解。

$$
K\longrightarrow
\operatorname{Tr}_R(\Phi_K)=HH_R(A;K)
\xrightarrow{\ \tau_{\rm BV}\ } R_M,\qquad
[Z_M]=\tau_{\rm BV}([k_W]).
$$

此处 $\Phi_K$ 是在右 $A$ 模上张量 $K$ 的函子，第一箭头为 Hochschild 零链。$[k_W]$ 表示该零链给出的类。这个公式区分了迹复形、插入类和取值映射。

**证明。** 取可计算导出张量积的平坦或余纤维模型。代数的 Morita 迹是把双模两端粘合，

$$
HH_R(A;K)=K\otimes^{\mathbb L}_{A\otimes_R^{\mathbb L} A^{\rm op}}A .
$$

左右模的换序用标准对合。用双边 bar 分解计算，长度 $n$ 的链可写为 $K\otimes_R A^{\otimes_R n}$，含相应次数移位。令 $\tau_{\rm BV}$ 在长度零上取 $P_!\operatorname{Str}\rho$，在正长度上取零。内部微分的相容性由定理 1 保证。长度一的 Hochschild 边界是带符号的左右作用之差，其像是超迹下的分次交换子。更长的边界仍为正长度。故该处方为链映射。这也直接证明了所示因子分解。$\square$

对同伦相干模型，要么选取相容的严格化，要么保留高阶配对同伦。后一种情形下，若 $\tau_j$ 表示长度 $j$ 的分量，将单纯面微分记为 $b$，则按总复形号约定需逐阶解

$$
\partial_{\rm Hom}\tau_j=-\tau_{j-1} b .
$$

右端在上一步成立后为闭元。其 Hom 复形中的上同调类即下一步障碍。这里针对普通 dg bar 模型，真正的 $A_\infty$ 记法还要加所有高阶乘法项。单个零链的量子主方程只管第一步。

## 3. 形式圆柱定理

下面给出不要求逐圈计算量子核的充分条件。取 $R_\hbar=R[[\hbar]]$，$A_\hbar$ 是导出 $\hbar$ 完备的结合代数。所有双模、锥和卷积均在导出完备范畴中，约化均指模 $\hbar$ 的导出基变换。单位双模是 $A_\hbar$。这是对形式量子核的条件，含负次幂的振荡因子 $e^{iS/\hbar}$ 本身不属于这个完备代数。应用时需要先构造合适的核模型。设一个圆柱的量子核 $K_\hbar$ 满足以下三点。

1. **相同外源下的缝合。** 没有标记的持续时间，圆柱缝两次后可与原圆柱相对外端识别。此识别无反常并对所有切口标签相容，给出结合的等价
   $m:K_\hbar\star K_\hbar\simeq K_\hbar$，其中 $\star$ 为完备的相对导出张量积。
2. **可取伴随。** $K_\hbar$ 在卷积下有右对偶 $K_\hbar^R$，对偶数据可模 $\hbar$ 约化。例如用在所需一侧完美的双模并验证其对偶仍在所用范畴中。
3. **仅在经典阶验证可逆。** $K_0$ 对卷积可逆。经典相对圆柱给出可逆对应且系数可逆时满足此条。投影掉约束前的态空间未必满足。

**定理 3（圆柱的形式量子刚性）。** 在以上假设下，

$$
K_\hbar\simeq A_\hbar,\qquad
\operatorname{Tr}(\Phi_{K_\hbar})
\simeq \widehat{HH}_{R_\hbar}(A_\hbar).
$$

这里没有假定量子圆柱已是恒等函子。

**证明。** 取对偶的单位和余单位

$$
A_\hbar\longrightarrow K_\hbar^R\star K_\hbar,
\qquad
K_\hbar\star K_\hbar^R\longrightarrow A_\hbar .
$$

约化后 $K_0$ 可逆，故两个箭头均为等价。任一箭头的锥 $D$ 满足 $D/\hbar=0$。由逐次扩张归纳 $D/\hbar^r=0$ 对每个 $r$ 成立，由导出完备性 $D\simeq\lim_rD/\hbar^r=0$。故量子核本身可逆。现在对 $m$ 的一侧卷积逆核，得到 $K_\hbar\simeq A_\hbar$。

更强地，要求 $m\circ(1\star v)=1_{K_\hbar}$。因为 $K_\hbar\star-$ 是等价，给出 $v:A_\hbar\to K_\hbar$ 及上述同伦的选择空间可缩，且 $v$ 为等价。结合性与可消去性也给左单位律。因此保乘法的图间限制保存此识别，可沿外源的相干下降数据粘合。最后取迹即得结论。$\square$

若量子核只是可分裂的幂等核，仍可作一次精确化简。设 $\Phi_K=i r$、$r i\simeq1_{\mathcal C_{\rm phys}}$ 且两边范畴可对偶化。由迹的循环性

$$
\operatorname{Tr}_{\mathcal C}(i r)
\simeq\operatorname{Tr}_{\mathcal C_{\rm phys}}(r i)
\simeq\operatorname{Tr}_{\mathcal C_{\rm phys}}(1).
$$

这里做的是先由圆柱确定物理范畴，再求该范畴的维数。尚不能据此断言物理范畴就是某个给定模叠的层范畴。

## 4. 几何化所需的下降

若 $A$ 是交换导出代数，$Y=\operatorname{Spec}A$，则

$$
HH_R(A)=A\otimes^{\mathbb L}_{A\otimes_R^{\mathbb L} A}A
=\mathcal O\left(Y\times^h_{Y\times^h_JY}Y\right).
$$

正是相对自由环叠 $\mathcal L_J Y$ 的函数。形式版本取相应完备化。对于非交换的量子代数，定理 3 给出量子 Hochschild 链。若经典约化交换，且迹与该基变换相容，经典约化才自动恢复上式。要在量子阶得到同一个几何环叠，例如可要求物理范畴在外源上与该叠的准凝聚层范畴有相容的 Morita 等价。

更一般地，设 $p:Y\to J$ 满足相对核定理、投影公式、相应的导出基变换与连续性。核函子与相对准凝聚核对应，余评价核为 $\Delta_*\mathcal O_Y$，评价为 $Rp_*L\Delta^*$，三角恒等式就是恒等核的卷积公式。因此

$$
\operatorname{Tr}_J(\Phi_K)\simeq Rp_* L\Delta^* K .
$$

若 $K=\Delta_*\omega$，由自交方块的基变换得到

$$
\boxed{\operatorname{Tr}_J(\Phi_K)
\simeq R(p e)_* e^*\omega,\qquad
e:\mathcal L_JY\to Y.}
$$

这是迹的系数对象。$R(p e)_*$ 是层的导出直像，不能自行当作物理积分。取值还用到第 2 节的量子类与泛函。全局比较要有相容的迹及取值下降数据。在非仿射情形不能只逐开集算普通自由环再粘合，这样可能漏掉稳定子扇区。

还可用一个纯几何的充分条件。记 $W_{\rm fld}$ 为切开场叠，限制映射为 $r_\pm:W_{\rm fld}\rightrightarrows Y$，外源固定。场下降给出

$$
X_M\simeq W_{\rm fld}\times^h_{Y\times^h_JY}Y .
$$

这本身就是场对应的范畴迹。给定相干端点同伦 $r_-\simeq r_+$，则 $X_M\simeq W_{\rm fld}\times^h_Y\mathcal L_JY$。若切开对应为恒等对应，则 $X_M\simeq\mathcal L_JY$。若对应是自同构的图，得到扭曲环。一般不能把 $X_M$ 换成 $\mathcal L_J X_M$。

当切开的箭头组成有效群胚 $W_{\rm fld}\rightrightarrows Y$，也能得到一个真正的自由环。令 $X$ 为该群胚的商，故 $W_{\rm fld}=Y\times_X^hY$。绕一圈的箭头链可用首顶点上的总自同构与其余各边恢复，因为箭头可逆。于是循环神经的 $j$ 级等价于

$$
N^{\rm cyc}_j W_{\rm fld}
\simeq (Y^{\times_X(j+1)})\times_X\mathcal L_JX .
$$

面映射删除顶点，改变起点时按共轭移动总自同构。这正是 $Y\times_X\mathcal L_JX\to\mathcal L_JX$ 的 Čech 神经。有效下降给出其实现为 $\mathcal L_JX$。要让量子态也下降，必须保留核的相干共轭数据，遇到扭曲线时取该线的截面。这里的 $X$ 是切口演化群胚的商。

## 5. 参考与限度

- [Ben-Zvi、Francis、Nadler，Integral Transforms and Drinfeld Centers](https://arxiv.org/abs/0805.0157)，导出迹、核及完美叠。须区分模范畴作为线性范畴的迹和幺半范畴作为代数的迹。
- [Ben-Zvi、Nadler，Nonlinear Traces](https://arxiv.org/pdf/1305.7175)，命题 4.1 与备注 4.2 给出几何对应的迹及恒等情形的旋转相容性。备注 2.19 讨论准凝聚层理论的限制。
- [实际引力检验与反例](gravity-trace-tests.md)说明何处能验证假设，以及为何无权环公式不能对所有填充成立。

本文给出的是形式量子核与具备上述数据的 BV–BFV 理论的条件定理。经典几何对应可逆、量子核有对偶、圆柱无反常幂等、标签能几何化、解析推前存在，这几件事需要分别证明。

---

[第 3 卷 · BV 积分何时是相对迹](../proofs/03-relative-trace.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[万有 BV 取值何时由 Hochschild 链表示？](bv-hochschild-comparison.md)
