# 相对形式谱、焊接与三维引力的分类

**研究草稿 · 2026-12-22**

问题是一个带内部对称性的形式空间怎样成为时空的局部模型，又需要什么条件才能确定引力作用量。本文区分三个命题。

| 结论 | 需要的结构 | 分类范围 |
|---|---|---|
| 定理 1 | 一个 $L_\infty$ 代数态射及带标架的平坦数据 | 齐性模型的形式邻域和全阶形式坐标 |
| 定理 2 | 约化丛、两条扩张三角及其相容同伦 | 一阶 Cartan 形式与存在障碍 |
| 定理 3 | 三维非退化标架、Lorentz 联络和明确限制的局部拉氏量 | 四参数作用量、二次李代数及联络平移分类 |

前两项处理运动学。第三项使用额外动力学假设。全文不假设 AdS 渐近条件，未把这些结果提升为任意量子引力与 CFT 的等价。

## 1　先给出相对模型的点

采用特征零和上同调分次，$V[1]^n=V^{n+1}$。对增广局部导出 Artin 代数 $R$，记 $\mathfrak m_R$ 为增广理想。使用幂零测试下的 Maurer–Cartan 空间，令

$$
F_{\mathfrak a}(R)=
\operatorname{MC}_\bullet(\mathfrak a\otimes\mathfrak m_R).
$$

取一个 $L_\infty$ 态射 $i:\mathfrak h\to\mathfrak g$。直观上 $\mathfrak h$ 是稳定子，$\mathfrak g$ 是模型的全部无穷小对称性。定义

$$
\mathcal D_i=F_{\mathfrak h}\times^h_{F_{\mathfrak g}}* .
$$

因此 $\mathcal D_i(R)$ 的点包含一个 $a\in F_{\mathfrak h}(R)$ 以及一条指定的路径 $\gamma:i_*a\simeq0$，并保留这些数据之间的高阶同伦。只规定 $i_*a$ 的同伦类为零会丢掉路径本身。对普通光滑李群的闭子群 $H\subset G$，这是 $BH\to BG$ 在平凡 $G$-丛处的纤维沿标准约化的形式完备化。普通局部 Artin 点为

$$
\exp(\mathfrak g\otimes\mathfrak m_R)/
\exp(\mathfrak h\otimes\mathfrak m_R).
$$

### 定理 1　形式齐性模型

令 $\mathfrak k_i=\operatorname{hofib}_{\mathrm{Lie}_\infty}(i)$。则

$$
\mathcal D_i\simeq F_{\mathfrak k_i},
\qquad
\mathbb T_0\mathcal D_i\simeq
\operatorname{cofib}_{\mathrm{Ch}}(\mathfrak h\longrightarrow\mathfrak g).
$$

对于带基点的形式模问题 $X=F_{\mathfrak l}$，考虑下列数据组成的空间。给出 $p:X\to F_{\mathfrak h}$ 和 $i_*p\simeq0$ 的指定平凡化，使诱导的商方向微分为等价。记该空间为 $\operatorname{Cart}^{\rm fr}_{\rm flat}(X;i)$。这里固定平坦参考标架，未对所有整体对称性取商。则

$$
\boxed{
\operatorname{Cart}^{\rm fr}_{\rm flat}(X;i)
\simeq\operatorname{Eq}_{\rm FMP}(X,\mathcal D_i)
\simeq\operatorname{Eq}_{\mathrm{Lie}_\infty}(\mathfrak l,\mathfrak k_i).
}
$$

$\operatorname{Eq}$ 表示等价态射组成的空间，保留其同伦。

**证明。** 由 Lurie–Pridham 对应，控制代数与形式模问题之间的等价保持同伦极限，第一式随即成立。遗忘到底层复形保持同伦纤维。由于 $\mathbb T_0 F_{\mathfrak a}\simeq\mathfrak a[1]$，

$$
\mathbb T_0\mathcal D_i
\simeq\operatorname{fib}(\mathfrak h[1]\to\mathfrak g[1])
\simeq\operatorname{cofib}(\mathfrak h\to\mathfrak g).
$$

映射到同伦纤维的泛性质把 $(p,\gamma)$ 变成一个实际的映射 $\mathrm{dev}:X\to\mathcal D_i$。它的微分就是形式焊接。形式模问题之间的映射若在切复形上为等价，就在所有局部导出 Artin 测试上为等价。其理由是小扩张产生同伦拉回，从剩余域出发归纳即可。最后再用控制代数对应的充分忠实性。证毕。

这一论证依赖已经给出的映射 $\mathrm{dev}$。两个抽象切复形同构一般不足以构造它。

**最短的二阶反例。** 取两份相同的分次空间 $kx\oplus ky$，$|x|=1, |y|=2$，微分均为零。第一份阿贝尔，第二份仅有 $[x,x]=2y$。它们的切复形相同。对 $R=k[\varepsilon]/(\varepsilon^3)$，二者的一阶方向 $\varepsilon x$ 都存在于模 $\varepsilon^2$ 的层上。但在第二份中任一提升 $\varepsilon x+\varepsilon^2 b x$ 都满足

$$
d\alpha+\tfrac12[\alpha,\alpha]=\varepsilon^2y\ne0 .
$$

第一份没有此障碍。这个差别正是一阶近似遗漏的非线性信息。可取 $i:0\to\mathfrak g$，其中 $\mathfrak g$ 是第一份阿贝尔复形的移位 $[1]$。此时 $\mathfrak k_i$ 就是第一份阿贝尔代数，所以反例也直接适用于形式齐性模型。

### 1.1　何处使用相对形式谱

当完备 CE 模型适用时，用记号

$$
F_{\mathfrak k_i}\simeq
\operatorname{Spf}\widehat C^*(\mathfrak k_i),
\qquad
\widehat C^*(\mathfrak k_i)
=\big(\widehat{\operatorname{Sym}}((\mathfrak k_i[1])^\vee),d_{\rm CE}\big).
$$

这里用连续、滤过的 Koszul 对偶解释，默认所需完备性与对偶条件。一般情形以前述 Artin 点为定义。不能在任意非幂零李代数上直接用未滤过的普通 cdga 导出张量替代该同伦纤维。

在基底 $S$ 上，若有零截面及到 $S$ 的相容投影，可对 $S$-线性控制李代数取相对版本。此时对分裂幂零增厚 $A\oplus I$（$I$ 可有非零乘法），局部点为 $\operatorname{MC}_\bullet(\mathfrak k_{i,A}\otimes_A I)$。只给出 $S$ 到一个形式邻域的嵌入、没有相容投影时，一般要使用带锚映射的 dg Lie algebroid。这里要求相应形式模问题框架的有限性和收敛性，参见文末 [1–3]。

还需区分经典相对 Chevalley–Eilenberg 复形 $C^*(\mathfrak g,\mathfrak h)$。对普通连通稳定子，它描述齐性空间的[不变微分形式](https://arxiv.org/abs/2309.09576)，可由原点处取值得到。例如 $\mathfrak h=0,\mathfrak g=k$ 阿贝尔时，经典复形是次数一生成的外代数，形式直线的函数却是次数零的 $k[[z]]$。两种“相对”有不同含义。

## 2　从局部形式邻域到全局焊接

设 $H\to G$ 已积分，$P$ 是 $X$ 上的 $H$-丛，$Q=P\times^H G$。记 $p:X\to BH$、$q:X\to BG$ 为分类映射。对普通光滑或全纯情形，下面的复形退化为标准向量丛。对导出情形，在有相应切复形、伴随表示及基变换的框架中工作。定义

$$
B=\operatorname{ad}P,\qquad
C=\operatorname{ad}Q,\qquad
D=\operatorname{cofib}_{\mathrm{QCoh}(X)}(B\to C).
$$

如果从一个等变李代数对构造，则 $D=P\times^H\operatorname{cofib}(\mathfrak h\to\mathfrak g)$。这是伴随复形的余纤维。普通子群时 $D=P\times^H(\mathfrak g/\mathfrak h)$。对 $Q/H\to X$ 的约化截面 $s$，也有 $D=s^*\mathbb T_{(Q/H)/X}$。焊接的目标是这个沿截面取出的切复形。

设 $\mathcal A_P=\operatorname{fib}(dp:\mathbb T_X\to B[1])$，采用连接态射为 $a_P=dp$ 的旋转约定。于是有两条三角

$$
\begin{aligned}
 B&\longrightarrow\mathcal A_P\longrightarrow\mathbb T_X
 \xrightarrow{a_P}B[1],\\
 B&\longrightarrow C\longrightarrow D
 \xrightarrow{\partial}B[1].
\end{aligned}
$$

**定义。** 一阶 Cartan 形式是 $\omega:\mathcal A_P\xrightarrow{\sim}C$，连同它在 $B$ 上限制为指定映射的同伦。这里首先是 $\mathcal O_X$-模的条件。平坦性和更高联络结构须另行检验。普通情形 $\mathcal A_P=TP/H$，这恰好给出在竖直基本向量场上取回原生成元、且处处非退化的等变 Cartan 形式 [5]。

### 定理 2　焊接的完整一阶障碍

设 $\operatorname{Cart}^{(1)}(P)$ 为以上数据的空间，有自然等价

$$
\boxed{
\operatorname{Cart}^{(1)}(P)
\simeq
\operatorname{Eq}(\mathbb T_X,D)
\times^h_{\operatorname{Map}(\mathbb T_X,B[1])}\{a_P\}.
}
$$

左边进入底空间的映射为 $e\mapsto\partial e$。因而一个给定的焊接等价 $e$ 可以提升，当且仅当

$$
o(P,e)=[a_P-\partial e]\in
\operatorname{Ext}^1_X(\mathbb T_X,B)
$$

为零。选定一个提升后，全部提升的空间等价于 $\operatorname{Map}(\mathbb T_X,B)$。

**证明。** 在稳定 $\infty$-范畴中，取余纤维将 $B$ 下的箭头 $B\to A$ 变成 $B[1]$ 上的箭头 $\operatorname{cofib}(B\to A)\to B[1]$。反向取纤维，按同一旋转约定，这两个操作互逆。故一个在 $B$ 上相容的 $\omega$ 恰好等于一个 $e$ 和一条路径 $\partial e\simeq a_P$。两条三角间的第一分量为恒等，故 $\omega$ 和 $e$ 同时为等价。路径空间非空的条件是两个端点同分支。选定一条路径后，其余路径由 $\Omega\operatorname{Map}(\mathbb T_X,B[1])\simeq\operatorname{Map}(\mathbb T_X,B)$ 参数化。证毕。

若给定 $D$ 上的非退化对称配对 $\eta$，则 $g=e^*\eta$。这里没有从任意李代数对推出 $\eta$ 的存在，也没有假设每个焊接都自动产生无挠联络。固定 $P$ 的公式在同构及开限制下自然，因而对 $P$ 的群胚取同伦和并做下降，可以保留不同丛及其自同构。

**可算的全局反例。** 取全纯 $X=\mathbb P^1$，$H=\mathbb G_m$，$G=\mathbb G_a\rtimes\mathbb G_m$，后者以标准权一作用在前者上。取 $P$ 为 $T_X=\mathcal O(2)$ 的标架丛，则 $D=T_X$，可取 $e=1$。李代数对的 $H$-模序列分裂，所以 $\partial=0$。但 $a_P$ 非零。事实上 $\mathcal O(2)$ 的过渡函数可取 $z^2$，其对数微分 $2\,dz/z$ 在 $H^1(\mathbb P^1,\Omega^1)$ 中非零，留数为 2，而从两个仿射图来的正则一形式在重叠处都没有 $dz/z$ 项。因此不存在这样的全纯 Cartan 形式。此反例针对全纯范畴，光滑向量丛的短正合列可以分裂。

### 2.1　全阶形式谱从哪里来

令 $Y=X\times_{BG}BH$ 表示 $Q$ 的所有 $H$-约化，$s:X\to Y$ 为 $P$ 对应的截面。$Y$ 沿 $s$ 的相对形式完备化是一个带零截面的 $X$ 上形式族。可在分裂形式模问题的范畴中写作

$$
\widehat Y_s
\simeq\operatorname{Spf}_X\widehat C_X^*(\mathfrak k_s),
\qquad \mathfrak k_s[1]\simeq D .
$$

最后一式只写底层复形。完整的 $\mathfrak k_s$ 还含控制该邻域的括号和下降数据，在局部标架下由第 1 节的同伦纤维描述 [4]。

设另外给出平坦提升 $q_{\rm dR}:X_{\rm dR}\to BG$ 以及它在 $X$ 上与 $q$ 的识别。令 $\widetilde Y=X_{\rm dR}\times_{BG}BH$。约化给出 $\mathrm{dev}:X\to\widetilde Y$。相对 $X_{\rm dR}$ 求微分就得到 $\mathbb T_X\to D$，即以该平坦联络计算的约化截面的协变导数。若它为等价，则在无穷小方向有

$$
\boxed{
\widehat{(X\times X)}_\Delta
\ \simeq\ \widehat{(X\times_{BG}BH)}_s
\quad\text{作为带截面的 }X\text{ 上形式族}.
}
$$

严格地，先在每个带标架几何点的导出 Artin 测试上应用定理 1。若在分裂形式模问题的相对对应 [1] 的适用范围内，并且两侧确为该类形式族，则上述实际映射的相对微分为复形等价，控制李代数的底层复形等价即检测李代数等价，因而得到整族等价。普通光滑代数几何下也可直接在局部平坦标架中用形式逆函数定理。在光滑微分几何中，左侧取对角形式喷射，结论有相同的逐阶解释。

几何上把相邻无穷小点 $(x,y)$ 送到 $Q_y$ 中的约化 $P_y$ 沿平坦联络搬回 $Q_x$ 的结果。该映射来自实际的平坦输运，不能仅由某个抽象的一阶同构推出。仅看到两个形式盘同构也无法反推出唯一的平坦输运。例取平行化的 $S^3$，模型群为平移群 $\mathbb R^3$，稳定子平凡。若存在平坦 Cartan 形式，它的三个余标架分量都闭。因 $H^1_{\rm dR}(S^3)=0$，每个分量均为恰当形式，其原函数在极值点的导数为零，与标架条件矛盾。

## 3　三维动力学能分类到何种程度

采用实三维定向流形，$\mathfrak s=\mathfrak{so}(3)$ 或 $\mathfrak{so}(2,1)$，固定标准不变型 $\beta$。借助三维定向体积形式将向量表示与伴随表示识别。记自旋联络为 $\omega$，非退化余标架为 $e$，记

$$
R=d\omega+\tfrac12[\omega,\omega],\qquad
T=de+[\omega,e],\qquad
\mathrm{CS}(\omega)=
\beta(\omega,d\omega)+\tfrac13\beta(\omega,[\omega,\omega]).
$$

配对和括号均包含外积。以下比较局部体拉氏量，模全微分。若有物理边界，则边界作用、极化和边界条件需要另外传递。

**假设。** 场只有 $e,\omega$。拉氏量是由这两个一形式及其外微分、常系数内部不变张量和楔积构成的三形式多项式。要求无穷小局部 Lorentz 不变至全微分。不使用逆标架、时空 Hodge 星、物质场、额外乘子或更高阶导数。

### 定理 3　三维一阶局部分类

在上述范围中，所有拉氏量唯一写成

$$
L=a\,\mathrm{CS}(\omega)
+2b\,\beta(e,R)
+c\,\beta(e,T)
+\tfrac{d}{3}\beta(e,[e,e]).
$$

这里 $d$ 作系数时为数值，作用于形式时表示外微分。记

$$
K=\begin{pmatrix}a&b\\ b&c\end{pmatrix},\quad
\Delta=ac-b^2,\qquad
\binom uv=K^{-1}\binom cd\quad(\Delta\ne0).
$$

每个 $\Delta\ne0$ 的拉氏量都来自二次李代数及其指定稳定子

$$
\mathfrak g=\mathfrak s\otimes A,\qquad
A=\mathbb R[t]/(t^2-vt-u),\qquad
\mathfrak h=\mathfrak s\otimes1.
$$

不变型为 $\beta(X,Y)\tau(rs)$，其中 $r,s\in A$，$\tau(1)=a,\ \tau(t)=b$。反之，固定上述有序基及归一化的此类非退化数据唯一给出一个拉氏量。这里保留了稳定子与商方向的尺度。

**证明一，穷尽项。** 三形式的次数只允许“一形式乘二形式”和“三个一形式”。$\mathfrak s$ 的不变二张量为 $\beta$ 的倍数，不变三张量为 $\beta(X,[Y,Z])$ 的倍数。这可由复化后自旋一表示的张量平方分解 $1\otimes1=0\oplus1\oplus2$ 看出，右边的数是自旋。分部积分使动能系数矩阵对称，故有三个系数。三次项因内部交替性与外积反对称性相消，对三个场标签对称，故有四种。

先用定理中前三项匹配全部动能系数。它们各自局部 Lorentz 不变至全微分，剩下纯三次式。在 $\delta\omega=d\alpha+[\omega,\alpha]$、$\delta e=[e,\alpha]$ 下，内部不变性消去齐次项，余量有形式

$$
\beta(d\alpha,A_1[\omega,\omega]+A_2[\omega,e]+A_3[e,e]).
$$

对紧支撑 $\alpha$ 分部积分，括号内二形式的外微分必须恒为零。独立改变 $d\omega,de$ 的一阶喷射，先取 $\omega=0$ 且 $e$ 可逆，得 $A_2=A_3=0$，再改变 $\omega$ 得 $A_1=0$。仅剩 $e^3$ 项。若整个四项组合为全微分，其 Euler 导数恒为零，独立喷射使四个系数全零，唯一性成立。

**证明二，二次李代数。** 在交换结合代数 $A$ 上定义 $[X\otimes r,Y\otimes s]=[X,Y]\otimes rs$，Jacobi 恒等式随结合律成立。由 $K(u,v)^t=(c,d)^t$，

$$
\tau(t^2)=au+bv=c,\qquad \tau(t^3)=bu+cv=d.
$$

于是双线性型在系数因子上的矩阵恰为 $K$，不变性来自 $\tau((rs)p)=\tau(r(sp))$。将 $\mathcal A=\omega+t e$ 代入此不变型的 Chern–Simons 三形式，展开并分部积分即得 $L$。这是 Mielke–Baekler 体系的一种统一写法，已有物理构造见 [6,7]。

**证明三，动力学。** 对 $(\omega,e)$ 的体变分给出

$$
K\binom{R}{T}
=-\frac12\binom{c}{d}[e,e].
$$

在 $\Delta\ne0$ 上等价于 $F_{\mathcal A}=0$。作代换

$$
r=t-\frac v2,\quad
\bar\omega=\omega+\frac v2e,\quad
\kappa=u+\frac{v^2}{4},\quad b_0=b-\frac{av}{2}.
$$

此时 $r^2=\kappa$ 且 $\mathcal A=\bar\omega+r e$。平坦性即

$$
d_{\bar\omega}e=0,\qquad
R_{\bar\omega}=-\frac{\kappa}{2}[e,e].
$$

$\bar\omega$ 由非退化余标架唯一确定为 Levi–Civita 自旋联络，时空为常曲率。原 $\omega$ 可以有常数挠率。平坦的是完整 Cartan 联络，度规曲率允许非零。证毕。

### 3.1　系数空间确实有一个相对基底

记 $\delta=v/2$。有代数簇同构

$$
\operatorname{Spec}\mathbb R[a,b,c,d,\Delta^{-1}]
\simeq
\operatorname{Spec}\mathbb R[a,b_0,\kappa,(a^2\kappa-b_0^2)^{-1}]
\times\mathbb A^1_v .
$$

正向由上式给定。逆向直接展开 $t=r+\delta$ 的矩，

$$
b=b_0+a\delta,\qquad
c=a\kappa+2b_0\delta+a\delta^2,\qquad
d=b_0\kappa+3a\kappa\delta+3b_0\delta^2+a\delta^3 .
$$

代入得 $\Delta=a^2\kappa-b_0^2$。当明确把常数联络平移视为等价且固定标架尺度时，最后一个仿射方向被消去。若物质直接耦合到原始 $\omega$ 或固定边界条件不随之变换，则不能擅自取此商。

给定参数空间 $S$ 上的一族实际平坦解 $\mathcal A_0$，若所用相对控制复形满足相应完备性与对偶假设，则平坦联络模叠沿该解族的形式邻域可记作

$$
\operatorname{Spf}_S
\widehat C_S^*\left(
\mathbb R\Gamma(M;\operatorname{ad}\mathcal A_0)
\right).
$$

这是**场的变形**的形式谱。第 2.1 节的相对谱描述**时空无穷小点**。基底和控制代数都不同。若只有参数而无选定平坦解族，则还需构造解叠并逐背景完备化。原始微分同胚鬼与 Chern–Simons 鬼的全局量子等价也不能仅从体方程推出。非退化 Palatini–Cartan 理论的 BV–BFV 结果见 [8]。

### 3.2　限制的必要性

- 若 $\Delta=0$，$\omega,e$ 的方程不能按上式同时反解。例如 $L=\mathrm{CS}(\omega)$ 不约束 $e$。
- 固定 $\kappa$，改变 $a,b_0$ 并保持 $\Delta\ne0$，平坦方程仍相同，作用配对却改变。故单靠未配对的解空间或形式盘不能选出作用量的归一化。
- 若允许逆标架、Hodge 星或额外场，就重新允许曲率平方、物质及其他项。此分类不包含这些理论。
- 这里采用无穷小规范不变性。大规范变换下的水平量子化、积分周期、反射正性和边界反常是另外的问题。

## 4　与仓库主问题的接口

由齐性模型先得到商方向的切复形。给定约化和焊接后，用定理 2 计算一阶障碍。加入平坦结构后，定理 1 和第 2.1 节给出全阶邻域的比较。三维定理 3 恰好提供一类动力学，在其非退化解上自动产生所需的平坦 Cartan 联络。

因此在这些解上可应用[基础笔记 B 节](foundations.md)中平坦伴随局部系统的限制判据。要使用[闭振幅重建](reconstruction.md)，还须提供量子积分及其带源的闭振幅。这里没有从相对形式谱本身推出 CFT。

## 参考文献

1. Calaque–Grivaux，[Formal moduli problems and formal derived stacks](https://arxiv.org/abs/1802.09556)，引言的分裂族与一般基底，以及定理 1.7。
2. Lurie，[Derived Algebraic Geometry X](https://www.math.ias.edu/~lurie/papers/DAG-X.pdf)，命题 1.2.10。
3. Nuiten，[Koszul duality for Lie algebroids](https://arxiv.org/abs/1712.03442)，定理 1.3。
4. Fiorenza–Manetti，[L-infinity structures on mapping cones](https://arxiv.org/abs/math/0601312)，移位映射锥的高阶括号。
5. Attard、François、Lazzarini、Masson，[Cartan Connections and Atiyah Lie Algebroids](https://arxiv.org/abs/1904.04915)，定理 4.5、命题 4.7。
6. Cacciatori 等，[Chern–Simons formulation of three-dimensional gravity with torsion and nonmetricity](https://arxiv.org/abs/hep-th/0507200)，§3。
7. Meusburger–Schroers，[Generalised Chern–Simons actions for 3d gravity and kappa-Poincaré symmetry](https://arxiv.org/abs/0805.3318)，§2。
8. Canepa–Schiavina，[Fully extended BV-BFV description of General Relativity in three dimensions](https://arxiv.org/abs/1905.09333)，定理 31、§5。

---

[第 6 卷 · 从边界数据检验体理论](../proofs/06-gravity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[一次 Q 流形上的 Einstein 作用量与有限量子模型](q-gravity.md)
