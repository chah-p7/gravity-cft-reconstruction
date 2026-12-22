# 从万有迹到量子场论

**猜想 C 的可证版本 · 带插入的相对迹、切口重构与有质量标量场**  
2026 年 12 月 22 日

## 摘要

本文给出三个可分别检验的结论。

1. 对有质量实标量场，直接从局域微分算子和切口双模计算带系数 Hochschild 迹。正半空间的零次迹类在反射内积下完成，恰好得到全部自由玻色 Fock 空间。全空间归一化温和取值只有一个。可从同一批读数恢复正能量、真空、局域场、因果性及时间片公理。
2. 对一般实标量源，给出直接作用于迹取值的解析、正性和聚类条件。借助修订后的 Osterwalder–Schrader 定理，它们足以产生真空扇区的 Wightman 场论，证明不需要预给 Hilbert 空间。
3. 在允许切割、弯折及缝合的几何实验中，闭振幅给出最小态空间。何时不交并变成 Hilbert 张量积，可以用圆柱闭振幅与制备矩阵元之差严格判定。另给出有对偶切口的导出版本。

第一条是具体的非微扰构造，第二条是条件重构，第三条研究更强的几何函子性。三者的适用范围不同。这里没有证明一切场叠自动存在正取值，也没有将平直时空的重构直接延拓到任意曲时空和缺陷。

## 1　输入哪些数据，才有重构问题

固定 $k=\mathbb C$ 与 $\mathbf V=\mathbf{Mod}_{Hk}(\mathbf{Sp})\simeq\mathbf D_\infty(k)$，取上链分次。下文所有未写完成号的导出张量积均为代数导出张量。拓扑连续性与 Hilbert 完成在明确标出的步骤加入。

对操作代数 $A$、左模 $K$ 和右模 $R$，本纲领的带标记万有迹为

$$
\mathbb U(A;K,R)=\mathbb{HH}_k(A;K\otimes_k R)
\simeq R\otimes_A^{\mathbb L}K.
$$

把 Hochschild 单纯链 $K\otimes R\otimes A^{\otimes n}$ 的 $K$ 移至末端，得到双侧 bar 构造。这给出自然的映射谱等价

$$
\operatorname{map}_{\mathbf V}(\mathbb U,W)
\simeq\operatorname{map}_{\mathbf{RMod}_A}
(R,\underline{\operatorname{Hom}}_k(K,W)).
$$

研究对象包括开集依赖、允许的插入及其复合、反射、平移和闭合读数。孤立的复形一般不够。下面的模型中，所有正质量都给出同一个抽象全空间 Schwartz 迹对象 $k[0]$，质量却能从带时间间隔的两点读数中恢复。

## 2　从一个局域微分算子计算万有迹

取 $d=s+1\ge2$，$m>0$，

$$
P=-\Delta_E+m^2,\quad V_U=C_c^\infty(U;\mathbb C),\quad
F_U=\operatorname{Sym}(V_U),\quad U\subset\mathbb R^d .
$$

记线性生成元为 $\phi(f)$，$M_f$ 为乘以该生成元。写 $(h,f)=\int hf$ 为复双线性配对。令 $D_U$ 为由乘法 $M_f$ 与平移微分 $\partial_h$ 生成的代数，标签线性，满足

$$
[\partial_h,M_f]=(h,f),\qquad [M_f,M_g]=[\partial_h,\partial_\ell]=0.
$$

这只是测试函数上的多项式微分操作代数，尚未引入洛伦兹场的正则对易关系。

左模 $K_U=F_U$ 取通常的乘法与微分，其中 $\partial_h\phi(f)=(h,f)$。右模 $R_U$ 也取底层 $F_U$，规定

$$
r\cdot M_f=M_fr,\qquad r\cdot\partial_h=M_{Ph}r-\partial_h r.
$$

这是局域二次作用量 $S(\varphi)=\tfrac12(\varphi,P\varphi)$ 的变分与分部积分规则。直接展开得 $(r\cdot\partial_h)\cdot M_f-(r\cdot M_f)\cdot\partial_h=(h,f)r$，而两个右微分的交换子因 $P$ 对称而消失。这里输入的是动力学及其量子分部积分规则，未输入概率测度、协方差、态向量或 Fock 表示。右模本身也不被假定是物理反射的 Hilbert 对偶。

### 定理 1　导出迹及全部次数

定义 $\mathbb U(U)=\mathbb U(D_U;K_U,R_U)$。则有复形模型

$$
\mathbb U(U)\simeq
\left(F_U\otimes\Lambda^\bullet V_U,\ d_P\right),\qquad
d_P(r\otimes h_1\wedge\cdots\wedge h_j)
=\sum_{\ell=1}^j(-1)^{\ell-1}
(M_{Ph_\ell}-\partial_{h_\ell})r\otimes h_{\widehat\ell},
$$

其中 $h_{\widehat\ell}$ 表示删去该项后的外积，外积次数 $j$ 放在上同调次数 $-j$。特别地

$$
\boxed{H^{-j}\mathbb U(U)=0\quad(j>0),\qquad
H^0\mathbb U(U)\simeq\operatorname{Sym}(V_U/PV_U).}
$$

最后一个同构为带 Wick 换序的线性同构，未声称任意重叠区域上的普通乘积下降。

**证明。** 令 $B=\operatorname{Sym}(V_U)$ 表示微分生成的子代数。由 Heisenberg 代数的 PBW 正规序，$D_U$ 是自由右 $B$ 模，$K_U=D_U\otimes_B k$，其中所有微分在 $k$ 上作用为零。故

$$
R_U\otimes_{D_U}^{\mathbb L} K_U\simeq R_U\otimes_B^{\mathbb L} k .
$$

以 Koszul 分解计算即得上述模型。无限维时使用有限维生成子空间的过滤余极限，每个张量只涉及有限个标签。

令 $C=P^{-1}$ 为全空间 Schwartz 逆，傅里叶乘子为 $(|p|^2+m^2)^{-1}$。所有局域测试函数先零延拓。写 $C(f,g)=(f,Cg)$。在多项式上定义收缩算子

$$
D_C\bigl(\phi(f_1)\cdots\phi(f_n)\bigr)
=\sum_{i<j} C(f_i,f_j)\prod_{\ell\ne i,j}\phi(f_\ell).
$$

每一项上指数 $e^{D_C}$ 只有有限多项。因 $[D_C,M_{Ph}]=\partial_h$ 且 $[D_C,\partial_h]=0$，

$$
e^{D_C}(M_{Ph}-\partial_h)e^{-D_C}=M_{Ph}.
$$

故原复形链同构于纯乘法 Koszul 复形。$P$ 在 $V_U$ 上单射，取 $PV_U$ 的向量空间补，Koszul 复形只消去 $PV_U$ 方向，得所述全部上同调。构造中逆算子只用于求解已给出的关系。证毕。

### 局域缝合

包含映射由零延拓给出。对互不相交的开集，多项式乘法及外积给出链映射，因为跨区域的 $(h,f)$ 为零。这些映射满足相干结合和交换。在换序后的坐标中，跨区二点收缩进入乘法公式，必须保留原复形上的插入映射。

在这个代数模型中还可以验证 Weiss 余下降。设覆盖使每个有限点集都含于某一片。按多项式次数加外积次数过滤，微分保持或降低该次数。固定总次数的分次项由有限张量幂 $V_U^{\otimes n}$ 的对称及反对称直和项组成。对任一有限 Čech 循环，取包含其中所有测试函数支撑的紧集 $K$。在 $K^n$ 上用 $\{U_i^n\}$ 的 Lebesgue 数，在 $K$ 附近取足够细的有限光滑分割，分别乘到每个张量因子上。每个分块的各因子支撑同时落在某个 $U_j$，故可在该块的 Čech 链上插入指标 $j$ 给出收缩。分块操作与原包含映射交换，求和恢复原循环。这里 Čech 图保留全部交集，空集上的单位项也取 $k$，故次数零为全单形的增广链，直接收缩。特征零下对称化与反对称化是直和投影。逐级过滤再取余极限得到结论。

## 3　全空间为何只有一个温和取值

全空间把标签扩大为 $\mathcal S(\mathbb R^d)$。此时 $P$ 是双射，故相同计算给出

$$
\mathbb U_{\mathcal S}(\mathbb R^d)\simeq k[0].
$$

归一化映射 $\tau(1)=1$ 唯一，具体为

$$
\tau(F)=(e^{D_C}F)(0),\qquad
\tau(\phi(Ph)F)=\tau(\partial_hF).
$$

若从紧支撑标签出发，只要求各阶读数延拓为温和分布，同一恒等式由稠密性延拓到 Schwartz 标签，故归一化温和读数依然唯一。紧支撑复形本身不等于 Schwartz 复形。

二点函数及全部高阶矩由此直接求得

$$
S_2(f,g)=C(f,g),\qquad
S_{2r}(f_1,\ldots,f_{2r})=\sum_{\text{完全配对 }\pi}
\prod_{\{i,j\}\in\pi} C(f_i,f_j),\qquad S_{2r+1}=0 .
$$

求和得特征泛函 $Z(f)=\tau(e^{i\phi(f)})=\exp[-C(f,f)/2]$。指数可由矩展开定义，级数绝对收敛。每一步从分部积分关系得到，未使用无穷维 Lebesgue 测度。

## 4　从正半空间的万有迹得到真正的 Hilbert 空间

设 $U_+=\{t>0\}$，$\Theta$ 为时间反射加复共轭并按因子延拓。利用不相交开集的插入与第 3 节的闭合取值，定义

$$
G([F],[G])=\tau((\Theta F)G),\quad [F],[G]\in H^0\mathbb U(U_+).
$$

将任一代表元改为边界，其与另一半空间的乘积仍是边界，故定义良好。反射同时作用在测试方向上，因 $P$ 实且反射不变，反射与微分交换。

### 定理 2　正半空间的迹类即稠密制备空间

令 $\omega_p=\sqrt{|p|^2+m^2}$，空间傅里叶变换采用酉归一化。定义

$$
(Tf)(p)=\frac{1}{\sqrt{2\omega_p}}\int_0^\infty
e^{-t\omega_p}\widehat f(t,p)\,dt,\qquad
\mathcal H_1=L^2(\mathbb R^s,d^sp).
$$

则 $T$ 在 $V_+$ 上的核恰为 $PV_+$，像稠密，且

$$
\boxed{\overline{H^0\mathbb U(U_+)}^{\,G}
\ \cong\ \Gamma_s(\mathcal H_1)=
\bigoplus_{n\ge0}\mathcal H_1^{\widehat\otimes_s n}.}
$$

在这个模型的半空间多项式迹类上，$G$ 已经正定。一般理论中仍需商去零范数向量。

**第一步，单粒子内积。** 对时间动量积分得

$$
C(t-u;p)=\frac{e^{-\omega_p|t-u|}}{2\omega_p}.
$$

反射使两个正时间的差变为和，故 $C(\Theta f,g)=\langle Tf,Tg\rangle$。分部积分给出 $TP=0$ 于 $V_+$。

若 $Tf=0$，令 $u=Cf$。由上式 $u$ 在 $t<0$ 上为零。在 $\operatorname{supp}f$ 的补集上 $Pu=0$，故 $u$ 实解析。也可直接看出 $u(x)\cos(mr)$ 在多加的坐标 $r$ 上给出调和延拓。取完全包含于 $U_+$ 且内部包含 $\operatorname{supp}f$ 的闭长方体 $Q$。因 $d\ge2$，其外部连通并与 $t<0$ 相交，解析唯一性给出 $u=0$ 于 $Q$ 外。于是 $u\in V_+$ 且 $f=Pu$。这证明所有单粒子零向量都已被相对迹的边界消去。$d=1$ 时该连通性论证失效。

任取非零、非负的正时间紧支撑光滑函数 $a$。对 $f(t,x)=a(t)b(x)$，有 $Tf=w(p)\widehat b(p)$，其中 $w$ 有界且处处严格正。空间测试函数的傅里叶变换稠密，有界乘法算子 $w$ 的像稠密，故 $T$ 的像稠密。

**第二步，多粒子配对。** 取 Wick 代表元 $:\!F\!:=e^{-D_C}F$。代入全局取值后，两侧各自的内部收缩被逆指数抵消，只剩跨反射面的配对。因此

$$
G\left([:\!\prod_{i=1}^n\phi(f_i)\!:],
[:\!\prod_{j=1}^{r}\phi(g_j)\!:]\right)
=\delta_{nr}\sum_{\sigma\in S_n}
\prod_{i=1}^n\langle Tf_i,Tg_{\sigma(i)}\rangle
$$

其中 $n\ne r$ 时右端按零理解。故把左边第一个制备送至

$$
\sqrt{n!}\,\operatorname{Sym}(Tf_1\otimes\cdots\otimes Tf_n),
$$

这里 $\operatorname{Sym}$ 是正交对称化。由定理 1，Wick 代表正好标记 $\operatorname{Sym}(V_+/PV_+)$。$T$ 在商上单射，代数对称幂仍单射，上式给出正定等距嵌入。各阶像稠密，直和完成即得 Fock 空间。常数类 $[1]$ 给出真空 $\Omega$。证毕。

**这个结论区分了两件事。** 全空间先取值只有一个归一化数值规则。切口保留了测试函数模掉局域方程的商，物理态空间来自这个商。先把所有插入送到全空间再试图从一个数恢复态，会丢掉这些制备。

## 5　动力学、因果性和局域网

### 5.1　时间演化与谱

将正半空间制备沿正时间平移 $a\ge0$，有 $Tf_a=e^{-a\omega}Tf$。多粒子配对给出

$$
T_a=\Gamma_s(e^{-a\omega})=e^{-aH},
\qquad H=d\Gamma(\omega).
$$

第 $n$ 粒子扇区的能量为 $\sum_j\omega_{p_j}$，动量是 $\sum_jp_j$。故能动量在闭未来光锥中，真空唯一，质量隙为 $m$。谱演算给出强连续酉时间演化。无限空间中不假定 $e^{-aH}$ 迹类。

### 5.2　洛伦兹场的显式恢复

对严格递减的欧氏时间序列，二点核的正时间差可延拓为 $\epsilon+i(t-u)$。取 $\epsilon\downarrow0$ 的温和分布边界值得

$$
W_2(x-y)=\int
\frac{d^sp}{(2\pi)^s2\omega_p}
e^{-i\omega_p(x^0-y^0)+ip\cdot(\mathbf x-\mathbf y)} .
$$

其余 $W_n$ 由同一 Wick 配对给出，每一对按原序取 $W_2$。不同配对中的每个变量只出现一次，相应分布是分离变量的张量积再置换，故各阶边界值良定。

对实紧支撑时空测试函数 $g$ 定义

$$
v_g(p)=\frac{1}{\sqrt{2\omega_p}}\int_{\mathbb R}
 e^{i\omega_p t}\widehat g(t,p)\,dt,\qquad
\Phi(g)=a^\dagger(v_g)+a(v_g).
$$

此处产生与湮灭算子来自已恢复的对称张量空间，对复标签按线性延拓。有限粒子域共同不变，$\|a(v)\psi_n\|\le\sqrt n\|v\|\|\psi_n\|$，产生算子对应 $\sqrt{n+1}$。故场为算符值温和分布，实场在该域上有稠密解析向量。其真空矩正是上述 $W_n$。

正质量壳测度 $d^sp/(2\omega_p)$ 洛伦兹不变。把单粒子空间酉等同于该测度的 $L^2$ 空间后，用壳上的拉回与平移相位得到 Poincaré 表示，二次量子化即作用于全空间。实场协变，正能谱如上。测试函数在正质量壳上的限制复线性张成稠密，因为与之正交的壳分布对所有测试函数为零。逐阶用 Wick 多项式得到循环性。

### 5.3　局域性与时间片

$P_L=\partial_t^2-\Delta_{\mathbf x}+m^2$ 在质量壳上为零，故 $\Phi(P_Lg)=0$。场的交换子为

$$
[\Phi(x),\Phi(y)]=(W_2(x-y)-W_2(y-x))\,1.
$$

括号中的分布解齐次双曲方程，初值为零、初速度为 $-i\delta$。由有限传播速度，其支撑包含于双向因果锥，故类空分离的场对易。取 Fock Weyl 算符 $W(g)=e^{i\overline{\Phi(g)}}$，定义

$$
\mathcal A(O)=\{W(g):g\in C_c^\infty(O;\mathbb R)\}'' .
$$

Weyl 关系使类空分离时的对易在有界算子层面也成立。区域包含给出同位素性，测试函数分割与 Weyl 关系给出可加性，协变性由上节得到。

取一个 Cauchy 面的开邻域 $N$。选 $\chi$ 从过去的 0 过渡到未来的 1，并把过渡区放在 $N$ 内。令

$$
h=(1-\chi)G_{\rm ret}g+\chi G_{\rm adv}g .
$$

在 Minkowski 空间的标准时间薄层中，由因果支撑，$h$ 紧支撑，且 $g-P_Lh$ 支撑于过渡区。一般 Cauchy 邻域用夹在其中的两张 Cauchy 面作同样切割，相关区域与紧源的因果支撑相交为紧。由场方程 $W(g)=W(g-P_Lh)$，故 $N$ 生成全局代数。这是时间片公理。

至此得到平直时空上的有质量自由实标量 Wightman 场及其局域网。若另一循环实现具有相同的全部有序真空矩，将两个实现中相同多项式作用于真空所得向量相互对应，内积一致，稠密性给出唯一的保持标记与真空的酉等价。

### 5.4　与真空相对迹的比较到底是哪一层

令 $A$ 为上述 Weyl 算符生成的全局物理代数，$\omega(a)=\langle\Omega,a\Omega\rangle$。取 GNS 左理想 $N_\omega=\{a:\omega(a^*a)=0\}$，有

$$
\overline{A/N_\omega}^{\,\omega}
\xrightarrow[\ [a]\mapsto a\Omega\ ]{\;\cong\;}
\Gamma_s(\mathcal H_1)
\xleftarrow[\ \text{第 4 节 Wick 映射}\ ]{\;\cong\;}
\overline{H^0\mathbb U(U_+)}^{\,G}.
$$

左箭头的等距性由定义给出。稠密性可将 Weyl 算符乘积作用于真空，取实参数的混合差商，得到全部场多项式制备，收敛由有限粒子解析向量估计保证。若使用先前由谱条件构造的左理想 $L_C$，且相应的谱滤波存在于所选代数中，则 $L_C\subseteq N_\omega$，再商去反射根空间给出同一个完成。Weyl 算符的平移不一定逐点范数连续，不能未经检验套用范数积分版本的谱滤波。

欧氏的 $D_U$ 是分部积分操作代数，洛伦兹的 $A$ 是物理可观测量代数。上式给出两种制备在物理完成后的酉识别，未将这两个代数或它们所有导出模直接等同。

### 5.5　为什么抽象万有迹仍然不够

将第 2 节右作用中的 $P$ 全部换成 $-P$，新算子在 Schwartz 空间仍可逆。相同 Koszul 计算给出的全空间迹依然是 $k[0]$，归一化温和取值依然唯一。但二点函数变成 $-C$，任取 $Tf\ne0$ 就有

$$
\tau_-\big(\phi(\Theta f)\phi(f)\big)=-\|Tf\|^2<0 .
$$

保持同一实场和反射约定时，这些读数不可能产生正定 Hilbert 空间。该例把反射正性与抽象表示对象的存在、唯一性严格区分开来。

## 6　一般相对迹何时给出相对论场论

前面的方法在非高斯情形不再有简单的 Wick 共轭。仍可把困难缩减为闭读数的几个条件。

### 定理 3　从源泛函到真空扇区

在平直欧氏时空考虑一类实标量插入。设万有迹与取值给出特征泛函

$$
Z(f)=\tau(\mathbb Z[f]),\qquad
S_n(f_1,\ldots,f_n)=i^{-n}D^n Z(0)[f_1,\ldots,f_n].
$$

以下取四维实标量约定，给出一组充分条件。

1. $Z(0)=1$，实源满足 $\overline{Z(f)}=Z(-f)$，读数欧氏协变，纯标量时即欧氏不变。
2. 对任意有限族正时间实源 $f_j$，在零附近要求 $[Z(f_j-\theta f_i)]_{ij}\succeq0$，其中 $\theta$ 仅反射时间。也可直接对正时间多项式制备验证反射配对半正定。
3. 在复 Schwartz 源某个固定半范数球 $p_r(f)<R$ 内，$Z$ 全纯且 $|Z(f)|\le M$，可取控制充分多导数和衰减的 Schwartz 范数 $p_r$。
4. 要求各阶矩满足 OS 空间聚类条件。即两组试验的空间分离趋于无穷时联合矩趋于两组矩的乘积，按 OS 测试函数意义理解。选择单一聚类真空时要在该取值上验证它。

则这些读数确定一个正能量、局域、Poincaré 协变的循环真空 Wightman 理论，唯一到酉等价。

**证明。** 混合导数给出置换对称，实性与欧氏协变下降到各阶。正时间指数插入的有限线性组合有非负反射范数。用实参数有限差分逼近任意多项式插入，所有差分点可同时取在零附近，极限仍为正。对有序时间支撑的联合测试函数，先在紧支撑上按不交有序时间小盒做分割，再用乘积测试函数的稠密性及温和连续性延拓正性。

对 $n$ 个方向取复参数半径 $R/(2n p_r(f_j))$，由多元 Cauchy 估计及 $n^n\le e^n n!$，

$$
|S_n(f_1,\ldots,f_n)|
\le M(2n/R)^n\prod_j p_r(f_j)
\le M(2e/R)^n n!\prod_j p_r(f_j).
$$

由 Schwartz 核定理得到联合温和分布。这个一致估计满足 Osterwalder–Schrader 第二篇论文 §IV.1 式 (4.2) 的强增长条件。与其余公理合用，调用该文修订后的重构定理即得结论。若不要求全纯，可直接验证 OS 的全阶增长条件。逐个 $n$ 分别温和不能替代统一的增长控制。

**一条容易忽略的限制。** 这里只得到由所选场生成的循环真空理论。强时间片性质、带电扇区、任意紧边界上的函子和所有散射态的渐近完备性不在这条定理的结论内。第 5 节的时间片论证另用了双曲方程。对于带规范冗余的理论，正性检验施加在物理插入上，不能无条件施加在全部鬼场上。

## 7　只用闭振幅检验几何场论的缝合

这一节取与 Lorentz 场重构不同的几何输入。给出允许的切口、带标记制备和配边操作，不给出任何线性态空间。设闭合读数 $z$ 由相应万有迹的相容取值给出，满足空实验归一化、不交并乘法、反射共轭、重新切割不改变同一个闭实验的读数，以及任意有限制备的反射正性。

### 7.1　最小重构

令 $P_X$ 为所有制备 $u:\varnothing\to X$ 的自由复线性张成，按反射共轭线性延拓 dagger。定义

$$
G_X(u,v)=z(u^\dagger v),\qquad
\mathcal H_X=\overline{P_X/\operatorname{rad}G_X}.
$$

对配边 $f:X\to Y$，令 $F(f)[u]=[fu]$。因为

$$
G_Y(v,fu)=G_X(f^\dagger v,u),
$$

零向量必送至零向量。复合律与伴随关系随即成立。$\mathcal H_\varnothing\simeq k$，闭配边作用为原读数。不交并乘法给出典范等距嵌入

$$
J_{X,Y}:\mathcal H_X\widehat\otimes\mathcal H_Y
\hookrightarrow\mathcal H_{X\sqcup Y}.
$$

若允许的配边不一定有界，仍可在制备稠密域上作用。延拓有界的充要条件是存在 $C_f$ 使 $G_Y(fu,fu)\le C_f^2G_X(u,u)$ 对全部线性组合成立。可弯折成有限范数制备 $f^\flat:\varnothing\to\bar X\sqcup Y$ 的配边自动 Hilbert–Schmidt。事实上有限正交制备族下

$$
\sum_{i,j}|\langle h_j,F(f)e_i\rangle|^2
=\sum_{i,j}|\langle\bar e_i\sqcup h_j,f^\flat\rangle|^2
\le\|f^\flat\|^2 .
$$

先对单个输入求上界，再由稠密性延拓并对所有有限族取上确界。零长度恒等态射在无限维情形不可随意弯折为有限范数的制备。

**唯一性。** 任一具有相同闭读数、制备向量张成稠密的实现，必通过 $[u]\mapsto F'(u)1$ 得到唯一的制备保持酉等价。若无制备稠密性，它只确定实现中的可见子空间。

### 7.2　一个只用闭读数就能计算的判据

给定制备 $c:\varnothing\to X\sqcup Y$，取有限个乘积制备 $p_i=u_i\sqcup v_i$。记 $G_{ij}=z(p_i^\dagger p_j)$，$b_i=z(p_i^\dagger c)$，$G^+$ 为 Moore–Penrose 广义逆。定义

$$
\delta(c)=\inf_{\{p_i\}}\left(z(c^\dagger c)-b^*G^+b\right).
$$

最小二乘投影公式表明它等于 $c$ 到 $\operatorname{im}J_{X,Y}$ 的距离平方。故强对称幺半性等价于所有 $c$ 的 $\delta(c)=0$。只要有界性和此条件成立，上述最小重构就是指定配边实验上的强对称幺半 dagger 函子。相干性可在稠密制备上逐一检验。

### 7.3　正长度圆柱的热迹判据

设几何中有自伴的正长度圆柱 $T_{X,t}$，满足半群律、在制备上 $t\downarrow0$ 时强趋于恒等。设每个圆柱可弯折成有限范数的 $\eta_{X,t}$，从而

$$
\langle\bar u\sqcup v,\eta_{X,t}\rangle
=\langle v,T_{X,t}u\rangle,\quad
\|\eta_{X,t}\|^2=z(S^1_{2t}\times X).
$$

以上约定内积对第二项线性。再要求对不交并的圆柱及弯折按几何分量并置。定义

$$
\boxed{D_X(t)=z(S^1_{2t}\times X)-\operatorname{Tr}(T_{X,t}^*T_{X,t})
=\operatorname{dist}^2(\eta_{X,t},\operatorname{im}J_{\bar X,X})\ge0.}
$$

等式由正交投影及矩阵元平方和直接得到。热迹一项可用有限正交制备族矩阵元平方和的上确界计算。若 $T_{X,t}=e^{-tH_X}$，此项即 $\operatorname{Tr}e^{-2tH_X}$。

**判据。** 在上述条件下，对所有切口在同一个 $t>0$ 上有 $D_X(t)=0$，当且仅当全部 $J_{X,Y}$ 满射。

**证明。** 必要性显然。充分性取 $U=X\sqcup Y$。因两个弯折圆柱都能由分离制备逼近，$\eta_{U,t}$ 按分量并置后也能由四个分离制备的和逼近。若 $v\perp\operatorname{im}J_{X,Y}$，则对任意 $u\in\mathcal H_U$ 有 $\langle v,T_{U,t}u\rangle=\langle\bar u\sqcup v,\eta_{U,t}\rangle=0$。因此 $T_{U,t}v=0$。由自伴与半群律，$T_{U,t/2^j}v=0$。与稠密制备配对并取极限，得 $v=0$。等距映射的像闭，故满射。证毕。

此判据只适用于闭合热圆柱有限的几何实验。例如无限体积自由场一般不能直接使用。正长度不可省略，否则将把无限维恒等算子误作 Hilbert–Schmidt 算子。

### 7.4　有对偶的拓扑情形与反例

若零长度圆柱也可弯折且满足蛇形恒等式，则 $d_X=z(S^1\times X)<\infty$ 时，$\dim\mathcal H_X=r_X\le d_X$，其中 $r_X$ 为有限 Gram 矩阵秩的上确界。判据变为 $d_X=r_X$。这与拓扑万有构造的管状配边判据相符。

取二维定向半单模型 $A=\mathbb C^n$，各本原幂等元的 Frobenius 权重均为一。每个连通闭曲面给出 $n$，不交并相乘。给每个连通制备的各边界同时标以相同颜色并对颜色求和，缝合恰好计数相容着色，故反射正性成立。未标记圆周制备只给出 $u=\sum_i e_i$ 的倍数，$r_{S^1}=1$。环面却有 $d_{S^1}=n$。环带态为 $\sum_i\bar e_i\otimes e_i$，到乘积制备空间的距离平方是 $n-1$。把 $e_i$ 插入加入制备后，秩恢复为 $n$，各方向都可见。

这个反例测出闭实验重构缺少的方向。原来的二维场论确实存在，失败的是缺少标记的最小重构。

## 8　导出层面的重构和障碍

取 $\mathbf V$ 富集的对称幺半实验无穷范畴 $\boldsymbol{\mathcal B}$，记空切口为 $\mathbb1$，富集态射对象为 $\mathcal B(X,Y)$。由交换律，$R=\mathcal B(\mathbb1,\mathbb1)$ 是交换代数对象。假设相干的闭取值给出 $E_\infty$ 代数态射 $z:R\to k$。这是一个额外的链级要求，单独的零次乘法不保证这样的提升。

定义

$$
P_X=\mathcal B(\mathbb1,X),\qquad F_z(X)=P_X\otimes_R^{\mathbb L} k .
$$

复合给出函子性，并置给出含幺松对称幺半结构。$F_z(\mathbb1)\simeq k$，闭操作按 $z$ 作用。其强幺半性恰由下面的全部余纤维控制

$$
\mathcal D_{X,Y}=
\operatorname{cofib}
\left(P_X\otimes_R^{\mathbb L}P_Y\to P_{X\sqcup Y}\right)
\otimes_R^{\mathbb L}k .
$$

**定理 4　有对偶时的单个杯态检验。** 设所有切口有对偶。$F_z$ 强对称幺半，当且仅当对每个 $X$，余评价杯态的类在以下映射的像中

$$
H^0(F_z(X)\otimes_k F_z(X^\vee))
\longrightarrow H^0F_z(X\sqcup X^\vee).
$$

**证明。** 在富集态射逐一作 $R\to k$ 基变换后的范畴里，若杯态有原像，域上的 Künneth 公式将其写成有限个互补次数的齐次张量之和。把杯的一条腿沿评价折回，用蛇形恒等式得到 $\mathrm{id}_X$ 在同伦范畴中是有限个经空切口移位的复合之和，故在稳定幂等完备包络中 $X$ 是有限个 $\mathbb1$ 的移位直和的收缩项。固定 $Y$ 时，幺半比较两侧都延拓为关于 $X$ 的正合函子，在 $\mathbb1$ 处为等价，故在其移位、有限和与收缩项上都是等价。全部 $\mathcal D_{X,Y}$ 消失。反向由强幺半性立即得到。

同理，任何与 $z$ 相容的富集强幺半实现，在上述包络上作正合延拓后，典范的制备评价 $F_z(X)\to F'(X)$ 在空对象处为等价，因此处处为等价。这项唯一性依赖可生成性。在 $\mathbf{Mod}_{Hk}(\mathbf{Sp})$ 中，有对偶条件将值限制为完美对象。连续无限维模型需要第 7 节的正长度版本或第 6 节的解析重构。

**物理约化和高阶信息。** 另有相干缝合映射

$$
\Theta_X:F_z(X)\longrightarrow
\underline{\operatorname{Hom}}_k
(\mathcal B(X,\mathbb1)\otimes_R^{\mathbb L}k,k),
\qquad
\Theta_X(u)(v)=z(vu)
$$

（公式按基变换线性延拓）。在有反射且零次制备正好是所用实验的条件下，第 7 节的物理商是 $H^0\Theta_X$ 的像，再取 Hilbert 完成。一般不能把 $\operatorname{cofib}(\operatorname{fib}\Theta_X\to F_z(X))$ 当成导出像，因为它总等价于 $\Theta_X$ 的整个目标。应保留映射本身、其纤维与余纤维。若基变换产生额外零次类，还要验证这些类的物理实现与正性。

## 9　证明到哪里

| 目标 | 结论 |
|---|---|
| 从相对万有迹产生一套连续非拓扑场论 | 有质量自由实标量例子已完成，$d\ge2$ |
| 从一般带源取值恢复相对论真空理论 | 在定理 3 的解析、正性、协变和聚类条件下成立 |
| 从闭实验得到全部指定切口的幺半函子 | 在有界缝合和第 7 节的完备判据下成立 |
| 无穷范畴层面的切口重构 | 有相干乘法取值时有松幺半重构，有对偶时有定理 4 的充要判据 |
| 从任意场叠自动得到相互作用连续极限、所有规范扇区及延展缺陷 | 尚未证明。需要具体动力学、解析估计、反常处理和可生成性证明 |

**对猜想 C 的修正。** 要求从带插入、反射和切口的万有迹恢复由这些实验生成的最小理论。进一步声称它给出全部扇区时，必须检验生成性。即使全空间归一化取值唯一，原始插入与切口仍不可删除。

## 文献与归属

1. K. Osterwalder 与 R. Schrader，[Axioms for Euclidean Green’s Functions II](https://doi.org/10.1007/BF01608978)，§IV.1，式 (4.1)–(4.2) 与修订后的重构定理。另见 [Kravchuk、Qiao、Rychkov，§9.2.2](https://arxiv.org/abs/2104.02090) 对增长条件的分析。
2. M. Khovanov，[Universal construction of topological theories in two dimensions](https://arxiv.org/abs/2007.03361)，§1 式 (6)，拓扑万有构造与管状配边分解。
3. O. Gwilliam 与 K. Rejzner，[Relating nets and factorization algebras of observables: free field theories](https://arxiv.org/abs/1711.06674)，自由场的因子化代数与局域网背景。
4. [Algebraic Quantum Field Theory 讲义](https://moretti.maths.unitn.it/LectureNotesAQFT.pdf)，§1.2.4，Klein–Gordon 场的时间片。
5. D. Schlingemann，[From Euclidean field theory to quantum field theory](https://arxiv.org/abs/hep-th/9802035)，定理 3.4、3.7，另一条由具有零时刻代数的欧氏局域网重构有界可观测量的路线。

OS 重构、Wick 配对、Fock 表示和拓扑万有构造均有已有理论。本文在同一相对迹模型中写出显式比较，区分直接计算和外部定理，不作首创性断言。
