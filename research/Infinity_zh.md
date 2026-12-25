# 量子晶体与相对万有迹的 ∞ 范畴表述

[BV 包含定理](BV_Inclusion_zh.md) · [成果总览](../RESULTS_zh.md) · [十组原命题与逐式证明](Closure_zh.md) · [几何主稿](../QUANTUM_THEORY_zh.md) · [记号](../proofs/README.md)

把一圈带标记的过程从某处切开。两端的场可以不同，只要给出两者的等价，还要记住这种等价的自同伦。闭合时对全部这些数据取余端。若先把场压到连通分支，稳定子对迹的贡献就可能消失。下文用这个计算贯穿十个方向。

**阅读约定。** 各节先陈述高阶问题，再给出能证明的结论和原模型的落点。第 0 节证明空间值核的统一比较。第 1–4 节处理切口，第 5–7 节处理逆问题，第 8–10 节讨论分析、规范与填充。旧稿中所有矩阵秩、范数、序关系和概率权都有明确的取值层。它们不会仅凭范畴等价自动出现。

## 0　共同语言与一个可证明的迹比较

### 0.1　对象和映射

取导出测试站点上的 ∞ 拓扑斯 $\mathcal H$。$\mathcal S$ 表示空间，$\mathcal V$ 是可呈示对称幺半 ∞ 范畴，张量分别保持余极限。需要纤维正合列时再要求稳定，默认线性模型为 $\mathbf{Mod}_k$，即域 $k$ 上的导出 ∞ 范畴。几何极限、余极限、纤维积和余端均在相应 ∞ 范畴中取。$\operatorname{Map}$ 是空间，稳定情形的映射谱记为 $\operatorname{map}$。全篇 $\mathbb U$ 表示万有迹，$\mathbb T$ 表示切复形，$L_X$ 表示余切复形。

| 层次 | 对象 | 要保留的比较 |
|---|---|---|
| 场与参数 | $X\in\mathcal H$，参数 $T\to X_{\mathrm{dR}}$ | 基变换和全部形式提升 |
| 开放过程 | 核 $K:B^{op}\times C\to\mathcal V$ | 自然变换及其全部高阶同伦 |
| 闭合过程 | 自核的余端 $\mathbb U_B(K)$ | 读出空间 $\operatorname{Map}(\mathbb U_B(K),R)$ |
| 线性边界 | $E_1$ 代数、双模、双模映射 | Morita $(\infty,2)$ 范畴中的合成与迹 |
| 物理实现 | 带反射、拓扑、支撑或正锥的目标 | 保持所选结构的态射 |

第一层可用带系数的对应描述。下面的显式计算采用小 ∞ 群胚作为边界。两个不同层次的比较，只有给出连接它们的函子及相干变换后才能合成。

### 0.2　由切片直接得到两个转移核

在允许约化的站点上置 $X_{\mathrm{dR}}(T)=X(T_{\mathrm{red}})$，必要时层化。量子晶体记录

$$
\widehat X_x=T\times_{X_{\mathrm{dR}}}X,\qquad
\mathscr C_X(x)=\mathcal H_{/\widehat X_x}
$$

及拉回、标记和细分见证。对一固定测试对象逐点求值，得到空间。设两片总标记空间给出 $E\to B\leftarrow F$。对 $b\in B$ 取同伦纤维。$E_b$ 用路径逆向输运，$F_b$ 用路径正向输运，故分别得到 $B^{op}\to\mathcal S$ 与 $B\to\mathcal S$。输运来自纤维族。多端点时对入端取反向、出端取正向。这个构造无需先指定端点微分算子代数。

**匹配公式。**

$$
E\times_B F \simeq \int^{b\in B} E_b\times F_b .
$$

核方向相反时交换两因子即可。证明可把右边写成三元数据 $(e,f,\gamma:p(e)\simeq q(f))$ 的空间。具体地，对固定 $e,f$，分解路径的余端为
$\int^b\operatorname{Map}_B(p(e),b)\times\operatorname{Map}_B(b,q(f))$。
由余 Yoneda 得路径空间，再对 $e,f$ 求和即得公式。闭合两个端点则为沿对角的同伦拉回。以 $B=BG$ 和恒等对应为例，闭合给出 $G$ 对自身共轭作用的同伦商，保留每个共轭类的中心化子。若先取 $\pi_0 BG$，只能得到一点。

### 0.3　线性化、任意多切口及尺度推前

对小边界 $B,C$ 定义核的 ∞ 范畴为 $\operatorname{Fun}(B^{op}\times C,\mathcal V)$。设 $K:B\to C$、$J:C\to D$ 为核，定义

$$
(J\circ K)(b,d)=\int^{c\in C}K(b,c)\otimes J(c,d),
\qquad
\mathbb U_B(M)=\int^{b\in B}M(b,b).
$$

单位核为 $\operatorname{Map}_B(-,-)\odot\mathbf1$，$\odot$ 表示空间余张量。单位律即余 Yoneda。对任意 $R$，从迹到 $R$ 的映射空间是余端定义图上向常值 $R$ 的余锥空间。故万有性同时控制取值、取值间同伦及其高阶相容。

**比较定理。** 设 $F:\mathcal V\to\mathcal W$ 强对称幺半且保持小余极限。对任意固定小边界、有限带标记核网络和沿小索引左 Kan 延拓的尺度推前，有自然等价

$$
F(J\circ K)\simeq FJ\circ FK,\qquad
F\mathbb U_B(M)\simeq\mathbb U_B(FM),\qquad
F\,u_!D\simeq u_!(FD).
$$

这些比较对细分、切口次序和尺度复合相干。第三式说线性化与左 Kan 延拓交换。若粗化同时改变匹配边界，另见 §1。

**证明。** 余端是扭箭头索引上的余极限。将网络所有内部边的索引取乘积，在每个索引处张量所有顶点核。每种切口次序都计算此图的同一余极限，因为张量逐变量保余极限。对任意靶对象映出，得到同一多重极限。比较全部保留指定的普遍余锥，带此条件的选择空间可缩，因而各次序比较连同五边形及更高单形同时成立。细分插入单位核由余 Yoneda 消除。逐点左 Kan 延拓由逗号 ∞ 范畴上的余极限计算，复合律由限制函子复合的左伴随唯一性给出。最后将 $F$ 移入各余极限及张量即证。这里的相干性只涉及上述普遍构造，未选择圆旋转不变的读出。

**推论。** $F(X)=k[X]=\operatorname{colim}_X k$ 满足假设。确实它左伴随于从单位映出的空间函子，且 $k[X]\otimes k[Y]\simeq k[X\times Y]$。故任意空间值标记的逐边自由线性化保持上述相对万有迹。使用的是纤维核，绝不能用 $k[E]\times_{k[B]}k[F]$ 替换右侧的线性余端。例如两个点集各有两元且 $B=*$，匹配线性化维数为 4，而两个增广到 $k$ 的线性拉回维数为 3。

**推广边界。** 逐测试对象公式在预层中自然成立。若要在层中使用，须在层的目标中计算余极限，检查层化与张量相容。把自由链换成 $\operatorname{IndCoh}_0$、连续对偶或 BV 推前时，须重新构造核比较并验证相关余极限。自由链公式不识别这些实现。

## 1　量子晶体与尺度

[原题](Quantum_Crystal_Geometric_Trace_zh.md)

给出交换方块 $X'\xrightarrow{g'}X,\ Y'\xrightarrow g Y$，竖边为 $f':X'\to Y'$ 与 $f:X\to Y$。在局部系统上有基变换

$$
f'_!g'^*D\longrightarrow g^*f_!D .
$$

**空间情形。** 方块为同伦拉回时，取任意 $y'\in Y'$，两侧都是在 $X_{g(y')}$ 上对同一族取余极限，故等价。多个方块粘贴把纤维的典范识别复合起来，所有高阶相容由同一拉回锥给出。在一般系数系统中这是待检验的 Beck–Chevalley 条件。

**可观测量上的误差。** 稳定目标中定义缺陷为上述箭头的余纤维。对具体标记消失即该标记上交换。若两个函子正合且保余极限，只需在一组局部化生成元上检查，因为缺陷的零对象类稳定且对余极限封闭。若比较改为先把两侧反射响应各自投影再配对，有限概率实现的误差为 $\langle(1-P)f,(1-P)g\rangle$。它检验所选读出，不保证整个基变换等价。

## 2　猜想 A 与局域余下降

[原题](../proofs/01c-relative-reconstruction.md)

对协议 ∞ 范畴 $J$ 和局域呈示 $u:I\to J$，给定 $v:D\to u^*E$。在稳定目标取

$$
L=\operatorname{colim}_I D,\quad Z=\operatorname{colim}_I u^*E,\quad
U=\operatorname{colim}_J E,\quad K=\operatorname{cofib}(L\to U).
$$

**判据。** $K\simeq0$ 当且仅当对每个目标 $R$，$\operatorname{Map}(U,R)\to\operatorname{Map}(L,R)$ 为等价。若有一组余生成元，只需检验其全部移位。证明由 Yoneda 及映射谱纤维列。合成的余纤维列给出

$$
\operatorname{colim}_I\operatorname{cofib}(v)\longrightarrow K
\longrightarrow\operatorname{cofib}(Z\to U).
$$

左项记录标记变化，右项记录几何呈示不足。两项皆消失充分，逆向可能因连接映射相消而失败。若 $u$ 终且 $v$ 逐点等价，则闭合。对有限维度零操作，长度至 $d-1$ 的行列饱和判据检验可见商。一般高阶情形必须检验整条映射谱，未给出统一有限长度。

## 3　带记忆切口、双重 bar 与 Morita 复合

[原题](A_infty_II_Geometric_Reconstruction_zh.md) · [零次商](A_infty_II_Observable_Quotient_zh.md)

在 $\mathbf{Mod}_k$ 的 Morita $(\infty,2)$ 范畴中，取 $E_1$ 代数 $A,B$，$M\in\mathrm{RMod}_A$，$N$ 为 $(A,B)$ 双模，$P\in\mathrm{LMod}_B$。约定双模包含左右作用交换的所有相干性。定义

$$
D_{p,q}=M\otimes A^{\otimes p}\otimes N\otimes B^{\otimes q}\otimes P .
$$

**双重实现定理。** 两种括号的相对张量均等价于 $\operatorname{colim}_{(\Delta^{op})^2}D$。因为面和退化由乘法、单位与作用给出，双模结构给出双单纯对象。先实现任一方向得到另一方向的 bar，余极限交换给出结论。对任意有限链用多单纯图同证。几何缝合已由另一单纯图给出时，必须先构造包含两个方向的联合图，单独拥有两个 bar 不提供这份数据。

**空间边界如何产生作用。** 若 $B$ 是连通带基点小空间，则 $B\simeq B\Omega_b B$。局部系统的纤维带有由路径串接得到的相干环路作用。对空间值核施行 §0 的自由线性化，便得到 $k[\Omega_b B]$ 上的模。反向由作用的 bar 取伴随族，在基点取纤维恢复原模，沿路径输运恢复整族。因此 §0 的匹配由该相对张量计算。非连通时逐分支取和，或直接保留整个索引群胚。这里得到的是环路链代数，尚无与形式微分算子代数的典范等价。

**反向重构。** 对 $A\to S$，$S\otimes_A S$ 在 $S$ 双模中有由中间插入单位给出的余乘。若扩张标量 $S\otimes_A-$ 保守且保持其像分裂的余单纯图的全化，余单子版 Barr–Beck 给出模范畴的下降等价。若只在某个完备子范畴验证这些条件，结论只在该子范畴成立。可分矩阵块的显式收缩见补篇 §3。双数代数的增广模在每阶都有 Tor，故仅保留零次会破坏这个比较。

## 4　BV、带系数迹与扭曲

[相对迹](../proofs/03-relative-trace.md) · [反常](../proofs/03b-relative-anomaly.md)

令 $A^e=A\otimes A^{op}$，$M$ 为自双模。在上节 Morita 范畴中，$A$ 的对偶取 $A^{op}$，评价与余评价都由正则双模给出。两条三角等式化为相对张量的单位律，故

$$
\mathbb U_A(M)=\operatorname{Tr}_A(M)\simeq A\otimes_{A^e}M .
$$

此处左因子取右 $A^e$ 作用。只在双模 Morita 层取迹，未要求全对偶性。

**带系数的环境独立性。** 设 $P$ 为 $(A,B)$ 双模，$Q$ 为其 Morita 逆，给定相容单位和余单位等价，且 $N\simeq Q\otimes_A M\otimes_A P$。则

$$
\mathbb U_B(N)\simeq
\mathbb U_A(M\otimes_A P\otimes_B Q)\simeq\mathbb U_A(M).
$$

第一步把同一循环多重 bar 的起点移过 $Q$，由对称张量置换和余极限换序得到。第二步用逆双模关系。多个环境改变的相容来自同一多重 bar 和三角等式。移动切口不要求选取 $S^1$ 不变的数值泛函。若环境系统本身带有非平凡环路，还须检验其在读出上的作用。

**接上 BV 的准确条件。** 对几何线性实现 $M$ 和 BV 模型 $N$，先固定上述环境比较。比较数据的空间为
$\operatorname{Eq}_{\mathrm{Bimod}_B}(Q\otimes_A M\otimes_A P,N)$。
一旦给出其中的点，迹比较随之得到。对整族标记应在相应函子 ∞ 范畴中取等价空间。若已有自然双模变换，且两侧保余极限且正合，可按 §1 在生成元上证明它是等价。可分离辅助因子 $K\simeq k$ 给出特例 $M\otimes K\simeq M$。裸复形的等价不会自动提升为该空间的点。

**扭曲系数。** 对自等价 $\sigma$ 取图双模 $A_\sigma$。对普通代数，零次同调施加 $am\sim m\sigma(a)$，故
$[abc-bac]=[bc\sigma(a)-ac\sigma(b)]$。
取 $k\times k$ 和交换两因子的 $\sigma$，普通迹零次为 $k^2$，扭曲迹零次为零。矩阵密度 $D$ 可逆时，$\sigma=\mathrm{Ad}_D$ 给出取值 $\mathrm{Tr}(mD)$。对于没有给定密度的局域代数，不能从这一计算推断存在 $D$。交换的路径函数若保留普通逐点乘法，其交换子仍为零。非交换性需由有序过程复合或接触延拓产生，系数扭曲决定如何封口。

## 5　作用量重构是提升空间问题

[原题](../proofs/03c-logarithmic-derivative.md)

在层的稳定 ∞ 范畴取允许的势对象 $\mathcal P$、闭响应对象 $\mathcal Z$ 和变分映射 $d:\mathcal P\to\mathcal Z$。例如可取实加性势和闭一形式的层。令 $\Gamma_X$ 表示导出截面谱，$z$ 是 $\Omega^\infty\Gamma_X\mathcal Z$ 的点。解空间为

$$
\mathcal A_z=\operatorname{fib}_z
(\Omega^\infty\Gamma_X\mathcal P\to\Omega^\infty\Gamma_X\mathcal Z).
$$

**障碍与自由度。** 解存在当且仅当 $z$ 在 $\pi_0\Gamma_X\operatorname{cofib}(d)$ 中的像为零。给定一解后，平移给出 $\mathcal A_z\simeq\Omega^\infty\Gamma_X\operatorname{fib}(d)$。证明是截面保持极限、稳定性将余纤维列变为纤维列，再取长正合列。若还要求局域或等变势，须先在相应层或等变范畴中构造 $d$。局部解之间的粘合见证由覆盖的 Čech 全化给出。

**离散检验。** 给乘积配置图加上同站点三角形及异站点方形作二胞腔。取实胞腔上链，闭一上链的障碍就是 $H^1$ 中的类。交换相邻不同站点的修改再合并同站点修改，使所有闭路可缩，故障碍消失。连通时差常数，严格正概率归一化固定常数。非邻接混合差分消失才进一步给出团势。相位值作用量需要更换系数并保留周期。

## 6　反射正性与导出 GNS

[物理态](../proofs/04-positivity.md) · [导出 GNS](../proofs/04a-derived-gns.md)

取带共轭的 $\mathbf{Mod}_{\mathbb C}$。令制备对象 $V$ 带相干 Hermitian 配对 $\bar V\otimes V\to\mathbb C$，即配对空间上交换并共轭的 $C_2$ 同伦不动点。设 $V$ 连同时间作用是单对象时间幺半群类别到该 ∞ 范畴的函子。若要求拓扑连续，须在连续表示的目标中给出，不能仅将时间参数视为离散集合。

**两种核。** 配对伴随映射 $\beta:V\to\bar V^\vee$ 的纤维记录导出退化。物理根空间则取 $H^0\beta$ 的普通核。域上的代数对偶正合，长正合列给出

$$
H^{-1}(\bar V^\vee)\to H^0\operatorname{fib}(\beta)
\to H^0 V\to H^0(\bar V^\vee).
$$

因此物理根是中间箭头的像。若 $H^0$ 配对半正定，商根后完成得到物理 Hilbert 空间。每个保持配对的操作下降为等距映射，满足压缩不等式的操作下降为收缩，因为根向量仍为零范数。由稠密性，连续延拓唯一，故保持复合。作用在高阶态上的信息可能在此丢失。

**有限实现。** $GT_t=T_t^*G$ 和 $T_t^*GT_t\le G$ 连同连续半群律给出商上非负自伴生成元。零能空间是正时间算子的普通固定空间。若取同伦等化子，所得纤维还可有余核贡献，不应用其全部同调计数真空。有限维公式仍为 $\operatorname{rank}G-\operatorname{rank}(G(T_t-1))$。

## 7　振幅与可见态的逆问题

[原题](../proofs/05-reconstruction.md)

令 $\mathcal P$ 为开放制备的 ∞ 范畴，$\mathcal E$ 为封口探针的 ∞ 范畴，振幅为 $H:\mathcal P^{op}\times\mathcal E\to\mathcal V$。每个制备给出响应行 $H(p,-)$。设 $Y:\mathcal D\to\operatorname{Fun}(\mathcal E,\mathcal V)$ 为候选理论的响应函子。

**可见重构。** 若 $Y$ 全忠实，则提升 $H$ 到 $\mathcal P^{op}\to\mathcal D$ 的空间要么空，要么可缩。其非空当且仅当所有响应行在 $Y$ 的本质像中。证明是全忠实函子等价于其满本质像的包含，函数范畴继承全忠实性，取最大子群胚后取 $H$ 处纤维即得。这里提升包含到指定 $H$ 的比较等价。若另知 $\mathcal D$ 稳定幂等完备、$Y$ 正合、制备生成 $\mathcal D$ 的厚闭包，则该范畴等价于响应行在目标中的厚闭包，因为全忠实性提升所有态射及幂等分裂。

**有限秩版本。** 在普通向量空间层，取词的拼接表 $H_{u,v}=f(uv)$ 的线性行空间。右添字母在行关系上良定义，空词求值得终端，故最小维数为表的秩。这里取线性张成，上一段取稳定厚闭包，两种最小性服务于不同的重构问题。全忠实性须由探针稠密性等输入保证，闭标量表本身不保证它。

## 8　连续极限、时间片与规范场模型

[二维四次场](BV_Response_phi4_2_zh.md) · [时间片](papers/Cauchy_Contact_Obstruction.tex) · [热核判据](../QUANTUM_THEORY_zh.md)

### 8.1　去截断与全化

对同一稳定目标中的逆塔 $X_n\to Y_n$，自然性给出
$\operatorname{fib}(\lim X_n\to\lim Y_n)\simeq\lim\operatorname{fib}(X_n\to Y_n)$，
因为极限交换。对可数复形塔，极限由 $\prod X_n$ 上 $1-\mathrm{shift}$ 的纤维计算，故

$$
0\to\lim{}^1 H^{j-1}X_n\to H^j(\lim X_n)\to\lim H^jX_n\to0.
$$

这是乘积上长正合列的核余核分解。若只有逐级同调群而无相容链映射，尚未给出这座塔。若要把极限移过 bar 实现，仍须另验交换。例取 $X_{n,m}=k$ 当 $m\ge n$，否则零，$n$ 逆向、$m$ 正向，非零之间为恒等。先对 $m$ 取余极限再对 $n$ 取极限得 $k$，反序得零。

对二维四次场，变测度的图域是解析输入。补篇 §8.1 给出有界截断、稠密测试和统一尾估计下的闭图传递。只有先指定共同实现并验证图域与比较映射，才能在上述塔中使用它。代数拟同构本身不提供任何一致范数界。

### 8.2　时间片的操作空间

令 $\mathcal O$ 为时间可排序操作 ∞ 操作子，$W$ 为 Cauchy 一元箭头，$\mathcal Q$ 为选定的 AQFT 局部化操作子。比较 $j:\mathcal O[W^{-1}]\to\mathcal Q$ 诱导限制函子 $j^*$。给定时间片代数 $F$，延拓空间为

$$
\operatorname{fib}_F\big(
\mathrm{Alg}_{\mathcal Q}(\mathcal V)^\simeq
\to\mathrm{Alg}_{\mathcal O[W^{-1}]}(\mathcal V)^\simeq
\big).
$$

若同一输入输出的两操作在 $\mathcal Q$ 中由路径相连，任何延拓都将其送成同伦映射。若它们在闭零链代表的输出上给出不同 $H^0$ 类，延拓空间必空。补篇 §8.2 正以相切钻石和时间带检验这一必要条件。应用于具体模型结构须识别其导出限制及允许的嵌入。增加同伦可加性后原例不再适用。即使所有二元差异消失，也未证明高阶操作空间等价。

### 8.3　二维规范场的尺度对象

固定紧群 $G$。以概率核为箭头、积分为复合，取其普通范畴的神经作为映射空间离散的 ∞ 范畴。面积加法幺半群的作用给出卷积转移 $K_{s+t}=K_s K_t$。中心性、Haar 配对及弱连续性是这个模型的附加条件，可显式要求面积到概率测度的映射弱连续。对 $SU(2)$，基本特征标给共轭类的紧区间坐标。单面积全部矩由多项式稠密性决定该面积的中心律。各不可约表示的实标量 Fourier 系数连续、乘法、初值为一，二等分及连续性排除零和负数，故单面积值决定指数率。特征标张成在连续类函数中稠密，因而重构整条中心半群。进一步识别热核仍用主稿的矩条件。该例说明 ∞ 范畴框架可容纳离散映射空间的严格模型。

## 9　规范下降与引力

[Diff 下降](../notes/diff-descent.md) · [Einstein 切口](../notes/covariant-cauchy.md)

背景 $x$ 的稳定子记为 $G=\operatorname{Aut}(x)$。等变对象属于 $\operatorname{Fun}(BG,\mathcal V)$。若 $C,B$ 有给定作用，等变映射空间为 $\operatorname{Map}(C,B)^{hG}$，其中作用为共轭。这由自然变换的端公式得到。令 $p:C\to B$ 已等变。其等变右逆空间为

$$
\operatorname{fib}_{1_B}\big(
\operatorname{Map}(B,C)^{hG}\xrightarrow{p\circ-}
\operatorname{Map}(B,B)^{hG}\big).
$$

所需的截面、同伦与进一步相干方程可统一写成一个图的极限。取等变解与取该解空间的同伦不动点一致，因为极限交换。若 $p$ 已逐点等价，则它在函子 ∞ 范畴中是等价，完整逆等价数据的空间可缩。这个结论不选择某个具有算子范数界的链收缩。

对有限离散群且 $|G|$ 在 $k$ 中可逆，平均幂等元将平凡模分裂为自由群代数模的直和因子，故导出不变量由普通不变量计算。补篇 §9 的平均公式进一步给显式线性收缩。反常线则需在可逆对象的 Picard ∞ 群胚中找等变平凡化。符号线的无等变基说明加性障碍消失不足。对全体背景，须在背景 ∞ 群胚上取全局截面，单点稳定子检验不能取代背景间输运。

## 10　体边比较和填充权重

[填充迹](../notes/filling-trace.md) · [轨道计算](../notes/handlebody-orbits.md)

设 $\partial:\mathcal F\to\mathcal B$ 送填充到边界，$D:\mathcal F\to\mathcal V$ 为带权振幅。边界对象是左 Kan 延拓

$$
(\partial_!D)(b)=\operatorname{colim}_{(f,\partial f\to b)}D(f).
$$

在群胚情形索引即同伦纤维，包含边界识别及其自同伦。对候选边界理论 $Z$，伴随给出
$\operatorname{Map}(\partial_!D,Z)\simeq\operatorname{Map}(D,\partial^*Z)$。
故一套相容的逐填充读出给出唯一到可缩选择的比较。要成为体边等价，须逐边界证明所得映射是等价，并在要求缝合时验证相应幺半结构。若选取的封口探针在目标中联合保守，可逐探针判定。仅用真空标量未必保守。

**权重的地位。** 对有限群胚，线性余极限是同伦余不变量。数值群胚基数中 $1/|\operatorname{Aut}|$ 的归一化还需指定积分规则。对于无穷填充，收敛也须单独处理。选用 Ising 等权射线读出后，前三亏格系数为 $8,384,245760$。要求正 Euler 混合 $w_g=\int t^{g-1}d\nu(t)$ 满足 $w_gc_g=1$ 就要求 $w_2^2\le w_1w_3$，而所需比值为 $40/3$。故在此权族内不存在归一化读出，最优最大误差约为 57.003%，见补篇 §10。这是所选正权参数空间中方程无解，不排除其他填充函子。

## 11　把十个方向合成一个比较问题

对每个允许的网络、参数、切口细分和尺度，保留相应操作形成索引 ∞ 范畴 $\mathcal I$。把几何线性实现与 BV 实现送入同一目标，得到 $U,V:\mathcal I\to\mathbf{Mod}_k$。若还要保持开放复合，先在带边界的核或双模范畴中构造比较，再闭合。只有在这一步后，闭振幅比较才由迹的函子性推出。

**整族比较的判据。** 已给出各对象的等价 $e_i$ 时，它们组成自然等价的所有方式为

$$
\operatorname{fib}_{(e_i)}
\left(
\operatorname{Eq}_{\operatorname{Fun}(\mathcal I,\mathbf{Mod}_k)}(U,V)
\longrightarrow\prod_i\operatorname{Eq}(U_i,V_i)
\right)
$$

（取小模型的对象集）。自然变换空间由端 $\int_i\operatorname{Map}(U_i,V_i)$ 计算，等价性逐点判定。边给出自然性方块，二维单形给出方块复合间同伦，更高单形继续约束。若要求对称幺半比较，应改在相应幺半函子范畴中取同一个纤维。逐点等价不能保证纤维非空，例如 $B(\mathbb Z/2)$ 上的平凡线与符号线。

| 已能证明 | 仍需输入 |
|---|---|
| 空间值核自由线性化保持缝合与迹 | 同一核到具体 BV 或形式层实现的比较 |
| 多重 bar 换序和 Morita 不变性 | 端点作用、连续完成及其与尺度图的相容 |
| 给定响应的提升障碍和可见重构 | 探针全忠实性、物理正性和局域性 |
| 等变逆与正权反例 | 实际反常线平凡化、引力填充测度 |

这个判据定位了完整线性化猜想中尚缺的构造。若只给出逐切片 BV 复形的重构，就仍需在开放双模层产生相干比较。若已有该比较，§§0、3、4 便将它送到带标记的闭合迹，不额外要求圆旋转不变的读出。

## 结构性参考

- [Haugseng, Iterated spans and classical topological field theories](https://arxiv.org/abs/1409.0837) 提供带局部系统的高阶对应框架。
- [Lurie, Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf) 参阅 §4.4 的相对张量和 §4.7 的单子重构。
- [Hoyois–Scherotzke–Sibilla, Higher traces, noncommutative motives, and the categorified Chern character](https://arxiv.org/abs/1511.03589) 提供高阶迹的函子性背景。
- [Benini 等，On the equivalence of AQFTs and prefactorization algebras](https://arxiv.org/abs/2412.07318) 对照 §8.2 的操作子与局部化问题。
