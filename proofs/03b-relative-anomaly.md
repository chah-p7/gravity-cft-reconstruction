# 3B　积掉一部分场后，反常留在哪里？

[总纲](../README.md) · [3　BV 推前](03-relative-trace.md) · [3A　保留剩余作用](03a-relative-composition.md) · [算例检查](../tests/test_relative_ward.py)

两个变量按 $x\mapsto e^t x,\ y\mapsto e^{-t}y$ 变换。面积元 $dx\,dy$ 不变。积掉 $y$ 后，$dx$ 却带权重 $+1$。若振幅要保持不变，第一次积分的结果应当带权重 $-1$。这个权重可以放在哪里？

本篇先构造带作用的系数，再证明何时能用一份处处非零的密度把作用消去。§4 用所有测试插入检验这个条件，§5 解释为什么只要求有一个标量取值会得到不同答案。§6 标出向导出叠推广时还缺的输入。

**范围。** 光滑有限维、特征零、上链分次。谈平凡化时用实正密度，谈代数闭合时在仿射或坐标模型中用代数张量积。除特别说明外，不取无穷维完成。$Q$ 为次数 $1$ 且平方为零的向量场。分次积分采用移位后的链映射约定。

## 1　从散度到相对模线

设 $L\to X$ 为 Lie algebroid，锚为 $\rho$。若将右作用写成 $f\cdot v=-\rho(v)f+\beta(v)f$，代入 $f\cdot(av)=(fa)\cdot v$ 可得

$$
\beta(av)=a\beta(v)-\rho(v)a.
$$

所以在允许场依赖变分后，不能把这个 $\beta$ 当作普通的 $L$-一形式。两个这样的右作用之差才是张量。

**命题 1（典范系数）。** 记 $A=C^\infty(X)$，$U=U_A(L)$。在局部自由模型中，$\omega_L=\det L^*$ 上有右作用

$$
\nu\cdot_S v=-\mathcal L_v^L\nu+\hbar^{-1}\rho(v)(S)\nu.
$$

这里 $\hbar$ 可逆。记该模的截面为 $N_S$。在稳定无穷范畴 $\mathbf{Mod}_k$ 中，令 $\mathbb D_S=A\otimes_k N_S$，则

$$
\mathbb{HH}_k(U;\mathbb D_S)\simeq N_S\otimes_U^{\mathbb L}A .
$$

**证明。** 顶次形式满足 $\mathcal L_{av}^L\nu=a\mathcal L_v^L\nu+\rho(v)(a)\nu$。Lie 导数的交换关系及 $d_L^2 S=0$ 给出右模关系。将 Hochschild 链逐层循环排列为 $N_S\otimes U^{\otimes j}\otimes A$，首尾面就是两个模作用。几何实现得到双侧 bar 张量积。这里没有选择积分轮廓。

**路径积分。** 当 $L=TX$ 时，右作用正是 $-e^{S/\hbar}\mathcal L_v(e^{-S/\hbar}\nu)$。对紧支撑插入，积分全导数给出 Schwinger–Dyson 关系。若 $L\ne TX$，要把 $\nu$ 变成底流形上的顶次形式，还需要配对 $\det L^*\otimes Q_L\to\det T^*X$，其中

$$
Q_L=\det L\otimes\det T^*X .
$$

以下使用此线的密度版本。$Q_L$ 的作用是两个 Lie 导数之和。对 $av$，两个因子中多出的 $-\rho(v)(a)$ 与 $+\rho(v)(a)$ 抵消，故这是一个联络。Jacobi 恒等式和锚保持括号给出平坦性。此为 [Evens–Lu–Weinstein 的典范表示](https://arxiv.org/abs/dg-ga/9610008)。

## 2　一次积分的障碍，两次积分的合成

设 $\Phi:L\to K$ 覆盖 $p:X\to Y$，$\Psi:K\to H$ 覆盖 $q:Y\to Z$。采用[相对模类的标准定义](https://arxiv.org/abs/0712.3021)：

$$
Q_\Phi=Q_L\otimes p^*Q_K^\vee,\qquad
\operatorname{mod}(\Phi)=\operatorname{mod}(L)-\Phi^*\operatorname{mod}(K).
$$

**定理 2。** 相对正密度线有平坦正截面，当且仅当 $\operatorname{mod}(\Phi)=0$。存在时，选择构成 $\exp H^0(L)$ 的挠集。此外

$$
Q_{\Psi\Phi}\simeq Q_\Phi\otimes p^*Q_\Psi,\qquad
\operatorname{mod}(\Psi\Phi)=
\operatorname{mod}(\Phi)+\Phi^*\operatorname{mod}(\Psi).
$$

**证明。** 用正截面 $\sigma_L,\sigma_K$ 表示两条线，写 $\nabla\sigma_i=\theta_i\sigma_i$。平坦性给出 $d\theta_i=0$，相对联络形式为 $\theta_L-\Phi^*\theta_K$。将相对截面乘 $e^{-f}$，形式减去 $d_Lf$。故能消去它当且仅当其类为零，任意两个解相差闭零上链。复合时用评价消去中间的 $p^*(Q_K^\vee\otimes Q_K)$ 即得两式。多步复合由同一组对偶评价相容地给出。

**路径积分。** 若 $\delta\log\mathcal D\eta=\delta f$，加入 $\hbar f$ 等于把相对测度乘 $e^{-f}$。两次积分的 Jacobian 相乘，因而对数变分相加。若只许局域反项，须在允许的局域复形内找到 $f$。整体光滑原函数不足以保证局域性。

## 3　余切型 BV 模型中可以匹配到全阶

令 $p:(M,Q_M)\to(N,Q_N)$ 是有限维分次流形间的 $Q$-下沉映射，$Q_Mp^*=p^*Q_N$。取可比较的全局 Berezin 密度，设

$$
\sigma=\mu_M\otimes p^*\mu_N^{-1},\qquad
a_p=\operatorname{div}_{\mu_M}Q_M-p^*\operatorname{div}_{\mu_N}Q_N.
$$

这是相对 Berezinian 上的作用 $\mathcal L_Q\sigma=a_p\sigma$。因 $\mathcal L_Q^2=0$，有 $Q_Ma_p=0$。改变 $\sigma\mapsto e^{-f}\sigma$ 使 $a_p\mapsto a_p-Q_M f$。对 $M=L[1]$，奇方向的逆行列式给出 $\operatorname{Ber}(L[1])|_X\simeq\det T^*X\otimes\det L$，相应作用恢复 §2。参见 [Bruce 的模类综述](https://arxiv.org/abs/1705.03323)。

**定理 3。** 在 $T^*[-1]M$ 和 $T^*[-1]N$ 上取余切提升 $S_i=\langle z^+,Q_i\rangle$。约定 $\{S_i,f\}=Q_if$，$\Delta_i S_i=\operatorname{div}_{\mu_i}Q_i$，后式由对纤维线性函数取 BV 散度得到。令 $F_i(S)=\frac12\{S,S\}-\hbar\Delta_iS$。则

$$
F_M(S_M+\hbar f)=p^*F_N(S_N)
\quad\Longleftrightarrow\quad Q_Mf=a_p
$$

对次数零的基底函数 $f$ 成立。因此存在这种修正恰好等价于 $[a_p]=0$。

**证明。** $Q_i^2=0$ 给出经典主方程。$f$ 不含反场，故 $\Delta_M f=\{f,f\}=0$。两边相减仅余 $\hbar(Q_M f-a_p)$。这里只拉回基底函数 $F_N(S_N)$，没有假定两条奇余切丛之间存在自然投影。

**路径积分。** $e^{-(S_M+\hbar f)/\hbar}=e^{-f}e^{-S_M/\hbar}$。这个修正匹配了两端的曲率，若基底曲率也为零才得到绝对量子主方程。一般含高次反场的理论另有逐圈障碍，见[第 2 篇](02-quantization.md)。

## 4　用所有插入检测相对 Ward 恒等式

假设纤维无边界且插入沿纤维适当支撑。在奇纤维维数为偶数的约定下，令 $P_\sigma(F)=p_!(F\sigma)$。奇数维时将目标作相应奇偶移位，以移位后的微分写同一公式。

**定理 4。** 在上述密度平凡化中，

$$
Q_NP_\sigma(F)-P_\sigma(Q_M F)=P_\sigma(a_pF).
$$

因此 $P_\sigma$ 是从 $(\mathcal O_M,Q_M+a_p\cdot)$ 到 $(\mathcal O_N,Q_N)$ 的链映射。若要求用处处非零正密度对所有局部测试插入实现无扭曲链映射，其存在性等价于 $[a_p]=0$。

**证明。** 纤维积分对相关向量场自然。局部写成基底方向与竖直方向之和，竖直全导数由分部积分消失，故 $Q_Np_!(F\sigma)=p_!(\mathcal L_Q(F\sigma))$。将奇元素 $a_p$ 移到 $F$ 左边抵消 Leibniz 符号即得公式。因 $Q_Ma_p=a_p^2=0$，扭曲微分平方为零。若右侧对全部测试函数消失，逐个奇单项式用互补单项式配对，再用紧支撑测试函数分离偶变量密度，得 $a_p\sigma=0$。非退化性给出 $a_p=0$。反向由 §3 更换密度即可。

**路径积分。**

$$
Q_{\rm IR}\int \mathcal D\eta\,F-
\int\mathcal D\eta\, Q_{\rm UV}F
=\int\mathcal D\eta\,a_p F.
$$

保留相对密度线时，扭曲项正是该线上的作用。在一般 Lie algebroid 态射上，§2 只构造了线和联络，实际纤维积分还需本节的几何条件。此处判断的是 $Q$-等变性。[BV 半密度的 Stokes 推前](https://arxiv.org/abs/1507.01221)与奇 Laplacian 的链相容性另有证明，见[第 3 篇](03-relative-trace.md)。

## 5　相消、精确修正与固定点反例

**相消。** 保留一个奇变量 $c$，取 $Q_M=c(x\partial_x-y\partial_y)$，$Q_N=cx\partial_x$，$p(x,y,c)=(x,c)$。平坦密度下总散度为零，剩余散度为 $c$，相对散度为 $-c$。它在原点附近不可消去，因为 $Q_M f$ 在 $x=y=0$ 上为零。对紧支撑 $F$，

$$
cx\partial_x\int F\,dy-\int c(x\partial_x-y\partial_y)F\,dy
=-c\int F\,dy .
$$

这正是开头缺少的权重。非紧尺度轨道上的配分函数收敛性须另证。

**精确修正。** 取 $Q=c\partial_x$，投影到只保留 $c$ 的基底。密度 $e^{x^2}|dx|$ 给出 $a_p=2cx=Q(x^2)$。乘 $e^{-x^2}$ 后恢复平坦密度和无扭曲的分部积分。

**固定点反例。** 改取 $Q=cx\partial_x$，相对散度 $c$ 非恰当。但 $P(F)=F(0,c)$ 仍满足 $P Q=0$，甚至 $P(1)=1$。物理上 $P(F)=\int\delta(x)F(x,c)\,dx$。再取 $c=0$ 可得标量链映射。故模类非零不能排除一切标量迹。本例没有证明这种取值满足额外的物理态公理。

## 6　导出叠与反常匹配的适用范围

**命题 5。** 对有完美相对余切复形的导出叠态射 $X\xrightarrow pY\xrightarrow qZ$，令 $K_{X/Y}=\det L_{X/Y}$。由传递三角 $p^*L_{Y/Z}\to L_{X/Z}\to L_{X/Y}$ 与分次行列式的乘法性得到

$$
K_{X/Z}\simeq K_{X/Y}\otimes p^*K_{Y/Z}.
$$

**路径积分。** 在行列式层面，这表达了 $\mathcal D(\phi/\chi)=\mathcal D(\phi/\varphi)\mathcal D(\varphi/\chi)$。该等价本身没有给出平坦晶体、正则化或量子积分。

**条件性匹配。** 若已有相容的对称幺半拉回和可逆反常对象 $\mathcal A_X$，定义 $\mathcal A_p=\mathcal A_X\otimes(p^*\mathcal A_Y)^\vee$。在 $\mathbf{Pic}(\mathbf{Coeff}(X))$ 中消去中间对偶线得到

$$
\mathcal A_{qp}\simeq\mathcal A_p\otimes p^*\mathcal A_q .
$$

平凡化空间为 $\operatorname{Eq}(\mathcal A_p,\mathbf1)$。它非空当且仅当类在 $\pi_0\mathbf{Pic}$ 中为单位。选定一点后，空间等价于 $\Omega\mathbf{Pic}$，所以选择与高阶同伦分别由 $\pi_1,\pi_2,\ldots$ 记录。即使无穷小模类消失也须检查整体作用，例如反射 $x\mapsto-x$ 在原点把 $dx$ 送到 $-dx$，故商叠上没有处处非零的等变顶次形式。绝对值密度不受该符号影响。

**路径积分。** 两段粗粒化若各有相容平凡化，就得到 $\mathcal A_{\rm UV}\simeq(qp)^*\mathcal A_{\rm IR}$。这说明给定反常对象后如何匹配。一般相互作用场论中，仍须从局域 BV 障碍构造该对象，证明其无穷小化与重整化相容，并为实际物理切口构造带系数 Hochschild 比较。本文没有从行列式恒等式推出一般反常流入定理。

[四项有限检查](../tests/test_relative_ward.py)仅使用 Python 标准库。第二项用有理数精确积分 $x^my^n(1-y^2)^2$，边界项为零。它们不替代全次数证明。
