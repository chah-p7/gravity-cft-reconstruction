# 从导出反射配对到万有迹

**不定度规、鬼数抵消与物理迹的延拓障碍**

研究笔记 · 2026 年 12 月 22 日

设沿反射面切开的半时空制备对象是 $K=\mathbb U(M_+)$。我们要回答三个问题。配对能否自然给出闭合迹？这个迹在上同调上是否必须为正？将物理态选在零鬼数，得到的普通迹能否提升到完整的导出万有迹？

| 给定的结构 | 能推出的结论 |
|---|---|
| 相干平衡的反射配对，允许不定及退化 | 给出带系数万有迹的取值，且两种数据有映射谱层面的对应 |
| 可对偶的制备对象，配对导出非退化 | 借逆配对闭合得到范畴迹，符号型从收缩公式中消去 |
| 零鬼数上同调的反射配对半正定 | 物理商上的有限秩操作具有正迹 |
| 所有非零鬼数扇区的交错特征标相消 | 在所测的操作代数上，导出迹等于物理迹 |
| 只有零鬼数正性 | 不保证导出迹为正，也不保证物理迹可延拓到完整导出操作代数 |

## 1　分清三种配对

取 $\mathbf V=\mathbf{Mod}_{H\mathbb C}(\mathbf{Sp})\simeq\mathbf D_\infty(\mathbb C)$，单位 $\mathbf1=H\mathbb C$。所有张量、Hom 与余端均取导出意义。小写 $\operatorname{map}$ 是映射谱，$\operatorname{Map}$ 是其底层映射空间。取上链分次，$K[1]^i=K^{i+1}$。$\overline K$ 表示复共轭，$K^\vee$ 表示线性对偶。

本文的反射配对为次数零的相干 Hermitian 形

$$
\beta:\overline K\otimes K\longrightarrow\mathbf1 .
$$

在严格上链模型中写 $h(x,y)=\beta(\bar x,y)$，第一变量共轭线性。对齐次向量，采用

$$
h(Qx,y)+(-1)^{|x|}h(x,Qy)=0,\qquad
h(x,y)=(-1)^{|x||y|}\overline{h(y,x)} .
\tag{1}
$$

只有 $|x|+|y|=0$ 时才可能非零。这里的符号来自复形的对称交换。若从 BRST 文献中常用的不定 Hermitian 形 $b$ 和 $b(Qx,y)=b(x,Qy)$ 出发，而且 $b$ 只配对相反鬼数，则置

$$
h(x_p,y_{-p})=(-1)^{p(p+1)/2}b(x_p,y_{-p})
$$

就得到式 (1)。相邻两个相位之比为 $(-1)^{p+1}$，互为相反数的两个次数的相位之比为 $(-1)^p$。零次的符号不变。若鬼数选择律另有平移或异常线，应先相应调整目标，本文不暗中平凡化这条线。

需要区分三个层次。

- **链上配对**作用于全部制备，包括鬼和反鬼。
- **物理配对**作用于选定的闭态模去恰当态及其余零范数态之后的空间。
- **万有迹上的配对**来自两次插入的闭合与反射。即使物理态配对正定，它也可能不定。§5 给出例子。

## 2　定理一　反射配对与带系数的迹

设 $A\in\mathbf{Alg}_{E_1}(\mathbf V)$ 为切口的操作代数，$K\in\mathbf{LMod}_A$。反射把另一侧变成右模 $K^r\in\mathbf{RMod}_A$，其底层为 $\overline K$。要求把操作穿过切口的两种读法相容。严格零次的等式是

$$
\beta(\bar x\cdot a,y)=\beta(\bar x,ay).
$$

在带伴随的模型里，右作用由反射伴随给出。对一般导出代数，还须给出所有有限串操作的相容同伦。称这组数据为相干平衡配对。等价地，它给出右模态射 $\eta:K^r\to K^\vee$，后者的右作用为预合成。此表述只涉及开放切口。

令 $P=K\otimes K^r$，其左右作用在两端。则有自然等价

$$
\boxed{
\begin{aligned}
\mathbb U_A(P)&=\mathbb{HH}_{\mathbb C}(A;P)
 \simeq K^r\otimes_A K,\\
\operatorname{map}_{\mathbf V}(\mathbb U_A(P),\mathbf1)
&\simeq
\operatorname{map}_{\mathbf{RMod}_A}(K^r,K^\vee).
\end{aligned}}
\tag{2}
$$

因此 $\beta$ 的全部平衡数据典范地确定一个万有迹取值 $\tau_\beta$，反之亦然。这里不要求正定性、非退化性或有限维性。

**证明。** 长度 $n$ 的 Hochschild 链是 $K\otimes K^r\otimes A^{\otimes n}$。用对称结构将 $K$ 移到末尾，得到 $K^r\otimes A^{\otimes n}\otimes K$。两个端面变为两侧模作用，其余面为乘法，退化由单位给出。得到整个单纯对象的等价。几何实现后，右侧恰为双侧 bar。再应用张量–Hom 伴随即得第二式。证毕。

在零长度链上，取值为

$$
\tau_\beta(x\otimes\bar y)=(-1)^{|x||y|}h(y,x).
$$

非零长度上的相干性由映射谱总化表达

$$
\operatorname{map}_{\mathbf V}(\mathbb U_A(P),\mathbf1)
\simeq
\operatorname{Tot}_{[n]\in\Delta}
\operatorname{map}_{\mathbf V}
(K^r\otimes A^{\otimes n}\otimes K,\mathbf1).
$$

这同时说明何时不能只凭一张配对矩阵宣布已构造了迹。若操作尚不能相干地穿过切口，矩阵仅给出了第零层。对于完整的一族边界条件，用小的 $\mathbf V$-富集无穷范畴 $\mathbf A$ 代替单对象代数，改用相应的同伦余端，逐项旋转和证明相同。

**一个容易误解的区别。** 这里得到的是带系数 $P$ 的迹。对端点代数本身得到无系数迹需要另一步。比如 $A=M_2(\mathbb C)$ 中，$\lambda(a)=\langle e_1,ae_1\rangle$ 是正态，但 $\lambda(E_{12}E_{21})=1$，$\lambda(E_{21}E_{12})=0$。对角矩阵元一般没有循环性。

## 3　定理二　由配对构造操作代数及闭合

仅给 $K,\beta$ 时，也有一个内禀的操作代数。令

$$
\mathcal I_\beta=K\otimes\overline K,\qquad
m=1_K\otimes\beta\otimes1_{\overline K}.
$$

物理意义是先制备一个态，再与另一侧的反射态收缩。严格模型中

$$
(x\otimes\bar y)(u\otimes\bar v)
=h(y,u)\,x\otimes\bar v .
$$

该代数允许没有单位。定义 $\tau=\beta\circ\sigma_{K,\overline K}$，其中 $\sigma$ 为对称交换。

**命题。** $\mathcal I_\beta$ 有一个自然的相干循环取值。对齐次元素有

$$
\tau(ab)=(-1)^{|a||b|}\tau(ba).
\tag{3}
$$

**证明。** 一个长度 $n+1$ 的循环词有 $n+1$ 组 $K,\overline K$。将每个 $\overline K$ 与循环中下一项的 $K$ 用 $\beta$ 收缩。所有排列的符号由对称幺半结构给出。先把相邻两项相乘再闭合，和直接同时收缩，得到同一个配对图。循环换起点也保留这个图，由对称幺半相干性得到全部比较。特别地，两项的比较就是式 (3)。

若需要带单位的严格 bar 模型，可将代数增广为 $\mathbf1\oplus\mathcal I_\beta$，令迹在新单位上为零并线性延拓。在严格复形模型中，对每个循环张量先相乘后取迹。结合律、式 (3) 和单位律给出到常值循环对象的映射，限制到增广的相对部分就得到原取值。这个代数化的加单位步骤不用于定义物理上的正归一化态。证毕。

### 3.1　非退化时何以成为范畴迹

若 $K\in\mathbf{Perf}(\mathbb C)$，且 $\eta_\beta:\overline K\to K^\vee$ 为等价，定义

$$
\operatorname{coev}_\beta
=(1_K\otimes\eta_\beta^{-1})\operatorname{coev}_K .
$$

则 $\mathcal I_\beta\simeq\underline{\operatorname{End}}(K)$，且

$$
\boxed{
\tau_\beta(T)
=
\beta\circ\sigma\circ(T\otimes1_{\overline K})
\circ\operatorname{coev}_\beta
=
\operatorname{Tr}_{\mathbf V}(T).
}
\tag{4}
$$

**证明。** 代入 $\beta=\operatorname{ev}_K\circ(\eta_\beta\otimes1_K)$，将 $\eta_\beta$ 移过对称交换后与 $\eta_\beta^{-1}$ 消去。剩下的是对偶定义的迹。证毕。

例如不分次时，$h(x,y)=x^\dagger Jy$，$J=\operatorname{diag}(1,-1)$，则逆配对闭合给出 $\operatorname{tr}(J^{-1}JT)=\operatorname{tr}(T)$。不定符号与逆矩阵相消。超迹中的 $(-1)^p$ 来自次数交换，与 $J$ 的负特征值是两件独立的事。

若 $A$ 作用在完美对象 $K$ 上，表示本身给出

$$
\mathbb{HH}_{\mathbb C}(A)
\longrightarrow\mathbb{HH}_{\mathbb C}(\mathbf{Perf}(\mathbb C))
\simeq\mathbf1 .
$$

这是对角系数的迹，来自循环对象，保留圆周作用。即使 $\beta$ 退化，完美表示仍有这条范畴迹，但式 (4) 中使用逆配对的具体写法不再成立。无限维物理空间则需另定迹类理想和相应拓扑完成。一般带系数的式 (2) 没有自动的圆周等变结构。

## 4　物理正性下降到哪里

写 $V_p=H^p(K)$。由式 (1)，闭态与恰当态正交，因此配对下降为

$$
h_p:\overline{V_{-p}}\otimes V_p\to\mathbb C.
$$

如果配对导出非退化，且 $K$ 完美，则取上同调得到 $\overline{V_{-p}}\simeq V_p^\vee$。此时非退化不保证正定。若仅要求 $h_0$ 半正定，定义

$$
N_0=\operatorname{rad}(h_0),\qquad
\mathcal H_{\rm phys}=\widehat{V_0/N_0}.
$$

这里选择鬼数零为物理次数。有的理论需要平移鬼数或先施加额外的相对约束。对允许的次数零闭操作，若存在关于 $h_0$ 的伴随，则 $h_0(Tn,v)=h_0(n,T^\sharp v)=0$，故零态子空间不变。无限维时还需论证作用可以在指定稠密域上实现或连续延拓。

**物理迹的直接构造。** 对 $x,y\in V_0$，

$$
x\otimes\bar y\longmapsto |[x]\rangle\langle[y]|,\qquad
\tau_{\rm phys}(|[x]\rangle\langle[y]|)=h_0(y,x).
$$

将任一因子改变一个零态都不影响操作。按 §3 的乘法，这给出到有限秩操作的代数同态。任意有限秩算符 $T$ 的普通迹满足

$$
\tau_{\rm phys}(T^\dagger T)=\sum_j\|Te_j\|^2\ge0.
$$

在未完成空间上由这些态生成的有限秩操作已经满足这个公式。完备化后可取所有有限秩操作并继续到迹类理想。这说明反射正性确实自然产生了物理操作上的正迹。

### 4.1　为何完整零次上同调仍可能不定

在域上有自然的 Künneth 分解

$$
H^0(\mathcal I_\beta)
=\bigoplus_{p\in\mathbb Z} I_p,\qquad
I_p=V_p\otimes\overline{V_{-p}}.
\tag{5}
$$

由式 (1) 的次数选择律，

$$
I_p I_q=0\quad(p\ne q),\qquad
\tau(x_p\otimes\bar y_{-p})=(-1)^p h_p(y_{-p},x_p).
$$

反射伴随为

$$
(x_p\otimes\bar y_{-p})^\sharp=(-1)^p y_{-p}\otimes\bar x_p .
$$

直接代入可验证 $\sharp$ 是反线性反自同构、$\sharp^2=1$ 且 $\tau(a^\sharp)=\overline{\tau(a)}$。特别地，$I_p^\sharp=I_{-p}$。

**定理三　全体零次闭合操作上的正性判据。** 设 $h_0$ 半正定。对上述完整的收缩代数，下列两条等价。

1. 对全部 $a\in H^0(\mathcal I_\beta)$，有 $\tau(a^\sharp a)\ge0$。
2. 对每个 $p\ne0$，$h_p$ 恒为零。

**证明。** 若第二条成立，迹和乘法的贡献只来自 $I_0$，由物理有限秩迹的计算知其半正定。反过来，若某个 $h_p$ 非零，取 $x\in V_p,y\in V_{-p}$ 使 $h_p(y,x)=1$。令

$$
e=x\otimes\bar y,\qquad s=(-1)^{p+1},\qquad a=e+s e^\sharp .
$$

则 $e^2=e$，$(e^\sharp)^2=e^\sharp$，且 $ee^\sharp=e^\sharp e=0$。因而

$$
\tau(a^\sharp a)=s\,\tau(e+e^\sharp)=2s(-1)^p=-2 .
$$

矛盾。证毕。

**推论。** 若配对导出非退化，则完整零次收缩代数上的这个迹为正，当且仅当所有非零鬼数的上同调消失，且这里已假设 $h_0$ 半正定。结论针对全体收缩操作。实际允许的操作代数可以小得多，§6 给出较弱的判据。

这个定理显示两种“零鬼数”差异很大。先各自取 $H^0$ 后配对，只看到 $I_0$。先缝合再取 $H^0$，还会看到每个总鬼数相消的 $I_p$。不定性因此可以一直留到万有闭合对象的零次上同调。

## 5　一个带非零微分的反例

下面使不定性真正出现在万有迹的上同调上。取外部操作代数 $A=\mathbb C\oplus\mathbb C$，分量标为 $1,2$，对合为逐项复共轭。取两个扇区

$$
K_1=\mathbb C e_1,\qquad
K_2=\mathbb C e_2\oplus\mathbb C f_-\oplus\mathbb C f_+\oplus D,
$$

其中 $|e_1|=|e_2|=0$，$|f_\pm|=\pm1$，这些向量微分为零。再加入两个可缩对组成的四维复形

$$
D^{-1}=\mathbb C u,\quad D^0=\mathbb C v\oplus\mathbb C w,\quad
D^1=\mathbb C z,\qquad Qu=v,\quad Qw=z.
$$

其余微分为零。对两个 $e_i$ 取正交单位范，另置

$$
h(f_-,f_+)=1,\quad h(f_+,f_-)=-1,\quad
h(u,z)=1,\quad h(z,u)=-1,\quad h(v,w)=h(w,v)=1.
$$

其余配对为零。直接代入式 (1)，例如 $h(Qu,w)-h(u,Qw)=1-1=0$。整个配对非退化，零次链空间的 $v-w$ 为负范数向量。$w$ 不闭，$v$ 为恰当态，$D$ 无上同调。因此

$$
H^0(K)=\mathbb C e_1\oplus\mathbb C e_2
$$

严格正定。$H^{-1},H^1$ 分别由 $f_-,f_+$ 生成，均在第二扇区。

令 $(a,b)$ 在两扇区中分别按 $a,b$ 乘法作用。由于 $A$ 交换且半单，

$$
\mathbb U=\mathbb{HH}_{\mathbb C}(A)\simeq A[0].
$$

计算 §3 的范畴迹。$D$ 的贡献为 $-b+2b-b=0$。第二扇区剩下一个偶态、两个奇态，故

$$
\boxed{
\tau_{\rm der}(a,b)=a-b,\qquad \tau_{\rm phys}(a,b)=a+b .
} \tag{6}
$$

由两次插入所得的反射配对在 $H^0(\mathbb U)$ 上为

$$
B_{\rm der}(x,y)
=\tau_{\rm der}(x^*y)
=\bar x_1y_1-\bar x_2y_2 .
$$

它的 Gram 矩阵为 $\operatorname{diag}(1,-1)$，而 $B_{\rm phys}$ 的矩阵为单位阵。**就算物理态上同调严格正定，万有迹本身的零次上同调仍可带非退化不定配对。**

这里使用 $A$ 的交换性来定义 $x^*y$。一般非交换 $A$ 上，$HH_0(A)=A/[A,A]$ 没有由乘法自动下降的代数结构。此时必须指定二输入的几何缝合核，或者在可乘的插入代数上讨论配对，不能直接把两个 Hochschild 类相乘。

## 6　导出迹什么时候等于物理迹

取完美制备复形 $K$。在复数域上，可将其表示为有限复形。对次数零闭算符 $T$，有

$$
\operatorname{Tr}_{\mathbf V}(T)
=\sum_p(-1)^p\operatorname{tr}(T|_{K^p})
=\sum_p(-1)^p\operatorname{tr}H^p(T).
\tag{7}
$$

**证明。** 对 $Z^p=\ker Q^p$，$B^p=\operatorname{im}Q^{p-1}$，使用两个 $T$-不变短正合列

$$
0\to Z^p\to K^p\to B^{p+1}\to0,\qquad
0\to B^p\to Z^p\to H^p(K)\to0.
$$

普通迹对不变短正合列可加。相邻次数的边界项符号相反，逐项抵消。第一等号来自 Koszul 对称交换。证毕。

若 $h_0$ 仅半正定，$T$ 保持根空间 $N_0$，则

$$
\tau_{\rm der}(T)-\tau_{\rm phys}(T)
=\operatorname{tr}(T|_{N_0})+
\sum_{p\ne0}(-1)^p\operatorname{tr}H^p(T).
$$

非零鬼数扇区是否相消，取决于允许的操作能否区分它们。

### 6.1　逐扇区的充要判据

设实际容许的偶操作代数为 $A=\bigoplus_\lambda M_{d_\lambda}(\mathbb C)$，带标准对合，作用与 $Q$ 交换，物理商给出 $*$-表示。写

$$
H^p(K)\simeq\bigoplus_\lambda V_\lambda\otimes\mathbb C^{m_{p\lambda}},
\qquad
\mathcal H_{\rm phys}\simeq\bigoplus_\lambda V_\lambda\otimes\mathbb C^{r_\lambda}.
$$

定义 $\nu_\lambda=\sum_p(-1)^p m_{p\lambda}$。则

$$
\tau_{\rm der}(a)=\sum_\lambda\nu_\lambda\operatorname{tr}(a_\lambda),
\qquad
\tau_{\rm phys}(a)=\sum_\lambda r_\lambda\operatorname{tr}(a_\lambda).
$$

逐块测试秩一正交投影立即得到

$$
\boxed{
\begin{aligned}
\tau_{\rm der}\text{ 为正}&\iff \nu_\lambda\ge0\quad\forall\lambda,\\
\tau_{\rm der}=\tau_{\rm phys}&\iff \nu_\lambda=r_\lambda\quad\forall\lambda .
\end{aligned}}
\tag{8}
$$

若分别按正的单位取值归一化，第二行只需同一正比例。仅检查单位元取值不够。例如 $(\nu_1,\nu_2)=(-1,3)$ 和 $(r_1,r_2)=(1,1)$ 对两块一维代数的单位都给出 $2$，但第一块投影足以区分。两组数可由第一扇区增加 $\pm1$ 鬼数各一个态、第二扇区增加 $\pm2$ 鬼数各一个态实现。

## 7　物理迹向高阶操作的延拓障碍

**定理四。** 设 $K$ 完美，$H^0(K)$ 非零且正定，存在 $p\ne0$ 使 $H^p(K)\ne0$。取全部导出操作 $D=\underline{\operatorname{End}}(K)$。则不存在取值

$$
\lambda:\mathbb{HH}_{\mathbb C}(D)\longrightarrow\mathbf1
$$

使其在每一个次数零闭算符上的限制都等于 $\operatorname{tr}H^0(T)$。

**证明。** 在域上 $K$ 等价于其全部上同调的直和。用任一这样的分裂，在 $H^0(K)$ 与 $H^p(K)$ 中各选一条直线。令 $u$ 将第一条直线同构到第二条，$v$ 反向，均在其余补空间为零。它们定义次数 $p,-p$ 的操作上同调类。记 $e_0=vu$，$e_p=uv$。任意 Hochschild 迹在上同调上满足

$$
\lambda(e_p)=(-1)^{p(-p)}\lambda(e_0)=(-1)^p\lambda(e_0),
$$

因为分次交换子是长度一的 Hochschild 边界。但物理迹要求 $\lambda(e_0)=1$ 且 $\lambda(e_p)=0$。矛盾。证毕。

**这项障碍并不要求 $p$ 为奇数。** 即使只剩一个非零的偶鬼数，跨鬼数的态射仍将两个投影的迹联系起来。§5 的物理迹能在较小的 $A=\mathbb C^2$ 上定义，因为那个代数未包含上述全部操作。

### 7.1　一个自然的修正

若物理读数只测鬼数零闭操作及其低次同伦，可在完整的 $K$ 已缝合后取操作代数的连通覆盖 $D_{\le0}=\tau_{\le0}D$，此处使用上链分次。它的谱同伦群在负次数为零。连通结合代数谱具有到其零截断的自然代数映射。于是在有限维物理商且操作保持根空间的前提下，有

$$
D_{\le0}\longrightarrow H^0D
\longrightarrow\operatorname{End}(\mathcal H_{\rm phys}).
$$

若有些操作不保持根空间，先取所允许的保根子代数。应用 Hochschild 函子与矩阵迹即得

$$
\mathbb{HH}_{\mathbb C}(D_{\le0})
\longrightarrow
\mathbb{HH}_{\mathbb C}(\operatorname{End}(\mathcal H_{\rm phys}))
\longrightarrow\mathbf1 .
$$

这条迹保留源上相应的高阶相干性。它不声称已经延拓到 $D$。取连通覆盖发生在选择最终读数时，不在每条缝上把 $K$ 预先截成 $H^0K$。

### 7.2　一般操作代数的检验

对任意复线性 dg 代数 $A$，令 $j:H^0(A)\to H^0\mathbb{HH}_{\mathbb C}(A)$ 由长度零链诱导。一个次数零线性读数 $\ell$ 能否来自某个映射 $\mathbb{HH}_{\mathbb C}(A)\to\mathbf1$ 的同伦类，等价于

$$
\ell|_{\ker j}=0 .
$$

必要性显然。充分性来自先在 $\operatorname{im}j$ 上定义读数，再把线性函数延拓到整个零次 Hochschild 同调。域上 $\operatorname{Hom}_{h\mathbf D_\infty(\mathbb C)}(C,\mathbb C)=H^0(C)^\vee$，这里的 $h\mathbf D_\infty(\mathbb C)$ 指导出同伦范畴。此处只判定取值同伦类的存在，不断言选择空间可缩。若读数须圆周等变且目标作用平凡，则把 $j$ 的目标换成 $H^0(\mathbb{HH}_{\mathbb C}(A)_{hS^1})$，使用同伦轨道伴随。带连续性、局域性或其他限制时还需在相应的取值范畴中另作检验。

## 8　对万有迹纲领的结论

一条可执行的逻辑次序为

1. 在完整的制备复形上构造反射以及所有切口平衡同伦。
2. 用式 (2) 得到带系数的万有迹取值。若存在逆配对且对象可对偶，用式 (4) 计算范畴迹。
3. 独立检验零鬼数上同调的反射半正性，形成物理商及物理操作上的普通迹。
4. 在实际容许的操作上用式 (8) 比较二者。若要求向更多操作延拓，检验 §7 的障碍。

因此正性公理最好写成对指定物理态、指定插入以及反射取值的约束。要求完整导出万有迹上的所有配对都正定，会排除本来可以有良好物理态的模型。反过来，若某个负方向属于明确要求正性的物理实验集合，就必须判为该取值的失败，不能简单借鬼数将它忽略。

## 文献与适用边界

- [Dütsch–Fredenhagen，Deformation stability of BRST-quantization](https://arxiv.org/abs/hep-th/9807215)，§2，不定配对、物理商及微扰正性条件。
- [Hoyois–Scherotzke–Sibilla，Higher traces, noncommutative motives, and the categorified Chern character](https://arxiv.org/abs/1511.03589)，定理 2.14、命题 4.24，旋转相容性与富集 Hochschild 迹。
- [Lurie，Higher Algebra](https://www.math.ias.edu/~lurie/papers/HA.pdf)，§7.1，模谱、导出无穷范畴和连通代数。

本文的扇区计算针对完美复形和指明的代数。未证明任意量子规范场论的无鬼定理、无穷维热核的迹类性质或重整化下的反射正性。是否把物理次数选为零、哪些带荷算符可测、何时采用超迹，都属于模型数据。
