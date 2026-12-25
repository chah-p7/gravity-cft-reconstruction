# 三维环面引力的非微扰返回项与实时间响应

[约化模型](York_Torus_zh.md) · [复算](check_york_echo.py)

**问题。** 在同一个环面宇宙中能否找到两种扭曲取值，使一个给定观测量的局部幂级数逐阶相同，但精确答案不同？能。选取固定共形模的返回核，短时差异是超越所有幂次的指数项。在对数 York 时间的波响应中，出现同一缝合长度决定的首个奇性。本文使用前篇的标量排序和线角色，不将谱滤波时间当成引力的物理时间。

## 1　一个严格的非微扰谱观测量

沿用 $H_k=\hbar\sqrt{\Delta_k}$，其中 $\Delta_k$ 是模曲面上的正 Laplace 算子，$P:z\mapsto z+1$ 的角色为 $e^{2\pi ik/6}$。在双曲面积测度下取核。用无量纲单位，固定 $\tau>0$，取
$$
F_k(\tau,\hbar;z)=\langle z|\exp(-\tau H_k^2/\hbar)|z\rangle
=K_k(t;z,z),\quad t=\tau\hbar .
$$
这是局部谱测度的 Gaussian 滤波，等式明确指定了半经典尺度。若用与 $\hbar$ 无关的固定无量纲热时间，则应称短时非微扰。$|z\rangle$ 表示分布核的取点，非归一化态。对标准区域内一点，局部标架变换在对角核上抵消。此处取 $k=1,2$，两种扇区都具有离散谱。

**定理。** 对 $z=iy$，$y>\sqrt2$，令
$$
d_1=2\operatorname{arsinh}(1/(2y)),\quad
d_2=\min\{2\operatorname{arsinh}(1/y),2\log y\}.
$$
则 $d_2>d_1$，且
$$
\boxed{
F_1-F_2=
\frac{1}{2\pi t}\sqrt{\frac{d_1}{\sinh d_1}}\,
e^{-d_1^2/(4t)}(1+O(t)).
}
$$
特别地每个有限阶 $N$ 都有 $F_1-F_2=o(\hbar^N)$，但固定充分小的正 $\hbar$ 时差异严格为正。对 $z=2i$，
$$
d_1=0.4949329231\ldots,\quad
F_1-F_2\sim\frac{0.1559646112}{\tau\hbar}
\exp\left(-\frac{0.06123964959}{\tau\hbar}\right).
$$

**证明。** 对 $\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$，若 $c\ne0$，则 $\operatorname{Im}\gamma(iy)=y/(c^2y^2+d^2)\le1/y$，位移至少 $2\log y$，反演 $S$ 达到此界。若 $c=0$，位移为 $2\operatorname{arsinh}(|n|/(2y))$。由 $y^2>2$ 得最短非平凡标签恰为 $P,P^{-1}$，其次长度为 $d_2$。

前篇的镜像和中，恒等标签逐点抵消。两个最短标记的系数差为 $2\cos(\pi/3)-2\cos(2\pi/3)=2$。其余项由双曲热核上界 $h_t(r)\le C t^{-1}e^{-r^2/(4t)}$ 及轨道点指数计数控制。具体地，对 $t\le1$ 提出 $t^{-1}e^{-d_2^2/(4t)}$，剩余项由可求和的 $C e^{-(r^2-d_2^2)/4}$ 支配。对固定 $r>0$，在前篇的热核积分中令 $v=(u^2-r^2)/(4t)$，则 $\cosh u-\cosh r\sim 2tv\sinh(r)/r$。Taylor 展开并以指数尾控制余项得
$$
h_t(r)=\frac1{4\pi t}\sqrt{\frac r{\sinh r}}e^{-r^2/(4t)}(1+O(t)).
$$
代入即证。若改取 $F_k-F_l$，只需用 $2(\cos(\pi k/3)-\cos(\pi l/3))$ 取代系数 2。由此还能读出最短缝合长度
$$
d_1^2=-4\lim_{t\downarrow0}t\log|F_1-F_2|.
$$

## 2　同一效应在真正 York 时间中的位置

记 $s=\log(T_2/T_1)>0$，实时间传播为 $U_k(s)=e^{-is\sqrt{\Delta_k}}$。取可由传播及其伴随直接构造的局部响应
$$
W_k(s;z)=\left\langle z\left|\frac{\sin(s\sqrt{\Delta_k})}{\sqrt{\Delta_k}}\right|z\right\rangle,\qquad
\partial_s W_k=\operatorname{Re}U_k(s;z,z).
$$
这里实部指 Hermitian 部分。核按时间分布理解。只对差作点测量，恒等标签已抵消。有限传播速度适用于这两个波核，不能推断整个正频复传播核在到达前为零。

**定理。** 在 $s<d_1$，$W_1-W_2=0$。在 $d_1<s<d_2$，
$$
\boxed{W_1-W_2=2\,J(s,d_1),}
$$
其中用 $J_1$ 表示第一类 Bessel 函数，置
$$
J_0^{\rm sh}(s,r)=\frac{\mathbf1_{s>r}}{2\sqrt2\pi\sqrt{\cosh s-\cosh r}},
$$
$$
J(s,r)=J_0^{\rm sh}(s,r)-
\frac12\int_r^s
\frac{u J_1(\tfrac12\sqrt{s^2-u^2})}{\sqrt{s^2-u^2}}
J_0^{\rm sh}(u,r)\,du\qquad(s>r),
$$
且 $s<r$ 时 $J=0$。特别地
$$
W_1-W_2=\frac{(s-d_1)^{-1/2}}{\sqrt2\pi\sqrt{\sinh d_1}}+
O((s-d_1)^{1/2})
\quad(s\downarrow d_1,\ s>d_1).
$$

**证明。** 先在双曲平面上验证核。对正算子 $D$ 的正弦响应 $J_D$ 有
$$
e^{-tD}=\frac{1}{2\sqrt\pi\,t^{3/2}}\int_0^\infty u e^{-u^2/(4t)}J_D(u)\,du ,
$$
由标量 Gaussian 积分分部积分得到。令 $D=\Delta_{\mathbb H}-1/4$，代入 $J_0^{\rm sh}$ 逐项恢复前篇的 $e^{t/4}h_t$。以 $u^2$ 为变量的 Laplace 变换唯一性给出该移位响应。最后要消除移位。令 $p=1/(4t)$，则热核额外因子 $e^{-t/4}=e^{-1/(16p)}$ 在变量 $u^2$ 上对应与
$$
\delta_0(v)-\frac{J_1(\sqrt v/2)}{4\sqrt v}\mathbf1_{v>0}
$$
作卷积。逐项展开 Bessel 级数即可验证变换。换回 $u$ 得到上式的 $J$。修正核在 $s=u$ 处有界，故积分项为 $O(\sqrt{s-r})$，不消掉首项奇性。再按几何标签取像，任意有限时间区间仅有限多个群元有贡献。由 §1 的位移分类即证。

当 $z=2i$ 时第一次非零响应对应
$$
\frac{T_2}{T_1}=e^{d_1}=\frac{9+\sqrt{17}}8=1.6403882032\ldots.
$$
这是模空间波响应的到达时间。它不代表局域引力子或时空虫洞。将时间或模参数涂抹，会把分布奇性展宽。

## 3　返回项能否从真实演化测得

由谱演算可直接得到
$$
F_1-F_2=
\frac1{\sqrt{\pi t}}\int_0^\infty e^{-s^2/(4t)}
\partial_s(W_1-W_2)\,ds.
$$
严谨地先以光滑空间测试函数配对，再取已平滑热核的对角。这个公式把两个计算联系起来。零时间附近波核之差消失，所有局部幂级数都相同，Gaussian 权却会采到第一个返回奇性，生成指数小项。也可以从 §2 的首项独立算出 §1 的系数。

**限定。** 比较的是两种允许的全局边界条件，局部 Hamiltonian 表达式相同。这个指数项来自非平凡的模群路径。没有证明存在新 Einstein 鞍点，也没有证明所有物理量的微扰展开相同。前篇的全局热迹在尖端汇集了任意短的平移，确实会在幂次项上区别角色。固定 $z$ 的估计对 $y\to\infty$ 不一致。若只允许平凡角色，单个扇区内最短两支相对恒等像的系数仍为 2，局部结论照样成立。

## 4　复算与背景

运行 `python -B research/check_york_echo.py`，需要 SciPy。程序核对小整矩阵中的最短位移、波前系数以及四个时间尺度上单个镜像的直接热核与波响应积分。它没有用有限枚举代替 §1 的全群尾估计。

- [Carlip，环面引力的模群与算子排序](https://arxiv.org/abs/gr-qc/9209011)。
- [双曲平面热核积分](https://arxiv.org/abs/hep-th/0607126)。本文的波核从该积分反演。
