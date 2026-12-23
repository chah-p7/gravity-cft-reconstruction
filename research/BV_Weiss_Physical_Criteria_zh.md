# 猜想 A 的物理条件能放宽到哪里

2026-12-23 · 研究证明稿

[猜想 A](https://github.com/chah-p7/gravity-cft-reconstruction/blob/main/research/notes/Universal_Trace_Conjecture_A_zh.md) 比较独立的物理复形与盘限制的同伦左 Kan 延拓。下面分开处理有限实验、内部变分、高阶同伦的范数和切口传播。几种完备化的结论不能相互替代。本稿的组合论证有待独立复核。

## 1　有限探针的精确 Weiss 定理

对固定背景上的每个外部实验 $a$，给出占用区域 $S_a$。当且仅当 $S_a\cap V=\varnothing$ 时，允许在 $V$ 内追加插入并读出此实验。可把需要留出的隔离带并入 $S_a$。允许任意复杂的占用区域。取任一有限通道族 $J$，包含始终可读的真空坐标。记 $J(V)$ 为活跃指标，$F_J(V)$ 为所有内部插入在这些读数中的实际线性像，取复线性叠加。假定几何缝合给出自然的遗忘映射。空集取单位的像。

**条件 U（有限读数的局域可分辨性）。** 对非空 $W\subset V$，若 $J(W)=J(V)$，一组读数的线性组合在所有 $W$ 内插入上消失，则在所有 $V$ 内插入上消失。

条件只检验单个包含关系。它允许已有线性关系，不要求任何矩阵满秩。由有限维对偶，它等价于这些包含诱导的 $F_J(W)\to F_J(V)$ 为同构。也可先证所有读数对较小插入的像稠密，因有限维而自动精确。其物理意义是缩小制备区域可增加代价，但在保留相同的有限读数时不产生新的绝对选择定则。强制预算固定则可能失败。

**定理 1。** 条件 U 推出每个 $F_J$ 的普通复向量空间值 Weiss 同伦余下降，包括所有正 Čech 次数。更一般地，若 $F_J$ 为非正上同调次数的独立实验复形，只需上述同活跃集包含诱导各阶同调同构。

**证明。** 固定 Weiss 覆盖 $\{V_i\}$。在增广交替 Čech 链上，先看任意一个只含有限多指标的循环及其全部面，把增广的 $V$ 也列入。对其中每个非空交集 $V_I$ 选一点。对每个不活跃的 $a\in J$ 再从 $V_I\cap S_a$ 选一点。总共只选了有限个点。Weiss 性给出一个 $V_k$ 同时包含这些点。于是
$$
V_I\ne\varnothing\Rightarrow V_{Ik}\ne\varnothing,\qquad
J(V_{Ik})=J(V_I).
$$
空交集保持空。相应面映射 $r_I:F_J(V_{Ik})\to F_J(V_I)$ 均可逆。对 $I$ 上的系数 $v$，在最前面插入顶点 $k$，系数取 $r_I^{-1}v$，重复顶点项置零。删除第一顶点给出 $v$，其余面由包含方块交换而与先取面后插入的项相消。故在该循环上 $\partial h+h\partial=1$。对复形先对内部微分取同调再应用上述计算，按反场数及 Čech 次数为第一象限的谱序列收敛。证毕。

若只在每个 $J$ 上分别证明，则得到有限实验塔逐阶段的结论。若还要求内在 pro 范畴中的无限余极限，则须另行检验。取同伦逆极限可得到 $\operatorname{holim}_J |\check C(F_J)|\simeq\operatorname{holim}_JF_J(V)$，没有自动把左侧换成 $|\check C(\operatorname{holim}_J F_J)|$。

**可验例子。** 在连通、维数至少二的流形上，取具有解析系数的有质量自由标量，外部探针为有限个互异位置处的普通点场与其分离乘积，采用无自收缩的 Wick 读数。若带任意数量内部点插入的振幅差在任一小球中恒为零，它在避开外部点及碰撞的有序配置空间上解析，由该空间连通而全为零。对由普通涂抹场乘积生成的内源，Wick 配对是局部可积的配对核乘积，无额外接触项，故也分离全部内源。具有相同延拓性质且无未检测接触项的相互作用理论可用同一判据。单独的反射正性不保证此性质。

**两个严格性警告。** 第一，$k$ 随循环与探针族变化，逆映射的物理制备代价未必有界。第二，若直接用位于零次的读数商，定理只适用于该商，不能据此消除原始实验复形中的内禀高阶结构。

## 2　只用有界探针检验变分关系

给定外部数据 $b$ 和可独立改变的实模 $x_1,x_2,\dots$。概率 $\mu$ 在标准 Borel 空间上。给定 $b,x_{>n}$ 后，前 $n$ 模具有全空间严格正 $C^1$ 密度，坐标对数导数 $\beta_i$ 可积并满足分部积分。不要求与高斯等价或存在谱隙。取 $C_q=L^1(\mu;\Lambda^q\ell^2)$，Hilbert 外幂。对有限槽光滑有界柱系数及有界一阶导数，允许有界 $b$-因子，从
$$
\delta(F e_i)=-\partial_iF-\beta_i F
$$
逐槽交替延拓，取最小图闭包 $\delta_{\min}$。记 $\mathscr T=\bigcap_n\overline{\sigma(b,x_{>n})}^{\,\mu}$。

**命题 2。** 反场数 $q$ 下的约化同调为
$$
\ker\delta_q/\overline{\operatorname{im}\delta_{q+1}}
\simeq
\begin{cases}
L^1(\mathscr T,\mu),&q=0,\\
0,&q>0.
\end{cases}
$$

**证明。** 有界光滑柱形式分离 $L^1$，其外微分有界，故 $\delta$ 可闭。Banach 伴随 $d_{\max}$ 的域是本质有界形式中沿每个有限切片有弱外微分，且导数由同一个本质有界形式给出者。用有限尾坐标及外部测试离解，在紧集上以 $C^1$ 逼近除掉正密度可得通常的分布恒等式。逆向用径向截断及对数导数可积性。切片分布微分给出 $d_{\max}^2=0$。若 $a=\delta_{\min}c$，对所有适合次数的 $G\in\operatorname{Dom}d_{\max}$ 有 $\langle a,d_{\max}G\rangle=0$。对闭图使用 Hahn–Banach 分离得 $(a,0)\in\operatorname{graph}\delta_{\min}$，故确为复形。

零次边界的湮灭子为各切片上弱导数为零的有界函数，正是 $L^\infty(\mathscr T)$。条件期望的核即边界闭包。若 $q>0$，取 $A\in\ker\delta_q$ 及湮灭所有 $q$ 次边界的 $G\in L^\infty$，故 $d_{\max}G=0$。对前 $n$ 个变量用光滑紧支撑概率密度 $\rho_n$ 选锚点 $y$。置
$$
F_{s,y}(x)=(y+s(x_{\le n}-y),x_{>n}),\qquad
Q_nG=\int\rho_n(y)\operatorname{pr}_{\Lambda^q\ell^2_{>n}}G(y,x_{>n})\,dy .
$$
始终固定 $b$。有限切片密度严格正，积分不依赖零测集代表。Cartan 公式给 $G-Q_nG=d\alpha_n$，其中 $\alpha_n$ 是沿 $F_{s,y}$ 拉回取 $ds$ 分量积分再对 $y$ 平均，范数至多 $C_n(1+|x_{\le n}|)\|G\|_\infty$。粗糙形式在每个更大有限切片先磨光再取极限。锚点平均保证局部 $L^1$ 收敛，因 $s$ 与 $1-s$ 至少一个不小于 $1/2$，可分别对 $x_{\le n}$ 或 $y$ 换元。

乘以半径 $R$ 内为一、$2R$ 外为零、梯度至多 $C/R$ 的 $\chi_R(x_{\le n})$，则 $\chi_R\alpha_n$ 在伴随域，截断误差一致有界且移向尾部。故
$$
0=\langle A,d(\chi_R\alpha_n)\rangle\ \Longrightarrow\
|\langle A,G\rangle|=|\langle A,Q_nG\rangle|
\le\|G\|_\infty\|\operatorname{pr}_{\Lambda^q\ell^2_{>n}}A\|_1\longrightarrow0.
$$
再次 Hahn–Banach 即得结论。

若 $\mathscr T=\sigma(b)$ 模零测，则外部探针完备。一般时额外障碍恰为 $L^1(\mathscr T)\to L^1(\sigma(b))$ 的条件期望核。此结果不推出边界闭像，不能替代普通拟同构。

## 3　不损失范数的收缩，静态二点读数何时足够

令 $d$ 为柱外微分的最小 $L^2$ 闭包，$\delta=d^*$。先取 $\mathbb R^n$ 上光滑正密度 $\mu=e^{-V}dx$ 且 $V$ 凸。记 $C_P$ 为最小的方差形式 Poincaré 常数，$\sigma^2=\|\operatorname{Cov}X\|_{\rm op}$。记 $L_*$ 为在各反场次数上共同的最小收缩范数，收缩到常数。

**命题 3。** 在上述对数凹情形，
$$
\sigma^2\le L_*^2=C_P\le C_{\rm KLS}\sigma^2 .
$$
右端采用近期 KLS 证明中的维数无关 Poincaré 定理，先对白化后的分布应用。见 [Song–Zhang v2](https://arxiv.org/pdf/2610.01447v2)、[Bizeul–Klartag–Lehec](https://arxiv.org/abs/2610.05474)。下述高阶部分另证。若不用这个近期输入，可直接使用 $C_P$，或由 [Milman 定理 1.5](https://arxiv.org/pdf/0712.4092) 改用所有单位 Lipschitz 读数的一阶绝对涨落。

**证明。** $\delta h_0 f=f-\mathbb Ef$ 对 $f-\mathbb Ef$ 配对得 $C_P\le\|h_0\|^2$。线性探针给 $\sigma^2\le C_P$。对 $k>0$ 及正交于 $\ker d_k$ 的 $v\in\operatorname{Dom}d_k$，有 $\delta v=0$，且每个分量均值零，因为常形式闭。分部积分得
$$
\|dv\|^2=\|\nabla v\|^2+\langle(\nabla^2V)^{[k]}v,v\rangle
\ge C_P^{-1}\|v\|^2 .
$$
$[k]$ 表示逐槽作用后求和。先对紧支撑光滑形式用联合图范数公式，再截断及局部磨光推广。零次直接用 Poincaré。故各次像闭。正次数调和形式各分量也均值零，因为常形式有线性原像，线性函数平方可积，截断可入图域。同一估计排除调和形式。取 $d$ 的最小范数原像并对偶，正交分解即得收缩。

**连续版本。** 假定有可数正交模，有限坐标边缘光滑正且对数凹，协方差算子范数一致有界，柱外微分可闭。对闭形式 $u$ 取图逼近 $u_j$。在包含其全部坐标及外槽的真实边缘上，投影到 $\ker d$ 得 $w_j$，并取 $dv_j=w_j$，则
$$
\|u_j-w_j\|\le C\|du_j\|,\quad
\|v_j\|\le C\|u_j\|,\qquad C=\sqrt{C_{\rm KLS}}\,\sigma.
$$
用有限维图逼近再拉回可知 $v_j$ 在全空间最小域中，范数按边缘定义保持。弱子列及闭图给出原像。若条件律随外部变化，取本质一致常数及可测的条件分解，零次投影改为条件期望。

**有界非凸扰动。** 令 $V=V_0+W$，$V_0$ 凸，$\operatorname{osc}W\le A$。参考概率 $\nu\propto e^{-V_0}$ 与 $\mu$ 的密度比上下界之比至多 $e^A$，$d$ 的图域不变，原像代价增加至多 $e^{A/2}$。又 $\sigma_\nu^2\le e^A\sigma_\mu^2$，因此
$$
\sigma_\mu\le L_*(\mu)\le e^A\sqrt{C_{\rm KLS}}\,\sigma_\mu.
$$
允许高度有界、曲率任意大的起伏。要取统一界，$A$ 需对截断和外部条件一致。独立块还可分别处理。若每块全阶 Hodge Laplacian 在非调和部分有下界 $\lambda_i$，乘积的 Laplacian 是逐块和，非调和部分下界 $\min_i\lambda_i$。所以逐块有界扰动不必累加总振幅。

**严格放宽的例子。** $\mu_n\propto\prod_i e^{-\sqrt{1+x_i^2}}dx_i$ 对数凹且协方差算子范数与 $n$ 无关。加 $\|x-y\|^2/(2t)$ 后，固定 $t$ 令一个 $y_i\to+\infty$，该坐标平移后的极限是方差 $t$ 的高斯，支配收敛用势的一阶导数有界即可。强凸性给相反上界。故最大钉扎易感率 $\chi(t)=t$，旧条件 $\int_0^\infty [\chi(t)-at/(a+t)]_+t^{-2}dt$ 发散，但此处有与维数和次数均无关的收缩。

## 4　一般非凸势，可允许不同尺度的曲率相消

沿用前一稿的有限维正则性。$\mu$ 光滑严格正、各阶矩有限，钉扎协方差在任意正时间紧区间上一致有界。记 $\mu_t=\rho_t dx=\mu*\mathcal N(0,tI)$，$W_t=-\log\rho_t$，$P_t=e^{t\Delta/2}$。加势 $\|X-y\|^2/(2t)$ 的协方差为 $\Sigma_{t,y}$。定义
$$
\kappa_q(t)=\frac qt-\frac1{t^2}\sup_y\sum_{i=1}^q\lambda_i^\downarrow(\Sigma_{t,y}),\quad
K_q(t)=\int_0^t\kappa_q(s)ds,\quad
I_q=\int_0^\infty e^{-2K_q(t)}dt.
$$
按从大到小排列协方差特征值。假定各固定模型的 $\kappa_q$ 在零点可积，族上一致控制 $I_q$ 即可，无须把负曲率单独积掉。

**命题 4。** 对每个有限模型所有相关次数 $I_q<\infty$ 时，存在 $\|h_{q-1}\|\le\sqrt{q I_q}$ 的 BV 收缩。下式同时给出有限时段版本。

**证明。** $\nabla^2W_t=I/t-\Sigma_{t,y}/t^2$，故 $q$ 槽曲率下界为 $\kappa_q$。由光滑测试形式 $u$ 演化
$$
\partial_t u_t=\tfrac12\Delta u_t-\mathcal L_{\nabla W_t}u_t .
$$
为严格处理零点，先在 $\eta>0$ 置 $u_\eta=u$。正时间段漂移全局 Lipschitz，后验再加线性源等于平移 $y$，协方差一致界给出中心化次高斯矩和所需高阶导数界。有限段的扩散流拉回实现演化，$d$ 交换。分部积分得
$$
(\|u_t\|_{\mu_t}^2)'=-\|\nabla u_t\|^2-2\langle(\nabla^2W_t)^{[q]}u_t,u_t\rangle,\qquad
\|u_t\|_{\mu_t}\le e^{K_q(\eta)-K_q(t)}\|u\|_{\mu_\eta}.
$$
且 $\partial_t P_tu_t=-P_t(d\delta_t+\delta_td)u_t$。关键改进是对测试 $v$ 用逐系数后验平均 $S_tv=P_t(\rho_0 v)/\rho_t$。它是 $P_t:L^2(\mu_t)\to L^2(\mu)$ 的伴随。由热方程商法则
$$
\partial_t S_tv=\tfrac12\Delta S_tv-\nabla W_t\cdot\nabla S_tv,\quad
\partial_t\|S_tv\|_{\mu_t}^2=-\|\nabla S_tv\|_{\mu_t}^2 .
$$
故 $\int_0^\infty\|\nabla S_tv\|^2dt\le\|v\|_\mu^2$。先取有界光滑测试，Jensen 控制初端，再由稠密性延拓。对 $\eta\le s<T$，
$$
\left|\left\langle\int_s^T P_t\delta_t u_tdt,v\right\rangle_\mu\right|
=\left|\int_s^T\langle u_t,dS_tv\rangle_{\mu_t}dt\right|
\le e^{K_q(\eta)}\|u\|_{\mu_\eta}\|v\|_\mu
\sqrt{q\int_s^T e^{-2K_q(t)}dt}.
$$
用到了外微分的反对称化代价 $\sqrt q$。这给出原像积分的范数 Cauchy 性。取 $T\to\infty$ 的子列使 $e^{-K_q(T)}\to0$。对非闭测试形式用 $q+1$ 次估计控制 $du$ 项，得 $P_\eta u=dB_{q,\eta}u+B_{q+1,\eta}du$。以图弱闭性令 $\eta\downarrow0$，再逼近任意闭形式，最后取最小原像的伴随得到结论。原条件 (R) 给 $K_q(t)\ge q\log(1+t/a)-qB$，所以 $I_q\le ae^{2qB}/(2q-1)$。这里只主张覆盖旧条件，不声称每个参数上的数值估计都更小。

**只检验到某个尺度。** 若在有限 $T$ 有 $\chi(T)=\sup_y\|\Sigma_{T,y}\|\le T$，则 $\mu_T$ 对数凹。对闭形式，在时间 $T$ 由命题 3 解 $u_T=dv_T$，将 $P_Tv_T$ 加入短时积分。非闭核心先在 $T$ 用完整收缩公式，再按上一段取极限。得到
$$
\|h_{q-1}\|\le\sqrt{q\int_0^T e^{-2K_q(t)}dt}
+e^{-K_q(T)}\sqrt{C_{\rm KLS}(\sigma^2+T)} .
$$
若 $W_T$ 仅与凸势相差振幅 $A$，第二项再乘 $e^A$。此处 $\sigma^2=\|\operatorname{Cov}_\mu X\|$。不需知道 $T$ 以后的全部响应曲线。该估计在有限模型逐个成立，取统一界后向连续域转移仍须证明闭域比较。

**非凸障碍。** 取 $\mathbb R^2$ 上 $\mu_\epsilon\propto e^{-(r^2-1)^2/\epsilon^2}dx$，$0<\epsilon\le1$。协方差有界，标量 Poincaré 常数也一致有界。径向密度 $p(r)\propto r e^{-(r^2-1)^2/\epsilon^2}$，用 $|f(r)-f(1)|^2\le|r-1|\int_{[r,1]}|f'|^2$（区间端点按大小重排）。$s<1$ 时 $\int_0^s(1-r)p(r)dr\le p(s)$；$s\ge1$ 时 $\int_s^\infty(r-1)p(r)dr\le C p(s)$，令 $v=r^2-1$ 即得。故径向方差受控。角向对径向平均用圆周 Poincaré 和 Cauchy–Schwarz，常数至多 $\mathbb E r^2$。但 $u=\chi(r)d\theta$，其中 $\chi$ 在 $r\le1/4$ 为零、$r\ge1/2$ 为一，满足 $\delta u=0$，$\|u\|\gtrsim1$，$\|du\|^2\lesssim\epsilon^{-1}e^{-9/(16\epsilon^2)}$。由 $\|u\|^2=\langle du,h_1u\rangle$ 可见收缩代价指数发散。每个固定模型的支撑仍为整个平面。极小概率的中心区域已足以影响角向高阶关系。

## 5　切口只检查可制备态

设 $J:X\to\mathcal H_\Sigma$ 为有界制备映射，$H\ge0$，$P_E=\mathbf1_{[0,E]}(H)$。则
$$
\forall E<\infty,\ P_EJ\text{ 紧}\quad\Longleftrightarrow\quad
e^{-\ell H}J\text{ 对某个（等价地每个）}\ell>0\text{ 可按算子范数有限秩逼近}.
$$
右推左由左乘有界的 $e^{\ell H}P_E$，左推右由高能尾范数至多 $e^{-\ell E}\|J\|$ 及 Hilbert 目标的正交有限秩逼近。对 $J(A)=A\Omega$，这是 Haag–Swieca 型局域相空间紧性，参见 [Buchholz–Porrmann](https://www.numdam.org/item/AIHPA_1990__52_3_237_0/)。若 $H=-\Delta$ 于 $\mathbb R^d$，$J$ 为有界区域上 $L^2$ 函数延零，$P_E J$ 在 Fourier 表示中有平方可积核，尽管全空间有连续谱。开通道的紧性仍不能替代闭环所需的迹估计。

## 6　若选择保留实验记录的范数完备化

还有一种与第 1 节不同的精确判据。设完整可控操作的记录包含随机紧支撑 $K$，时空取第二可数流形，记录的变分总量有限。假定实验系数按记录分解为 $L^1$ 直积分，局域子空间恰为 $K\subset V$ 的分量，允许对记录作任意有界可测后选择。相位的两条分支取支撑并集。此处指全部可控耦合的支撑，不能仅取最终读出位置。

**命题 5。** 在这种分解中，各个固定链次数的全部 Weiss 增广 Čech 复形在 $\ell^1$ 求和下有范数一以内的填充，当且仅当几乎所有非零记录的 $K$ 有限。并不需要统一点数上界或有限期望点数。

**证明。** 任取 Weiss 覆盖，各 $U^n$ 第二可数，分别选可数子覆盖取并，仍为 Weiss 覆盖。给每个有限记录指派首个含其支撑的成员，指派可测。按指派标签切分每个系数后前插该标签，交替边界给出恒等，互斥切分的 $L^1$ 范数正好相加。若存在无限支撑的正变分质量，选择一个非零记录向量，其变分测度推至紧集空间。由 Radon 内正则性可取正质量的紧族 $\mathcal K$，其元素均为无限紧集。对任意有限点集 $S$，存在开邻域 $O_S$ 不包含任何 $K\in\mathcal K$ 作为子集。否则取半径递减至零的邻域及其中的 $K_j$，紧子列的极限包含于 $S$，矛盾。$\{O_S\}$ 是 Weiss 覆盖，却在零阶增广处遗漏这部分质量，连稠密性都失败。证毕。

对于非正次数复形，若微分逐次有界并与支撑包含相容，第一象限双复形逐列消元给出相应总复形的正合性。后选择不必与微分交换。必要性仅指逐链次数的判据，因为某些记录在取同调后可能消失。这里是指定的 $\ell^1$ 完备 Čech 模型，不将它等同于所有拓扑范畴的同伦余极限。

## 7　结论边界

有限实验定理能给每个阶段的精确几何重构，约化同调定理能分开尾部扇区和实验冗余，范数定理控制原像代价，切口紧性控制有限精度通道。它们可以分别使用。若要恢复一个独立给定的完整物理复形，仍要比较有限实验拓扑、物理能量范数和所选的支撑完备化。带荷开放边界数据不可从未包含这些通道的标量探针中凭空恢复。
