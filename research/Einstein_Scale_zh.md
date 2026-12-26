# 不反演 ℏ 的 Einstein 度规消元与 BDiff 收缩障碍

[相对万有迹定义](../QUANTUM_THEORY_zh.md) · [三维 Cartan 约化](Einstein_Cartan_zh.md) · [各有限次数消失的证明](Einstein_Scale_Cohomology_zh.md) · [符号检查](check_einstein_scale.py) · [粘合测试](../tests/test_einstein_scale.py)

**结论分两层。** 保留形状方向的微分时，消去整体尺度给出移位的链同伦等价，但两端在每个有限次数的上同调都为零。若只对尺度取微分，把形状保留为参数，则一次上同调可以非零。后者是另一种读出，不能代替前者。

**设定。** $M$ 为闭、非空、定向的光滑三维流形，$\ell>0$，$\Lambda=-1/\ell^2<0$。$X$ 是光滑黎曼度规在 $C^\infty$ 截面空间中的开集。用实 Bastiani 微积分，取**所有**通常的有限次光滑形式：在图中对底点与切向量联合光滑，对向量槽连续、交替、多线性。允许乘任意光滑函数，不限于局部泛函、基本形式或有紧支撑的形式。拓扑为图中取值及各阶导数在紧集上一致收敛，非负幂形式级数取逐系数拓扑，$\hbar$ 次数为零。记 $G=\mathrm{Diff}^+(M)$（用体积密度也可允许反向）。沿用总纲 $S=-I_E$ 的符号，
$$
S(g)=a\int_M(R_g+2/\ell^2)\,dV_g,\qquad a>0,\qquad
C(X,S)=(\Omega^\bullet(X)[[\hbar]],D_S),\quad
D_S=\hbar d+dS\wedge .
$$
$D_S^2=0$。这是扭曲 de Rham 读出，不宣称已构造无穷维的 BV 体积或把微分形式与多向量场作无穷维顶次对偶。等变结论可在作用群胚的神经上逐层取同一复形，再作同伦全化。除非特别说明，下文均按核除以实际像取上同调。若改取固定实数 $\hbar=h_0\ne0$，则 $e^{-S/h_0}$ 是非零闭零形式；它不是这里的形式幂级数。

## 1　原收缩不存在

粗拓扑同伦型有 $X_{hG}\simeq BG$。光滑商叠 $[X/G]\to BG$ 的相对纤维仍是度规族。把整个度规变量无损收缩到常系数底，至少要有纤维上 $C(X,S)\simeq\mathbb R[[\hbar]]$。这一要求有三个独立问题。

**几何。** 凸同伦以某个 $g_0$ 为终点。若它严格 $G$ 等变，$g_0$ 应被所有局部微分同胚保持。但支撑于一个小球的流可以固定中心并在中心有导数 $2I$，这与正定度规不相容。此点本身不排除同伦相干等变替代。

**链级。** 令 $K$ 为从恒等到常值的凸同伦积分，$c$ 为常值映射。精确地有
$$
D_S K+K D_S=\hbar(c^*-1)+dS\wedge K+K(dS\wedge -).
$$
即使作用量恒定，这只给出乘 $\hbar$ 后的差。若 $dS\ne0$，$c^*$ 也不是链映射，对 $1$ 计算即得 $D_Sc^*1=dS$ 而 $c^*D_S1=0$。

**任何替代同伦。** 令 $g=s^2\hat g$，其中 $s=\mathrm{Vol}_g(M)^{1/3}$，$\mathrm{Vol}_{\hat g}(M)=1$。则
$$
S(s,\hat g)=A(\hat g)s+B s^3,\qquad
A=a\int_M R_{\hat g}\,dV_{\hat g},\quad B=2a/\ell^2>0.
$$
对每个固定 $\hat g$，$\partial_s S=A+3Bs^2$ 在正半轴至多有一个零点。因此 $dS\ne0$ 的开集稠密。若 $D_S f=0$，模 $\hbar$ 有 $f_0dS=0$，故 $f_0=0$。逐阶归纳得
$$
\boxed{H^0 C(X,S)=0.}
$$
同样逐层同伦全化的零次也为零，而常系数 $BG$ 有非零单位。更直接地，假设任何保次数的同伦逆存在，单位必须映成非零闭零形式，矛盾。故连忘掉等变性后的纤维收缩都不存在。这个零次论证本身只排除未移位的常系数读出。

**非临界开集上的复形可缩。** 在 $dS$ 处处非零的区域可用度规诱导的 $L^2$ 梯度 $V=\operatorname{grad}S/\|\operatorname{grad}S\|^2$。闭流形上梯度是光滑 Einstein 张量密度经度规识别的张量，故此式有意义。Cartan 公式给出
$$
[D_S,\iota_V]_+=1+\hbar\mathcal L_V,\qquad
h=\iota_V\sum_{j\ge0}(-\hbar\mathcal L_V)^j,\qquad
[D_S,h]_+=1 .
$$
逆级数与 $D_S$ 交换，因被取逆的算子是上述反交换子。$V$ 自然等变。此处是闭流形的作用量，不包含有边界的任意变分。例子为 $M=S^3$：若有负 Einstein 度规，则三维常负曲率，闭性保证完备，单连通性迫使它为非紧双曲空间，矛盾。该例有显式收缩，链空间本身并非零。更一般地，即使有临界度规，[有限方向论证](Einstein_Scale_Cohomology_zh.md)仍给出每个有限次数的上同调消失，因而也排除了与常系数线的任意移位拟同构。这一加强不声称构造了严格等变的全局收缩，也不意味着数值路径积分为零。

## 2　整体尺度的链同伦等价

记 $Y$ 为单位体积度规空间，$U=\{\hat g\in Y:A(\hat g)<0\}$，$X_U=U\times\mathbb R_{>0}$。在 $X_U$ 上取

$$
r=\sqrt{-A/(3B)},\qquad S_*=-2Br^3,\qquad y=(s-r)\sqrt{2B(s+2r)} .
$$

于是

$$
S-S_*=B(s-r)^2(s+2r)=y^2/2,\qquad
\partial_s y=3B(s+r)/\sqrt{2B(s+2r)}>0 .
$$

每条纤维的像是 $(-2\sqrt B\,r^{3/2},\infty)$，包含从 $0$ 到其中任一点的线段。$s,A,r,y$ 都在 $G$ 作用下不变。$A\ge0$ 时正半轴没有驻点；$A=0$ 时的 $s=0$ 不属于场空间。不能删去 $B>0$ 的假设：例如 $A=B=0$ 时每个尺度都驻定。

**定理。** 有逐阶连续、$G$ 等变的链同伦等价

$$
\boxed{C(X,S)\simeq C(U,S_*)[-1].}
$$

右侧零形式位于一次，微分为 $-D_*$，其中 $D_*=\hbar d_U+dS_*\wedge$。这个移位只来自一个实变量。

### 2.1　含驻点截面的区域

将 $dy$ 放在最左，写 $\omega=\alpha+dy\wedge\beta$，其中 $\alpha,\beta$ 是依赖于 $y$ 的底上形式。在保持 $y$ 不变的坐标中，令 $L=y+\hbar\partial_y$，则

$$
D_S\omega=D_*\alpha+dy\wedge(L\alpha-D_*\beta).
$$

对系数定义

$$
Qf=\frac{f(y)-f(0)}y=\int_0^1 f'(ty)\,dt,\qquad T=-\partial_y Q,
\qquad H=\sum_{j\ge0}\hbar^jQT^j,
$$

$$
Pf=\sum_{j\ge0}\hbar^j(T^jf)(0)
=\left.\exp(-\hbar\partial_y^2/2)f\right|_{y=0} .
$$

$Q$ 在零处光滑。$P$ 的第二式由 $(T^jf)(0)=(-1)^jf^{(2j)}(0)/(2^jj!)$ 得到，只涉及有限阶导数，不要求 $f$ 解析。把 $P$ 的输出沿纤维作常值延拓，由 $yQ=1-\mathrm{ev}_0$ 逐阶相消得 $LH=1-P$。令 $E=\exp(-\hbar\partial_y^2/2)$，由 $Ey=(y-\hbar\partial_y)E$ 得 $PL=0$。因乘 $y$ 单射，$L$ 逐阶单射；由 $LHL=L$ 得 $HL=1$。于是

$$
p\omega=P\beta,\qquad i\eta=dy\wedge\eta,\qquad h\omega=H\beta,
\qquad pi=1,\qquad D_Sh+hD_S=1-ip .
$$

横向算子与 $P,H$ 交换，故 $pD_S=-D_*p$，$D_Si=-iD_*$。正是将 $dy$ 放在最左，才有这里的负号。

**局部性的限度。** $P$ 只读驻点截面的喷射，但 $H$ 不保持输入的支撑。在单条纤维上取紧支撑光滑函数 $f$，使它在零附近恒为一。支撑外 $[\hbar^0]Hf=Qf=-1/y$。下面先施行 $h$ 再乘截断，不能把 $h$ 当作逐阶微分算子。

**原尺度的 Jacobian。** 有 $P(y^{2j})=(-\hbar)^j(2j-1)!!$、$P(y^{2j+1})=0$，不是正实轴上的收敛 Gaussian 积分。由于 $ds=(\partial_y s)dy+d_U s$，$Z=p(ds)=P(\partial_y s)$。对 $x=s-r$ 用 $y=x\sqrt{6Br}\sqrt{1+x/(3r)}$ 作局部级数反演，得

$$
[\hbar^j]Z=\frac{(-1)^j(2j-1)!!}{(6Br)^{j+1/2}(3r)^{2j}}
\binom{-(2j+1)/2}{2j},\qquad (-1)!!=1.
$$

特别地，

$$
Z=\frac{1}{\sqrt{6Br}}\left(1-\frac{5\hbar}{144Br^3}+\frac{385\hbar^2}{41472B^2r^6}+O(\hbar^3)\right).
$$

独立校验：在以 $A<0$ 为自由参数、$B$ 固定的标量族中，对 $ds,s\,ds$ 用链映射得 $p(s\,ds)=(\hbar\partial_A+r)Z$、$p(s^2ds)=(\hbar\partial_A+r)^2Z$。由 $pD_S1=0$ 又有 $p(s^2ds)=r^2Z$，故 $\hbar Z''+2rZ'+r'Z=0$，撇号指 $\partial_A$。这里不把 $A$ 假设为度规空间上的局部坐标。

### 2.2　过渡带上的修正

令 $V=\{\partial_s S\ne0\}$；$X_U,V$ 覆盖 $X$。在 $V$ 上取 $V_s=(\partial_s S)^{-1}\partial_s$，由第 1 节得

$$
k=\iota_{V_s}(1+\hbar\mathcal L_{V_s})^{-1},\qquad D_Sk+kD_S=1 .
$$

**这里**的逆级数及 $k$ 逐阶是有限阶微分算子，保持支撑。取 $\chi=\chi_0(A/(3Bs^2))$，其中 $\chi_0$ 在 $-1$ 的邻域恒为一，支撑紧含于 $(-3/2,-1/2)$。则 $\operatorname{supp}\chi\subset X_U$，$\operatorname{supp}(1-\chi)\subset V$。特别地，在每个 $s>0,A=0$ 的点附近 $\chi$ 恒为零；不要求趋向缺失端点 $s=0$ 时有一致界。

记 $\partial F=D_{\rm out}F-(-1)^{|F|}FD_{\rm in}$，目标用上述移位微分。仍以 $p$ 表示先限制到 $X_U$ 再投影。令

$$
i_0=\chi i,\quad i'=i_0-k\partial i_0,\quad h_0=\chi h+(1-\chi)k,
\qquad R=1-i'p-\partial h_0,\quad h'=h_0+kR .
$$

1. $\partial i_0=\hbar d\chi\wedge i$ 的输出支撑在过渡带 $\operatorname{supp}d\chi\subset X_U\cap V$。由 $k$ 的局部性，$k\partial i_0$ 可延零。由 $\partial k=1$、$\partial^2=0$ 得 $\partial i'=0$。驻点截面附近 $i'=i$，故 $pi'=1$。
2. 在重叠区展开 $\partial h_0$，得到

$$
R=\hbar\left[k(d\chi\wedge i)p-d\chi\wedge(h-k)\right].
$$

两项的**输出**都支撑在过渡带；第二项在 $h$ 之后乘 $d\chi$。在重叠区外，由 $\chi=1$ 的平台或 $\chi=0$ 的邻域直接得 $R=0$。于是 $kR$ 也可延零。由 $\partial R=0$ 得 $\partial(kR)=R$，即

$$
pi'=1,\qquad 1-i'p=D_Sh'+h'D_S .
$$

以上的乘法、拉回、有限次求导和紧区间参数积分逐阶连续，支撑条件保证了各处的延零。这样不需要对非局部的 $H$ 作支撑假设。

### 2.3　等变性与剩余方程

在作用群胚第 $p$ 层 $G^p\times X$ 取**总微分形式**，$S$ 从 $X$ 拉回。作用仅改变形状，且形状变换与 $y$ 无关。纵向向量场在各面、退化映射下相关，截断不变，上述算子与相应拉回交换。令 $q$ 为形式次数，$\partial_{\rm simp}$ 为面拉回的交错和。全化微分取 $D_S+(-1)^q\partial_{\rm simp}$。降一次的同伦与第二项反交换，目标总复形按同一约定整体移位。由此得到神经全化的比较，并未将全化认作严格不变子复形。

$dS_*=r\,dA$，且 $dS=dS_*+y\,dy$。单位体积总标量曲率的临界方程仍在，补上尺度方程恢复指定宇宙常数的 Einstein 方程。**保留方程不等于保留非零上同调。** [完整证明](Einstein_Scale_Cohomology_zh.md)表明 $C(X,S)$ 在每个有限次数都正合，故 $C(U,S_*)[-1]$ 也如此。

## 3　只把尺度作为变量时，能读出什么？

若要记录每个形状上的尺度类，改用投影 $X\to Y$ 的相对形式。把形状当参数，仅对 $s$ 取微分。令 $\mathcal F=C^\infty(X)[[\hbar]]$，取两项复形

$$
C_{\rm vert}:\quad \mathcal F\xrightarrow{D_{\rm vert}}\mathcal F\,ds,\qquad
D_{\rm vert}f=(\hbar\partial_s f+(A+3Bs^2)f)\,ds .
$$

**命题。** $H^0(C_{\rm vert})=0$，且作为形状函数的模，

$$
\boxed{H^1(C_{\rm vert})\cong C^\infty(U)[[\hbar]],\qquad
[f\,ds]\longmapsto P(f\,\partial_y s).}
$$

**证明。** 零次同第 1 节。第 2 节的构造仅保留相对微分后，底上微分为零，$dy$ 改为 $d_s y=(\partial_s y)ds$。相对二形式为零，故 $\partial i_0=\hbar d_s\chi\wedge d_s y=0$，逆映射为 $F\mapsto[\chi F\,d_s y]$，在 $X_U$ 外延零。任意 $F$ 不需要在 $A=0$ 处延拓。平台保证 $pi_0=1$，而 $h_0+kR$ 的同伦恒等式仍成立，所以投影为零当且仅当该相对一次形式恰当。

例如 $U\ne\varnothing$ 时，$[\chi\,d_s y]$ 的投影为 $1$，是非零类。取闭双曲曲面与圆的乘积，先将乘积度规归一到体积一，再把曲面度规乘 $\lambda^2$、圆度规乘 $\lambda^{-4}$。总体积不变，$A(\lambda)=\lambda^{-2}A(1)<0$。沿该族 $D_*1=r\,dA\ne0$，可见这一相对单位甚至不是剩余微分下的闭元。该命题**改变了复形**，不提供完整引力理论的非零观测量。

## 4　匹配、边界与相对迹

**先匹配再消元。** 将闭体分成有限多片，固定无角点的切口，保留完整匹配的光滑领圈。对不重计的体积分，相反外法向使内切口两侧的 GHY 项相消；按开覆盖积分则须计入重叠修正。将作用量和形式都拉回同一匹配空间，$S=\sum_i S_i$，且

$$
D_{S_1+S_2}(\alpha\wedge\beta)=D_{S_1}\alpha\wedge\beta+(-1)^{|\alpha|}\alpha\wedge D_{S_2}\beta .
$$

这是不同扭曲之间的配对，不是说同一个 $D_S$ 是楔积导子。对整体缩放保留**同一** $s$，用总体积归一化形状。边界外曲率迹乘 $s^{-1}$、面积乘 $s^2$，故各片有 $S_i=sA_i+s^3B_i$，其中 $B_i=B\,\mathrm{Vol}_{\hat g}(M_i)$，$\sum B_i=B$。在固定匹配图上先加总再施行一次 $p$，结合律保证结果与重分组无关；重排形式需计入 Koszul 符号。固定切口时只对保持切口和匹配数据的群谈严格等变。对更大的群须把切口一同搬运。

**先独立消元会改变问题。** 若各 $B_i>0,A_i<0$，令 $r_i=\sqrt{-A_i/(3B_i)}$，则

$$
\sum_i S_i(s)-\sum_i S_i(r_i)=\sum_i B_i(s-r_i)^2(s+2r_i)\ge0 .
$$

共同最小值等于独立最小值之和当且仅当所有 $r_i$ 相同。例如 $s^3-3s,s^3-12s$ 给出独立值 $-18$、共同值 $-5\sqrt{10}$；改为 $s^3-3s,2s^3-6s$ 则两者均为 $-6$。若某片 $A_i\ge0$，它单独的下确界在正半轴上不取到。这只是共享参数的检验。固定领圈度规时整体缩放不是单片的相对纵向变量。

**结论边界。** 未线性化的 $[X/G]\to BG$ 仍保留度规族与作用量标记。这里没有从常系数收缩得到几何相对迹等价，也没有从固定匹配图推出任意切口的相对量子推前。自由外边界或角点还须处理边界作用、边界荷与可能的新尺度项。本文未证明真空测度、连续相对积分、全部 Hochschild 迹或完整 Einstein 振幅保持。

## 5　公式来源和复算

- 一维多项式投影和同伦与 [Cattaneo–Mnev，§4.2.1，(98)–(100)](https://arxiv.org/abs/2605.30558v2) 的公式相符，需将其 $i\hbar$ 换为 $-\hbar$ 并调整分次。这不替代上述光滑半轴、移动驻点和无驻点区域的粘合证明。
- 非临界区的形式逆可与 [Li–Li–Saito，引理 2.12、推论 2.13](https://arxiv.org/abs/1311.1659v3) 对照。该文的复几何及多向量模型与这里不同。带边界的 BV 推前另见 [Cattaneo–Mnev–Reshetikhin，定理 2.9、推论 2.12](https://arxiv.org/abs/1507.01221v2)。

在仓库根目录运行：

```sh
python -B research/check_einstein_scale.py
python -B -m unittest discover -s tests -p 'test_einstein_*.py' -v
```

第一条需 SymPy；第二条只用标准库。有限检验覆盖坐标方向、Jacobian、共形 Hessian、移位符号、过渡带修正、相对投影和有限 Koszul 块，不能替代无穷维证明。
