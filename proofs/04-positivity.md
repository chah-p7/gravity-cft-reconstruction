# 4　反射正性怎样产生物理态

[总纲](../README.md) · [证明目录](README.md) · [原稿索引](../notes/README.md)

**问题。** 积分能给出数值，什么条件使两个插入之间的数值成为物理内积？本篇只对平直欧氏标量的有限个质量极点作完整检验。下文已指定时间反射、实结构和传播子的归一化。

## 1　命题 4.1　正性等价于各传播极点的权重非负

令 $d\ge2$，质量 $m_j>0$ 互异，系数 $c_j$ 为实数，$P$ 是实多项式。设动量二点函数为

$$
C(p)=P(p^2)+\sum_{j=1}^N\frac{c_j}{p^2+m_j^2}.
$$

对支撑紧含于正时间半空间的复测试函数 $f$，定义 $q(f)=\langle\theta f,C f\rangle$，$\theta$ 只反射时间，内积对第一槽共轭。则 $q\ge0$ 当且仅当全部 $c_j\ge0$。

**证明。** $P$ 在位置空间是对角线上的接触项，与反射后的分离支撑不相交。令 $\widehat f$ 只对空间坐标作 Fourier 变换，$\omega_j=\sqrt{|\mathbf p|^2+m_j^2}$。时间方向的逆变换为 $e^{-\omega_j|t|}/(2\omega_j)$，故

$$
q(f)=\sum_j c_j\int
\left|\int_0^\infty e^{-\omega_jt}\widehat f(t,\mathbf p)\,dt\right|^2
\frac{d^{d-1}\mathbf p}{(2\pi)^{d-1}2\omega_j}.
$$

充分性直接成立。反过来，取非负非零光滑紧支撑 $g$ 在正时间，令

$$
f=\prod_{\ell\ne j}(-\Delta_E+m_\ell^2)g.
$$

分部积分无边界项，在第 $i$ 个质量壳，乘子为 $\prod_{\ell\ne j}(m_\ell^2-m_i^2)$。只有第 $j$ 项留下，且在零空间动量附近 Laplace 振幅非零，故 $q(f)$ 的符号就是 $c_j$ 的符号。证毕。

## 2　反例与正例

取 $0<m<M$。虽然实欧氏动量上 $(p^2+m^2)^{-1}(p^2+M^2)^{-1}$ 处处正，部分分式分解却给重质量项负系数。取上面的 $j$ 为重质量即可得到负范数。一个良定义的 Ward 商不能保证幺正性。

单质量自由场时，上述公式是到质量壳 $L^2$ 空间的等距映射，先商零空间再完备。更强的[点源定理 §2](../notes/scalar-axioms.md)在 $d\ge3$、$m\ge0$、衰减 Green 核和高斯真空下，允许只取一个固定正时间点 $x$ 的全部有限阶源 $J_x$，并给出

$$
\overline{J_x/(-\Delta_E+m^2)J_x}^{\,\mathrm{refl}}
\simeq L^2\left(\mathbb R^{d-1},
\frac{d^{d-1}\mathbf p}{(2\pi)^{d-1}2\omega}\right).
$$

此处稠密性与核的刻画需要独立证明。一般相互作用理论还必须检查多点正性。矩阵留数见[反射正性 §2](../notes/reflection-positivity.md)，接触项为何仍影响碰撞见[乘积奇性 §2–4](../notes/ope-singularities.md)，实时间重构的四项条件见[场论公理 §7](../notes/topos-trace-qft.md)。

---

上篇 [3 · BV 积分何时是相对迹](03-relative-trace.md)　｜　续篇 [4A · 导出 GNS](04a-derived-gns.md)　｜　下篇 [5 · 振幅究竟能恢复什么](05-reconstruction.md)
