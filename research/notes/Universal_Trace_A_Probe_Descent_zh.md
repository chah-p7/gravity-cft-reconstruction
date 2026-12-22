# 从局域探针到万有迹

**强化猜想 A 的无穷范畴版本 · 参数化谱、相干缝合与量子提升**

研究稿 · 2026 年 12 月 22 日

**记号。** 无穷范畴用粗体，如 $\mathbf{Sp}$、$\mathbf{Mod}_{k,\infty}$、$\mathbf{QCoh}(X)$、$\boldsymbol{\mathcal{C}}$。范畴内的对象及其代数用通常字重。

先固定一条原则。场的匹配保留整个空间，线性响应保留整个模谱。只有读出指定实验结果时才取某个同调群。沿同一条缝的换标架、换标架之间的路径以及路径之间的同伦，都属于输入数据。

| 要回答的问题 | 直接阅读 |
|---|---|
| $\mathbf{Mod}_{k,\infty}$ 究竟表示什么 | 第一部 §I |
| 怎样把场叠的匹配变成相干求和 | 第一部 §II–III |
| 如何得到真正的高阶迹、全部 Ward 同伦与相干切除 | 第一部 §IV–V |
| 一个会在任意高次产生非零同调的模型 | 第一部 §VI |
| 如何从实际可用的探针判定完备性 | 第二部 §2–5 |
| 哪些物理输入仍无法由公理推出 | 第二部 §1、§6–8 |
| 协变、因果、时间片、正性、幺正和高阶 Ward 障碍 | 第三部 §VII–IX |

## 第一部　保持全部高阶数据的构造

### I　系数、映射谱与读数

普通交换环 $k$ 对应 Eilenberg–Mac Lane 环谱 $Hk$。固定记号

$$
\boxed{\mathbf{Mod}_{k,\infty}
:=\mathbf{Mod}_{Hk}(\mathbf{Sp})
\simeq \mathbf{D}_\infty(k).}
$$

右端由无界链复形的无穷范畴局部化得到，见 [Higher Algebra，定理 7.1.2.13](https://www.math.ias.edu/~lurie/papers/HA.pdf)。普通模范畴仅是标准 $t$ 结构的心，三角导出范畴是取同伦范畴的结果。下文一般取交换环谱 $R\in\mathbf{CAlg}(\mathbf{Sp})$，令 $\boldsymbol{\mathcal{V}}=\mathbf{Mod}_R(\mathbf{Sp})$。当 $R=Hk$ 时回到上述记号。对于结合代数谱 $D$，用 $\mathbf{LMod}_{D,\infty}$ 与 $\mathbf{RMod}_{D,\infty}$ 区分左右作用。

对稳定无穷范畴 $\boldsymbol{\mathcal{C}}$，区分映射谱 $\operatorname{map}_{\boldsymbol{\mathcal{C}}}$、映射空间 $\operatorname{Map}_{\boldsymbol{\mathcal{C}}}=\Omega^\infty\operatorname{map}_{\boldsymbol{\mathcal{C}}}$ 与同伦范畴中的态射集合 $\pi_0\operatorname{Map}_{\boldsymbol{\mathcal{C}}}$。当 $\boldsymbol{\mathcal{C}}$ 是 $\boldsymbol{\mathcal{V}}$-线性的，还可用富集 Hom 对象 $\underline{\operatorname{Hom}}_{\boldsymbol{\mathcal{V}}}$。本文采用

$$
\pi_j\operatorname{map}_{\boldsymbol{\mathcal{C}}}(E,F)
=\operatorname{Hom}_{h\boldsymbol{\mathcal{C}}}(E[j],F),\qquad
\pi_{-m}\operatorname{map}_{\mathbf{Mod}_{k,\infty}}(M,N)
=\operatorname{Ext}^m_k(M,N)
$$

其中第二式对普通模 $M,N$、$m\ge0$ 成立。对上链复形 $C$，$\pi_j(HC)=H^{-j}(C)$。单个未移位映射空间不能直接读出映射谱的负同伦群。保留映射谱，或保留所有移位的映射空间及其结构图，可以解决这个问题。

**直接检验。** 设 $k=\mathbb Z$，$M=N=\mathbb Z/p$。低阶 Hom 只见一个 $\mathbb Z/p$，但由乘 $p$ 的两项自由分解，映射谱的 $\pi_0$ 与 $\pi_{-1}$ 都为 $\mathbb Z/p$。后一项检测非分裂扩张。仅对底层普通范畴取神经没有这个效果。

**第二个区别。** $H\mathbb C$-模谱保留全部复系数同调，不能恢复被复系数消去的整系数扭元。若要保留全部非稳定同伦型，还须同时保存原场叠。即便取 $R=\mathbb S$，悬挂谱也不是一般空间的完全不变量。

### II　任意无穷拓扑斯上的参数化量子化框架

取 Grothendieck 无穷拓扑斯 $\boldsymbol{\mathcal{X}}$，可选择导出仿射测试对象某一小站点上的空间值层。固定基底 $S\in\boldsymbol{\mathcal{X}}$，所有乘积在切片 $\boldsymbol{\mathcal{X}}_{/S}$ 中作。对边界场 $B\to S$，保留两套数据

$$
\boldsymbol{\mathcal{G}}(B)=\boldsymbol{\mathcal{X}}_{/B},\qquad
\boldsymbol{\mathcal{V}}_R(B)=\mathbf{Mod}_{R_B}
\big(\mathbf{Sp}(\boldsymbol{\mathcal{X}}_{/B})\big).
$$

$R_B$ 为常环谱的拉回。前一项记录在 $B$ 上变化的全部场与辅助选择。后一项记录在 $B$ 上变化的谱值线性响应。若 $\boldsymbol{\mathcal{X}}=\boldsymbol{\mathcal{S}}$，直化给出 $\boldsymbol{\mathcal{V}}_R(B)\simeq\mathbf{Fun}(B,\mathbf{Mod}_R(\mathbf{Sp}))$。一般叠情形使用切片与内部稳定化，不用单一拓扑点集代替场叠。

对每个 $f:E\to B$，限制响应给出反变函子 $f^*$，有伴随

$$
f_!\dashv f^*\dashv f_* .
$$

这里 $f_!$ 表示沿匹配空间的同伦依赖和。它与代数几何中 $f_*$、Verdier 理论中带适当支撑的 $Rf_!$ 各有自己的定义。把它识别成某个具体的振荡积分，需要单独证明。

**从操作性要求导出线性化。** 在本模型中，固定背景时允许用 $R$-模谱线性叠加。独立制备用张量积组合。对一族带参数的历史 $f:E\to B$ 及其振幅标签 $L\in\boldsymbol{\mathcal{V}}_R(E)$，假设读数可以逐历史相干指定，且其间恰施加给定的传输与内部关系。则出射读数函子为

$$
V\longmapsto\operatorname{map}_{\boldsymbol{\mathcal{V}}_R(E)}(L,f^*V).
$$

由伴随，它的表示对象被迫为 $f_!L$。这条自由叠加假设有实际内容。若还要按额外的实验零态取商，就必须给出这些关系或另证比较为等价。第二部正是为了区分这一点。

**构造与证明。** 无穷拓扑斯中拉回在切片上既有左伴随又有右伴随。因而 $f^*$ 保持极限和余极限。逐层稳定化及常环谱模化后，拉回仍可达、保极限且保余极限，伴随函子定理给出两端。记 $R_B[T]$ 为 $T\to B$ 上加基点、取内部悬挂谱、再自由 $R_B$ 模化的结果。对任意 $T\to E$，

$$
f_!R_E[T]\simeq R_B[T\xrightarrow{} E\xrightarrow f B],
\qquad R_B[T]\otimes R_B[T']\simeq R_B[T\times_B T'] .
$$

第一式将两边映到任意 $V$ 后，都由切片内 $T\to\Omega^\infty f^*V$ 的映射空间表示。第二式来自自由模化的对称幺半性。这些对象及全部移位生成整个参数化模谱范畴。确实，若从所有这些移位映入一个谱均不可见，则其每个空间层级被切片 Yoneda 判为终对象，从而该谱为零。也可取切片的小生成系。

因此对任一拉回方块 $E'=B'\times_B E$，记 $g:B'\to B$、$g':E'\to E$、$f':E'\to B'$，有

$$
\boxed{g^*f_!\simeq f'_!g'^*,\qquad
f_!(L\otimes f^*V)\simeq f_!L\otimes V.} \tag{I}
$$

在上述自由生成元上第一式即迭代拉回，第二式即 $T\times_E(E\times_B T')\simeq T\times_B T'$。自然比较均由伴随给出，相关函子分别保余极限并正合，因此生成元上的等价延伸到所有对象。这一步既不使用有限维性，也不要求切片有足够多的普通点。

**无损检查。** 若 $f^*:\boldsymbol{\mathcal{G}}(B)\to\boldsymbol{\mathcal{G}}(E)$ 为等价，则未稳定切片上的余单位 $f_!1_E\to1_B$ 为等价，即 $E\to B$ 自身为等价。反向显然。这样保留空间值证据可避免仅凭同调不变量宣称场叠本身等价。对于未超完备拓扑斯，此检查也不依赖仅由同伦层检测等价。

### III　从任意场叠的同伦匹配到参数化谱的余端

对边界场 $A,B$ 取核无穷范畴 $\boldsymbol{\mathcal{V}}_R(A\times_S B)$，核的态射及其所有高阶态射都保留。场的对应 $A\xleftarrow{s}W\xrightarrow{t}B$ 配系数 $L$，定义其开放核

$$
K_W=(s,t)_!L .
$$

两条相邻核与单位分别是

$$
K\star_B H=(p_{13})_!(p_{12}^*K\otimes p_{23}^*H),
\qquad \mathbb I_B=(\Delta_B)_!\mathbf1_B.
$$

这里 $\mathbf1_B$ 为系数单位。下标为 $!$ 的推前是左伴随，定义中已经是相干求和。

**高阶切除定理。** 给定 $A\leftarrow W\to B$ 和 $B\leftarrow W'\to C$，在实际拼合场满足下降、两片标签在匹配后以外张量复合的条件下，有

$$
\boxed{K_W\star_B K_{W'}\simeq
(s\pi_1,t'\pi_2)_!
(\pi_1^*L\otimes\pi_2^*L'),\quad
\pi_j:W\times_B^h W'\to W_j .} \tag{II}
$$

其中 $W_1=W,W_2=W'$。对实际几何场叠要求的是与匹配拉回等价，不能只要求轨道集合相同。

**证明。** 在 $A\times B\times C$ 上，两次拉回把核分别变为 $W\times C$ 和 $A\times W'$ 上标签的依赖和。对同底上的 $u:D\to T,v:E\to T$，式 (I) 两次给出

$$
u_!P\otimes v_!Q
\simeq u_!(P\otimes u^*v_!Q)
\simeq (u\pi_D)_!(\pi_D^*P\otimes\pi_E^*Q).
$$

代入后，两个辅助空间在三重积上的拉回正是 $W\times_B^hW'$，再沿 $p_{13}$ 推前即得式 (II)。代入对角对应，就得到左右单位律。所有匹配都在切片内进行，故对任意 $S'\to S$ 基变换相容。

**为什么这是完整的同伦余端。** 对空间和给定外部标记 $a,c$，

$$
(K\star_B H)(a,c)\simeq
\operatorname*{colim}_{b\in B}K(a,b)\otimes H(b,c).
$$

输入端沿路径求逆传输。这是群胚指标上的同伦余端。亦可把切口写成自由谱富集路径范畴，态射对象为 $R[\operatorname{Map}_B(b,b')]$。路径空间上的所有单形都进入这个公式。在任意无穷拓扑斯中，式 (II) 给出内部版本，不将 $B$ 替换成一组选定的全局点。

**相干性证明。** 对一串 $B_0,\ldots,B_m$ 的核，直接在 $\prod_{j=0}^m B_j$ 上张量所有相邻拉回，再一次推往首尾。任一分段复合都由式 (I) 规范地比较到这个多元操作。对任意嵌套分段，拉回方块的粘贴给出同一底变换，左伴随的复合由逆像函子的复合取伴随得到，投影公式由同一幺半结构给出。更具体地，在各自由生成元上每个比较都是对同一串标记的极限锥的识别，带极限锥的表示空间可缩。这个相容性逐个单形成立，因所有多元函子分别保余极限，沿生成元的自由延拓与局部化传给全部核。等价地使用带标签的跨度与满足基变换的系数系统。这样得到对称幺半的核合成，边界、核、核间映射构成 $(\infty,2)$ 层次。仅有同伦范畴上的二元结合律不足以作出这一结论。

### IV　高阶万有迹、读数与旋转

对 $B\xleftarrow{s}W\xrightarrow{t}B$，令 $P=W\times^h_{B\times_S B}B$，$i:P\to W$，$q:P\to S$，$a:B\to S$。由单位对角核给出评价与余评价，两个蛇形恒等式都是式 (II) 的单位律。故在上述核范畴中的迹为

$$
\boxed{
\mathbb U_R(W,L)=a_!\Delta_B^*K_W
\simeq q_!i^*L,\qquad
\operatorname{map}_S(\mathbb U_R,V)
\simeq\operatorname{map}_P(i^*L,q^*V).
} \tag{III}
$$

第一式由对角的同伦基变换给出，第二式为谱丰富伴随。因此所有相干线性读数由同一对象表示，连同指定表示等价的选择空间可缩。取 $V=\mathbf1_S$ 可读出完整的取值谱。内部对偶为 $q_*\underline{\operatorname{Hom}}(i^*L,\mathbf1_P)$，由投影公式与两组伴随推出，无须先取 $H^0$。

在空间模型中，给小的谱富集边界范畴 $\boldsymbol{\mathcal{A}}$ 和其双模 $K$，以 $R$ 为相对底，写

$$
\begin{aligned}
\mathbb{HH}_R(\boldsymbol{\mathcal{A}};K)
&=K\otimes_{\boldsymbol{\mathcal{A}}^e}\boldsymbol{\mathcal{A}}
\simeq |C_\bullet(\boldsymbol{\mathcal{A}};K)|,\\
\operatorname{map}_R(\mathbb{HH}_R(\boldsymbol{\mathcal{A}};K),V)
&\simeq\operatorname{Tot}_{[n]\in\Delta}
\operatorname{map}_R(C_n(\boldsymbol{\mathcal{A}};K),V).
\end{aligned} \tag{IV}
$$

对自由路径范畴，式 (IV) 计算式 (III)。取 $C_n$ 为第二部 §5.3 的富集 bar 对象，张量均在模谱中计算。可用一套对象代表与全部富集 Hom 作模型。若直接把对象组成空间，则按该空间作同伦求和，不能只取连通分支。对一般小的稳定线性范畴，式 (IV) 是 Morita 迹。$R=\mathbb S$ 时是谱意义的 Hochschild 同调，$R=Hk$ 时是相对于 $Hk$ 的 Hochschild 同调，二者不应混为绝对 $\mathrm{THH}$。

**探针操作的全部高阶关系。** 一条缝对应一个单纯方向。$r$ 条缝产生 $(\Delta^{op})^r$ 上的多单纯对象。消去一组缝就是沿忽略这些坐标的投影作左 Kan 延拓。对于任意递增的消缝旗标，合成投影的限制函子具有给定的复合相容性，取左伴随后给出消缝的全部相容同伦。相同限制函子的左伴随连同伴随数据若存在则选择空间可缩。余极限 Fubini 给出最终实现与次序无关。这个论证处理固定图中的切口，角点和多重交叠上的新匹配条件必须进入原始图。

**旋转。** 一般系数双模只保证上述带标记的收缩。对恒等双模有循环 bar 结构，因而给出真正的 $S^1$ 作用。在空间模型中单位对应的闭合场为自由环 $\operatorname{Map}(S^1,B)$，作用来自旋转。若实验还要求消去转动标记，对 $S^1$ 作用对象 $U$ 与平凡作用目标 $V$ 有

$$
\operatorname{map}(U_{hS^1},V)
\simeq\operatorname{map}(U,V)^{hS^1}.
$$

这是等变读数的泛性质。负循环对象使用 $U^{hS^1}$。同伦轨道与同伦不动点的方向不同。若给定一般双模，应另证其循环提升。

### V　为什么高阶关系不会因“先算同调”而漏掉

对映射谱总化，固定低阶读数只是塔 $\operatorname{Tot}_n$ 的一个有限阶段。真正的取值空间来自整塔。设 $Y_n$ 为相应的部分总化谱，则

$$
0\to\lim\nolimits^1_n\pi_{j+1}Y_n
\to\pi_j(\lim_nY_n)
\to\lim_n\pi_jY_n\to0 .
$$

即使每个阶段都知道同伦群，也不能擅自删去左端。对形式参数塔同理。没有收敛条件时以整个极限谱为定义，不能用某张谱序列的第二页代替结果。

同样，对一般的场下降图 $D:I\to\boldsymbol{\mathcal{X}}$，在每个测试对象 $T$ 上由下式保留匹配

$$
\operatorname{Map}_{\boldsymbol{\mathcal{X}}}(T,\lim_I D)
\simeq
\operatorname{Map}_{\mathbf{Fun}(I,\boldsymbol{\mathcal{X}})}
(\operatorname{const}_I T,D).
$$

右端为完整相干锥。若 $I$ 是带高阶单形的有限指标，可沿单形附着计算锥空间，用到面限制之间的同伦拉回。对无限指标，必须保留整个逆极限或证明所用变换与它相容。式 (II)–(IV) 证明的是场的匹配变成带边界参数的卷积与迹，绝未把任意同伦极限变成固定稳定范畴内的普通推出。第二部 §1 解释后一命题为何在无穷范畴中仍然失败。

### VI　高阶规范场的压力测试

取 $A=\mathbb Z/p$，$B=B^2A$。令 $W=*$ 的两个端点都取基点。几何闭合是

$$
P=*\times^h_{B^2 A} *\simeq BA.
$$

只看基本群胚会把 $B^2 A$ 换成点，使闭合丢掉 $BA$。采用谱值路径代数 $D=R[\Omega B]=R[BA]$，乘法来自拼接。两个独立端点标架形成外双模 $D\otimes_R D$，它在包络代数上自由。于是

$$
\mathbb{HH}_R(D;D\otimes_R D)\simeq D\simeq R[BA].
$$

这里可选一个对象，因为 $B$ 连通；保留的是该对象的全部自同伦空间，绝没有将其取 $\pi_0$。

取 $a$ 为 $A$ 的生成元。群环的周期自由分解交替用 $a-1$ 和 $1+a+\cdots+a^{p-1}$，正合性可由前者的核为常系数和、后者的核为增广理想验证。与平凡模张量后，微分交替是 $0$ 与乘 $p$。故

| 系数谱 | $\pi_0$ | $\pi_{2j+1}$，$j\ge0$ | $\pi_{2j}$，$j\ge1$ |
|---|---|---|---|
| $H\mathbb Z$ | $\mathbb Z$ | $\mathbb Z/p$ | $0$ |
| $H\mathbb F_p$ | $\mathbb F_p$ | $\mathbb F_p$ | $\mathbb F_p$ |
| $H\mathbb C$ | $\mathbb C$ | $0$ | $0$ |

模 $p$ 时有无限多个非零同调群。对偶映射谱在每个非正次数也有相应的上同调。复系数使这些扭信息消失，即使所用的模范畴始终是稳定无穷范畴。若取有限同伦型的加权积分，$BA$ 的同伦基数为 $1/p$，这个归一化须由额外的积分规则指定。不能在模 $p$ 系数下除以 $p$。

**与第二部 §7.3 的关系。** 一次匹配发生在 $BA$，下一次切割还可能读取 $\mathbf{Loc}_k(BA)$ 里的各种表示。若过早把 $BA$ 推到点上的一个复模谱，或者把 $B^2 A$ 只换成其复形值局部系统范畴，这些再次切割的能力均可能消失。保持 $\boldsymbol{\mathcal{G}}$ 层直到所有需要的匹配都完成，可以避免这个错误。

## 第二部　从实验生成元到探针范畴及其可证范围

沿一条缝分别观测两片上的场。若先把两片都读成规范不变的数，就可能失去跨缝的相对标架。本文从允许把带荷探针送到边界的实验出发，问哪些探针足以恢复全部匹配，以及为什么闭合后自然出现 Hochschild 链。

| 问题 | 结论 | 位置 |
|---|---|---|
| 任意场叠的同伦极限能否变成线性同伦余极限 | 不能。稳定线性目标有一般性禁阻，圆周上的有限规范场已经能测出失败 | §1 |
| 哪些探针能重构一条缝 | 有限群、无扭转、相干矩阵元可读时，联合表示忠实是充要条件 | §2 |
| 能否构造所需方向的反变函子 | 从导出仿射商叠的可控探针构造模范畴，识别为准凝聚层范畴。对完美叠，有限同伦拉回变为相对张量积 | §3–4 |
| 闭合后能否得到线性万有迹 | 可以。对全部系数和切口普遍成立的充要条件是探针生成整个边界范畴 | §5 |
| 只有中性读数时何时仍能切除 | 对空间的上链，在逐阶有限条件下，有一个幺幂性判据 | §6 |
| 场叠能否唯一选出量子理论 | 不能。同一场叠可以给出四维或一维闭合空间。对已构造的形式量子比较可以逐阶证明等价 | §7–8 |

最短的物理推导见 §1、§2、§5 和 §7。本文接续仓库中的[局域源证明](https://github.com/chah-p7/gravity-cft-reconstruction/blob/6310f48beba54223caaaa36ae5086798ff20fb3f/proofs/01-local.md)和[同伦缝合的路径核模型](https://github.com/chah-p7/gravity-cft-reconstruction/blob/6310f48beba54223caaaa36ae5086798ff20fb3f/notes/homotopy-sewing.md)。这里检验独立给定的一族实验探针，不假设 BV 量子化。

本部取 $k=\mathbb C$，除非专门换域。除明确说明的普通表示、零次商及群代数计算外，本部的所有 dg 模型均在相应的稳定无穷范畴中使用。小写 $\operatorname{map}_k$ 始终是映射谱。上链分次 $C[1]^i=C^{i+1}$。张量、拉回、余端和映射空间取导出意义。$\mathbb U$ 表示万有迹对象，$Z$ 表示选定的物理取值。

### 1　原命题的两个反例

#### 1.1　稳定目标的禁阻

设 $\boldsymbol{\mathcal{X}}$ 有严格初对象 $\varnothing$，$\boldsymbol{\mathcal{D}}$ 稳定。若 $Q:\boldsymbol{\mathcal{X}}^{op}\to\boldsymbol{\mathcal{D}}$ 把每个拉回方块送成推出方块，则 $Q$ 等价于常值函子。

**证明。** 对任意 $B$ 取 $\varnothing\times_B\varnothing\simeq\varnothing$。变换后的方块中三个角是 $Q(\varnothing)$，其中两条箭头为恒等。稳定范畴中推出也是拉回，故 $Q(B)\to Q(\varnothing)$ 为等价，且该映射自然。即使不允许空场，若 $*\to B$ 是一个离散集合的点，则 $*\times_B*=*$，同理得到 $Q(B)\simeq Q(*)$。证毕。

这个论证针对稳定范畴内的普通推出。以边界代数为底的张量积有不同的泛性质。

#### 1.2　真的时空覆盖

取有限群 $G$，令 $\mathfrak F(U)=\operatorname{Map}(U,BG)$ 为平坦规范场群胚。以两个开弧 $U,V$ 覆盖圆周，交集有两个连通分支。于是

$$
\mathfrak F(U)\simeq BG,\quad
\mathfrak F(V)\simeq BG,\quad
\mathfrak F(U\cap V)\simeq BG\times BG .
$$

两个限制经平凡化都是对角。下降给出

$$
BG\times^h_{BG\times BG} BG\simeq [G/G],
$$

右侧按共轭取商。两条交叠弧各有一个换标架，消去一条后，另一条成为绕行一周的 holonomy。

设 $Q_0(X)=C^*(X;k)$。有限群可平均，故局部三项全为 $k$。即便改在交换 dg 代数中作推出，仍有

$$
k\otimes_k^{\mathbf L}k\simeq k,\qquad
Q_0(\mathfrak F(S^1))\simeq k^{\operatorname{Conj}(G)}.
$$

比较只给出常值类函数。取 $S_3$ 得 $1\to3$ 的维数差。再看原猜想的有限不交盘系，每个盘并的标量值都自然等价于 $k$，含空盘的指标范畴可缩，该盘图的线性同伦余极限仍为 $k$。

非平凡信息已经在取每一片的标量读数时丢失。$H^{>0}(BG;\mathbb C)=0$ 与规范场具有高阶结构相容。要保留表示、系数与相干扭转。

### 2　从可操作的实验推出探针完备性

#### 2.1　物理输入

先研究一条没有相位扭转的有限规范缝。两侧各保留一个标架，相对变换是 $g\in G$。下列假设均可在开放切口上表述。

1. **相干读出。** 对带荷探针 $V$ 可以制备向量 $v$、读出协向量 $\ell$，并用参照支路干涉得到复矩阵元。若只有概率且不能比较相位，这项假设不成立。
2. **标架协变。** 连续两次换标架的传输是两次传输的复合，恒等标架传输为恒等，反向传输为伴随。于是传输给出酉表示 $\rho$。射影复合见 §7。
3. **独立复合与控制。** 可并行使用任意有限个探针，允许叠加、反向探针及恒等支路。可在带外部标架的扩展空间作有限矩阵操作，消去标架时作规范平均。
4. **局域匹配。** 在本模型中切口的场数据恰为一个标架同构。独立两片的系数在给定匹配后相乘。若另有边界相互作用，须把它列作独立的切口核。

第三条含有具体的实验能力，不能从幺正性单独推出。下面不另行假设探针生成全部态。

#### 2.2　定理一　忠实性判据

设 $V$ 是全部基本探针的有限直和，$N=\ker\rho$。可读出的匹配函数线性空间恰为

$$
\boxed{A_{\rm read}=\mathrm{Fun}(G/N,k)\ \subseteq\ k^G.} \tag{1}
$$

因此以下条件等价。

- 探针能区分任意两个换标架。
- $\rho$ 忠实。
- 给定两侧局域历史后，探针能生成任意跨缝匹配函数。
- 恒等圆柱闭合后可读出全部类函数。

**证明。** 单探针振幅是 $m_{\ell,v}(g)=\ell(\rho(g)v)$。并行实验把矩阵元相乘，叠加给出加法，恒等支路给出常数。所有函数都经 $G/N$ 分解。反过来，对 $a\ne b\in G/N$，取一个矩阵元 $m_{ab}$ 区分它们，令

$$
p_{ab}(g)=\frac{m_{ab}(g)-m_{ab}(b)}{m_{ab}(a)-m_{ab}(b)} .
$$

则 $\prod_{b\ne a}p_{ab}(g)=\delta_a(g)$。至多 $|G/N|-1$ 个并行因子就足够。固定局域历史后以这些指示函数为基，即可实现任意匹配读数。把两端闭合时作共轭平均，像恰为 $G/N$ 上类函数的拉回。若 $1\ne n\in N$，恒等元的共轭类与 $n$ 的共轭类无法区分，故闭合检测的完备性也反推忠实性。证毕。

#### 2.3　关系是否也完整

设 $\boldsymbol{\mathcal{P}}$ 由探针张量词、有限和与直和因子组成。任意矩阵 $T:V_1\to V_2$ 经群平均成为交织算子，若本来就是交织算子则保持不变。故允许的操作在等变映射上是满的。矩阵系数的张成空间是 $k^{G/N}$，由有限群表示的完全可约性及不同不可约表示矩阵系数的正交性，每个 $G/N$ 的不可约表示都出现在某个张量词中。

因此对忠实探针有

$$
\int^{P\in\boldsymbol{\mathcal{P}}} P^\vee\otimes P
\simeq
\bigoplus_{\lambda\in\widehat G}V_\lambda^\vee\otimes V_\lambda
\xrightarrow{\ \sim\ } k^G .
$$

余端的关系把交织算子从一侧移到另一侧。将每个对象分解为不可约对象的直和，沿投影和包含关系消去非对角块，重数空间按矩阵迹收缩，剩下上式中每个不可约块各一次。最后一箭头是矩阵元映射，由正交性及 $\sum_\lambda(\dim V_\lambda)^2=|G|$ 为同构。这证明没有遗漏额外的线性关系。有限群、特征零的半单性还排除了这里的高阶 Tor，不能照搬到一般导出边界。

#### 2.4　可复核的 $S_3$ 计算

取 $s$ 为符号表示，$V$ 为三维置换表示中坐标和为零的二维子表示。对 $W=s,V$ 分别把 $1,W,\ldots,W^{\otimes m}$ 的所有矩阵元在六个群元素上排成矩阵。闭合时只取各表示的特征标。下表为有理数精确秩。

| 探针 | $m=0$ | $m=1$ | $m=2$ | $m=3$ |
|---|---:|---:|---:|---:|
| 符号表示，开放 | 1 | 2 | 2 | 2 |
| 符号表示，闭合 | 1 | 2 | 2 | 2 |
| 二维标准表示，开放 | 1 | 5 | 6 | 6 |
| 二维标准表示，闭合 | 1 | 2 | 3 | 3 |

手算也能核对。$s^2=1$，而 $V^{\otimes2}\simeq 1\oplus s\oplus V$。按恒等、对换、三循环排序，$\chi_V=(2,0,-1)$，故 $1,\chi_V,\chi_V^2$ 已经张成三维类函数空间。

### 3　从实验操作构造反变函子

#### 3.1　从局域环和一个探针开始

考虑一类比有限群更大的边界场叠

$$
B=[\operatorname{Spec}A/G].
$$

这里 $A$ 是非正上链次数的交换 dg 代数，$G$ 是特征零的线性约化代数群，作用是有理的。选择忠实的有限维代数表示 $V$，要求 $G\hookrightarrow GL(V)$ 为闭嵌入。取 $A$ 为已给出的标架下局部场函数与关系的复形。由一般物理公理不能确定 $A$ 的微分。

假设在标架下可将矩阵操作与 $A$ 中的系数相乘，保留其链级微分和同伦，并只允许等变的端点插入。对两个由 $V,V^\vee$ 构造的张量词 $P,Q$，可操作的矩阵复形为

$$
D_B(P,Q)=(A\otimes P^\vee\otimes Q)^G .
$$

微分来自 $A$，复合为矩阵复合与系数乘法。线性约化性确保取不变量正合。此处对连续代数群用代数表示及其不变量，不对非紧群作有限体积平均。

以这些对象和映射构成小 dg 范畴及其相应的稳定包络模型 $\boldsymbol{\mathcal{P}}_B$。将其闭包扩充到有限和、移位、锥与直和因子。令

$$
\mathfrak Q_{\rm pr}(B)=
\mathbf{Mod}_{\boldsymbol{\mathcal{P}}_B}
=\mathbf{Fun}^{\rm ex}_k(\boldsymbol{\mathcal{P}}_B^{op},\mathbf{Mod}_{k,\infty}).
$$

这里用稳定幂等完备包络后的记法。一个模对每种探针提供响应，并指定对前置任意操作的反变相容性。采用所有此类线性模是自由余完备化的选择。物理上真正可制备的响应可能只占其中一部分。张量词的复合给出对称幺半结构，分别保余极限地延拓。

#### 3.2　定理二　物理探针构造的识别

在上述条件下，有对称幺半等价

$$
\boxed{\mathfrak Q_{\rm pr}(B)\simeq\mathbf{QCoh}(B).} \tag{2}
$$

**证明。** 将探针 $P$ 送到带 $G$ 作用的自由 $A$ 模 $A\otimes P$。两者间的导出 Hom 正是 $D_B(P,Q)$。它们是紧对象，因为 $P$ 有限维，且有理表示取不变量正合并与直和交换。

下面独立检验生成性。坐标环 $k[G]$ 是 $k[GL(V)]$ 的商。后者由矩阵元和逆行列式生成，逆行列式来自 $V^\vee$ 的最高外幂。因此 $V,V^\vee$ 的混合张量词系数张成 $k[G]$。每个有限维不可约有理表示都嵌入右正则表示，可用一个非零线性泛函取矩阵元来验证。其像落在有限多个张量词系数空间之和里，由完全可约性，它必是某个有限张量词直和的直和因子。

若等变 $A$ 模 $E$ 的上同调非零，在某个 $H^i(E)$ 内取非零有限维不可约子表示 $P$。由正合性

$$
H^i\mathbf R\operatorname{Hom}_B(A\otimes P,E)
=\operatorname{Hom}_G(P,H^i E)\ne0 .
$$

所以这些探针检测零对象。由紧生成的 Morita 论证，受限 Yoneda 的左伴随把模 $M$ 送到 $\int^{P}M(P)\otimes (A\otimes P)$。单位在可表模上是余 Yoneda 等价，紧性使右伴随保余极限，故单位处处为等价。余单位由检测性也是等价。两侧张量都由生成元上的张量和分别保余极限确定。证毕。

**反变性。** 沿 $u:B'\to B$ 将探针背景限制到 $B'$，得到 $u^*$。对严格等变的仿射图，这就是变换表示并沿 $A\to A'$ 扩标。式 (2) 使该定义可与换图相容，且与忠实生成表示的选择无关。对一般完美叠，以下直接用 $\mathfrak Q(B)=\mathbf{QCoh}(B)$，其实际可用探针是否生成仍要另证。

**物理层次。** 式 (2) 给出携带所有线性探针响应的运动学范畴。作用量、反常、极化、实结构和真空尚未选定。要得到具体量子动力学，还要指定每块上的传播核与相干的组合规则。§7 给出不能省去这些数据的例子。

### 4　哪种同伦下降会变成余下降

#### 4.1　完美叠的有限下降

采用 Ben-Zvi–Francis–Nadler（BFN）的完美叠条件，即对角仿射，且准凝聚层范畴由完美复形紧生成、紧对象正是完美对象。令

$$
\mathfrak Q:(\mathbf{PerfStk}_k)^{op}
\longrightarrow \mathbf{CAlg}(\mathbf{Pr}^L_k),
\qquad X\longmapsto\mathbf{QCoh}(X).
$$

目标中的对象是可呈示的对称幺半稳定 $k$-线性范畴，张量分别保余极限。箭头是保余极限的对称幺半函子。这里一条缝的推出由相对张量积计算。

**定理三。** 对完美叠图 $X\xrightarrow f B\xleftarrow gY$，

$$
\boxed{
\mathfrak Q(X)\otimes_{\mathfrak Q(B)}\mathfrak Q(Y)
\xrightarrow{\ \sim\ }
\mathfrak Q(X\times_B^{h}Y).
} \tag{3}
$$

在可分解为有限次拉回和有限乘积的图上，所有中间叠均完美时，有

$$
\mathfrak Q\!\left(\operatorname*{holim}_i X_i\right)
\simeq
\operatorname*{hocolim}_{i^{op}}^{\mathbf{CAlg}(\mathbf{Pr}^L_k)}
\mathfrak Q(X_i).
$$

**证明。** 原始比较把一对响应 $(E,F)$ 送往 $\pi_X^*E\otimes\pi_Y^*F$。纤维积的匹配同伦使该操作对 $\mathbf{QCoh}(B)$ 平衡。仿射情形为

$$
\mathbf{Mod}_A\otimes_{\mathbf{Mod}_C}\mathbf{Mod}_{A'}
\simeq\mathbf{Mod}_{A\otimes_C^{\mathbf L}A'} .
$$

这来自双线性函子的泛性质，两个相容的代数作用等价于张量积代数的作用。完美叠情形应用 [BFN 定理 4.7](https://arxiv.org/pdf/0805.0157)，它断言上述外张量比较为等价。比较保持幺半结构，故给出目标中的推出。有限乘积由底为点的特例得到。有限偏序图可在极小元 $i$ 处切开，以其严格上集的极限为匹配对象，将 $X_i$ 和剩余子图的极限拉回，归纳即得。比较由同一个外张量操作产生，重括号及换序相容。证毕。

特别地，若时空覆盖的非空有限交形成的有限下降图计算场叠，且上述条件成立，式 (3) 就把这套场下降转成相应的范畴值余下降。无穷覆盖和超覆盖须另证连续性。

#### 4.2　真实几何出处与唯一性

一个独立检验的例子为 $\mathfrak F(M)=\operatorname{Map}(M,T)$，其中 $M$ 取有限单纯集的同伦型，$T$ 为完美叠。时空按同伦推出粘合，映到 $T$ 自动变为同伦拉回。由 [BFN 推论 4.12](https://arxiv.org/pdf/0805.0157)，

$$
\mathfrak Q(\mathfrak F(M))
\simeq M\otimes\mathbf{QCoh}(T).
$$

右侧在对称幺半范畴的目标中取空间张量。可按单形附着逐次应用式 (3)。固定点值和标记后，在有限同伦型上，要求同伦不变、空集取初对象、保同伦推出，则这种延拓唯一到可缩选择。具体地，逐点包含给出从点值的 $M$ 参数余极限到延拓值的自然比较。它在可缩单形上是等价，再对每次有限附着归纳。

此处唯一性针对底层范畴值函子，未固定所有配边映射。一般时空场方程需要另证相应的下降。若要求从完整有限不交盘系重构任意流形，还要有合适的局域性和穷尽连续性，不能仅用上述有限单形归纳。

#### 4.3　相互作用需要放在哪里

对于区域的场限制 $B_0\xleftarrow{s}W\xrightarrow{t}B_1$，把从局部作用或实验得到的系数记为 $L\in\mathbf{QCoh}(W)$。以它定义

$$
\Phi_{W,L}(E)=t_*(L\otimes s^*E).
$$

对第二段 $B_1\xleftarrow{u}W'\xrightarrow{v}B_2$，假设拼合的系数是 $\pi_1^*L\otimes\pi_2^*L'$，这表达给定匹配后独立的局域振幅相乘。若有相反的边界扭线，还要指定相消同构。由 [BFN 命题 3.10、推论 3.23](https://arxiv.org/pdf/0805.0157) 的基变换及投影公式，

$$
\Phi_{W',L'}\Phi_{W,L}
\simeq
\Phi_{W\times^h_{B_1}W',\,\pi_1^*L\otimes\pi_2^*L'} .
$$

这把几何匹配变成传播核复合。这里的 $t_*$ 是准凝聚层推前，不自动给出幺正时间演化或有支撑的振荡积分。形式上的反变拉回与具有两个边界的动力学函子有不同的类型。

### 5　万有迹的充要判据

这一节从实际能插入的探针出发。只知道范畴值式 (3)，并不能把两侧分别取全局函数后直接张量。

#### 5.1　切口的分辨率

令 $B$ 为完美边界场叠，$\boldsymbol{\mathcal{P}}\subseteq\mathbf{Perf}(B)$ 是小的全 $k$-线性探针子范畴。这里的“全”要求所用探针之间的全部导出映射均被保留。记对角为 $\Delta:B\to B\times B$。构造一个自然态射

$$
D_{\boldsymbol{\mathcal{P}}}=\int^{P\in\boldsymbol{\mathcal{P}}}P^\vee\boxtimes P
\xrightarrow{\epsilon}\Delta_*\mathcal O_B .
\tag{4}
$$

每一项在对角上的求值 $P^\vee\otimes P\to\mathcal O_B$ 给出这条箭头。直观上，左边是所有允许的探针往返一次，右边是原样传递所有边界态。定义误差对象

$$
D_{\rm miss}=\operatorname{cofib}(\epsilon).
$$

**定理四。** 以下三条等价。

1. 对任意 $E\in\mathbf{QCoh}(B)$，若每个 $\mathbf R\operatorname{Hom}_B(P,E)$ 都无上同调，则 $E=0$。
2. $\epsilon$ 为等价。
3. 对每个两端限制 $c=(s,t):W\to B\times B$，$W$ 完美，及任意系数 $L\in\mathbf{QCoh}(W)$，式 (5) 的闭合比较为等价。

**第一与第二条的证明。** 用核 $D$ 作用于 $E$，约定为 $E\mapsto p_{2*}(p_1^*E\otimes D)$。$D_{\boldsymbol{\mathcal{P}}}$ 对应的函子和到恒等函子的比较是

$$
T_{\boldsymbol{\mathcal{P}}}(E)=
\int^{P\in\boldsymbol{\mathcal{P}}}\mathbf R\operatorname{Hom}_B(P,E)\otimes P
\longrightarrow E .
$$

对任一 $Q\in\boldsymbol{\mathcal{P}}$，由紧性和稳定性，映入的源 $Q$ 可与上述余端交换。余 Yoneda 得

$$
\mathbf R\operatorname{Hom}_B(Q,T_{\boldsymbol{\mathcal{P}}}E)
\simeq
\int^{P}
\mathbf R\operatorname{Hom}_B(P,E)\otimes
\mathbf R\operatorname{Hom}_B(Q,P)
\simeq\mathbf R\operatorname{Hom}_B(Q,E).
$$

若第一条成立，比较的锥被所有探针判零，故比较为等价。由 BFN 推论 4.10 的核与连续函子等价，核的态射 $\epsilon$ 本身为等价。反过来，若第二条成立，$T_{\boldsymbol{\mathcal{P}}}E\simeq E$，而第一条中的任一不可见对象都使余端为零，故该对象为零。

在 §2–3 中，检测性由矩阵元和表示论独立证明。对任意边界直接声明第一条是一项附加假设。这个区别决定了论证是否循环。

#### 5.2　从几何闭合计算代数迹

给定上一节的 $W,L$。物理上先把两端的场连同一个匹配同构一起保留，故几何闭合为

$$
W_{\rm cl}=W\times^h_{B\times B}B,\qquad i:W_{\rm cl}\to W.
$$

独立地，开放探针测得的双模是

$$
K_W(P,Q)=
\mathbf R\Gamma(W,L\otimes s^*P^\vee\otimes t^*Q).
$$

令 $\mathbb U_{\boldsymbol{\mathcal{P}}}(W,L)$ 为其 Hochschild 链。由余端换序、基变换与投影公式得

$$
\begin{aligned}
\mathbb U_{\boldsymbol{\mathcal{P}}}(W,L)
&=\mathbb{HH}_k(\boldsymbol{\mathcal{P}};K_W)
=\int^{P\in\boldsymbol{\mathcal{P}}}K_W(P,P)\\
&\simeq \mathbf R\Gamma(W,L\otimes c^*D_{\boldsymbol{\mathcal{P}}})\\
&\longrightarrow \mathbf R\Gamma(W,L\otimes c^*\Delta_*\mathcal O_B)\\
&\simeq \mathbf R\Gamma(W_{\rm cl},i^*L).
\end{aligned}
\tag{5}
$$

这里 $\mathbf R\Gamma(W,-)$ 保余极限由完美性保证。中间箭头就是应用 $L\otimes c^*(-)$ 和全局截面到式 (4)。因此第二条推出第三条。若第三条普遍成立，取 $W=B\times B$ 和 $c=\mathrm{id}$，令 $L$ 遍历所有完美对象的对偶，则 $\mathbf R\Gamma(B\times B,L\otimes D_{\rm miss})=0$。完美对象紧生成，所以 $D_{\rm miss}=0$。定理四证毕。

更精确地，**某一次实验遗漏的信息**恰为

$$
\boxed{
\operatorname{cofib}\big(\mathbb U_{\boldsymbol{\mathcal{P}}}(W,L)\to
\mathbf R\Gamma(W_{\rm cl},i^*L)\big)
\simeq
\mathbf R\Gamma(W,L\otimes c^*D_{\rm miss}).
} \tag{6}
$$

个别振幅碰巧一致不能推出探针完备。只有配合足够多的测试核，才能反推 $D_{\rm miss}=0$。

#### 5.3　泛性质、切除性和唯一性

**泛性质。** 一种相干线性读数对每种端点标记 $P$ 给出 $K_W(P,P)\to V$，对每条探针间操作给出跨切口移动该操作的同伦，并对任意有限串操作给出相容的高阶同伦。明确写成长度 $n$ 的实验复形

$$
C_n=\bigoplus_{P_0,\ldots,P_n}
K_W(P_n,P_0)\otimes
\boldsymbol{\mathcal{P}}(P_0,P_1)\otimes\cdots\otimes\boldsymbol{\mathcal{P}}(P_{n-1},P_n).
$$

面映射是复合和双模作用，退化是插入恒等操作。总化记录的不只是零次 Ward 方程。由 $|C_\bullet|=\mathbb U_{\boldsymbol{\mathcal{P}}}$ 及实现到映射空间的伴随，当定理四成立时

$$
\boxed{
\operatorname{map}_k(\mathbf R\Gamma(W_{\rm cl},i^*L),V)
\simeq
\operatorname{Tot}_{[n]\in\Delta}\operatorname{map}_k(C_n,V).
} \tag{7}
$$

右边只使用开放实验数据。左边由几何闭合独立计算。二者由式 (4)–(5) 比较。一般带系数的 Hochschild 链没有自动的完整圆周作用，保留该结构还需要相应的循环数据。

**切除性。** 若有两片 $X\xrightarrow f B\xleftarrow gY$，系数分别为 $L_X,L_Y$，把式 (5) 应用于 $W=X\times Y$、$c=f\times g$、$L=L_X\boxtimes L_Y$，即得

$$
\boxed{
\begin{aligned}
&\mathbf R\Gamma(X\times^h_B Y,\pi_X^*L_X\otimes\pi_Y^*L_Y)\\
&\quad\simeq
\int^{P\in\boldsymbol{\mathcal{P}}}
\mathbf R\Gamma(X,L_X\otimes f^*P^\vee)
\otimes
\mathbf R\Gamma(Y,L_Y\otimes g^*P).
\end{aligned}} \tag{8}
$$

右边是两片的响应模在探针范畴上的导出平衡张量积。对多条不相交的缝在各因子使用式 (4)。余端 Fubini 定理和对角求值的自然性给出分批缝合的相容同伦。角点若有独立的匹配条件，必须纳入下降图，不能仅将普通双边切口公式逐条套用。

**唯一性。** 固定所有开放实验数据和读数概念，式 (7) 由 Yoneda 唯一决定带表示同构的 $\mathbb U$，选择空间可缩。对满足检测性的不同探针生成系，式 (5) 都给出到同一几何对象的自然等价。此结论不选择 $Z:\mathbb U\to k$。对于固定投影约束、只允许少量测试核的实验集，第三条到第二条的逆推也不一定成立。

#### 5.4　回到圆周

对 $W=B=BG$，$s=t=\mathrm{id}$，$L=\mathcal O_B$，取忠实生成的探针。此时

$$
\begin{aligned}
\mathbb{HH}_k(\mathbf{Perf}(BG))
&\simeq\mathbf R\Gamma([G/G],\mathcal O)
\simeq k^{\operatorname{Conj}(G)},\\
\mathbf{QCoh}(BG)\otimes_{\mathbf{QCoh}(BG\times BG)}
\mathbf{QCoh}(BG)
&\simeq\mathbf{QCoh}([G/G]).
\end{aligned}
$$

第一行是复形，第二行是范畴。第二行的对象还能记录每个共轭扇区的中心化子表示。以 $G=S_3$ 为例，第一行维数为 $3$，第二行的有限维表示心有 $3+2+3=8$ 个简单对象。上一轮环面的八态来自对环方向再闭合一次，不要把它与圆周的一次闭合混为一谈。

若只用符号表示及其张量闭包，第一行左侧的像只有由常数与符号张成的二维空间。式 (6) 在这一实验上恰好留下一个一维余核。这比单纯列出不等价更精确。

#### 5.5　导出方向的最小测试

取 $B=\operatorname{Spec}k[x]$，两片均为原点，$L_X=L_Y=k$。自由秩一模已是紧生成元，故只需一个探针及其全部局部算子 $k[x]$。式 (8) 成为

$$
k\otimes^{\mathbf L}_{k[x]}k
\simeq [k\xrightarrow{0}k]\simeq k[1]\oplus k.
$$

这是用 $k[x]\xrightarrow{x}k[x]$ 分解一次后直接得到的，次数为 $-1,0$。普通集合交只能得到一个点。这里额外的 $H^{-1}$ 是匹配方程的导出自交，不应一概称为规范群上同调。

### 6　只有中性标量读数时的判据

这一节把场当作空间或无穷群胚，使用奇异上链 $C^*$。对代数叠，这个操作通常不同于取准凝聚函数。二者不能无条件交换。

**定理五。** 设 $f:X\to B$ 为任意空间映射，$\pi_0B$ 有限，对域 $k$，每个同伦纤维 $X_b$ 的 $H^j(X_b;k)$ 逐阶有限维。以下三条等价。

1. 对所有 $Y\to B$，乘法与拉回产生的映射
   $$
   C^*(X;k)\otimes^{\mathbf L}_{C^*(B;k)}C^*(Y;k)
   \longrightarrow C^*(X\times_B^hY;k)
   $$
   是等价。
2. 在每个连通分支只取一个点 $Y=*\to B$ 检验，上式均为等价。
3. 每个 $H^j(X_b;k)$ 作为 $\pi_1(B,b)$ 表示都有共同的不变有限过滤，其各分次的群作用平凡。

**证明。** 第三条推出第一条由 [Lurie，DAG XIII，推论 1.1.10](https://www.math.ias.edu/~lurie/papers/DAG-XIII.pdf) 应用于纤维化替换。第一条显然蕴含第二条。下面证明反向。

令 $A=C^*(B;k)$，$E=f_*k_X$ 为 $B$ 上的局部系统，其在 $b$ 处的值为 $C^*(X_b;k)$。常值单位 $k_B$ 有自然 $A$ 作用，故有余单位

$$
k_B\otimes_A^{\mathbf L}\Gamma(B,E)\longrightarrow E .
$$

取纤维即第二条的比较映射。局部系统的等价逐分支可测，所以第二条推出该余单位为等价。任意 $A$ 模均为完美模的过滤余极限，完美模由 $A$ 经有限锥、移位和直和因子生成。因此左端是由 $k_B$ 有限构造出来的局部系统的过滤余极限。

有限构造出的每项都有有界、有限维、逐阶幺幂的上同调表示。这类表示对核、商、扩张和直和因子封闭。固定 $j$，过滤余极限逐点与上同调交换。选有限维目标 $H^j(E_b)$ 的一组基，并在同一有限阶段提升它们。该阶段的表示就满射到目标，所以目标也幺幂。证毕。

**物理解释。** 在有限维酉表示中，不变过滤可以正交分裂，幺幂性遂等价于平凡作用。只要固定边界以后，某片的纤维上同调具有非平凡酉荷，中性标量张量公式就无法对所有另一片成立。一个点探针足以暴露失败。§5 的带荷探针正好补回这些渠道。

以 $*\to BG\leftarrow *$ 为例，几何匹配是离散集合 $G$。特征零有限群的中性标量计算给 $k$，实际为 $k^G$。边界群作用为正则表示。若改在特征 $p$ 下，有限 $p$ 群的表示具有平凡分次的过滤，上链可恢复这些匹配。故连系数选择都可能改变同一个场空间的下降结论。

### 7　量子相位为什么无法由裸场叠恢复

#### 7.1　有相同场叠和不同闭合维数的模型

取 $G=\mathbb Z_2\times\mathbb Z_2$，记 $g=(a,b),h=(c,d)$。令相邻开放区段的合成规则为

$$
u_g u_h=\alpha(g,h)u_{g+h},\qquad
\alpha(g,h)=(-1)^{bc}.
$$

这个相位是归一化二余循环，因为指数是双线性的，结合律两边都有相同的三个交叉项。其模为一，对应带相位的酉复合。记 $X=u_{(1,0)},Z=u_{(0,1)}$，有 $X^2=Z^2=1$，$XZ=-ZX$。可分别取交换两个坐标的矩阵与 $\operatorname{diag}(1,-1)$。四个 $1,X,Z,XZ$ 线性无关，恰好张成 $M_2(k)$。

于是同一有限群及其平坦场叠有两种不同的闭合结果。

| 合成相位 | 开放代数 | $HH_0$ 维数 |
|---|---|---:|
| $1$ | $k[G]\simeq k^4$ | 4 |
| $(-1)^{bc}$ | $k_\alpha[G]\simeq M_2(k)$ | 1 |

两者都是有限维半单 $*$ 代数，都可取单位元系数作为正忠实迹，即 $\tau(a^*a)=\sum_g|a_g|^2$。因而线性、结合律、反射正型和单位归一化不能在两者间作出选择。这里允许的是射影标架作用或带反向边界相消的相位。若明确规定端点只能有严格普通表示，已额外固定了这部分物理数据。

这个差别也能直接从闭合历史读出。第 $g$ 个扇区在 $h$ 换标架下获得相位

$$
\chi_g(h)=\alpha(h,g)/\alpha(g,h)=(-1)^{da-bc}.
$$

每个 $g\ne0$ 都存在 $h$ 使相位为 $-1$，故取不变量后只剩恒等扇区。代数侧矩阵迹与几何侧扭线的计算一致。仅将 $C^*(BG;k)$ 换成未扭曲 $\mathbf{QCoh}(BG)$ 还不能凭空选出 $\alpha$。对带扭转的探针，需要相容的射影表示、扭曲层或带合成相位的核。

#### 7.2　固定相位后，从规范平均推导量子缝合

上一例的相位可以从干涉实验输入。设每个带标架的匹配 $g$ 恰有一条复振幅线。选单位标架 $u_g$，使 $u_1$ 为单位。假设两段匹配的复合保范数、移动括号不改变实验结果。则

$$
u_g u_h=\alpha(g,h)u_{gh},\qquad
\alpha(g,h)\alpha(gh,j)=\alpha(h,j)\alpha(g,hj).
$$

第一式由振幅线是一维及合成保范数推出，第二式由三段复合推出。改换线的单位基向量 $u_g\mapsto\beta(g)u_g$ 使相位乘一个余边界。故固定群标记、只允许逐线改标架时，合成数据的剩余选择正由 $H^2(G;U(1))$ 分类。记得到的代数为 $A=k_\alpha[G]$，取 $u_g^*=u_g^{-1}$。一般 $u_g^{-1}$ 会与 $u_{g^{-1}}$ 差一个相位。

**定理六。** 设两片边界为有限维酉右 $A$ 模 $N$ 与左 $A$ 模 $M$，物理上在最后一条缝消除相对标架。由等权规范平均得到的匹配空间自然等于 $N\otimes_A^{\mathbf L}M$。若是一片的两端闭合，令 $K$ 为相应的 $A$ 双模，则平均后空间自然等于 $\mathbb{HH}_k(A;K)$。

**证明。** 作用 $T_g(n\otimes m)=nu_g^{-1}\otimes u_gm$ 满足 $T_gT_h=T_{gh}$，因为相位互消。若要求换标架不影响结果且对已经不变的输入保持原值，则消去标架的正交投影为

$$
P=\frac1{|G|}\sum_{g\in G} T_g.
$$

事实上任何以不变子空间为值、在该子空间恒等且满足 $P'T_g=P'$ 的线性映射都有 $P'=P'P=P$。计算

$$
\ker P=\sum_g\operatorname{im}(T_g-1)
=\operatorname{span}\{nu_g\otimes m-n\otimes u_gm\}.
$$

第一步用 $1-P$ 是各 $1-T_g$ 的平均，第二步替换 $n$ 为 $nu_g$。这恰好给出平衡张量积。自闭合时用 $T_g(z)=u_g z u_g^{-1}$，同样得到 $\ker P=\operatorname{span}\{az-za\}$。商即 $HH_0(A;K)$。

最后，任一有限维射影表示中，取一个到子表示的任意线性投影，再按共轭平均，就给出模投影。这是扭曲群代数的 Maschke 论证。因 $k=\mathbb C$，$A$ 以及 $A^e$ 都半单，故更高平衡 Tor 和 Hochschild 同调消失，普通商给出的比较也是导出等价。多条独立缝的左右行动相互交换，平均次序相容，重复切割的一致性由二余循环方程保证。证毕。

这一步从物理消除标架的规则推出了具体量子切除。它没有预先要求平衡张量积。若需问开放探针是否足够，可取一个非零 $\alpha$-射影探针 $W$，再允许与 §2 的忠实普通探针张量。对任一不可约 $\alpha$-射影表示 $U$，$W^\vee\otimes U$ 为普通表示，故可从普通探针生成。$U$ 由余求值嵌入 $W\otimes W^\vee\otimes U$，再由除以 $\dim W$ 的求值分裂出来。这样只要能进行相应的交织操作和直和因子分离，就能检测所有同扭转扇区。

**即使排除射影标架，取值仍有自由度。** 对点场叠，令二维定向拓扑场论的圆周 Frobenius 代数为 $\mathbb C$，乘法与单位固定，余单位为 $\varepsilon(1)=t>0$。配对非退化且反射型为 $t|z|^2$。乘法的伴随将 $1$ 送到 $t^{-1}(1\otimes1)$，故闭亏格 $g$ 的曲面取值为 $t^{1-g}$。不同 $t$ 保持同一底层代数，改变球面归一化。它说明即使固定了底层万有对象，标量取值还需要独立归一化条件。

#### 7.3　更高的规范对称性会要求更高的探针

设 $A$ 为非平凡有限阿贝尔群，取拓扑场边界 $B=B^2A$。考察模谱值局部系统 $\mathbf{Loc}_k$。在连通空间 $S$ 上，取基点纤维可把局部系统识别为 $C_*(\Omega S;k)$ 的模，因为回路给出全部相干传输。此处 $\Omega B=BA$，复系数下 $C_*(BA;k)\to k$ 为拟同构。故 $\mathbf{Loc}_k(B)\to\mathbf{Mod}_{k,\infty}$ 的取纤维函子为等价，而

$$
*\times^h_{B^2 A} *\simeq BA,\qquad
\mathbf{Loc}_k(BA)\simeq\mathbf{LMod}_{k[A],\infty} .
$$

从两侧点的模谱值局部系统在 $\mathbf{Loc}_k(B)$ 上张量，只得到 $\mathbf{Mod}_{k,\infty}$。右边的标准心却有 $|A|$ 个简单表示。缺失的二级传输无法靠增加同类型探针数目修复。这是对空间上 $\mathbf{Loc}_k$ 的检验，不与完美代数叠的式 (3) 冲突。它提示高阶规范荷可能需要范畴值探针或更高扭转数据。

### 8　量子变形、连续极限与猜想 A 的状态

#### 8.1　整阶量子提升引理

设 $R=k[[\hbar]]$。假设已经从量子实验给出带微分的开放操作、相容的双模以及一个独立构造的闭合复形 $F_\hbar$。由移动切口的相干 Ward 同伦，取得实际的比较

$$
\eta_\hbar:
\widehat{\mathbb{HH}}_R(\boldsymbol{\mathcal{P}}_\hbar;K_\hbar)
\longrightarrow F_\hbar .
$$

采用导出完成，要求两端导出完备，导出模 $\hbar$ 约化确实给出式 (5)。若经典探针满足定理四，则 $\eta_\hbar$ 为等价。式 (8) 的量子比较也有同样结论。

**证明。** 令 $N=\operatorname{cofib}(\eta_\hbar)$。导出完备对象对有限锥封闭，且 $N\otimes_R^{\mathbf L}k=0$。用 $R/(\hbar^m)$ 的有限幂过滤，其分次均为 $k$，逐层取三角得 $N\otimes_R^{\mathbf L}R/(\hbar^m)=0$。取导出逆极限得 $N=0$。证毕。

这个结论允许 $\hbar$-挠元。它只把“比较一旦构造出来，是否为等价”化到经典层次。若量子移动切口存在反常，$\eta_\hbar$ 自身可能无法构造。任给一个经典同构并不能跨过这个障碍。

#### 8.2　无穷图还缺什么

有限下降不保证连续极限。取 $X_n=\{0,1\}^n$，转移为忘掉最后一位。$\operatorname{colim}_n k^{X_n}$ 中每个函数只依赖有限多个坐标。若对 $\lim X_n$ 允许所有集合函数，则全零序列的指示函数无法由此得到。若只允许连续到离散域的读数，紧性又迫使每个读数经过某个有限阶段。故必须指定观察拓扑、能量界以及完成方式。本例在集合函数范畴内陈述，不是对仿射概形反极限公式的反例。

#### 8.3　已经证明的版本

在有完整场下降的有限切割中，设场值为完美叠，边界探针是全的紧生成族，系数在保留所有边界信息后相乘，且取值相干地允许移动切口。则由式 (3) 得到范畴值余下降，由式 (5)–(8) 得到线性万有迹、两侧切除与固定输入后的唯一性。对有限规范群和线性约化群的导出仿射商，§2–3 给出了从实验控制推出生成性的独立证明。任何实际构造出来并满足 §8.1 约化条件的形式量子比较也为等价。

无条件的强化猜想 A 为假。若将其改写成探针完备后的物理重构命题，尚有三项工作需要真实模型提供。

- 从局域动力学证明带边界场及系数的下降，特别是角点、反常相消和无穷覆盖。
- 从物理可控性证明相应层级的探针及其操作能够检测全部边界对象。式 (6) 提供了诊断缺口的方法。
- 从实际实验构造量子切口同伦与标量取值，并验证正性、谱条件和规范独立性。BV 比较可用来检验这些条件。

固定可表示读数函子的唯一性、固定点值后有限同伦型上的延拓唯一性、物理理论本身的唯一性是三个不同命题。前两个有上述证明，最后一个被 §7.1 的例子排除。

### 第二部的参考文献与证明依赖

- [Ben-Zvi、Francis、Nadler，Integral Transforms and Drinfeld Centers in Derived Algebraic Geometry](https://arxiv.org/abs/0805.0157)，命题 3.10、推论 3.23、命题 3.24、定理 4.7、推论 4.10、4.12。为 §3–5 的几何输入。
- [Ben-Zvi、Nadler，Nonlinear Traces](https://arxiv.org/abs/1305.7175)，命题 4.1，几何对应的闭合与导出不动点。
- [Hoyois、Scherotzke、Sibilla，Higher traces, noncommutative motives, and the categorified Chern character](https://arxiv.org/abs/1511.03589)，命题 4.24，带系数范畴迹的 bar 计算。
- [Lurie，Derived Algebraic Geometry XIII](https://www.math.ias.edu/~lurie/papers/DAG-XIII.pdf)，推论 1.1.10，§6 中的充分性。
- [Freed、Quinn，Chern-Simons Theory with Finite Gauge Group](https://arxiv.org/abs/hep-th/9111004) 与 [Willerton，The twisted Drinfeld double of a finite group via gerbes and finite groupoids](https://arxiv.org/abs/math/0503266)，有限规范场和相位扭转的背景。§7.1 使用二维的二余循环直接计算，与三维的三余循环例子有别。

本文将标准定理、在指定假设下的推论及反例分开陈述，不作首创性主张。

## 第三部　物理公理在量子化范畴中的含义

### VII　先问一条公理约束哪个对象

令 $\boldsymbol{\mathcal{V}}$ 是对称幺半、可呈示、稳定的无穷范畴，张量分别保余极限。例如 $H\mathbb C$-模谱。物理理论至少可能有以下四种数据。

- **局域可观测量** $U\mapsto\mathscr A(U)\in\mathbf{Alg}_{E_1}(\boldsymbol{\mathcal{V}})$，乘法编码带次序的插入。
- **边界与传播** $\Sigma\mapsto\boldsymbol{\mathcal{C}}_\Sigma$，$W\mapsto K_W$，在核或模的 $(\infty,2)$-范畴中赋值。若有更高余维缺陷，需要相应的更高态射数据。
- **万有闭合** $\mathbb U(M)$，由实际可实施的切口理论和匹配决定。
- **物理实现** $Z_M:\mathbb U(M)\to\mathbf1$，以及共轭、反射、状态、拓扑和正性条件。要谈能量与范数，须给出通往物理 Hilbert 空间或算符代数的实现。

这四种数据间的比较必须构造。一个具有对偶和范畴迹的对象并不自动带有 Lorentz 因果性。一个满足时间片的可观测量网也不自动指定闭流形上的积分。

### VIII　把公理写成可检验的范畴条件

| 物理公理 | 在量子化目标中的表达 | 实际应检验什么 |
|---|---|---|
| 时空协变 | 从带几何结构的时空及其允许嵌入给出相干函子 | 复合、恒等、背景同构及所有高阶相容性 |
| 局域包含 | 局部嵌入所诱导的算符映射在指定物理部分忠实 | 例如在 $H^0$ 或所有指定同调群上单射，或在物理表示中忠实 |
| 因果独立 | 类空分离插入的两个乘法次序有指定交换同伦，且多重插入相干 | 高阶交换关系能否同时填充，分次交换是否采用正确对称规则 |
| 独立系统复合 | 不交并对应幺半张量；共享规范边界时使用带参数的匹配 | 物理上独立的输入与实际共享的背景分别是什么 |
| 时间片公理 | 每个 Cauchy 嵌入的像都是等价 | 比较的余纤维在所有次数消失，不能只验零次 |
| 切除与下降 | 适当的相对张量、余端或带标记覆盖的实现比较为等价 | 对角核是否由可用探针生成，是否需要完成 |
| 规范对称 | 沿场的整个无穷群胚相干传输，存在扭转时保留扭线或更高扭转 | 对称性是否严格、射影或只能相对于一个反常理论存在 |
| 幺正性 | 在具有适当 dagger 和正型实现的目标中，反向可逆传播实现为酉算符 | 伴随能否实现反演，态范数是否保留 |
| 反射正性 | 在反射可拼接的制备上，取值产生半正定 Gram 矩阵 | 所有有限制备族的矩阵正性及零向量商 |
| 谱条件 | 在物理 Hilbert 实现中，时间或时空平移表示的生成元满足所需谱约束 | 强连续性、自伴性、正能量，或联合谱位于闭未来锥 |

以下四项给出具体的数学区别。

**1．同位素性与时间片不能混同。** 若 $f:E\to F$ 是稳定无穷范畴中的单态，按高阶范畴的单态定义，其对角 $E\to E\times_F E$ 为等价。但 $E\times_F E\simeq E\oplus\operatorname{fib}(f)$，所以 $f$ 已为等价。直接要求所有区域包含都是这种单态，会把所有局部扩张都变成等价。若意在表达局域代数的单射，可指定 $t$ 结构，在物理次数上要求单射。对于 Cauchy 嵌入才要求所选理论中的等价。

记 $\boldsymbol{\mathcal{L}}$ 为允许的时空范畴，$W$ 为 Cauchy 嵌入。对底层协变函子，时间片条件严格等价于通过 $\boldsymbol{\mathcal{L}}[W^{-1}]$ 分解，因为这是无穷范畴局部化的泛性质。若同时要求因果正交操作，须对带该操作的结构作相容局部化。这不会迫使真实时间演化为恒等。在固定时空中，不同 Cauchy 识别的复合仍能给出非平凡的自同构。

**2．局域因果性比一条交换同伦强。** 对类空分离的 $i:U\to M$、$j:V\to M$ 要有

$$
\mu_M(\mathscr A(i)\otimes\mathscr A(j))
\simeq
\mu_M(\mathscr A(j)\otimes\mathscr A(i))\circ\beta ,
$$

其中 $\beta$ 是交换两个输入的对称约束。对三个及更多输入，所有合法交换序列及其相互比较都要相容。一种精确定义是选取局域时空的正交彩色操作子，用其同伦相干版本的代数编码全部允许操作。对有时间先后关系的输入仍保留次序，不要求整个局域代数交换。相关框架见 [Brunetti–Fredenhagen–Verch](https://arxiv.org/abs/math-ph/0112041)、[Benini–Schenkel–Woike](https://arxiv.org/abs/1709.08657) 和[同伦时间片研究](https://arxiv.org/abs/2208.04344)。

**3．切口可对偶与物理幺正性不同。** 一条可逆传播 $K$ 即使有逆，也要在物理实现中验证 $U(K^{-1})=U(K)^\dagger$。一般配边只需满足相应的反射伴随关系，不能要求产生与湮灭配边全都可逆。欧氏正宽圆柱常产生 $e^{-tH}$，对 $H\ge0$ 是压缩半群，不要求它为酉算符。

给定正半空间制备 $P_i$，令

$$
G_{ij}=Z(\overline P_i\cup_\Sigma P_j).
$$

反射正性要求 $\sum_{ij}\bar c_iG_{ij}c_j\ge0$ 对所有有限族成立。商去零范数向量再完成才得到相应的物理 Hilbert 空间。单凭 $H\mathbb C$-模谱的可对偶性得不到不等式。具体地，奇移位直线 $H\mathbb C[1]$ 可对偶，恒等的范畴迹为 $-1$，因为交换奇移位的两个因子带负号。它可以贡献超迹，不能无条件当作正的普通态数。

**4．正性约束最终取值，导出结构控制它能否存在。** 设 $\mathbb U$ 为线性万有迹。由上面的全部等价得到候选取值谱 $\operatorname{map}(\mathbb U,\mathbf1)$。归一化、反射正性和谱条件一般不对加法与任意复数倍封闭。因此物理选择通常形成带约束的空间，不应直接当作候选模谱的线性子对象。若还要求相干对称性，要取同伦不动点或带扭转的相干截面。只在 $H^0$ 上求不变可能无法提升。

**一个高阶 Ward 障碍的显式例子。** 在 $k=\mathbb F_p$ 和 $G=\mathbb Z/p$ 上，取平凡模谱 $K=Hk$。在 $\mathbf{Fun}(BG,\mathbf{Mod}_{k,\infty})$ 中选非零类

$$
\alpha:K\to K[2],\qquad
[\alpha]\in H^2(G;k)\simeq k,
\qquad E=\operatorname{fib}(\alpha).
$$

第一部 §VI 的周期分解给出该非零类。忘掉等变结构，$\operatorname{Ext}^2_k(k,k)=0$，故 $E\simeq K\oplus K[1]$。它的 $\pi_0,\pi_1$ 都是平凡 $G$ 表示 $k$。因此 $\pi_0(E)^G$ 中有候选读数 $1$。但同伦不动点保纤维，长正合列包含

$$
\pi_0(E^{hG})\longrightarrow H^0(G;k)
\xrightarrow{\ \cup\alpha\ }H^2(G;k).
$$

最后一箭头将 $1$ 送到非零 $\alpha$，故这个读数不能相干提升。取零类构成的分裂模型具有完全相同的逐次同调表示，却允许该提升。作为读数谱的具体实现，可以取可对偶对象 $E^\vee$ 到单位的映射对象，其底层等变映射谱正是 $E$。这说明即使逐个列出所有同调群及群作用，也可能遗漏决定物理取值是否存在的 Postnikov 数据。这个例子测试高阶相干性，不把模 $p$ 系数解释成正定 Hilbert 理论。

### IX　将强化猜想 A 写成一个可反驳的重构问题

先固定几何源、边界系数、可用探针、扭转和目标范畴。令 $\boldsymbol{\mathcal{T}}$ 为具有这些结构的候选理论无穷范畴，$\boldsymbol{\mathcal{D}}$ 为完整局部数据的无穷范畴，$r:\boldsymbol{\mathcal{T}}\to\boldsymbol{\mathcal{D}}$ 为限制。只讨论等价类及其自同伦时，取最大无穷群胚，定义

$$
\mathfrak M_A=\operatorname{hofib}_{A}(r^\simeq:
\boldsymbol{\mathcal{T}}^\simeq\to\boldsymbol{\mathcal{D}}^\simeq).
$$

- 存在性等于 $\mathfrak M_A$ 非空。
- 固定标记的强唯一性等于 $\mathfrak M_A\simeq *$，仅证明 $\pi_0$ 为单点不够。
- 若还要求从局部决定全部非可逆理论态射，需要证明限制在每对对象的映射空间上为等价，强于对象的唯一重构。
- 若只要求固定读数函子的表示对象唯一，式 (III) 或第二部式 (7) 已经给出该结论。完整物理实现的模空间仍可能有多种选择。

在模型允许时，可用局部操作的左 Kan 延拓或操作子的诱导函子 $r_!$。对独立构造的理论 $F$，检验余单位

$$
r_!rF\longrightarrow F.
$$

若在所研究的整个满子范畴上均为等价，限制在那里全忠实。再证 $r_!A$ 满足物理公理及 $A\to r r_! A$ 为等价，才可推出该标记下的完整重构。对线性单输出的图，这一比较可以用余纤维检测。对多输入操作或一般代数对象，应在保守的底层函子上检测，不能直接假定其代数无穷范畴稳定。

**结论。** 第一部给出空间值与谱值的同伦匹配、万有读数和切除。第二部对一类实际探针证明完全生成，并给出失败的反例。第三部表明还要检验 $r_!A$ 是否保留因果、时间片、正性与谱条件。高阶化保留了能判断这些问题的障碍和同伦，并未将这些物理断言变成自动成立的范畴恒等式。

## 无穷范畴版本的补充文献

- [Lurie，Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)，定理 7.1.2.13，导出无穷范畴与模谱。
- [Haugseng，Iterated spans and classical topological field theories](https://arxiv.org/abs/1409.0837)，带系数跨度、相干合成与对偶。[On (co)ends in ∞-categories](https://arxiv.org/abs/2008.03758)，余端的不同模型。
- [Martini–Wolf，Colimits and cocompletions in internal higher category theory](https://arxiv.org/abs/2111.14495)，无穷拓扑斯内部的参数化余极限与自由余完备性。
- [Hoyois–Scherotzke–Sibilla](https://arxiv.org/abs/1511.03589)，定理 2.14、命题 4.24，旋转相容性与富集 bar 迹。
