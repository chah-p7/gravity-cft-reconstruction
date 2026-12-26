# Einstein 扭曲形式复形的有限次上同调

[尺度消元与相对读出](Einstein_Scale_zh.md) · [共形变分检查](check_einstein_scale.py) · [有限方向检验](../tests/test_einstein_koszul.py)

**命题。** 设 $M$ 是闭、非空、定向的光滑三维流形，$a,\ell>0$，$X$ 是全部光滑黎曼度规构成的开集。令

$$
S(g)=a\int_M(R_g+2/\ell^2)\,dV_g,\qquad \delta=dS\wedge,\qquad D_S=\delta+\hbar d .
$$

采用[主文](Einstein_Scale_zh.md)的实 Bastiani 光滑形式，允许乘任意光滑函数；形式级数只有非负幂。则无论是否存在临界度规，都有

$$
\boxed{H^q(\Omega^\bullet(X)[[\hbar]],D_S)=0\quad\text{对每个有限 }q\ge0.}
$$

这里是核等于实际像，不取闭包。证明先固定 $q$，再在临界点附近选出 $N=q+1$ 个方向。在这 $N$ 个方向上构造 $\delta$ 的局部原像即可，无须给整个度规 Hessian 求逆。最后才恢复 $\hbar d$。

## 1　临界度规处任意大的非退化块

若 $dS(g_0)=0$，对协变度规变分 $h$ 的一阶公式为

$$
0=dS_{g_0}(h)=a\int_M\left\langle -\operatorname{Ric}_0+
\left(\tfrac12 R_0+\ell^{-2}\right)g_0,h\right\rangle\,dV_0 .
$$

因 $M$ 闭，无边界项。取迹得 $R_0=-6/\ell^2$，于是 $\operatorname{Ric}_0=-2g_0/\ell^2$。取 $\Delta=\operatorname{div}\nabla$。共形变换给出 $R_{e^{2u}g_0}=e^{-2u}(R_0-4\Delta u-2|\nabla u|^2)$，积分分部得

$$
S(e^{2u}g_0)=a\int_M\left(e^uR_0+2e^u|\nabla u|^2+2\ell^{-2}e^{3u}\right)dV_0 .
$$

取 $u=tf+wh$，在 $(0,0)$ 对 $t,w$ 求混合导数：

$$
\mathcal B(f,h)=a\int_M\left(4\langle\nabla f,\nabla h\rangle+12\ell^{-2}fh\right)dV_0 .
$$

对任意非零实光滑函数 $f$，$\mathcal B(f,f)>0$，常数方向也不例外。取 $N$ 个线性无关的光滑函数 $f_i$（例如支撑在互不相交小球内的非零函数），矩阵 $(\mathcal B(f_i,f_j))$ 可逆。这里没有断言整个 Hessian 正定，也不需消去规变零模。

## 2　只解有限个未知量

取点态自伴对数图 $g=g_0\exp(2H)$，按 $g_0$ 自伴端同态分解 $H=\sum_i t_i f_i I+z$。补空间 $Z$ 可取为上述有限维子空间的 $L^2(g_0)$ 正交补：有限个连续线性泛函和可逆 Gram 矩阵给出连续投影。令 $F_i(t,z)=\partial_{t_i}S(t,z)$。则 $F(0,0)=0$，$\partial_t F(0,0)$ 正是第 1 节的可逆矩阵。

对 $F(t,z)-y=0$ 应用[Glöckner，注 1.9、定理 5.2](https://arxiv.org/abs/math/0511218v2)：参数为 $(z,y)\in Z\times\mathbb R^N$，未知量 $t$ 只在 Banach 空间 $\mathbb R^N$ 中。所用映射光滑，因为标量曲率及体积密度光滑依赖度规的有限阶导数，积分在紧流形上进行。由此可解得光滑的 $t=t(y,z)$，得到局部坐标 $(y,z)=(F(t,z),z)$。将像缩小为 $B_\varepsilon(0)\times W$，保证径向线段都在图中。未使用一般的 Fréchet 逆函数定理。

## 3　固定原标架的局部原像

只改写系数的自变量，**保留原图的 $dt_i$ 和 $Z$ 向量槽**。在原图的分解下有

$$
dS=\sum_{i=1}^N y_i\,dt_i+\eta,\qquad
\eta=(d_zS)_{t\text{ 固定}},\qquad \iota_{\partial_{t_i}}\eta=0 .
$$

这里不能将 $dt_i$ 简单换成 $dy_i$。把 $q$ 形式写成有限和 $\sum_I dt_I\wedge\omega_I(y,z)$，$\omega_I$ 只接收 $Z$ 方向的向量。称 $v=|I|$ 为纵向次数。记 $e_i=dt_i\wedge$、$c_i=\iota_{\partial_{t_i}}$，定义

$$
\delta_0=\sum_i y_i e_i,\qquad b=\sum_i c_i\partial_{y_i}^{\rm coeff},\qquad
E_y=\sum_i y_i\partial_{y_i}^{\rm coeff} .
$$

上标表示只对系数求导。用 $c_i e_j+e_j c_i=\delta_{ij}$、$\sum_i e_i c_i=v$，得

$$
b\delta_0+\delta_0 b=E_y+\sum_i c_i e_i=E_y+N-v .
$$

当 $v<N$，定义

$$
(J_v\omega)(y,z)=\int_0^1 u^{N-v-1}\omega(uy,z)\,du .
$$

对固定向量槽做标量积分；紧区间上可逐次求导，所得形式仍联合光滑。对 $u^{N-v}\omega(uy,z)$ 求导积分，得 $(E_y+N-v)J_v=1$。若 $\delta_0\omega=0$，则对 $u>0$ 有 $\delta_0(y)\omega(uy,z)=u^{-1}\delta_0(uy)\omega(uy,z)=0$，故 $\delta_0 J_v\omega=0$。因此

$$
\delta_0\omega=0,\quad v<N\quad\Longrightarrow\quad \omega=\delta_0 bJ_v\omega .
$$

现在设 $\delta\omega=0$，取最高纵向分量 $\omega_v$。因 $\delta=\delta_0+\eta\wedge$，后项不增加纵向次数，所以 $\delta_0\omega_v=0$。减去 $\delta(bJ_v\omega_v)$ 消去此分量，新余项仍闭，且只能有更低的纵向次数。到 $v=0$ 时上述等式直接给出余项为零。由 $v\le q<N$，此有限下降过程给出局部光滑原像。非临界点附近直接取满足 $dS(V)=1$ 的向量场，使用 $\delta\iota_V+\iota_V\delta=1$ 即可。

**为什么必须先固定次数？** 在 $v=N$ 的纵向顶次常数上，$E_y+N-v$ 为零，不能求逆。只取一个尺度时 $dy$ 正是这个例外，主文的投影给 $P(1)=1$。这里每个 $q$ 都重新选取 $N>q$，不是把一维收缩迭代无穷次。

## 4　只对 $\delta$ 粘合，再逐阶恢复 $\hbar d$

对于第 3 节所得的开覆盖，可以在本题的 $X$ 上直接构造光滑分割。固定背景度规，闭流形上的光滑张量空间的 Fréchet 拓扑由递增的整数阶 Sobolev 范数给出。在每个点取一个闭包仍落在所属开集内的 Sobolev 小球。将该范数的平方代入实光滑截断，得到 $0\le b_i\le1$，支撑在该开集，并在更小的开球上恒为一。截面空间可分、可度量，故这些更小的球有可数子覆盖。置

$$
\rho_i=b_i\prod_{j<i}(1-b_j).
$$

每点附近从某个 $b_i=1$ 开始，所有后项恒为零。望远镜相消得 $\sum_i\rho_i=1$，且和局部有限。没有假设任意 Fréchet 流形都存在光滑分割。

若 $q>0$ 且 $\delta\omega=0$，在各开集取 $\delta\beta_i=\omega$，则 $\sum_i\rho_i\beta_i$ 为全局原像，乘积按零延拓。这一步用的是 $\delta$ 的 $C^\infty$ 线性，直接对 $D_S$ 粘合会多出 $\hbar\,d\rho_i\wedge\beta_i$。$q=0$ 时局部闭元已经为零。

若 $D_S\omega=0$，写 $\omega=\sum_{j\ge0}\hbar^j\omega_j$。对 $q>0$，从 $\beta_{-1}=0$ 开始递归解

$$
\delta\beta_j=\omega_j-d\beta_{j-1}\qquad(j\ge0).
$$

$j=0$ 时右边 $\delta$-闭；其后由 $\delta d=-d\delta$、$\delta\omega_j=-d\omega_{j-1}$ 和 $d^2=0$ 知每一步右边都 $\delta$-闭。故每步都有全局解，且 $D_S\sum_j\hbar^j\beta_j=\omega$。$q=0$ 时对系数依次使用 $\ker\delta|_{\Omega^0}=0$。全程没有反演 $\hbar$。

## 5　等变范围及其限制

对作用神经的每层 $G^p\times X$，把群方向并入水平槽，分割从 $X$ 拉回。沿有限个 $y$ 方向的构造不依赖群坐标，故能在整个群因子上操作，每层的形式上同调均为零。按神经次数过滤主文的总复形，先取 $D_S$ 上同调的第一象限谱序列第一页为零。每个总次数仅有有限层，故总上同调也为零。由主文的链同伦等价，消元后的总复形同样正合。

分割无须严格等变。因此本论证**没有**证明严格不变子复形正合，也没有构造自然的严格等变连续收缩。它不适用于未经另证的局部泛函、分布形式、半无限形式或 BV 多向量模型。关于无穷维普通形式与 BV 分次的差别，可参看 [Johnson-Freyd，注 2.4](https://arxiv.org/abs/1206.5319v4)。没有顶次本身不足以证明消失：若 $S$ 恒定，常数仍然闭。这里用到了临界点处的任意大非退化块和允许光滑分割的形式空间。
