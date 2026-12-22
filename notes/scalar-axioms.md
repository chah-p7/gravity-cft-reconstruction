# 从点源的表示对象到满足场论公理的自由标量场

[目录](../README.md) · [可表性](point-source.md) · [OPE 与唯一性](free-ope.md) · [接触项](ope-singularities.md)

在表示对象与真实场论之间有一个可以检验的步骤。固定一个欧氏正时间点，把从该点发出的所有有限阶源同平面的镜像配对。哪些源的范数为零？这些源能否生成整个单粒子 Hilbert 空间？

**定理。** 令时空维数 $d\ge 3$，$n=d-1$，$m\ge 0$，$\hbar>0$ 为实数。取实标量、平直欧氏动力学算子 $P_m=-\Delta_E+m^2$、衰减的 Green 核，采用中心高斯自由场及其真空正规序。对每个 $a>0$，在 $y=(a,0)$ 处都有

$$
\boxed{
[Q_y[-1],E_{P_m}]
\cong K_y/P_m K_y
\hookrightarrow
\mathcal H_1=L^2\left(\mathbb R^n,\frac{d^n p}{(2\pi)^n 2\omega_p}\right),
\qquad \omega_p=\sqrt{|p|^2+m^2}.
}
$$

箭头保持下文的反射内积，像稠密。对称代数取玻色内积完备化后得到全 Fock 空间。对应场满足 Wightman 公理，其局域 Weyl 网满足同位性、Poincaré 协变、类空局域性、可加性与时间片公理。第 6 节展示另一种同样可表的动力学不能通过反射正性检验。

这里 $Q_y$ 是[点源定理 B](point-source.md)平移到 $y$ 的右模复形。反射和核都是指定的物理数据。无质量情形若只假定调和性、基本算符值奇性与真空衰减，分离点的高斯性也可由[可去奇点论证](free-ope.md)推出。下文用 Wick 公式选择基本场关联函数在所有对角线上的具体分布实现。

## 1. 从基本解到反射配对

约定空间 Fourier 变换 $\widehat f(t,p)=\int e^{-ip\cdot x}f(t,x)\,d^n x$。令 $P_m G_m=\delta$，$C_m=\hbar G_m$。对时间动量积分，或解一维 Green 方程并匹配导数跳跃，得

$$
C_m(t,x)=\hbar\int
e^{ip\cdot x-\omega_p|t|}\,d\nu_m(p),
\qquad d\nu_m(p)=\frac{d^n p}{(2\pi)^n 2\omega_p}.
$$

等式在温和分布意义下成立。$m=0$ 时原点附近 $d\nu_0$ 的径向因子是 $r^{n-2}dr$，$n\ge2$ 保证可积。整个欧氏动量空间的 Fourier 乘子 $\hbar/(p_0^2+|p|^2+m^2)$ 正、局部可积且至多多项式增长，定义连续正型协方差。$m=0$ 时 $G_0=1/((d-2)|S^{d-1}|\,|x|^{d-2})$。衰减条件排除附加齐次解，因两解之差是全空间光滑解，温和情形用 Fourier 支撑或调和 Liouville 定理即可。

记 $\theta(t,x)=(-t,x)$。对正时间内紧支撑的测试函数 $f,g$，内积取第一变量反线性。直接积分得到

$$
\begin{aligned}
B(f,g)
&=\iint \overline{f(t,x)}\,C_m(t+s,x-z)g(s,z)
\,dt\,dx\,ds\,dz\\
&=\langle Tf,Tg\rangle_{\mathcal H_1},\\
Tf(p)&=\sqrt{\hbar}\int_0^\infty e^{-t\omega_p}\widehat f(t,p)\,dt .
\end{aligned}
$$

由于镜像与原支撑严格分离，$B$ 还可作用于正时间紧支撑的点源及其任意有限阶导数。可以用测试函数逼近这些分布，核在相应的支撑积上光滑，且 $T$ 的积分在动量端有共同的指数控制。

## 2. 核恰为运动方程，像恰好稠密

取任意多项式 $A$，分布导数给出

$$
T(A(\partial)\delta_y)(p)
=\sqrt{\hbar}\,e^{-a\omega_p}A(\omega_p,ip).
$$

**核。** $A$ 若是 $m^2-z_0^2-\sum z_i^2$ 的倍数，像为零。反过来，若像为零，则连续性给出 $A(\omega_p,ip)=0$ 在实动量上恒成立。对 $z_0$ 作多项式除法，余式代入后为 $b(p)+\omega_p c(p)$。平方得到

$$
b(p)^2=(p_1^2+\cdots+p_n^2+m^2)c(p)^2 .
$$

右边括号中的多项式在 $n\ge2$ 时非常数且无重因子，因其与全部偏导没有公共非常数因子。由唯一分解，$b=c=0$。代换 $z_j=ip_j$ 在复多项式环上可逆，故原余式为零。这就证明 $\ker(T|_{K_y})=P_mK_y$，精确识别了余表示对象给出的商。

**稠密性。** 若 $h\in\mathcal H_1$ 与这个像正交，有限复测度 $d\mu=\overline h\,e^{-a\omega_p}d\nu_m$ 的全部空间矩为零。Cauchy–Schwarz 给出 $\int e^{b|p|}|d\mu|<\infty$ 对 $0<b<a$ 成立。其 Fourier 变换在管域 $|\operatorname{Im}z|<a$ 全纯，原点的全部 Taylor 系数为零，故恒为零。有限测度的 Fourier 唯一性给出 $h=0$。甚至只取空间导数，像也稠密。

由此还得到正时间平移算子

$$
T(A(\partial)\delta_{(a+s,0)})=e^{-s\omega}T(A(\partial)\delta_y),\qquad s\ge0 .
$$

因此 $U_s=e^{-s\omega}$ 为强连续自伴压缩半群，$U_0=1$，$U_sU_t=U_{s+t}$。这里 $a>0$ 不能遗忘。令 $a\downarrow0$ 时单位点源的像一般已无有限范数，实时间的点场要按算符值分布处理。

## 3. 全部多项式的反射正性

**基本场在对角线上的选择。** 由 $C_m$ 定义 $S_0=1$，奇数点为零，偶数点为配对积之和。每个配对使用互不重叠的变量组，乘积是分布外张量积再作置换，因而良定义。由公式可见它们满足欧氏不变性、置换对称性和温和性。若 $|C_m(f,g)|\le c\,p(f)p(g)$，$p$ 为一个连续 Schwartz 半范数，则

$$
|S_{2k}(f_1,\ldots,f_{2k})|
\le (2k-1)!!\,c^k\prod_i p(f_i).
$$

**一个更强的唯一性检验。** 若将线性 Schwinger–Dyson 方程作为温和分布的等式，另要求 $S_0=1$、$S_1=0$ 和上面所选的中心真空的单变量衰减，则 Wick 解唯一。事实上，对任意 $i$，

$$
(P_m)_{x_i}S_N=\hbar\sum_{j\ne i}\delta(x_i-x_j)
S_{N-2}(\widehat i,\widehat j).
$$

等号右边各项都是独立变量块的张量积。逐对使用 $P_m C_m=\hbar\delta$ 即验证 Wick 解。低阶解相同的两个候选在第 $N$ 阶之差被每个 $(P_m)_{x_i}$ 消灭。Fourier 变换后若 $m>0$，乘子处处非零。若 $m=0$，变换支撑在所有动量同时为零处，故差是多项式。要求涂抹后单独平移一个插入至无穷远时趋于零排除了这项，Wick 解的衰减见本节末尾。归纳完成。这个检验比只给出穿孔邻域的奇性更强，对复合插入另加的重整化条件仍需检验。

**反射正性。** 将一个正时间的多项式写成 Wick 单项式的线性组合。做法是逐项减去内部配对，降低次数，所以总能完成。写 $F_f=:\phi(f_1)\cdots\phi(f_k):$，$\Theta$ 表示反射并复共轭。两个正规序块之间只剩跨块配对，故

$$
\langle(\Theta F_f)F_g\rangle
=\mathbf1_{k=l}\sum_{\sigma\in S_k}
\prod_{i=1}^k\langle Tf_i,Tg_{\sigma(i)}\rangle .
$$

右端正是 $\sqrt{k!}\operatorname{Sym}(Tf_1\otimes\cdots\otimes Tf_k)$ 与相应向量的 Fock 内积，其中 $\operatorname{Sym}$ 是正交对称投影。于是任意有限线性组合都有非负的反射范数。一般正时间多变量测试核由有限外积和稠密逼近，结论由连续性延伸。这里的正规序首先指已涂抹场的多项式。对固定正时间点上的 jet 态可直接使用右端的 Fock 极限，未使用 $C_m(0)$。

结合第 2 节的稠密性，商去零向量并完备化恰得到

$$
\mathcal H=\Gamma_s(\mathcal H_1)=
\bigoplus_{k\ge0}^{\ell^2}\operatorname{Sym}^k\mathcal H_1.
$$

时间半群变为 $\Gamma_s(e^{-s\omega})$。欧氏聚类也可直接检查。将两组有界支撑的测试插入拉远时，每个跨组配对由 $C_m$ 在无穷远衰减而趋零，只余组内配对。对 Schwartz 插入也可用 $d$ 维动量乘子乘两个测试函数为 $L^1$，再用 Riemann–Lebesgue。下面直接构造实时间理论，不依赖未经检查的解析重建假设。

## 4. Wightman 场的直接构造

在 Lorentz 时空取度规号差 $(+,-,\ldots,-)$，令 $p\cdot X=\omega_p t-p\cdot x$。对 Schwartz 函数 $f$ 定义正能壳限制

$$
Lf(p)=\sqrt{\hbar}\int e^{i p\cdot X} f(X)\,d^dX .
$$

在全体有限粒子向量组成的稠密域 $\mathcal D_{\mathrm{fin}}$ 上取

$$
\Phi(f)=a^\dagger(Lf)+a(L\overline f),
\qquad [a(h),a^\dagger(k)]=\langle h,k\rangle .
$$

这里 $a$ 反线性，$\hbar$ 已吸收到 $L$。真空为第零层的 $\Omega=1$。

**场、定义域和正性。** 壳测度局部有限且多项式有界，$L$ 从 Schwartz 空间连续映入 $\mathcal H_1$。对第 $k$ 层向量，产生和湮灭项分别受 $\sqrt{k+1}\|Lf\|$ 和 $\sqrt{k}\|L\overline f\|$ 乘向量范数控制。故域不变，场是线性温和算符值分布，$\Phi(f)^*$ 在共同域上限制为 $\Phi(\overline f)$。Hilbert 内积给出 Wightman 正性。对实 $f$，反复作用于粒子数不超过 $k$ 的向量，范数至多增加因子 $(2\|Lf\|)^r\sqrt{(k+r)!/k!}$。有限粒子向量是解析向量，故由 Nelson 定理实场本质自伴。

**协变、谱和真空。** 在正能质量壳上，$d\nu_m$ 是 $\theta(p^0)\delta(p^2-m^2)d^dp/(2\pi)^n$ 所诱导的测度。因而

$$
(u(b,\Lambda)h)(p)=e^{ip\cdot b}h(\Lambda^{-1}p)
$$

给出正时向固有 Poincaré 群的强连续幺正表示。可先在避开壳尖的光滑紧支撑函数上用支配收敛，再用稠密性。对其二次量子化 $U=\Gamma_s(u)$，换元得 $U\Phi(f)U^{-1}=\Phi(f\circ(b,\Lambda)^{-1})$。各层的总动量是正能动量之和，故平移谱在闭正向光锥。真空不变，且每个正粒子数层的总能量几乎处处严格正，包括无质量情形，故平移不变向量只有真空线。

**循环性和不可约性。** 壳上任意避开尖点的紧支撑光滑函数都能在壳的邻域延拓，加截断再作逆 Fourier 变换，故 $L\mathcal S$ 稠密。负能壳与这些紧集分离，可令延拓在负能壳上为零，从而 $\Phi(f)$ 只含产生部分。重复作用生成稠密的有限粒子积，得到真空循环性。更强地，对每个这样的壳上函数，可在负能壳上指定共轭反射的值以得到实测试函数，故实测试函数的 $L$ 像在底层实 Hilbert 空间中稠密。与全部 Weyl 算子对易的有界算子也与全部单参数群的生成元在其域上对易。对 $h,ih$ 取线性组合可见它把真空送入全部湮灭算子的共同核，即真空线。由循环性它只能为标量。

**局域性。** 真空二点函数为

$$
W_2(X)=\hbar\int e^{-ip\cdot X}d\nu_m(p).
$$

它在时间下半平面有解析延拓，取 $t=-is$，$s>0$ 时正好得到第 1 节的 $C_m(s,x)$。全体有序多点函数由交换产生与湮灭项得 Wick 配对，所以在严格有序的虚时间上也回到第 3 节的函数。对易子是标量分布

$$
[\Phi(X),\Phi(Y)]=(W_2(X-Y)-W_2(Y-X))\mathbf 1.
$$

其空间 Fourier 变换为 $-i\hbar\sin(\omega_p t)/\omega_p$，解 Klein–Gordon 方程，初值为零，初速度为 $-i\hbar\delta_0$。由波动方程的有限传播速度，支撑在闭因果锥内。可先对光滑紧支撑近似初值用能量估计，再在分布极限取支撑。因此类空分离的场对易，并有 $[\Phi(t,x),\partial_t\Phi(t,y)]=i\hbar\delta(x-y)$。对分离的两组测试插入沿空间拉远，每个跨组壳上配对也由可积性趋零，得到实时间的空间聚类。

这些论证直接使用了 Hilbert 空间版本的 Wightman 公理。这里的唯一真空不要求正质量间隙。无质量场恰好没有该间隙。

## 5. 可观测量网与时间片

对开集 $O$，令 $\mathfrak A(O)$ 为实 $f\in C_c^\infty(O)$ 的有界 Weyl 算子 $\exp(i\overline{\Phi(f)})$ 生成的 von Neumann 代数，横线在这里指闭包。Fock 上的 Weyl 关系由标量对易子在解析向量上指数化得到。于是包含关系给出同位性，前节表示给出协变性，类空分离时 Weyl 相位为一，两个代数逐元素交换。对开覆盖取紧支撑上的有限单位分解，再用 Weyl 关系把一项写成有限项之积乘标量相位，得可加性。

**时间片。** 令 $P_L=\partial_t^2-\Delta_x+m^2$，则 $L(P_L h)=0$。对实紧支撑 $f$，令 $R f,A f$ 分别为推迟和超前解。给定任意包含整张 Cauchy 平面的时间带 $O=\{t_-<t<t_+\}$，取平滑 $\chi$，在带内从 $0$ 变到 $1$，带外分别恒定。设

$$
h=(1-\chi)R f+\chi A f,\qquad
g=f-P_Lh=[P_L,\chi]\,(R-A)f.
$$

因果支撑和时间截断使 $h$ 紧支撑，$g$ 紧支撑于时间带内。故 $\Phi(f)=\Phi(g)$，于是 $\mathfrak A(O)=\mathfrak A(\mathbb R^{1,n})$。同样的证明适用于任意光滑类空 Cauchy 面的开邻域。只需让过渡发生在邻域内，在源的因果影响区中用两张分居原面两侧的相邻 Cauchy 截面夹住过渡。具体地，对面 $t=s(x)$，$J(\operatorname{supp} f)$ 与面相交于紧集；先取面上下的常时间平移 $\pm1$，它们之间与该因果影响区的交集仍紧（两张平移面仍为 Cauchy 面）。在此紧集上取足够小的统一平移量 $\epsilon>0$，以 $\chi=\chi_0((t-s(x))/\epsilon)$ 实现截断。过渡区落在邻域内的要求只需在因果影响区满足。

## 6. 可表性不会强迫正性

取 $0<m_1<m_2$，改用 $\widetilde P=P_{m_1}P_{m_2}$。点源函子仍由同一个 $Q_y$ 余表示，欧氏协方差的 Fourier 乘子仍为正。但

$$
\hbar\widetilde P^{-1}
=\frac{C_{m_1}-C_{m_2}}{m_2^2-m_1^2}
$$

在这里用卷积核记号。取正时间内的非零非负紧支撑光滑函数 $h$，令 $f=P_{m_1}h$。分部积分没有边界项，$T_{m_j}f=(m_1^2-m_j^2)T_{m_j}h$。第二个质量的像在零空间动量处非零，故

$$
\widetilde B(f,f)=-(m_2^2-m_1^2)\|T_{m_2}h\|^2<0.
$$

反射正性已经在一次插入上破坏。这排除了对整个点源函子作无条件幺正场论解释。关于一般有理传播子的结果见 [Arici 等，Reflection positivity in higher derivative scalar theories](https://arxiv.org/abs/1712.04308)。

## 7. 适用范围与文献

以上把经典自由场构造与点源余表示放在同一条证明中。第 2 节的核与稠密性检验说明，构造出的 Hilbert 空间确实是点源商在给定反射内积下的完备化。第 4、5 节的实时间场和局域网使用标准自由场方法。这里没有构造所有复合算子在碰撞处的唯一重整化，也没有证明非线性引力满足这些公理。

- [Preskill, Quantum Field Theory, Chapter 1](https://www.preskill.caltech.edu/notes.html) 讨论自由标量场、协变性与 Wightman 公理。
- [Fewster–Rejzner, Algebraic Quantum Field Theory](https://arxiv.org/abs/1904.04051) 讨论代数量子场论的公理、表示与自由场。
- [Gwilliam–Rejzner, Relating nets and factorization algebras of observables](https://arxiv.org/abs/1711.06674) 比较自由理论的可观测量网与因子化代数。
- [可复现测试](../tests/test_point_sources.py) 中的有限模 Gram 矩阵只检验收缩系数与时间半群。连续反射正性的证明见第 1 至 3 节。

---

[第 4 卷 · 反射正性怎样产生物理态](../proofs/04-positivity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[算子乘积的奇性与接触项](ope-singularities.md)
