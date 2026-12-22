# 协变 Einstein 形式模问题与迹的切口独立性

[圆柱证明](gravity-trace-tests.md)在平直背景上显式构造了传播。这里用时空本身的 Green 算子取代特定的 Hamiltonian 分解。所得结论适用于弯曲背景，仍然保留 Cauchy 条件和可能的整体单值作用。

## 1. 形式模问题的 Cauchy 等价

取无边界、定时向、全局双曲的光滑 Lorentz 流形 $(M,g)$，$n\ge3$，满足 $\operatorname{Ric}(g)=\lambda g$，$\lambda=2\Lambda/(n-2)$。取因果凸且全局双曲的 Cauchy 开邻域 $j:U\hookrightarrow M$。为明确全体光滑截面的支撑问题，要求有一个光滑截断函数 $\chi$，满足以下条件。

- $\chi$ 在过去侧为零、未来侧为一，$\operatorname{supp}(d\chi)$ 在 $M$ 中闭且包含于 $U$。
- $\operatorname{supp}\chi$ 过去紧，$\operatorname{supp}(1-\chi)$ 未来紧。在 $U$ 中对限制函数也要求这两个性质。

例如围绕一个 Cauchy 面取任意较宽的全局 Cauchy 时间带，再在其内部较窄的时间带内过渡。这里没有要求沿空间方向紧支撑。截断只用于证明。

用 $\widehat{\mathfrak E}_g(V)$ 表示局部 Einstein BV $L_\infty$ 代数在背景 $g|_V$ 处定义的经典形式模问题。采用全部光滑截面、形式规范变换、有限维幂零 Artin 测试，不固定人工切口上的边界值。

**命题。** 限制给出自然等价

$$
j^*:\widehat{\mathfrak E}_g(M)
\xrightarrow{\sim}\widehat{\mathfrak E}_g(U).
$$

若两侧到同一外源 $J$ 的映射使此图在 $J$ 上相容，则同一结论对相对同伦纤维与相对自由环成立。

### 证明第一步　把 Einstein 切复形写成波算子

令 $Ih=h-\frac12g\,\operatorname{tr}_g h$。在 $n\ge3$ 时 $I$ 可逆，其逆为 $h\mapsto h-g\operatorname{tr}_g h/(n-2)$。记

$$
KX=\mathcal L_Xg,\qquad
Bh=(\operatorname{div}_g Ih)^\sharp,\qquad
P=2(\operatorname{Ric}-\lambda g)'_g .
$$

这里取 $(\operatorname{div}h)_b=\nabla^a h_{ab}$，$\Box=\nabla^a\nabla_a$。通过迹反转、密度识别和常数重标，通常的 Einstein 切复形可写为

$$
E(V)=
\left[\Gamma(TV)\xrightarrow K
\Gamma(S^2T^*V)\xrightarrow P
\Gamma(S^2T^*V)\xrightarrow B
\Gamma(TV)\right]
$$

次数从 $-1$ 到 $2$。事实上 $F=\operatorname{Ric}-Rg/2+\Lambda g=I(\operatorname{Ric}-\lambda g)$，在壳上有 $2F'_g=IP$。自然性与线性化 Bianchi 恒等式给 $PK=BP=0$。用 $Q$ 表示整个微分。

令逆向次数 $-1$ 算子的三块依次为 $W^0=-B$、$W^1=1$、$W^2=-K$。直接相乘，

$$
D=QW+WQ
=\operatorname{diag}(-BK,P-KB,P-KB,-BK).
$$

因为 $BKX=\Box X+$ 低阶项，$Ph=-\Box h+KBh+$ 低阶项，四个对角块均为正规双曲算子。由 $Q^2=0$ 得 $QD=DQ$。取推迟和超前 Green 算子 $G_{\rm ret},G_{\rm adv}$，前者作用于过去紧截面，后者作用于未来紧截面。唯一性给出 $QG=GQ$。故

$$
H_r=WG_{\rm ret},\qquad H_a=WG_{\rm adv},\qquad
QH_r+H_rQ=1,\qquad QH_a+H_aQ=1
$$

各自在相应支撑类上成立。不存在对全部光滑截面的无条件收缩。这里也无需以 Lorentz 内积建立正定谱分解。

### 证明第二步　写出同伦逆

令 $\operatorname{ext}_0$ 只对过渡区域支撑的截面作零延拓。定义

$$
S_\chi:E(U)\longrightarrow E(M),\qquad
S_\chi=(H_r^M-H_a^M)\operatorname{ext}_0[Q,\chi|_U].
$$

$[Q,\chi]$ 的系数支撑在过渡区域，在 $M$ 中既过去紧又未来紧。$Q[Q,\chi]+[Q,\chi]Q=0$，且 $H_r-H_a$ 与 $Q$ 反对易，故 $S_\chi$ 是零次链映射。

在 $V=M,U$ 上分别记 $L_V=H_r^V\chi+H_a^V(1-\chi)$。按上述支撑约定，各项作用于任意光滑截面。由分次交换子公式，

$$
(H_r^V-H_a^V)[Q,\chi]
=1-QL_V-L_VQ .
$$

在 $M$ 上左侧就是 $S_\chi j^*$。在 $U$ 上，由因果凸性和 Green 解的唯一性，限制 $M$ 中以过渡区域为源的推迟、超前解，分别得到 $U$ 中的相应解。因而

$$
S_\chi j^*\simeq1_{E(M)},\qquad
j^*S_\chi\simeq1_{E(U)} .
$$

这也说明换一个允许的截断不会改变导出范畴中的逆。典范的箭头是限制，证明选用的 Green 算子和截断没有成为物理结构。

### 证明第三步　提升到非线性形式解

Einstein BV 向量场的 Taylor 系数由局部微分算子给出，故限制与高阶括号相容。上一步说明限制的线性项为拟同构。张量幂零测试理想 $\mathfrak m$ 后按 $\mathfrak m^r$ 过滤，逐层只剩线性复形。平方零扩张的障碍、提升及其高阶自同伦在两侧相同。由有限归纳，Maurer–Cartan 空间等价。无需断言 $S_\chi$ 本身严格保持高阶括号。相对纤维与环的结论由同伦拉回保持等价得到。$\square$

这是基点附近的形式命题。它不把任意小邻域内的光滑非线性解整体延拓为无奇点时空，也不包含大微分同胚的商。

## 2. 从切口独立性到量子迹

若已经构造了相容的协变量子可观测量代数 $A_\hbar(V)$，有一个简单的逐阶判据。要求 Cauchy 映入给出代数链映射 $f:A_\hbar(U)\to A_\hbar(M)$，底层复形导出 $\hbar$ 完备，且 $f$ 模 $\hbar$ 的导出约化是拟同构。则 $\operatorname{cofib}(f)/\hbar=0$，依次推出模 $\hbar^m$ 均为零，取导出极限给 $f$ 为等价。这里需在所选的可观测量类上验证经典条件。无限维光滑场的任意拓扑对偶或局域复合场不自动保拟同构。

更一般地，设量子切口范畴取值于可对偶化对象，Cauchy 变换给出等价 $F:\mathcal C_U\to\mathcal C_V$。令实际的演化或插入随传输满足 $K_V\simeq F K_U F^{-1}$。则由循环性

$$
\boxed{\operatorname{Tr}(K_V)
\simeq\operatorname{Tr}(F K_U F^{-1})
\simeq\operatorname{Tr}(K_U).}
$$

这条证明不需要圆柱幂等。若实际量子取值泛函和插入类也对传输相容，则数值振幅同样与切口无关。量子主方程保证适当量子态闭合，单凭闭性不能构造这里假设的相干传输。

在固定 $M$ 内部，若只用经 $M$ 的限制来更换描述，则 $F_{UV}=F_{MV}F_{MU}^{-1}$，复合沿闭链相消。加入独立的重标记、几何自同构或真实传播之后，回程可以留下 $T$。在几何对应范畴中，若 $T$ 来自 $Y/J$ 的自同构 $t$，其图的迹是

$$
Y\times^h_{Y\times^h_JY}Y
\quad\text{两条箭头分别为}\quad
\Delta,\ \Gamma_t .
$$

这是扭曲环。当 $t$ 配有到恒等的同伦时才由此识别为普通自由环。不能把更换描述的同伦平凡性转用于所有传播。沿类时方向作周期识别还可能产生闭合类时曲线，超出全局双曲时空的定义域。因此物理闭合路径积分与范畴迹之间仍需[量子缝合比较](sewing-loop-trace.md)。

## 3. 文献与比较

- [Bär，Green-hyperbolic operators on globally hyperbolic spacetimes](https://arxiv.org/abs/1310.0738) 给出 Green 算子在过去紧、未来紧等支撑类上的延拓。
- [Benini–Musante–Schenkel，Green hyperbolic complexes](https://arxiv.org/abs/2207.04069) 发展超前、推迟同伦及相应拟同构。本文用过渡区域的截断直接计算全部光滑截面间的限制。
- [Dul，Factorization Algebras for Linearized Gravity](https://arxiv.org/abs/2509.21458) 在 Ricci 平坦情形讨论线性引力的 Green 算子与 Cauchy 性质。上文直接对含固定宇宙学常数的 Einstein 切复形验算。
- [Getzler，Lie theory for nilpotent L-infinity algebras](https://arxiv.org/abs/math/0404003) 命题 4.9 给出形式模问题的幂零比较。
- [Brunetti–Fredenhagen–Rejzner](https://arxiv.org/abs/1306.1058) 在重整化 BV 微扰引力中研究相对 Cauchy 演化和无穷小背景独立性。它与固定背景内的 Cauchy 等价是两个问题。
- [Ben-Zvi–Nadler，Nonlinear Traces](https://arxiv.org/abs/1305.7175) 命题 4.1 说明自对应的几何迹与导出不动点叠的关系。

---

[第 6 卷 · 从边界数据检验体理论](../proofs/06-gravity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[任意维 Einstein 线性 BV 复形的环相消](einstein-york.md)
