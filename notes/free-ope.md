# 点源如何决定自由标量场的算符乘积

[返回目录](../README.md) · [点源上同调与可表性](point-source.md) · [自由场的公理](scalar-axioms.md) · [碰撞与接触项](ope-singularities.md)

在 $d>2$ 维欧氏空间，一个点源能否决定它周围的全部算符关系？需要先说明点源的强度是在哪些实验中测定的。只给出真空二点函数，答案是否定的。若同一个单位算子系数在**任意其余分离插入**下都成立，加上调和性与无穷远条件，全部分离点关联函数就由它唯一决定。第 3 节从这个假设推出 Wick 配对。第 4 节把同一源强读作径向量子化的对易子。

全篇取实标量场，算子空间复化，$\hbar>0$。固定

$$
P=-\Delta,\qquad
h=\frac{d-2}{2},\qquad
G(x)=\frac{|x|^{2-d}}{(d-2)|S^{d-1}|},\qquad C=\hbar G .
$$

这里 $G$ 是满足 $PG=\delta_0$ 的衰减基本解，$C$ 是协方差。归一化来自 $-\int_{|x|=r}\partial_r G\,dS=1$。结论适用于 $\phi$ 生成的扇区。其他场的存在、复合算子的接触反项和一般相互作用的唯一性都需要另行讨论。

## 1. 穿孔解、点源和线性算子

令 $K_0$ 为原点支撑的分布，记

$$
V=H^1[K_0\xrightarrow{P}K_0]=K_0/PK_0
$$

其中两项在次数 $0,1$。记 $\mathrm{Sol}(B)$ 为原点小球上的光滑调和解，$\mathrm{Sol}^{\mathrm{ext}}(B^\times)$ 为穿孔球上能延拓为球上分布的调和解。以下可取原点的芽。

**命题 1.** 有互逆的自然映射

$$
\frac{\mathrm{Sol}^{\mathrm{ext}}(B^\times)}{\mathrm{Sol}(B)}
\quad\underset{J\mapsto (G*J)|_{B^\times}}{\overset{u\mapsto[P\widetilde u]}{\rightleftarrows}}\quad
V.
$$

**证明。** 任取分布延拓 $\widetilde u$，则 $P\widetilde u$ 支撑在原点。不同延拓的差属于 $K_0$，故像在商中相同。若 $P\widetilde u=PT$，其中 $T\in K_0$，则 $\widetilde u-T$ 是全邻域内的分布调和解，由椭圆正则性光滑。反之，$J$ 支撑紧，故 $G*J$ 良定义且 $P(G*J)=J$。更换 $J$ 为 $J+PT$ 只使解增加 $T$，限制到穿孔球后不变。证毕。

这里的增长条件很实质。有限阶点源只能给出有限个奇异多极项。任意穿孔解还可能有本性奇点，例如整个调和函数 $e^{x_1}\cos x_2$ 的 Kelvin 变换在正 $x_1$ 轴上按 $r^{2-d}e^{1/r}$ 增长，无法由有限个多极项与光滑函数相加得到。

每个点支撑分布是 Dirac 分布的有限个导数之和。取

$$
j_\alpha=[(-\partial)^\alpha\delta_0],\qquad
j_\alpha(f)=\partial^\alpha f(0)\quad (\Delta f=0).
$$

用 $\phi_\alpha$ 表示相应的 $\partial^\alpha\phi(0)$，$\phi=\phi_0$。作为带平移后裔的分次空间，

$$
V\simeq \mathbb C[p_1,\ldots,p_d]/(p^2)
\simeq\bigoplus_{\ell\ge 0}\mathcal H_\ell^\vee,\qquad
\mathcal H_\ell=\{f\in\mathbb C[x]_\ell\mid\Delta f=0\}.
$$

这里 $\mathbb C[x]_\ell$ 表示 $\ell$ 次齐次多项式，$p_i$ 代表 $-\partial_i$ 对源的作用。第二个同构由各阶导数与齐次多项式的完美配对给出，乘 $p^2$ 的转置是 Laplace 算子，故商的对偶恰为调和核。$\ell$ 层是对称无迹的 $\ell$ 阶导数，物理标度维数为 $h+\ell$。次数 $\ell$ 与上同调次数 $1$ 是不同的分级。选取正规序后，候选多项式局域算子空间是 $\mathcal A=\operatorname{Sym}V$。下一步要给出其依赖于位置的运算。

## 2. 从基本解构造场

对 $x\ne0$ 定义

$$
\gamma_x([J])=(G*J)(x),\qquad
\gamma_x(j_\alpha)=\left.\partial_y^\alpha G(x-y)\right|_{y=0}.
$$

由命题 1，$\gamma_x$ 良定义。记 $M_v$ 为对称代数中的乘法，$\iota_\lambda$ 为在线性生成元上取值 $\lambda\in V^\vee$ 的导子。定义

$$
\tau_x\phi=\sum_\alpha\frac{x^\alpha}{\alpha!}\phi_\alpha,\qquad
Y(\phi,x)=M_{\tau_x\phi}+\hbar\iota_{\gamma_x}.
$$

$\tau_x\phi$ 按导数次数完备。无穷级数先作为形式级数，或在有限模多项式态之间按径向顺序取矩阵元。没有假定点场是 Hilbert 空间上的有界算子。

**命题 2.** 在 $|y|<|x|$ 时有

$$
[\hbar\iota_{\gamma_x},M_{\tau_y\phi}]
= C(x-y)\operatorname{id}.
$$

**证明。** 导子法则给出 $[\iota_\lambda,M_v]=\lambda(v)\operatorname{id}$。将 $G(x-y)$ 关于 $y$ 展开并按齐次次数求和，得到

$$
\gamma_x(\tau_y\phi)=
\sum_\alpha\frac{y^\alpha}{\alpha!}
\left.\partial_z^\alpha G(x-z)\right|_{z=0}=G(x-y).
$$

收敛半径可直接验证。沿任意单位向量 $\theta$ 写 $y=t\theta$，核中出现的多项式 $|x|^2-2t\,x\cdot\theta+t^2$ 的两个复根模长均为 $|x|$。因此以 $t=0$ 为中心的分支在 $|t|<|x|$ 解析。内闭球上按齐次次数的展开局部一致，有限次求导也成立。证毕。

正规序把所有乘法放在所有导子左边。上式随即给出

$$
Y(\phi,x)Y(\phi,y)=
{:}Y(\phi,x)Y(\phi,y){:}
+ C(x-y)\operatorname{id}.
$$

反向排序有自己的展开区域。两个径向分支的差不能通过在同一区域相减两条未同时收敛的级数来计算。

**生成场唯一性。** 固定 $Y(\phi,x)1=\tau_x\phi$ 以及它和全部 $M_v$ 的对易子 $\hbar\gamma_x(v)$，则任何两个候选场之差均与所有乘法交换，且消灭 $1$，故消灭全部多项式态。这一结论固定了正规部分。只规定极部时还可以添加正则项。

## 3. 反向证明，单个碰撞律强制 Wick 定理

**定理 3.** 设 $S_n$ 是对称的分离点函数，$S_0=1$、$S_1=0$。对每个 $n\ge2$，固定其他互异点，要求下列条件成立。

1. $S_n$ 在每个变量离开其余插入时调和。
2. 当 $x_i\to x_j$ 时，

$$
S_n=C(x_i-x_j) S_{n-2}(\widehat i,\widehat j)
+o(|x_i-x_j|^{2-d}).
$$

3. 一个变量趋于无穷远时 $S_n\to0$。

帽号表示删去相应两点。第二条在固定其余插入时对所有逼近方向成立，规定了算符值的单位通道。则唯一解为

$$
S_{2m+1}=0,\qquad
S_{2m}=\sum_{\pi\in\mathcal P_2(2m)}\prod_{\{i,j\}\in\pi}C(x_i-x_j).
$$

$\mathcal P_2(2m)$ 为全部两两配对的集合。

**证明。** 取 $x=x_1$ 并作差

$$
F(x)=S_n(x,x_2,\ldots,x_n)
-\sum_{j=2}^n C(x-x_j) S_{n-2}(\widehat 1,\widehat j).
$$

此函数在有限个点以外调和，在每个点附近为 $o(r^{2-d})$。为说明可去性，在半径 $r$ 的球壳上用调和函数内部梯度估计得 $\nabla F=o(r^{1-d})$。$F$ 局部可积，挖去小球后对任意测试函数分部积分，涉及 $F$ 与 $\partial_r F$ 的边界项分别为 $o(r)$ 和 $o(1)$。因此它在整个空间上分布调和，进而光滑。无穷远处 $F$ 趋于零，Liouville 定理给出 $F=0$。递推确定全部配对，反向代入也验证存在性。证毕。

**为何真空二点函数不够。** 取一个独立的中心随机变量 $Z$，使 $Z^2$ 等概率为 $1/2$ 或 $3/2$。用 $Z\phi$ 代替一个高斯自由场，则二点函数仍为 $C$，四点函数却乘上了 $\mathbb E Z^4=5/4$。基本碰撞项现在是 $C Z^2$。第二条在外加两个插入时就会失败。

**幺正 CFT 推论。** 设 $d>2$，一个具有态算符对应的幺正欧氏 CFT 中，唯一维数零态为真空，其上有正维数间隙，径向 OPE 在分离球内范数收敛。若实标量初级场的维数 $\Delta_\phi=h$，把二点函数归一为 $C$ 后定理 3 适用。事实上，记平移与特殊共形生成元为 $\mathsf P_\mu,\mathsf K_\mu$，径向共轭满足 $\mathsf P_\mu^\dagger=\mathsf K_\mu$。共形对易关系给出

$$
\mathsf K_\mu\mathsf P^2|\phi\rangle
=4(\Delta_\phi-h)\mathsf P_\mu|\phi\rangle,\qquad
\|\mathsf P^2|\phi\rangle\|^2=
8d\Delta_\phi(\Delta_\phi-h)\|\phi\|^2 .
$$

幺正界饱和使这个后裔为零，故分离点上 $\Delta\phi=0$。将两点缩到一个不含第三点的球内，单位元项由二点函数固定。除去 $r^{-2h}$ 的整体因子后，其他态沿径向演化至少衰减一个正幂。具体地，在固定半径 $r_0$ 展开后，非真空部分到 $r<r_0$ 的范数至多乘 $(r/r_0)^{\Delta_{\rm gap}}$，与外部态配对即得第二条。反演协变性给出无穷远 $O(|x|^{-2h})$ 的衰减，可选不经过任何其余插入点的反演中心。因而整个生成扇区的分离点函数固定。参见 [Simmons-Duffin，式 (131)](https://arxiv.org/abs/1602.07982) 及 [Pappadopulo 等，径向收敛](https://arxiv.org/abs/1208.6449)。

## 4. 在圆柱上读出正则对易关系

先核对点源空间与径向模的归一化。取实正交归一球谐基 $Y_i$，阶数为 $\ell_i$，记

$$
\omega_i=\ell_i+h,\quad
f_i(x)=r^{\ell_i}Y_i(\Omega),\quad
g_i(x)=r^{-\ell_i-d+2}Y_i(\Omega).
$$

当 $|x|>|y|$ 时，

$$
G(x-y)=\sum_i\frac{g_i(x)f_i(y)}{2\omega_i}.
$$

对球谐模求解径向方程，内侧取正则解、外侧取衰减解，在源半径处连续。径向导数乘 $r^{d-1}$ 的外减内跳跃为 $-1$，恰给出 $1/(2\ell_i+d-2)$ 的系数。因此 $J\mapsto (J(f_i)/\sqrt{2\omega_i})_i$ 是 $V$ 到有限支撑模序列的同构。令 $z_i$ 对应第 $i$ 个单位向量，则第 2 节的场成为

$$
Y(\phi,x)=
\sum_i\frac{f_i(x)a_i^\dagger+g_i(x)a_i}{\sqrt{2\omega_i}},
\qquad a_i^\dagger=M_{z_i},\quad a_i=\hbar\partial_{z_i}.
$$

**由接触项反推对易子。** 也可以直接从算符值碰撞律出发。假设存在径向排序的场实现，模在共同稠密域的矩阵元意义下可微，并且等时乘积及下述跳跃存在。要求第 3 节的局部碰撞律对任意球壳外的其余插入成立，取可分离态的这些矩阵元。基本场对角线取局部可积延拓，不加点支撑项。由可去性证明，在两点相碰附近

$$
-\Delta_x T_r\phi(x)\phi(y)=\hbar\delta^{(d)}(x-y)\mathbf1
$$

在矩阵元意义下成立。设 $r=e^\tau$，将 $r^h\phi(r\Omega)$ 展开为 $\sum_i q_i(\tau)Y_i(\Omega)$。利用

$$
-\Delta_x\phi=r^{-h-2}
(-\partial_\tau^2-\Delta_{S^{d-1}}+h^2)(r^h\phi)
$$

及 $2h+2=d$，源项随体积元变换的因子正好消去。于是

$$
(-\partial_\tau^2+\omega_i^2)T_r q_i(\tau)q_j(\sigma)
=\hbar\delta_{ij}\delta(\tau-\sigma)\mathbf1 .
$$

分段光滑函数的二阶分布导数包含函数跳跃乘 $\delta'$ 及一阶导数跳跃乘 $\delta$。本式左端的奇异项因而是

$$
-[q_i,q_j]\delta'-[\dot q_i,q_j]\delta .
$$

逐项比较并利用 $\ddot q_j=\omega_j^2q_j$，得到

$$
[q_i,q_j]=[\dot q_i,\dot q_j]=0,\qquad
[q_i,\dot q_j]=\hbar\delta_{ij}\mathbf1.
$$

其中速度对易子来自对混合对易子取等时导数。取 $\tau=0$，径向反射使 $q_i$ 自伴而 $\dot q_i$ 反自伴，故

$$
a_i=\frac{\omega_i q_i-\dot q_i}{\sqrt{2\omega_i}},\qquad
a_i^\dagger=\frac{\omega_i q_i+\dot q_i}{\sqrt{2\omega_i}},
\qquad [a_i,a_j^\dagger]=\hbar\delta_{ij}\mathbf1.
$$

这与多项式表示完全相同。取 Lorentz 时间延拓 $\tau=it$，初始动量 $\pi_i=i\dot q_i$ 满足 $[q_i,\pi_j]=i\hbar\delta_{ij}\mathbf1$。

**真空表示唯一性。** 若归一真空 $\Omega$ 被所有 $a_i$ 消灭且由产生算子循环生成一个稠密的共同不变域，则对易关系强制

$$
\langle(a^\dagger)^m\Omega,(a^\dagger)^n\Omega\rangle
=\delta_{mn}\hbar^{|m|}\prod_i m_i!.
$$

这里 $m,n$ 只有有限个非零分量。此 Gram 矩阵正定，故相应的有限多项式态没有额外关系，完备化得到玻色 Fock 空间。两种这样的表示之间逐项匹配真空及所有单项式态，唯一地延拓为酉同构，在上述共同域上交织各模。结论依赖真空和循环性，未对任意无限维 CCR 表示断言唯一性。

## 5. 多点收缩、重展开与唯一性的范围

固定以 $C$ 为收缩核的正规序。对互异点 $x_1,\ldots,x_n$ 各给一个有限多项式 $F_i$，用独立的无迹导数基 $v_a$ 表示。记 $C_{ab}(x_i,x_j)$ 为相应微分作用于 $C(x_i-x_j)$ 的结果，例如对原始多指标为 $\partial_{x_i}^\alpha\partial_{x_j}^\beta C(x_i-x_j)$。分离点上这个定义通过运动方程商。

$$
D_{ij}=\sum_{a,b}C_{ab}(x_i,x_j)
\frac{\partial}{\partial v_a^{(i)}}
\frac{\partial}{\partial v_b^{(j)}},\qquad
m_n=\mu_{\rm nor}\exp\left(\sum_{i<j} D_{ij}\right).
$$

$\mu_{\rm nor}$ 将剩余因子放入同一个多局域正规序符号内。每次把湮灭部分移过一个产生部分时，产生一次标量收缩。展开指数，$k!$ 抵消同一个 $k$ 重配对的次序数。每次收缩降低多项式总次数二，故每组输入只需有限项。各 $D_{ij}$ 可交换，按任意分组将总和拆成组内项与组间项后，指数相应分解。由此先做组内再做组间的收缩得到同一个多局域结果。例如

$$
{:}\phi^2(x){:}\,{:}\phi^2(y){:}
= {:}\phi^2(x)\phi^2(y){:}
+4 C(x-y){:}\phi(x)\phi(y){:}
+2 C(x-y)^2\mathbf1 .
$$

从此式转成局域 OPE 还要展开未收缩的场。对外部有限个 Wick 多项式取矩阵元，将一簇内的剩余场在中心 $b$ 作 Taylor 展开。它们只会与簇外场收缩，因此只需展开 $G(z-x_i)$ 的有限次导数。设 $I$ 为簇内的指标集，只要 $\max_{i\in I}|x_i-b|<\min_{j\notin I}|x_j-b|$，第 2 节的核展开在严格缩小的区域内绝对收敛，按齐次次数求和。内收缩保持原式，簇内点须互异。沿嵌套簇逐层使用这一条件，可按相应次序迭代展开。两个分组在共同适用区域给出同一 Wick 函数，在不同区域则先回到该函数再重新展开。这是分离点因子化结合性的解析含义。

偶数维 $d\ge4$ 时还可使用有理型高维顶点代数。复坐标下令 $Q(z)=\sum_\mu z_\mu^2$，两个形式径向展开之差乘 $Q(z-w)^{d/2-1}$ 后为零。平移生成元由 $T_\mu\phi_\alpha=\phi_{\alpha+e_\mu}$ 作为导子延拓，直接得 $[T_\mu,Y(\phi,z)]=\partial_\mu Y(\phi,z)$。真空展开正则，生成模在真空上张成多项式态。可应用 [Nikolov 的重构定理 4.1 与结合性定理 4.3](https://arxiv.org/abs/hep-th/0307235)。奇数维的半整数幂不直接落在该有理模型内，以上实欧氏推导仍然成立。亦可对照 [Hollands，第 9 节](https://arxiv.org/abs/0802.2198)。

在上面的二次复合算子例子中，四维的单位通道为 $\hbar^2/(8\pi^4|x-y|^4)$，已不能局部积分。这里的唯一性固定了分离点 OPE 和选定正规序后的真空表示。如何给复合插入选择碰撞延拓、哪些 Ward 恒等式要求保留特定接触项，见[碰撞与接触项](ope-singularities.md)。基本场作为分布的正性、局域性及谱条件另见[自由场的公理](scalar-axioms.md)。

---

[第 4 卷 · 反射正性怎样产生物理态](../proofs/04-positivity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[广义无穷拓扑斯上的万有迹与量子场论公理](topos-trace-qft.md)
