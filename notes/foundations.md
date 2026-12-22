# 不依赖 AdS 的场论重建与引力比较

## Segal 缝合、形式模问题与两个拓扑斯

> 本篇是基础笔记。A 节假定存在算子实现。[存在性证明](reconstruction.md)给出另一组充分条件。[量子模型与反例](bulk-boundary.md)讨论三维体理论的物理范围。

**问题。** 若只给出高阶场的模叠、配边的下降结构，能否得到完整 CFT？如果已经知道所有闭曲面上的量子振幅，又能恢复多少？这里的区别关系到究竟应该比较哪两个拓扑斯。

**结论。** 在下述有热迹的幺正玻色模型中，知道所有闭曲面数值振幅，就能确定整个 Segal 算子函子的幺正同构类。若保留重建的所有标架，就能恢复该理论的自同构群胚。对三维真空引力的经典变形，则有一个对任意符号宇宙学常数有效的相对上同调判据。这两个定理都不要求 AdS 渐近条件。它们之间仍缺从量子引力积分得到边界振幅的步骤。

**阅读路线。** 第一部分直接给出两个定理和证明。第二部分计算中心荷、高阶缺陷、手征代数与完整有理模型。置于第二部分的 AdS 例子只用作反例。文末列出原始文献。

# 第一部分　去掉 AdS 后可以证明的结果

## A　Segal 场论究竟记住了什么

配边几何、场论函子、闭配边振幅是三层不同的数据。固定允许的几何、背景源、边界参数化与反常约定，记配边系统为 $\mathcal B$。为简化表述，下文取非手征、玻色、有向情形。系统可只有正宽度配边，零长度圆柱用强极限处理。

$$
Z:\mathcal B\longrightarrow\mathrm{Hilb},\qquad
Z(B)=H_B,\quad Z(W:B\to C):H_B\to H_C .
$$

它保留不交并的张量积、反射的伴随以及缝合的复合与部分迹。取 $\zeta(W)=Z(W)$ 于闭配边 $W:\varnothing\to\varnothing$，得到数值振幅。若原始理论取值于反常线，必须保留其相容乘子、缝合映射与比较标架。以下证明只处理可一致写成数值且严格缝合的情形。

圆柱的宽度 $t$ 与扭角 $\theta$ 是解析数据。在常见共形规范下它的算子为 $e^{-tH+i\theta P}$，其中 $H$ 含相应的真空能量平移。[19] 给出 Liouville 理论中的具体圆环半群，这里只借它说明模参数的作用，并不假定该非紧致例子满足下面的有限热迹条件。若把正宽度圆柱的连通参数空间直接取同伦型，再以同伦不变方式映到普通离散态射集，宽度依赖消失。若先做光滑、解析或共形的层化，下降本身没有这一后果。

### A.1　闭振幅重建定理

设 $\mathcal B$ 取一个小骨架，对反射、不交并和任意同型输出到输入的缝合封闭，允许自缝合。对象由连通切片的有限不交并组成。假定两个已经存在的理论 $Z,Z'$ 满足以下条件。

1. 两者是强对称幺半的幺正算子理论，反射对应 Hilbert 伴随。各配边给出有界算子。
2. 对每一种连通切片 $B$，选定同一个几何圆柱 $C_B$。其算子 $Q_B=Z(C_B)$ 及另一理论的 $Q'_B$ 均为正、自伴、单射、迹类算子。通常 $Q_B=e^{-t_0D_B}$，其中 $D_B$ 是切片上的哈密顿量。
3. 由有限多个配边组成闭图，每条缝合边允许独立插入 $n_e\ge1$ 个上述圆柱。对应的闭振幅等于算子网络的收缩。标准 Segal 迹缝合正给出这一性质。

**定理 A。** 在此范围内，

$$
\boxed{
Z\simeq_{\mathrm u}^{\otimes} Z'
\quad\Longleftrightarrow\quad
\zeta(W)=\zeta'(W)\quad\text{对每个闭的带源配边 }W .
}
$$

只须检验闭圆柱的正整数次幂、带上述正整数长度圆柱的闭缝合图，以及原本没有外腿的标量配边。若事先有一组在缝合、反射和张量积下生成所有配边的生成元，图顶点亦可只取这些生成元及其反射。对一般黎曼曲面，不能把带参数的裤面擅自换成一张固定的拓扑裤面。

**与已有工作的关系。** McNamara–Wang [20] 的 2026 年预印本定理 1.1 在其有限性、实性、乘法性、反射正性等框架下提出更一般的存在和唯一性重建，使用算子范畴和 Doplicher–Roberts 重建。本文只用已实现理论、正迹类圆柱与有限维不变量论，独立证明上面的唯一性和下文的群胚版本。并不依赖该预印本一般存在性论证的细节。

**证明的第一步，分离能级。** 闭圆柱给出

$$
s_n=\operatorname{Tr}(Q_B^n)=\sum_\lambda m_\lambda\lambda^n,\qquad n\ge1 .
$$

$\lambda>0$ 是不同的非零特征值，$m_\lambda$ 是有限重数。考虑有限正测度

$$
\mu_B=\sum_\lambda m_\lambda\lambda\,\delta_\lambda .
$$

支撑含于 $[0,s_1]$，其 $n$ 次矩是 $s_{n+1}$。若两个理论有相同的 $s_n$，由紧区间上多项式稠密知两个测度相等，故每个非零特征值及其重数相同。单射性排除了零本征空间。于是两边的态空间可分别用幺正标架写成同一个模型

$$
V_B=\widehat\bigoplus_{\lambda>0} V_{B,\lambda},
\qquad V_{B,\lambda}=\mathbb C^{m_\lambda}.
$$

没有选定标架时，剩余的独立换基群是紧群 $K=\prod_{B,\lambda}U(V_{B,\lambda})$，赋予乘积拓扑。若 $s_1=0$，该切片的空间为零，可直接略去。

**第二步，恢复每个分块的全部闭收缩。** 给一张有向闭图 $\Gamma$。顶点为配边或其反射，边为相同切片类型的配对。记 $P_\lambda$ 为谱投影。对每条边指定一个特征值，令 $c_{\Gamma,\boldsymbol\lambda}$ 为把边上的圆柱换成相应谱投影的有限维收缩。则

$$
\zeta(\Gamma_{\boldsymbol n})=
\sum_{\boldsymbol\lambda}c_{\Gamma,\boldsymbol\lambda}
\prod_e\lambda_e^{n_e}.
$$

把所有顶点算子取张量积，再将输出置换到与输入一致的次序。绝对收敛由下式保证

$$
\sum_{\boldsymbol\lambda}|c_{\Gamma,\boldsymbol\lambda}|
\prod_e\lambda_e
\le
\prod_v\|Z(W_v)\|\prod_e\operatorname{Tr}Q_{B_e}<\infty .
$$

因此这组数是有限复测度 $\sum c_{\Gamma,\boldsymbol\lambda}\prod_e\lambda_e\,\delta_{\boldsymbol\lambda}$ 的所有多重矩。再次由紧盒上多项式稠密，每个系数都唯一确定。这里允许不同边独立改变长度至关重要。

**第三步，找同一套幺正基。** 对任意有限组配边的任意有限组能级分块，它们全属于有限维混合张量表示。输入带对偶，输出带原表示。取复共轭等价于取反射后交换输入输出。由有限维 Schur–Weyl 对偶 [21]，所有换基不变的多项式都由同色指标完全收缩线性生成。具体地，对每个 $U(V)$，中心标量迫使 $V$ 和 $V^*$ 的出现次数相等。于是问题化成 $V^{\otimes p}$ 上的交换子，恰由置换张成。逐种颜色应用即得结论。

第二步说明所有这些多项式取值相等。紧群轨道可由不变多项式分离。倘若两个轨道不交，可在两轨道的紧并集上构造分别取零和一的连续函数，用坐标及其复共轭的多项式一致逼近，再对群平均，便得到能分离两者的不变多项式，矛盾。因此每个有限组分块都可同时用同一组幺正变换匹配。

对每个分块，匹配它的 $k\in K$ 构成闭集。上述论证给出有限交性质，紧性给出一个同时匹配所有分块的 $k$。有限能量矢量稠密，由有界性得全部配边算子相互交织。把各连通切片的幺正映射在不交并上取张量积，就得到幺半自然同构。反向由闭配边的源和靶都是张量单位立刻成立。证毕。

### A.2　从同构类升级到拓扑斯

闭振幅作为一个数值表，本身没有标记各个自同构。上面的证明提供了一个只用数值表的构造，能把它们一起恢复。

对已知可实现的 $\zeta$，第一步给出 $V_{B,\lambda}$ 和 $K$。第二步给出所有标量 $c_{\Gamma,\boldsymbol\lambda}$。令 $X_\zeta$ 为所有有限能级张量分块的取值中，满足这些完全收缩方程的点集。反射张量取伴随，零腿张量取给定标量，圆柱在各个分块上固定为相应特征值。赋予逐分块拓扑。定义作用群胚

$$
\mathcal R(\zeta)=[X_\zeta/K] .
$$

**推论 A。** 若 $\zeta$ 可由上述理论实现，$X_\zeta$ 非空且为单个 $K$ 轨道。把态空间标架忘掉后，有

$$
\boxed{
\mathcal R(\zeta)\simeq\mathcal T_\zeta
\simeq B\operatorname{Aut}_{\otimes,\mathrm u}(Z) .
}
$$

$\mathcal T_\zeta$ 表示以 $\zeta$ 为闭振幅的理论及幺正幺半自然同构组成的群胚。第一项不需要预先指定某个 $Z$。最后一项的写法需选一个实现为基点。

**证明。** 一个已有理论给出 $x\in X_\zeta$。第三步的轨道论证只用有限分块等式与紧性，所以对任何形式解 $y$ 都给出 $y=kx$。这也保证它的所有分块能组装成有界算子并满足缝合。保持所有分块的换基恰好是幺正自然自同构。任一理论选取能级标架便给出 $X_\zeta$ 中一点，改变标架对应且只对应上述箭头。证毕。

按普通群胚理解时，对神经取切片得到

$$
\mathcal S_{/N\mathcal R(\zeta)}\simeq\mathcal S_{/N\mathcal T_\zeta}.
$$

如保留连续拓扑，则采用相应拓扑群胚的同伦商。因为 $K$ 紧、$X_\zeta$ Hausdorff，轨道映射给出 $X_\zeta\cong K/K_x$，故 $EK\times_K X_\zeta\simeq BK_x$。这些陈述针对一个给定振幅的实现群胚，不自动给出所有参数族上的解析叠、导出切复形或扩展缺陷高范畴的等价。

### A.3　什么时候能得到典范同构

给定 $B$，将所有制备配边 $W:\varnothing\to B$ 作为形式生成元，赋予 Gram 核

$$
K_B(W_1,W_2)=\zeta(W_1^\dagger\circ W_2).
$$

若它正半定，除去零范数向量并完备化，得到 $\mathcal H_B^{\rm prep}$。对每个实现 $Z$，$[W]\mapsto Z(W)1$ 典范地等距嵌入态空间。但这些矢量全都在理论的自同构下不变，因此只要对称性在某个态上非平凡，这种单切片构造就会漏态。

**判据。** 在定理 A 的假设下，令 $G_B(\lambda)$ 为所有制备态投到 $\lambda$ 能级后的 Gram 矩阵。它可从 $\zeta(W_1^\dagger C_B^n W_2)$ 的矩逐项恢复。以下条件等价。

- 对每个连通 $B$ 和每个特征值，$\operatorname{rank}G_B(\lambda)=m_\lambda$。无限矩阵的秩取有限子矩阵秩的上确界。
- 每个连通切片的制备态都张成稠密子空间。
- 理论的幺正幺半自然自同构群平凡。

**证明。** 制备态闭包在正自伴圆柱作用下稳定，因而在其谱投影下也稳定。这证明前两条等价。每个自同构固定所有制备态，故第二条推出第三条。

为证明反向，设 $x$ 为一个实现对应的张量系，$G=K_x$。对任意 $G$-不变矢量 $v\in V_{B,\lambda}$，在紧轨道上定义 $f(kx)=kv$。它良定义且连续。有限分块坐标及其共轭生成的代数在此轨道上分离点，所以能一致逼近 $f$ 的每一分量。对逼近多项式 $p$ 取平均

$$
p_{\rm eq}(y)=\int_K k^{-1}p(ky)\,dk .
$$

得到等变的矢量值多项式，仍只用有限分块。将输出与一个对偶变量配对，应用第三步的同一不变量论，知道它由只剩一条输出腿的收缩张成。各内部谱投影可在迹范数下由无常数项的圆柱多项式逼近。确实，对固定孤立非零谱点 $\lambda$，函数 $\mathbf1_{\{\lambda\}}(t)/t$ 在谱上连续，零点处取零。用多项式逼近它，再乘 $Q_B$，误差的迹范数至多为一致误差乘 $\|Q_B\|_1$。在外腿上同理可用算子范数逼近。故每个这样的矢量都是缝合制备态的极限。令逼近误差趋于零，得到

$$
\operatorname{rank}G_B(\lambda)=\dim V_{B,\lambda}^{G}.
$$

若 $G$ 平凡，右侧就是 $m_\lambda$。证毕。

因此两种典范构造解决不同问题。直接用 Gram 核给出制备态空间。改用全部收缩的解群胚给出带对称性的理论。若判据成立，任意两个实现之间的幺正幺半同构唯一，才可以把整个比较写成无需选标架的逐态等同。

**最小例子。** 取有向二维拓扑场论的 Frobenius 代数 $\mathbb C e_1\oplus\mathbb C e_2$，$e_i e_j=\delta_{ij}e_i$，$\epsilon(e_i)=1$。每条正宽度圆柱为恒等，环面迹是 2。所有单圆制备态均在交换 $e_1,e_2$ 下不变，圆盘态 $e_1+e_2$ 已经张成该直线。于是 $m=2$ 而 Gram 秩为 1。全部缝合的自同构群是 $S_2$。相应的普通实现群胚是 $BS_2$，不会等价于一个点。这个例子用来检验有对称性时的重建，允许多个真空。

### A.4　给引力路径积分的一个可检验条件

即使还没有一个 Hilbert 空间实现，也可以检验闭振幅。对任意有限组制备配边，反射正性要求 $[K_B(W_i,W_j)]\succeq0$。单圆柱拟合一个正谱还不够。给出一个特别小的检验。

假设经已知能量平移后，闭圆柱满足 $s_n\to d$，且不交并乘法成立。取 $r$ 份长圆柱，在两端按置换 $\sigma$ 连接，把它们看成具有相同输入和输出的配边。沿两端与反射的另一张置换配边相粘，每个置换循环给一条长闭圆柱，故极限 Gram 矩阵为

$$
M_{\sigma,\tau}=d^{\# {\rm cycles}(\sigma^{-1}\tau)} .
$$

对反对称符号向量用正性，得到

$$
0\le\sum_{\pi\in S_r}\operatorname{sgn}(\pi)d^{\# {\rm cycles}(\pi)}
=d(d-1)\cdots(d-r+1).
$$

最后一个恒等式可将新字母独立成环或插入旧环归纳得到。对所有 $r$ 成立就迫使 $d\in\mathbb Z_{\ge0}$。例如 $d=3/2$ 在 $r=3$ 时已经失败。这个论证只用闭振幅和多分量切片的反射正性。它是 [20] 中由正性导出谱重数整性的基态特例。

## B　三维引力的无 AdS 形式等价

### B.1　只比较精确定义的两个问题

令 $M$ 为三维定向时空，固定非退化真空一阶引力背景 $(e,\omega)$，无额外边界条件。可以把比较曲面取为内部切片 $i:\Sigma\to M$。若设物理边界条件，必须换成对应的相对场复形。选欧氏或洛伦兹实形式，宇宙学常数符号任意。令 $\mathfrak s=\mathfrak{so}(3)$ 或 $\mathfrak{so}(2,1)$，将三维向量表示与伴随表示识别。采用 [22] 的符号约定，在欧氏情形 $\kappa=\Lambda$，在洛伦兹情形 $\kappa=-\Lambda$。令

$$
\mathfrak h_\kappa=\mathfrak s\otimes_{\mathbb R}
\mathbb R[u]/(u^2-\kappa),\qquad
t(X+uY,X'+uY')=b(X,Y')+b(Y,X'),
$$

其中 $b$ 为 $\mathfrak s$ 上固定的非退化不变型。$t$ 取乘积中的 $u$ 系数，故不变且非退化。$A=\omega+ue$ 的平坦性分解为

$$
F_A=\left(F_\omega+\frac{\kappa}{2}[e,e]\right)+u\,d_\omega e=0 .
$$

第二项给无挠条件，第一项给常曲率。非退化 $e$ 将无挠自旋联络识别为 Levi–Civita 联络。分别记 $\rho$ 为平坦背景的单值表示，$E=\operatorname{Ad}\rho$ 为伴随局部系统。

**引力侧** $\mathfrak G$ 取非退化三维 Palatini–Cartan 理论在此背景的带基点经典 BV 形式模问题。取通常的局部洛伦兹及微分同胚鬼。Cattaneo–Schiavina–Selliah [23] 的 BV 等价及 Canepa–Schiavina [24] 的扩展版本使它能用非退化 BF 模型计算。其平坦联络模型的控制 dg 李代数为 $(\Omega^\bullet(M;E),d_A,[-,-])$。事实上，平坦性方程给 Maurer–Cartan 方程，零次为无穷小规范变换，二次为方程，三次为 Bianchi 恒等式。非退化性在基点的幂零增厚下自动保持。这里不把全体有限规范变换或退化标架等同于度规的全局商。

**曲面侧** $\mathfrak J$ 取以如下固定奇异流代数为纤维、带平坦粘合的局部系统的形式模问题

$$
J^a(z)J^b(w)\sim
\frac{t(a,b)}{(z-w)^2}+\frac{J^{[a,b]}(w)}{z-w}.
$$

这里 $a,b\in\mathfrak h_\kappa$，把符号看成流标号空间上的两个张量，要求局部标架保持它们。可将两端同时复化，或指定实形式。只允许流标号的线性变换，固定中心单位与局部坐标的约定。基点为 $\rho|_\Sigma$ 诱导的局部系统。变化的是平坦粘合，未允许水平、局部 OPE 常数或其他初级场一起变化。这个定义使曲面侧独立可检验，也限定了结论的物理范围。

### B.2　相对上同调判据

**定理 B。** 取通常特征零形式模问题，保留所有无穷小规范变换，排除离散换分支。限制给出自然比较

$$
\boxed{
\mathfrak G\xrightarrow{\ \sim\ }\mathfrak J
\quad\Longleftrightarrow\quad
\mathbb R\Gamma(M,\Sigma;E)\simeq0.
}
$$

右边按限制映射的同伦纤维定义。判据成立时，两对象在同一形式测试拓扑斯 $\mathcal E$ 中给出等价切片 $\mathcal E_{/\mathfrak G}\simeq\mathcal E_{/\mathfrak J}$。特别地，取 $M=\Sigma\times\mathbb R$，切片为 $\Sigma\times\{0\}$，任何符号的宇宙学常数都满足判据，只需有相应的非退化真空背景。

**证明。** 首先计算曲面侧的无穷小标架群。单极点迫使生成元是导子，双极点要求它对 $t$ 反对称。若 $\kappa\ne0$，$\mathfrak h_\kappa$ 半单，所有导子都是内导子且中心为零。若 $\kappa=0$，其根基为阿贝尔理想 $u\mathfrak s$。任意导子保持根基，对 $\mathfrak s$ 的限制为取值于 $\mathfrak h_0$ 的一次余循环。Whitehead 引理说明减去一个内导子后，它在 $\mathfrak s$ 上为零。于是它在 $u\mathfrak s$ 上为 $\mathfrak s$-线性自映射。由伴随表示复化后不可约，该映射是标量。与 $\mathfrak s$ 的非退化交叉配对迫使此标量为零。又 $\mathfrak h_0$ 中心为零。因此三种情形统一为

$$
\mathfrak h_\kappa\xrightarrow{\operatorname{ad}}
\operatorname{Der}(\mathfrak h_\kappa,t)
\quad\text{是同构。}
$$

该同构与背景的伴随粘合相容。曲面侧因此由 $\Omega^\bullet(\Sigma;i^*E)$ 控制。在上述 BV 和平坦联络识别下比较映射就是限制。其切复形的同伦纤维为 $\mathbb R\Gamma(M,\Sigma;E)[1]$。若比较是等价，此纤维必消失。反之纤维消失意味着控制 dg 李代数的限制是拟同构，故诱导形式模问题等价 [26]，可用对 Artin 代数的小扩张逐层提升来验证。切片等价由沿等价拉回立得。证毕。

**反例检验。** 取平直的 $M=T^3$，$\Sigma=T^2$ 为坐标切片，$E$ 为平直 Cartan 联络的伴随系统。三圈的单值均为平移，固定全部平移生成元，故 $H^0(M;E)\ne0$。$t$ 给出自对偶性，由 Poincaré 对偶 $H^3(M;E)\ne0$。但 $H^3(\Sigma;i^*E)=0$，所以限制不可能为拟同构。即使 $\Lambda=0$，也不能把任意截面都当作能完整重建体内的边界。

### B.3　两个定理之间缺哪一步

定理 B 处理的是固定流奇异项的粘合变形。定理 A 处理的是完整的量子振幅。将它们接起来需要有定义的操作，把带作用量、积分周期、量子测度、规范处理及边界条件的体理论送到每个闭的带源边界几何上的数值。若未选定量子扇区，多个边界的联合振幅还可能不满足不交并乘法。若得到的量有反常，应先在相应反常线或相对场论中比较。

一旦一个具体引力构造和一个独立定义的 CFT 在相同的边界几何上都满足定理 A，且给出相同的全套闭振幅，已可推出边界算子函子的等价。要进一步推出体理论与边界理论的等价，还需证明这个体到边界构造在所选体理论及其态射上充分忠实，并刻画其本质像。定理 B 只给其中一个经典变形层面的可算检验。

另一个说明来自 Costello [25] 的定理 A。固定边界标签，在其开拓扑共形场论框架下，带单位的扩展 Calabi–Yau $A_\infty$ 范畴给出开理论，泛导出开闭扩张的闭态同调为 $HH_*(\mathcal A)$。这说明提高范畴层次可以自然生成闭态。若只保留同调，连续改变圆柱宽度得到同一个同调作用，完整的解析能谱仍需另行保留。

# 第二部分　从几何数据到有理 CFT 的计算

研究对象是三维经典引力的形式解叠、边界射影联络的模空间，以及手征场论的平坦扭曲和缝合。核心问题是哪些物理数据能由这些对象自然确定，哪些需要新的输入。

本文用紧致 $SU(N)$ 模型检验高阶重建，用非紧致 $\mathrm{AdS}_3$ 引力检验中心荷。两者的群、实形式、量子化及边界条件不同，不将它们的水平直接相等。本部分的“完整有理 CFT”限于给定手征理论、保持该手征对称性的有向半单开闭缝合框架，闭场代数按同构、开场代数按 Morita 等价比较。更一般的 Hilbert 空间值 Segal 理论另行讨论。

**主要结论**

- 三维引力的经典解叠保留局部变形和对称性，但遗忘作用量的标度。射影联络给出 Virasoro 中心扩张的代表，不能独自决定中心荷。
- 在 $SU(N)_k$ 模型中，限制一个四阶示性类即可恢复中心缺陷的结合子类，以及它们组成的连通同伦二型。
- 在简单幺正手征理论中，可用一个亏格二交叉留数、中心荷及两个权空间的维数识别 $L_k(\mathfrak{sl}_2)$。再给出一个整数，就能确定上述有理框架中的完整闭场代数同构类。
- 这个最后的整数有独立物理意义。它既是基本边界条件数，也是环面左右配对矩阵的迹。它一般不能由手征理论唯一推出。

## 1　为什么继续取高阶同伦群仍会丢失信息

取统一测试站点上的空间值层拓扑斯 $\mathcal E$。考虑 $\mathcal E_{/X}$，其中 $X$ 是一个带基点的形式模问题或一个解析模空间。作为 $\mathcal E$ 上的拓扑斯，切片能恢复 $X$。事实上结构态射的逆像将 $S$ 送到 $S\times X$，其左伴随是遗忘到 $\mathcal E$，因此 $\pi_{X!}(1)=X$。

**遗忘判据。** 设 $U$ 从带物理数据的对象遗忘到几何对象。若 $U(A)\simeq U(B)$，但一个可观测量 $I(A)\not\simeq I(B)$，则不存在仅依赖 $U$ 的函子性恢复 $I\simeq F\circ U$。否则函子 $F$ 必将上述等价送到等价。

这个简单判据也适用于从同一个切片继续取环空间、导出 Hom、上同调、谱序列或高阶自同构。它们可以列出可选的量子化类，但不能保证在没有其他输入时选中物理系统采用的那一个。

### 1.1　引力常数是一个实际反例

固定曲率半径 $\ell$，取三维纯 Einstein 作用量的体项

$$
S[g]=\frac1{16\pi G_N}\int_M (R+2\ell^{-2})\,\mathrm{vol}_g .
$$

把 $G_N$ 换为 $G_N/\lambda$，$\lambda>0$。经典体方程和微分同胚作用相同。导出层面，截面 $dS$ 和 $\lambda dS$ 的导出零点由余切纤维的数乘关联。标准最小 BV 模型也可同时重标反场，使未配备辛形式的微分复形及其形式场问题等价。这个操作改变 BV 配对和边界荷的归一化。

采用 [1] 的迹约定，在 Brown–Henneaux 渐近条件下，单个手征分量取

$$
a_\phi=L_1+qL_{-1},\qquad [L_m,L_n]=(m-n)L_{m+n},
\qquad q=-\frac{2\pi}{k_{\rm grav}}\mathcal L .
$$

要求 $\delta a=\epsilon'+[a,\epsilon]$ 保持此形式。令 $L_1$ 系数为 $f$，逐项消去另外两个受限方向，得到

$$
\epsilon=fL_1-f'L_0+(fq+\tfrac12 f'')L_{-1},
\qquad
\delta q=fq'+2f'q+\tfrac12 f''' .
$$

因此 $P=2q$ 有射影联络的变换律。其归一化中不再含 $G_N$。但由作用量确定的荷密度满足

$$
\delta\mathcal L=f\mathcal L'+2f'\mathcal L-\frac{k_{\rm grav}}{4\pi}f''',
\qquad
\boxed{c_{\rm BH}=6k_{\rm grav}=\frac{3\ell}{2G_N}.}
$$

这给出了归一化无法由裸形式模问题恢复的反例。相同的体内几何问题允许不同的经典渐近中心荷。即使固定 $G_N$，改变允许的边界变分和边界条件也会改变荷代数。[1] 使用更宽松的条件获得两份仿射流代数。这里没有把渐近经典中心荷当成未经检验的精确量子答案。

### 1.2　射影联络能自然产生什么

在穿孔形式圆盘上令 $f,g$ 表示向量场的系数。定义

$$
D_P f=f'''+2Pf'+P'f,\qquad
\omega_P(f,g)=\frac1{12}\operatorname{Res}(gD_P f\,dz).
$$

$D_P f$ 是射影联络沿向量场变分得到的二次微分，因此留数有坐标意义。分部积分给出反对称性。若 $P$ 换为 $P+b$，其中 $b$ 为二次微分，则

$$
\omega_{P+b}-\omega_P
=-\frac1{12}\operatorname{Res}(b[f,g]\,dz),
\qquad [f,g]=fg'-gf'.
$$

右边是 Chevalley–Eilenberg 余边界，且这个原始一次上链对 $b$ 可加。取 $P=0$、$f=z^{m+1}$、$g=z^{n+1}$，得到 $(m^3-m)\delta_{m+n,0}/12$。直接代入 Witt 括号即验证二余循环条件，因此对一般 $P$ 也成立。

Williams [2] 的因子化代数构造把这个现象提升到曲面上的局部 dg 李代数 $\Omega^{0,*}(\Sigma,T_\Sigma)$。相应的一次局部上同调为一维，乘上 $c$ 后取扭曲因子化包络，在圆盘上恢复普适 Virasoro 顶点代数。由此得到应力张量 OPE

$$
T(z)T(w)\sim\frac{c/2}{(z-w)^4}
+\frac{2T(w)}{(z-w)^2}
+\frac{\partial T(w)}{z-w}.
$$

高阶局部性自然给出反常的方向。作用量归一化和边界条件决定它的物理系数。即使给定了 $c$，这一步也尚未给出全部初级场及其三点系数。

## 2　从示性类恢复一个真正的高阶拓扑斯

### 2.1　先指定作用的微分上同调类

在紧致 $SU(N)$ 示例中，选择正整数水平 $k$，并取带联络的微分特征类

$$
k\widehat c_2:\mathbf B SU(N)_{\rm conn}
\longrightarrow\mathbf B^3U(1)_{\rm conn}.
$$

沿闭三维流形积分得到指数作用量，沿闭曲面积分得到带联络的预量子线。在群上做传递得到乘法 Wess–Zumino 丛 gerbe，再沿圈传递得到环群中心扩张。[3,4] 这些构造以已经指定的微分特征类为输入，单靠传递并没有完成量子化。

采用标准紧致量子化后，Andersen–Ueno [5] 定理 1.1 将 $SU(N)$ 的 Witten–Reshetikhin–Turaev 模函子与 WZW 共形块模函子识别，保持标记曲面上的模函子结构，允许各标号的非零标量归一化。这是独立的量子比较定理。

### 2.2　中心缺陷的 Postnikov 类

取标准 Cardy 理论中来自中心的可逆拓扑缺陷，限于子群 $H=\mathbb Z_d\subset Z(SU(N))$，$d\mid N$。保留缺陷间的可逆交织子，按融合构成一个范畴群。令 $\mathcal D_H$ 为这个范畴群的分类空间，即以单对象、缺陷作一态射、可逆交织子作二态射所得的同伦二型。本节将复数标量群视为离散群。

**命题 1。** 设 $x\in H^2(BH,\mathbb Z)$ 为标准特征线的一阶陈类，$i:H\hookrightarrow SU(N)$。则

$$
\boxed{
\pi_1\mathcal D_H=H,\quad \pi_2\mathcal D_H=\mathbb C^\times,\quad
[\alpha_H]\longleftrightarrow i^*(k c_2)
=k\binom N2x^2 .
}
$$

这里 $[\alpha_H]\in H^3(H,\mathbb C^\times)$ 是结合子的上同调类。有限群上的指数正合列给出 $H^3(H,\mathbb C^\times)\cong H^4(BH,\mathbb Z)$。

**证明。** 可逆缺陷的同构类就是所取的 $H$。由简单性，单位缺陷的可逆自同构是非零复标量。共轭作用因复线性而平凡。将每对融合选定一个标架，比较三条缺陷的两种结合顺序得到标量 $\alpha(a,b,c)$。五边形条件给出三余循环，改变融合标架仅产生余边界。

先取全中心 $\mathbb Z_N$。Runkel–Suszek [6] 表 1 的 WZW 结合子在代表 $0\le a,b,c<N$ 上为

$$
\alpha(a,b,c)=
(-1)^{k(N-1)a\lfloor(b+c)/N\rfloor}.
$$

循环群上，$\exp(2\pi i\,m a\lfloor(b+c)/N\rfloor/N)$ 对应 $m x^2$。可直接把指数中的实数取为提升，作群上同调微分，得到两个进位二余循环的杯积乘 $m$。代入上式得 $m=kN(N-1)/2$。限定到子群时，标准特征线也限制成该子群的标准特征线。

另从体内计算，基本表示在 $H$ 上分解为 $N$ 份同一特征线。因此总陈类限制为 $(1+x)^N$，二阶项正是 $\binom N2x^2$。两边一致。证毕。

**推论。** 取代表映射 $\alpha_H:BH\to K(\mathbb C^\times,3)$，由二型分类 [7]，

$$
\mathcal D_H\simeq\operatorname{hofib}_0(\alpha_H),
\qquad
\mathcal S_{/\mathcal D_H}\simeq
\mathcal S_{/\operatorname{hofib}_0(\alpha_H)}.
$$

这里的等价在选定分类数据后成立。不能把右边误写成四阶整系数映射的同伦纤维，那会改变同伦次数。若只保留缺陷的同构类，则至多看见 $BH$，恰好忘掉了上述结合子信息。

在 $SU(2)_k$ 上有 $\alpha(1,1,1)=(-1)^k$。平凡化这个反常等价于给出乘法相位 $\mu$ 使 $\delta\mu=\alpha$。其存在性等价于 $k$ 为偶数。再保留手征编织，生成元的扭转为 $\theta_J=i^k$，可进一步区分模 4 的信息。此处的偶数判据针对二维结合子，不能当作三维非自旋 $SO(3)$ Chern–Simons 水平的充分条件。

## 3　用有限个缝合数据识别整个手征代数

以下推论针对一类明确的手征模型。Carpi–Codogni 2026 年预印本 [8] 给出形式缝合配分函数的定义、一般简单幺正 VOA 的部分重建，以及仿射模型的全亏格重建。这里把 $\mathfrak{sl}_2$ 情形压缩成一个有限判据。该判据为本文根据已有结果的推导。

### 3.1　一个可提取的数

令 $U=\bigoplus_{n\ge0} U_n$ 为简单幺正、整数分次、CFT 型的普通顶点算子代数，权零仅为真空，权空间有限维。按 [8] 定义 3.1–3.2 的形式缝合规范，缝合两个把手，取 $q_1q_2$ 项。选权一空间关于归一化不变双线性型 $B$ 的正交归一基 $e_a$，则

$$
F_U=[q_1q_2]Z^{\rm sew}_{U,2}
=\sum_{a,b}
\left\langle J^a(w_1)J^a(z_1)J^b(w_2)J^b(z_2)\right\rangle_0 ,
$$

其中 $J^a(z)=Y(e_a,z)$。将球面四点函数视为其有理延拓，再交叉取两个单极点，定义

$$
\Theta(U)=\left|
(w_2-z_2)^2
\operatorname{Res}_{w_1=w_2}
\operatorname{Res}_{z_1=z_2}
F_U\,dz_1\,dw_1\right|.
$$

这是带指定局部坐标和缝合规范的手征振幅。普通实数值的非手征闭曲面配分函数并不自动给出这个量。

因权一场的单极点为 $[e_a,e_b]$，两次留数后恰好剩下两个括号的两点函数。求和并用不变性得到

$$
\Theta(U)=\left|\sum_{a,b}B([e_a,e_b],[e_a,e_b])\right|
=\left|\operatorname{tr}_B(\mathrm{Kill}_{U_1})\right|.
$$

绝对值消去不变双线性型的整体符号约定。幺正性保证 $U_1$ 约化，且其单李代数部分生成正整数水平的简单仿射子代数 [8] 式 (47)。若 $\dim U_1=3$，可能性只有三维阿贝尔代数或 $\mathfrak{sl}_2$。前者给零。后者在水平 $k'$ 的双极点系数是 $k'\operatorname{Tr}_{\mathbf 2}$，而 Killing 型为 $4\operatorname{Tr}_{\mathbf 2}$，故

$$
\boxed{\Theta(U)=12/k'.}
$$

### 3.2　有限识别定理

**定理 2。** 固定正整数 $k$，置 $V=L_k(\mathfrak{sl}_2)$，$d=\lfloor k/4\rfloor$。在上述假设下，以下四个标量条件给出 $U\simeq V$ 的充要判据。

$$
\boxed{
\dim U_1=3,\qquad
\Theta(U)=\frac{12}k,\qquad
c_U=\frac{3k}{k+2},\qquad
\dim U_d=\dim V_d .
}
$$

当 $d=0$ 或 $1$ 时，最后一个条件已经由其他假设保证。$\dim V_d$ 是标准仿射真空特征标的一个系数。

**证明。** 必要性由前面计算和 Sugawara 公式给出。反过来，头两个条件从 $U_1$ 识别其生成的幺正仿射子代数 $V'\simeq V$。

设 $\omega$ 为 $U$ 的共形向量，$\omega'$ 为 $V'$ 的 Sugawara 向量。由幺正性，权一流为初级场。两个应力张量与这些流的奇异 OPE 相同，故差场的模与全部流模交换，继而与 Sugawara 模交换。差场给出中心荷 $c_U-c_{V'}$ 的余陪集 Virasoro 作用。真空二点范数给出

$$
\|\omega-\omega'\|^2=(c_U-c_{V'})/2=0 .
$$

故两个共形向量相同，$V'$ 在 $U$ 内保留整个能量分次。

若正交补 $W=U\ominus V'$ 非零，它在全部流模下稳定，因为这些模的伴随仍为流模的线性组合。取最低非零权 $h$，在 $W_h$ 内取一个由零模生成的 $\mathfrak{sl}_2$ 的最高权态 $v$，自旋为 $j$。正模全部湮灭它。幺正性和仿射交换关系给出

$$
0\le\|E_{-1}v\|^2=(k-2j)\|v\|^2,
$$

其中 $E$ 为升算子，$[E,F]=H$。所以 $0\le j\le k/2$。由 Sugawara 的零模公式 [9]，

$$
0<h=\frac{j(j+1)}{k+2}\le\frac{k}{4}.
$$

$h$ 是整数，所以 $h\le d$。对任意正权 $r$ 的非零矢量 $w$，

$$
\|L_{-1}w\|^2=2r\|w\|^2+\|L_1 w\|^2>0 .
$$

因 $W$ 对 Virasoro 模稳定，可将 $v$ 沿 $L_{-1}$ 一直推到第 $d$ 层，得到 $W_d\ne0$。这与最后一个维数相等条件矛盾。故 $U=V'$。证毕。

**含义。** 不用预设 $U$ 由权一流生成，也不用预设它没有额外整数权扩张。第二个把手检测括号，中心荷排除额外余陪集能量，单个低能级的维数则排除所有剩余的正交补。结论只恢复手征 VOA 的同构类。标量测试本身不会给出所有同构之间的高阶相干选择。

**范围的必要性。** 对一般手征理论不能随意承诺亏格二已足够。$E_8\oplus E_8$ 与 $D_{16}^{+}$ 格点理论在光滑曲线上的真空振幅到亏格四都相同，亏格五才能区分，而权一李代数已经不同 [8,10]。

## 4　如何让左右配对、体场与缝合从高阶结构产生

本节只讨论半单有理模型。这里的体场指二维世界面内部的局部场，区别于三维时空内的引力场。

### 4.1　从边界范畴构造体场

令 $\mathcal C=\operatorname{Rep}V$ 为模张量范畴，$\mathcal M$ 为一套保持该手征对称性的边界条件所组成的不可分半单 $\mathcal C$-模范畴。给定边界生成元 $m$，定义内部 Hom

$$
\operatorname{Hom}_{\mathcal C}(X,[m,n])
=\operatorname{Hom}_{\mathcal M}(X\otimes m,n).
$$

将两次求值复合给出 $A=[m,m]$ 的乘法，恒等态射给出单位元。对所有边界条件同时取相容的内部自同态，得到

$$
\boxed{
F_{\mathcal M}=
\underline{\operatorname{Nat}}(\mathrm{Id}_{\mathcal M},\mathrm{Id}_{\mathcal M})
\simeq\int_{m\in\mathcal M}[m,m]
\simeq Z_{\rm full}(A)
\quad\text{于}\quad
Z(\mathcal C)\simeq\mathcal C\boxtimes\mathcal C^{\rm rev}.
}
$$

积分号表示范畴论的 end。这里使用内部自然变换，既保留每个边界条件的作用，又要求它与换边界和手征作用相容。纵向、横向复合在中心中给出辫交换乘法。半单情形的体场识别及其分解见 [11] 的式 (3.6)、(3.21)–(3.22)。

约定右手征标号按所选对偶规范书写。由简单对象分解，

$$
F_{\mathcal M}\simeq\bigoplus_{i,j} Z_{ij}(U_i\boxtimes U_j),
\qquad
Z(\tau,\bar\tau)=\sum_{i,j}Z_{ij}\chi_i(\tau)\overline{\chi_j(\tau)} .
$$

在给定模函子、规范化的对称特殊 Frobenius 结构和相应开闭实现数据后，TFT 构造给出满足有向代数缝合约束的相关函数 [12]。若只给出 $\mathcal C$，仍有一个自然选择 $\mathcal M=\mathcal C$，$A=\mathbf1$，这就是 Cardy 解。存在一个自然解不保证所有物理实现都选它。

### 4.2　从全中心得到比几何模叠更接近 CFT 的拓扑斯

Davydov–Kong–Runkel [13] 定理 3.14 比较两个群胚。

- $\mathcal P$ 的对象为简单特殊对称 Frobenius 代数，箭头为可逆双模的同构类。
- $\mathcal B$ 的对象为双份手征范畴中的简单交换极大特殊对称 Frobenius 代数，箭头为代数同构。

全中心给出 $\mathcal P\simeq\mathcal B$，从而 $\mathcal S_{/N\mathcal P}\simeq\mathcal S_{/N\mathcal B}$。这已经比较了闭场代数及保持手征对称性的可逆对偶，不限于比较谱的维数。原定理把双模同构取了商。若再保留双模之间的可逆交织子，得到一个二群胚，其额外结合子由第 2 节那一类三阶数据控制。二者的层次不能混淆。

### 4.3　一个整数足以区分所有 $SU(2)_k$ 分支

**定理 3。** 固定 $V=L_k(\mathfrak{sl}_2)$ 和上述有理缝合范围，设

$$
r=\#\operatorname{Irr}(\mathcal M)
=\dim_{\mathbb C}\operatorname{Nat}_{\rm lin}(\mathrm{Id}_{\mathcal M},\mathrm{Id}_{\mathcal M})
=\operatorname{Tr}Z.
$$

这里中间是普通线性自然变换空间，并非 4.1 节的内部自然变换对象。给定 $k,r$，边界模范畴的等价类、开代数的 Morita 类以及全中心的代数同构类都唯一确定。

**证明。** 第一个等式来自半单性和 Schur 引理。第二个等式是 Fuchs–Runkel–Schweigert [14] 定理 5.18，其一般形式为 $\operatorname{Tr}(CZ)$，而 $SU(2)$ 的所有标签自对偶。应用 Ostrik [15] 定理 6，不可分半单模范畴按 Coxeter 数 $k+2$ 的 ADE 图分类，每一图对应唯一等价类。$r$ 正是顶点数。

| 分支 | 允许的 $k$ | $r$ |
|---|---|---|
| $A_{k+1}$ | 所有正整数 | $k+1$ |
| $D_{k/2+2}$ | 偶数 $k\ge4$ | $k/2+2$ |
| $E_6$ | 10 | 6 |
| $E_7$ | 16 | 7 |
| $E_8$ | 28 | 8 |

固定 $k$，表中可行的顶点数两两不同。例如 $k=10$ 时为 $11,7,6$。由模范畴分类和全中心的 Morita 不变性即得结论。证毕。

**推论。** 若 $k$ 为奇数，只有 A 型可行。此时在这个有理框架里，连 $r$ 都不需要另给。对偶数 $k\ge4$，结合子允许额外 D 型。$k=2$ 是一个应保留的例外，没有独立 D 分支。$k\equiv2\bmod4$ 时 D 型所用开场代数通常不辫交换，不能称为玻色手征代数的局域扩张。

**高阶加强。** 对奇数 $k$，取 4.2 节 $\mathcal P$ 所对应的 Morita 二群胚，只留可逆双模和可逆双模映射。由于只有一个连通分支，它等价于单位代数处自同构范畴群的一次 delooping。该处的可逆双模就是可逆简单流，$SU(2)_k$ 中恰为 $\mathbf1$ 与 $J=U_k$。因此第 2 节的 $H=\mathbb Z_2$ 公式恢复了整个可逆 Morita 二群胚的同伦二型。这同时给出一个限制。所有奇数 $k$ 在这个二型上无法区分，尽管中心荷和初级场数目不同。保留可逆部分仍不足以恢复不可逆缺陷和态空间。

### 4.4　水平六的显式检验

固定 $k=6$，$c=9/4$，以两倍自旋 $i=0,\ldots,6$ 表示简单对象。两种不同的开场代数 $A=\mathbf1$ 与 $A'=\mathbf1\oplus J$ 给出如下环面配分函数 [16]。

$$
\begin{aligned}
Z_{A_7}&=\sum_{i=0}^{6}|\chi_i|^2,\\
Z_{D_5}&=\sum_{i\ {\rm even}}|\chi_i|^2+|\chi_3|^2
+\chi_1\overline{\chi_5}+\chi_5\overline{\chi_1},\\
Z_{A_7}-Z_{D_5}&=|\chi_1-\chi_5|^2.
\end{aligned}
$$

可以直接验证。$J=U_6$，$h_J=3/2$，相应简单流代数的双特征取值 $\Xi(J,J)=-1$，而 $U_i$ 绕 $J$ 的单值相位是 $(-1)^i$。代入 [16] 定理 3.27，偶标号不动，奇标号映到 $6-i$。也可直接用

$$
S_{ij}=\tfrac12\sin\left(\frac{\pi(i+1)(j+1)}8\right),
\qquad
h_i=\frac{i(i+2)}{32}
$$

验证这一置换与 $S,T$ 交换。它交换 $1,5$，其共形权相差整数。对奇数行做 $i\mapsto6-i$ 引入 $(-1)^j$，对奇数列做同样变换引入 $(-1)^i$，组合符号恒为正。两矩阵的迹分别为 7 和 5。代数缝合的存在使用全中心及 TFT 构造，并不只依赖环面模不变性。

该例说明从全部手征数据到非手征理论存在分支。它与定理 A 完全相容，因为两种理论在闭环面振幅上就已经不同。全亏格闭振幅、固定手征代数的共形块、裸配边拓扑斯是三个不同输入。

## 5　边界重建对量子引力的意义

对三维引力，首先要区分一个局部流代数、它的表示谱、选定的手征块以及完整幺正缝合。非紧致实形式下还会出现连续谱、积分测度和发散的真空迹。Liouville 理论的解析振幅以及相关 Virasoro 模函子的研究 [17,19] 提供了真实的解析构造。以 Virasoro TQFT 处理三维量子引力的方案 [18] 仍需按具体模型检验其体积分、求和范围及与单一边界理论的关系。

因此，可以把一个具体引力候选交给三个检验。先计算定理 B 的相对复形。再计算不交并、反射与圆柱矩，尤其是 A.4 的多分量正性。最后用定理 A 检查所有闭缝合收缩能否匹配一个独立构造的边界理论。第一项通过不能替代后两项。最后一项通过能确定边界函子的同构类，但仍未排除不同的体理论产生相同的边界振幅。

## 参考文献与定位

下列链接均指向原论文、预印本或讲义。定理 A 的整数圆柱证明、推论 A 的轨道构造、定理 B 的限制判据以及第二部分的有限标量识别，是本文的推导，不主张文献优先权。

1. Grumiller–Riegler，[Most general AdS3 boundary conditions](https://arxiv.org/abs/1608.01308)，§§2、4.2。
2. Williams，[The Virasoro vertex algebra and factorization algebras on Riemann surfaces](https://arxiv.org/abs/1603.02349)，定理 1.1、命题 5.3。
3. Fiorenza–Sati–Schreiber，[A higher stacky perspective on Chern–Simons theory](https://arxiv.org/abs/1301.2580)。
4. Waldorf，[Transgressive loop group extensions](https://arxiv.org/abs/1502.05089)。
5. Andersen–Ueno，[Construction of the Witten–Reshetikhin–Turaev TQFT from conformal field theory](https://arxiv.org/abs/1110.5027)，定理 1.1。
6. Runkel–Suszek，[Gerbe-holonomy for surfaces with defect networks](https://arxiv.org/abs/0808.1419)，§4，表 1。
7. Baez–Lauda，[Higher-Dimensional Algebra V. 2-Groups](https://arxiv.org/abs/math/0307200)。
8. Carpi–Codogni，[Vertex operator algebras, partition functions and Teichmüller modular forms](https://arxiv.org/abs/2605.26972)，定义 3.1–3.2，定理 12.19，式 (47)，例 13.11。2026 年预印本。
9. Koshida，[Coset construction of Virasoro minimal models and coupling of Wess–Zumino–Witten theory with Schramm–Loewner evolution](https://arxiv.org/abs/1809.09432)，§2.2。
10. Gaberdiel–Volpato，[Higher genus partition functions of meromorphic CFTs](https://arxiv.org/abs/0903.4107)。
11. Fuchs–Schweigert，[Bulk from boundary in finite CFT by means of pivotal module categories](https://arxiv.org/abs/2012.10159)，式 (3.6)、(3.21)–(3.22)。
12. Fjelstad–Fuchs–Runkel–Schweigert，[Uniqueness of open/closed rational CFT with given algebra of open states](https://arxiv.org/abs/hep-th/0612306)，定理 4.14。另见 [Cardy algebras and sewing constraints II](https://arxiv.org/abs/1310.1875)，定理 3.8。
13. Davydov–Kong–Runkel，[Invertible defects and isomorphisms of rational CFTs](https://arxiv.org/abs/1004.4725)，定理 3.14。
14. Fuchs–Runkel–Schweigert，[TFT construction of RCFT correlators I. Partition functions](https://arxiv.org/abs/hep-th/0204148)，定理 5.18。
15. Ostrik，[Module categories, weak Hopf algebras and modular invariants](https://arxiv.org/abs/math/0111139)，定理 6。
16. Fuchs–Runkel–Schweigert，[TFT construction of RCFT correlators III. Simple currents](https://arxiv.org/abs/hep-th/0403157)，定理 3.27。另见 Gannon，[The Cappelli–Itzykson–Zuber A-D-E classification](https://arxiv.org/abs/math/9902064)。
17. Baverez 等，[Virasoro conformal blocks and modular functor from Liouville CFT](https://arxiv.org/abs/2610.03540)。2026 年预印本。
18. Collier–Eberhardt–Zhang，[Solving 3d gravity with Virasoro TQFT](https://arxiv.org/abs/2304.13650)。
19. Guillarmou–Kupiainen–Rhodes–Vargas，[Segal’s axioms and bootstrap for Liouville Theory](https://arxiv.org/abs/2112.14859)，§6，命题 6.1。
20. McNamara–Wang，[Wormholes as red herrings. Reflection positivity and the reconstruction of unitary quantum field theories](https://arxiv.org/abs/2607.01322)，定理 1.1，§§4、7–9。2026 年预印本。
21. Etingof，[Lie Groups and Lie Algebras I & II](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf)，§27.4，定理 27.3。
22. Meusburger–Schroers，[Generalised Chern–Simons actions for 3d gravity and kappa-Poincaré symmetry](https://arxiv.org/abs/0805.3318)，§2。
23. Cattaneo–Schiavina–Selliah，[BV-equivalence between triadic gravity and BF theory in three dimensions](https://arxiv.org/abs/1707.07764)，定理 10、命题 12。
24. Canepa–Schiavina，[Fully extended BV-BFV description of General Relativity in three dimensions](https://arxiv.org/abs/1905.09333)，定理 31、§5。
25. Costello，[Topological conformal field theories and Calabi–Yau categories](https://arxiv.org/abs/math/0412149)，定理 A。
26. Calaque–Grivaux，[Formal moduli problems and formal derived stacks](https://arxiv.org/abs/1802.09556)，特征零形式模问题与 dg 李代数。

---

[第 6 卷 · 从边界数据检验体理论](../proofs/06-gravity.md) · [详证索引](README.md) · [总纲](../README.md)

[回到研究问题与结论](../proofs/README.md)
