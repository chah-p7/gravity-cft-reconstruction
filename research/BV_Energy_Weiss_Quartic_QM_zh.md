# 连续四次振子的 BV 收缩、物理能量估计与 Weiss 余下降

2026-12-23 · 研究证明稿

[猜想 A 原文](https://github.com/chah-p7/gravity-cft-reconstruction/blob/main/research/notes/Universal_Trace_Conjecture_A_zh.md) 固定时空开集偏序，对独立构造的物理复形检验

$$
\eta_U:\operatorname*{hocolim}_{D\in\operatorname{Disk}(U)}\mathbb F(D)\longrightarrow\mathbb F(U).
$$

这里 Disk 含空集及有限个不交坐标球之并。本文对一维时间圆周上的一个真实相互作用模型给出证明。对每个紧支撑先做 Hilbert 完备化，再允许支撑扩大。全开集不额外加入支撑逃向边界的极限。另给出两个独立反例，说明一般化需要新条件。本文不宣称仓库中自由生成的代数测试复形到本实现是拟同构。

## 1　独立的物理构造

取 $\hbar=1$，$M=S^1_\beta$，

$$
W(x)=m^2x^2/2+\lambda x^4/4,\quad m,\lambda>0,\quad
H=-\tfrac12\partial_x^2+W-E_0,\quad K_t=e^{-tH}.
$$

$E_0$ 是最低能量，正归一化基态 $\Omega$ 满足 $K_t\Omega=\Omega$。$K_t$ 在 $t>0$ 为迹类，由振子比较即可。以协方差 $(-\partial_t^2+m^2)^{-1}$ 的周期高斯路径为参考，乘以 $\exp(-\lambda\int X^4/4)$ 并归一化，得概率 $\mu$。Feynman–Kac 与高斯 Markov 性给出循环端点密度 $\prod K_{t_i}(z_i,z_{i+1})/\operatorname{Tr} K_\beta$，给定端点后各段为相互独立的相互作用桥。参见 [Simon](https://arxiv.org/abs/math-ph/9907022) 与[仓库第 7–8 节](https://github.com/chah-p7/gravity-cft-reconstruction/blob/main/notes/interacting-bv-trace.md)。

用 $K\Subset U$ 表示有限个不交正长度闭弧之并，允许空集、整圆，相接的弧合并。记 $\mathscr F_K=\sigma(X|_K)$，

$$
E_K=H^1_0(\operatorname{int}K),\quad \|h\|_E^2=\int(|h'|^2+m^2|h|^2),\quad
C_q(K)=L^2(\mathscr F_K,\mu;\widehat\Lambda^q E_K).
$$

整圆用周期 $H^1$。反场数 $q$ 对应次数 $-q$。令 $d$ 为沿 $E_K$ 的最大弱外微分，$\delta=d^*$ 为 BV 散度，取其图范数。等价地，$\delta$ 是如下核心算子的闭包

$$
\delta(Fh)=-D_hF+F\left(\int X(-h''+m^2h)+\lambda\int X^3h\right).
$$

高阶取交替逐槽散度，核心用光滑有界柱函数和紧支撑光滑方向。弱外微分的定义即对此核心分部积分。用紧支撑平滑方向正交化得到 $E_K$ 的可数正交基，坐标 $\int X(-e_i''+m^2e_i)$ 在给定端点的高斯桥上为独立标准高斯。连同端点它们生成路径信息，因为各中心化路径取值的 Cameron–Martin 表示向量可按基展开。有限槽测试乘以任意有限尾坐标和端点测试，离解即得下节的切片弱导数。反向由 Fubini 验证，有限方向逼近一般方向时线性项由高斯等距及倾斜密度有界控制，三次项由 Sobolev 嵌入与路径矩控制。取值型光滑柱测试也可在切片上直接验证。弱外微分在每个切片上平方为零，故伴随给出复形。对 $K\subset L$，延零方向、保留系数的包含保持范数及核心散度公式，故是有界链映射。

物理对象取 $\mathbb F(U)=\operatorname*{hocolim}_{K\Subset U}(C_\bullet(K),\delta)$。这里只使用路径测度与紧支撑，未使用盘覆盖。第 4 节说明如何在完备系数范畴中解释。

## 2　条件 BV 收缩

固定各端点 $z$ 及前 $N$ 个坐标以外的尾变量，写 $X=Y+\sum_{i=1}^N x_i e_i$。条件负对数密度略去常数为

$$
S_N=\tfrac12 |x|^2+\tfrac\lambda4\int_K X^4,\qquad
(\nabla^2 S_N)_{ij}=\delta_{ij}+3\lambda\int_K X^2e_i e_j .
$$

故 $\nabla^2S_N\ge1$。这个下界由势的符号与高斯能量度量算出，椭圆主符号本身不保证它。令 $d_N=\sum_i dx_i\wedge\partial_i$，$\delta_N=\sum_i\iota_i(-\partial_i+\partial_i S_N)$。由外乘和内乘的反对易关系及 $[\partial_i,-\partial_j+\partial_j S_N]=\partial_{ij}S_N$ 得

$$
\|d_Nu\|^2+\|\delta_Nu\|^2
=\sum_i\|\partial_i u\|^2+\langle(\nabla^2S_N)^{[q]}u,u\rangle
\ge q\|u\|^2 .
$$

$[q]$ 表示分别作用于每一槽再求和。先对光滑紧支撑形式计算，再径向截断和局部磨光推广到联合图域。截断交换子只含截断的一阶导数，紧集上权密度光滑严格正。背景见 [Johnsen](https://arxiv.org/abs/1703.10011)。

对闭 $q$ 形式 $u$，$q>0$，在 $\ker d_N$ 上定义 $\delta_N v\mapsto\langle u,v\rangle$，范数至多 $\|u\|/\sqrt q$。投影到 $\ker d_N$ 不改变 $\delta_N v$，因为正交补为上一相应伴随的像的闭包，落在 $\ker\delta_N$ 中。Riesz 表示给出 $d_N b=u$，$\|b\|\le\|u\|/\sqrt q$。

**无穷维极限。** 只投影闭形式的外代数指标至前 $N$ 槽，保留全部随机系数，所得形式在切片上闭。逐片取最小范数原像。可测性可由可数光滑紧支撑测试的弱方程验证。先满足前 $k$ 条约束，用有限 Gram 矩阵的广义逆求最小范数解，嵌套仿射闭子空间的投影在 $k\to\infty$ 时强收敛。全空间中的这些原像 $b_N$ 一致有界。取弱收敛子列，对任意固定有限槽测试，当 $N$ 足够大时全部方向均已包含，故极限满足 $db=u$。零次弱导数为零意味着各有限切片上为常数，高斯等价性与尾零一律说明它只依赖端点。整圆只剩常数。

取 $d$ 在闭形式上的最小范数右逆 $T_q$，在正交补置零。对正交分解取伴随，得 $h_q=T_{q+1}^*$ 和

$$
\boxed{\delta h+h\delta=1-\Pi_\partial,\quad
\|h_q\|\le(q+1)^{-1/2},\quad h^2=0.}
$$

$\Pi_\partial$ 是零次端点条件期望，在高阶置零。$\delta h$ 与 $h\delta$ 为正交投影。所有估计逐端点成立。给定支撑 $L\Subset U$ 和 $\epsilon>0$，先选 $L\subset\operatorname{int}K\subset K\subset N_\epsilon(L)\cap U$，算子不使用 $K$ 外路径。算子依赖于 $K$，不声称随支撑严格自然。

## 3　网格正则化与能量

取含端点的有限网格 $\pi$，$Q_\pi$ 为给定网格值的条件期望。设

$$
P_{\pi,0}=Q_\pi,\quad P_{\pi,1}=h_0Q_\pi\delta,\quad P_{\pi,q}=0\ (q\ge2),
\qquad
H_{\pi,0}=h_0(1-Q_\pi),\quad H_{\pi,q}=h_q\ (q\ge1).
$$

由 $\Pi_\partial Q_\pi=\Pi_\partial$、$\Pi_\partial\delta=0$ 得 $\delta h_0 Q_\pi\delta=Q_\pi\delta$，逐次代入即得

$$
P_\pi^2=P_\pi,\quad \delta P_\pi=P_\pi\delta,\quad 1-P_\pi=\delta H_\pi+H_\pi\delta,\qquad
\|H_\pi\|_{L^2\to L^2}\le1,\quad \|P_\pi\|_{\rm graph\to graph}\le\sqrt2.
$$

一次估计用 $\|P_{\pi,1}u\|^2+\|\delta P_{\pi,1}u\|^2\le2\|\delta u\|^2$。网格嵌套加密时由路径连续性和鞅收敛得 $Q_\pi u\to u$。一次像是有限节点中心化函数的指定 BV 原像，系数未必是柱函数。这是通过两项有限节点复形的分解，不能据此宣称所有反场次数上强收敛到恒等。

对长度 $t$ 的单弧，记

$$
\mathcal K_A(x,y)=K_t(x,y)\mathbb E_{xy}A,\quad
M_q(A)(x,y)=K_t(x,y)(\mathbb E_{xy}|A|^2)^{1/2},\quad R_s=(1+H)^{-s}.
$$

取链上的能量半范数 $b_{s,q}(A)=\|R_s M_q(A) R_s\|_{\rm op}$，$M_q$ 是非负核。$R_s$ 对 $s>0$ 为热半群的正 Gamma 平均，$R_0=1$。若 $|B(x,y)|\le D(x,y)$，则 $|R_s B R_s f|\le R_s D R_s |f|$。由纤维估计逐点得

$$
b_{s,q+1}(h_q A)\le(q+1)^{-1/2}b_{s,q}(A),\qquad
b_{s,0}(Q_\pi A)\le b_{s,0}(A).
$$

同理 $H_{\pi,0}$ 有界，$b_{s,1}(P_{\pi,1}A)\le b_{s,0}(\delta A)$，一次图半范数取平方和仍有 $\sqrt2$ 界。对物理能量半范数 $p_s(B)=\|R_s B R_s\|_{\rm op}$ 有

$$
\mathcal K_{Q_\pi A}=\mathcal K_A,\qquad p_s(\mathcal K_A)\le b_{s,0}(A).
$$

这些常数与网格、端点和 $\lambda>0$ 无关。非零端点均值零的 $A$ 满足 $p_s(\mathcal K_A)=0$ 却有 $\delta h_0A=A$。控制原像的链范数必须保留相消前的信息。

## 4　端点物理商和完备系数

[Davies–Simon，定理 6.3](https://math.caltech.edu/SimonPapers/173.pdf) 适用于此势，两端增长指数均为 4。由内禀超压缩性有 $K_t(x,y)\le C_t\Omega(x)\Omega(y)$。下界也成立。写 $p_t=K_t/(\Omega\otimes\Omega)$，它是相对于 $\Omega^2 dx$ 的对称 Markov 核。取紧集使余集的平稳质量小于 $1/(2C_{t/3})$，则每个出发点在时间 $t/3$ 落入紧集的概率至少 $1/2$。中间一步核在紧集平方上有正最小值，三步合成给出 $p_t\ge c_t>0$。常数允许依赖弧长。

若 $K$ 有 $r$ 个分支，端点边缘密度与 $\prod_{j=1}^{2r}\Omega(z_j)^2$ 等价且密度比上下有界。因此

$$
A\longmapsto \mathcal K^K_A(z)=\prod_{j=1}^r K_{t_j}(x_j,y_j)\ \mathbb E[A\mid z]
$$

在零次商上给出到 $Y(K)=L^2(\mathbb R^{2r},dz)$ 的有界同构，逆由除以各段核后取端点函数给出。$M_q$ 的平方可积性也随之成立。任意联合端点核均允许，未限制为有限秩张量。外部探针能检测端点条件均值，因为端点可由外侧路径连续极限获得，给定端点后两侧独立。取 $Y(\varnothing)=\mathbb C$，$Y(M)=\mathbb C$，全圆用 $\operatorname{Tr}(K_\beta)\mathbb E A$。其余次数映到零。

由桥缝合，包含 $K\subset L$ 的结构映射恰为下列运算的复合。

- 向外延长自由段，在端腿作用 $K_s$。
- 加入孤立长度 $s>0$ 的弧，张量上核 $K_s$。
- 合并跨过长度 $s>0$ 的缺口，将两条腿与 $K_s$ 做 Hilbert 配对。闭合最后一个缺口同理。

每个固定操作有界，合并的范数至多 $\|K_s\|_{\rm HS}$。这里没有假定 $s\downarrow0$ 的一致界。半群律给出复合相容性。因而 $C_\bullet(K)\to Y(K)[0]$ 是自然的逐对象有界链同伦等价。由第 2 节知它有图范数有界的逐对象同伦逆，无须这些逆严格自然。

**系数约定。** 一个精确选择是把完备 Hilbert 空间与有界映射视为加性范畴，取有界链复形的 dg 范畴（链同伦等价），再作稳定 Ind 完成，必要时取幂等完备化。无界的负次 BV 图复形先通过上面的自然比较在链同伦范畴中换为 $Y(K)[0]$。故只需要有界对象。$\mathbb F(U)$ 是这些对象的过滤余极限。用任意单个 Hilbert 空间 $V[0]$ 和所有平移检测等价就够，因为它们生成有界复形及其 Ind 完成。它们紧，映出保过滤余极限，在稳定范畴中又保有限余极限，故保这里的单纯实现。映到 $Y(K)[0]$ 的映射谱只有零次群 $\mathcal L(V,Y(K))$。因此下节只需对任意 $V$ 证明普通向量空间 bar 复形正合，把每个有界核算子后合成到 $\mathcal L(V,-)$ 即可。可参照 [Kerodon 关于紧对象的定义](https://kerodon.net/tag/0649)。取 $V=\mathbb C$ 也直接给出普通 $D(\mathbb C)$ 结论。

## 5　沿时间弧移动真空切口

以下是独立于 BV 谱估计的几何步骤。给定固定紧支撑 $L$，对 $K\subseteq L$ 使用 $Y(K)$。称一个支撑为 $(m,\epsilon)$ 小支撑，如果它可由至多 $m$ 个长度至多 $2\epsilon$ 的短弧覆盖。这里限制短弧数，不限制内部场变量的秩。

**局部填充引理。** 设 $L$ 由 $r$ 个弧组成，$\epsilon$ 小于最短弧长的五分之一。考虑支撑偏序的规范化 bar 链，$p$ 链由有限和 $(K_0\subsetneq\cdots\subsetneq K_p;v)$ 构成，$v\in\mathcal L(V,Y(K_0))$，首面推前系数。增广到 $\mathcal L(V,Y(L))$。若一个增广循环的所有支撑均为 $(m,\epsilon)$ 小支撑，则它能在 $L$ 内由 $(m+3r,\epsilon)$ 小支撑链填充。对整圆计 $r=1$。

**证明。** 先处理 $L$ 的一个分支 $[a,b]$，其余分支保持不动。给每个 $K$ 加上 $[a,a+\epsilon]$ 及 $[b-\epsilon,b]$ 两个窗口，包含给出自然变换。记 $\alpha=a+\epsilon$。以下只写该分支，$\alpha\le s\le b-\epsilon$。置

$$
B_sK=K\cup[a,s+\epsilon],\qquad
T_sK=[a,\alpha]\cup[s,s+\epsilon]\cup(K\cap[s,b]).
$$

定义系数映射 $Y(K)\to Y(T_sK)$。先推到 $Y(B_sK)$，再将其新增连续段在 $(\alpha,s)$ 处断开，在两个新腿插入 $\Omega\otimes\Omega$。$s=\alpha$ 不断开。填回这个缺口是恒等，因为 $\langle\Omega,K_{s-\alpha}\Omega\rangle=1$。在 $K$ 包含关系下这些映射自然，原因是断开处在每个 $B_sK$ 的固定连续区段之内，其余操作只接外腿。大支撑 $B_sK$ 仅用于计算系数，bar 中出现的是 $T_sK$。

对 $s<t\le s+\epsilon$，取共同上界

$$
R_{s,t}K=[a,\alpha]\cup[s,t+\epsilon]\cup(K\cap[t,b]).
$$

从 $K$ 经 $T_sK$ 或 $T_tK$ 再推至 $R_{s,t}K$ 的系数严格相同。前一路将右边窗口推进到 $t+\epsilon$，按半群律得到原来一路填到 $t+\epsilon$ 的核。后一路仅把新断口右侧的真空腿向左传 $t-s$，由 $K_{t-s}\Omega=\Omega$ 不变。若 $s=\alpha$，后一路将新腿配成标量 1。此核等式可先对纯张量核检查，固定正长度下所有操作有界，故对联合 Hilbert 核成立。

因此两条 bar 链映射经共同上界有棱柱同伦。具体而言对自然包含 $T\to R$，在旗标第 $j$ 个位置插入
$T K_0\to\cdots\to T K_j\to R K_j\to\cdots\to R K_p$
并以 $(-1)^j$ 求和，用 $T$ 的首项系数。交替边界中内部面两两抵消，留下两端之差。所有系数映到 $Y(L)$ 均与原增广相同。由有限步长不超过 $\epsilon$ 的网格，从 $s=\alpha$ 推至 $s=b-\epsilon$。起点为加窗后的原对象，终点只剩固定端窗，系数通过整段传播后插真空腿。每一步至多增加两端窗及一个长度不超过 $2\epsilon$ 的移动窗。

各分支依次操作，最后得到常值支撑，系数通过 $Y(L)$。正维规范化链在常值支撑上退化，零维增广循环的推前为零，由此得填充。整圆情形选一接缝，$a,b$ 为同一点，在接缝两边加入相接端窗，按相同公式移动。若 $B_sK$ 已是整圆，断开映射即 $c\mapsto c\,\Omega\otimes\Omega$，再闭合仍为 $c$，与原来保留外腿时先闭合其余缺口再断开相同。空集的增广为恒等。证毕。

## 6　任意 Weiss 覆盖的高阶相容性

给定 $U$ 的 Weiss 覆盖 $\{U_i\}$。令 $P$ 是 $U$ 中的上述紧支撑偏序，$P_0$ 为落在某一个 $U_i$ 内的支撑。增广 Čech 同伦余极限可先按交集内的紧支撑展开，再换成 $P_0$ 上的 bar。确切地，考虑非空有限指标集 $I$ 按反包含排列及 $K\subseteq U_I$ 组成的配对偏序。投影到 $P_0$ 为同伦终函子，因为在给定 $K$ 的逗号范畴内可将 $(I,L)$ 自然缩至 $(I,K)$，剩下的非空有限指标子集反向过滤。重复指标的普通 Čech 公式也可用同一论证，给定 $K$ 的可选指标形成非空单纯形。

现证 $P_0$ 上的 bar 到 $\operatorname*{colim}_{K\in P}\mathcal L(V,Y(K))$ 的增广正合。任一 $p$ 维循环只含有限多旗标。取一个大紧支撑 $L\Subset U$ 包含所有支撑，零维循环若在过滤余极限为零，可增大 $L$ 使其已经在 $Y(L)$ 的探针群中为零。把全部旗标的面也纳入，记其中所有支撑及 $L$ 的分支数最大值为 $r\ge1$。

取 $m=2r+3r(p+1)$。由 Weiss 性，$\{U_i^m\}$ 覆盖紧集 $L^m$。取足够小的 $\epsilon$，使前述所有非空分支长度大于 $5\epsilon$，并保证 $L$ 中任意 $(m,\epsilon)$ 小支撑落入一个 $U_i$。后一项取乘积最大距离下的 Lebesgue 数即可，短窗从其与支撑交集中选一点，不足 $m$ 个点用重复补齐。

为使支撑数不随细分发散，对这一有限面闭链系统递归构造链映射 $g$。同一旗标上只需在系数及各面像张成的有限维子空间选基后线性延拓。

1. 对顶点 $K$ 取其各分支端窗，中间缺口插入真空对，得到 $g$。推回 $K$ 为恒等，至多 $2r$ 个短窗。
2. 对 $q$ 旗标 $\sigma$，设最大支撑为 $K_q$。已构造的 $g(\partial\sigma)$ 是 $K_q$ 内的增广循环。$q=1$ 时用顶点推回恒等，$q>1$ 时用 $\partial^2=0$。第 5 节在 $K_q$ 内给出填充，定义为 $g(\sigma)$。短窗数至多 $2r+3rq$。
3. 原链与 $g$ 在 $P_0$ 内同伦。归纳将 $\sigma-g(\sigma)-h(\partial\sigma)$ 这个增广循环以终对象 $K_q$ 作锥，得到 $h(\sigma)$。因为 $K_q$ 本就在 $P_0$ 内，作锥无需小支撑。
4. 对变小后的原循环在 $L$ 内再用一次第 5 节。短窗数至多 $m$，故这次填充也完全在 $P_0$ 内。零次满射直接由任意紧支撑取端窗真空提升得到。

这证明了对每个 $V$ 的增广正合性，因而给出完备系数下的 Weiss 同伦余下降。此处没有交换 Banach 完备化与无穷直和，也不要求存在一个在所有覆盖、网格和链长上范数统一的 Čech 同伦。

**盘比较。** 取所有有限个不交开弧之并构成的 Weiss 覆盖。一维圆周上有限交仍属该基。也可直接展开 $(D,K)$，对每个盘可容纳的 $K$，包含它的 $D$ 可共同缩小，逗号范畴可缩。因此同一证明给出 $\eta_U$ 等价，包括 $U=M$。至此这个模型的猜想 A 闭合。

## 7　一般推广的两个独立反例

### 7.1　即使谱有隙，BV 原像也可能缺少任何有限阶能量界

另取 $\beta=1$，$V(x)=3\log(1+x^2)$，$H=-\partial_x^2/2+V$。势趋于无穷，二次型单位球在大紧集外有统一小的 $L^2$ 尾，由局部 Rellich 紧性知预解紧。严格正热核给出单重基态及正谱隙。它是局域椭圆、反射正、具有精确缝合的连续非高斯模型。分部积分由周期平移和有界 $V'$ 得到。令 $\rho(x)=K_1(x,x)/\operatorname{Tr}K_1$。由桥表示及
$|\int_0^1(V(x+B_t)-V(x))dt|\le 3\sup|B_t|$
和 Brownian 桥上确界的高斯尾，得 $\rho(x)\asymp(1+x^2)^{-3}$，同时验证迹有限。

取非零非负 $f\in C_c^\infty$，$c=\int f\rho$。设 $\delta B=f(X_0)-c$，方向度量取 $H^1$，$B$ 至少可积。令 $b(x)=\mathbb E[B(0)\mid X_0=x]$。对任意 $g(X_0)$ 分部积分，

$$
-(\rho b)'=\rho(f-c),\qquad
b(x)=\frac1{\rho(x)}\int_x^\infty \rho(y)(f(y)-c)dy .
$$

积分常数由 $\rho b\in L^1$ 决定。在正半轴远端 $-b(x)\asymp x$。对任意 $s\ge0$，取归一化平移紧支撑测试 $\psi_R=\psi(\cdot-R)$，则

$$
p_s(M_b)\ge
\frac{|\langle\psi_R,M_b\psi_R\rangle|}
{\|(1+H)^s\psi_R\|^2}
\gtrsim \frac{R}{(1+\log R)^{2\lceil s\rceil}}\to\infty .
$$

分母估计把整数幂展开即可，势的正阶导有界。输入 $M_{f-c}$ 有界。故若反场拓扑控制该切口的条件响应，就连收缩到常数的单个原像也不具此能量正则性。此例不排除保留这个插入的有限节点投影。另取 $f_R(X_0)=f(X_0/R)$，其中 $f$ 支撑在 $(1,2)$，则方差量级 $R^{-5}$，$H^1$ 方向梯度平方积分为 $O(R^{-7})$。若中心化 $L^2$ 上有有界散度右逆，分部积分和 Cauchy–Schwarz 将推出 Poincaré 不等式，与上述比例矛盾。

### 7.2　普通规范不变盘数据在低能就有缺失

在 $S^1\times\mathbb R$ 上取二维纯 $SU(2)$ 杨–米尔斯理论。使用普通规范不变标量插入，允许区域内闭 Wilson 环，切口不预先附带带荷端点。圆柱 Hilbert 空间为类函数 $L^2(SU(2))^{\rm Ad}$，归一化 Haar 下标架为特征标 $\chi_j$，$E_j=c j(j+1)$，$c>0$。圆柱热核的特征标展开与缝合可查[公式 6–7](https://arxiv.org/pdf/1011.0638)。[Lévy](https://arxiv.org/abs/math/0101239) 给出二维连续随机 holonomy 及曲面切割。局域规范固定后的二阶主符号为 $|\xi|^2$ 乘恒等，因为外乘和内乘反对易。有限图柱实验有严格分部积分，$\rho=\prod_f K_{a_f}(\mathrm{Hol}_f)$ 对 Haar 乘积给出光滑正密度，左不变场满足 $\int X_eF\,\rho=-\int F X_e\log\rho\,\rho$。热核卷积使实验期望在细化下相容。这里用的是图柱分部积分，不声称已经构造任意连续规范固定 BV 算子的闭域。连续 Wilson 关系见 [Driver 等](https://arxiv.org/abs/1602.03905)。

令 $U=S^1\times(-1,1)$，沿空间圈乘以 holonomy 为 $-1$ 的平坦中心背景。此对称性在每个盘并上可平凡化，故固定所有来自盘并的规范不变插入。它在圆柱态空间由 $T\chi_j=(-1)^{2j}\chi_j$ 实现。盘插入缝合得到的算子均与 $T$ 交换。全局 $W=\chi_{1/2}(\mathrm{Hol})$ 是有界乘法算子，$W\chi_0=\chi_{1/2}$。设 $A=K_1 W K_1$，则任意盘生成的 $B$ 满足

$$
p_s(A-B)\ge (1+E_{1/2})^{-s}
|\langle\chi_{1/2},(A-B)\chi_0\rangle|
=(1+E_{1/2})^{-s}e^{-E_{1/2}}>0.
$$

所以在保留此物理探针的闭包中仍不能逼近。若取零次实验商或非正次数的消解，零次盘比较不能满射。更一般地，严格中心不变的源图表的同伦余极限也只有平凡作用。保留开放平行移动矩阵和两端框架作用后，可以逐段收缩得到该 Wilson 环，但增强图表的全阶下降另需证明。

## 8　适用范围

- 盘比较的正面证明使用一维有序区间、正时间 Hilbert 核、真空腿和可逐端点控制的条件场复形。常数随桥长发散的地方只用于有限个固定支撑上的有界比较。
- $\mathbb F$ 的紧支撑 Ind 完成不同于直接取全开集单一 $L^2$ 闭包。在后者中任意有界集未必在同一紧支撑阶段出现。
- 网格正则化和跨支撑同伦分别证明。前者不自动给出后者。对更高维，需以完整边界场和边界对称性替换两条端腿，另证相应切口移动不会丢失实验信息。

