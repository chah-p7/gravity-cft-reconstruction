# 三维 Einstein 晶体的形式 Cartan 约化与边界荷障碍

[量子晶体与相对万有迹](../QUANTUM_THEORY_zh.md) · [虫洞相对标记](Ising_Wormhole_zh.md) · [有限检查](check_cartan_reduction.py)

**范围。** 定向三维欧氏、$\Lambda=-1/\ell^2$，在一个非退化 Einstein 解的形式邻域工作。取有限好覆盖的紧致体或有限型核心；内部切口取开双侧领圈。外边界可以固定整个领圈的背景及其识别，取同伦纤维。若要求保留任意外边界变换，另见第 6 节。微分同胚只取约化后为恒等的形式变换，不商去大微分同胚。本文的 Einstein 变形问题是局部 Einstein 方程、Noether 恒等式与局部微分同胚的经典 BV 层，其切复形用局部密度对偶。未指定数值路径积分。

**主结论。** 在这个范围内，(i) 存在局部显式收缩，除 Killing 层外其余方向可缩；(ii) 全部 Artin 提升族与平坦联络在给定 holonomy 的形式完成等价；(iii) 由此得到带切口的空间值几何相对迹和自由链化的等价，兼容任意次切割，并保留闭切面上的经典配对。若坚持把带角点边界的所有规范方向同时压到普通有限维平坦模空间且保持边界荷，存在无限秩反例。带正则化的物理量子积分不由 (i)–(iii) 推出。

## 1　从度规到一阶系统的代数消元

取定向正交标架丛和焊接形式 $e$，写 $E=e/\ell$。采用 $J_u v=u\times v$，$[J_u,J_v]=J_{u\times v}$，$P_u=iJ_u$，$[P_u,P_v]=-J_{u\times v}$。定义
$$
A=J_\omega+P_E,\qquad
F_A=J_{F_\omega-\frac12[E,E]}+P_{D_\omega E}.
$$
这里括号包含外积。第一项给曲率 $-1/\ell^2$，第二项给零挠率。在三维，Einstein 方程与常截面曲率方程等价。注意 Cartan 几何还带 $SO(3)$ 约化与非退化焊接形式；平坦主联络取在延拓的 $PSL(2,\mathbb C)$ 丛上，只比较给定解附近。

先从一阶作用量
$$
S_1=\kappa\int_M\left(\langle E\wedge F_\omega\rangle
-\tfrac16\langle E\wedge[E,E]\rangle\right)
$$
检查引入额外场的代价。$\kappa$ 吸收作用量的单位及总体符号。令 $K=\omega-\omega(E)$，$\omega(E)$ 由零挠率决定。展开曲率并积分分部，有
$$
S_1=S_1(E,\omega(E))+\frac\kappa2\int_M\langle E\wedge[K,K]\rangle
-\kappa\int_{\partial M}\langle E\wedge K\rangle .
$$
第一项是相应归一的度规体作用量。外边界变分原理所需的 GHY 项须另计。切口的最后一项在匹配场上因取向相反而消去，不可在单片上直接抹掉。

**逐点同伦。** 挠率对 $K$ 的导数为 $\mathcal L_E K=[K,E]$。在 $E$ 的单位基中，令 $Y=*_{E}[K,E]$，将一形式的三个内部向量作为列。叉积恒等式给出
$$
Y=(\operatorname{tr}K)I-K^{\mathsf T},\qquad
K=\tfrac12(\operatorname{tr}Y)I-Y^{\mathsf T}.
$$
故 $K\to$ 挠率这一块的同伦就是上式逆映射，反向以外取零。这个公式无需 Green 函数。对标量、无迹对称、反对称方向，星号后的算子特征值分别为 $2,-1,1$，重数 $1,5,3$，行列式为 $-2$。它是标架归一基中的代数值，不是泛函行列式。

对标架变化写 $\delta E=E u$。旋转参数与 $u$ 的反对称部分逐点一一对应，逆映射由反对称投影和叉积识别给出。对偶的 Noether 对取转置逆；对称部分是度规变化的一半（按 $E$ 归一）。若微分同胚也改变反对称部分，先以旋转参数减去其反对称贡献作三角换元。$K$ 在背景上为零，旋转与微分同胚对它的线性规范变分均为零。在 $(E,K)$ 坐标中体 Hessian 的混合块为零。因此线性化的一阶复形分裂为度规复形及上述可缩对，投影 $p$、包含 $i$ 满足 $pi=1$。这是局部微分算子分裂，固定整个领圈时也保持相对条件。

## 2　局部微分同胚的收缩与不可消去的核

复形暂用鬼参数在零次的分级，切复形再移位 $[1]$。在平坦背景，Cartan 公式
$$
\mathcal L_\xi A+D_A\lambda=D_A(\lambda+\iota_\xi A)+\iota_\xi F_A
$$
将旋转和向量场参数变为 $(\lambda+\iota_\xi\omega,\iota_\xi E)$。因 $E$ 可逆，这是同构。取不变非退化形式 $B(J_u,P_v)=u\cdot v$，其余两种同类配对为零。一阶体方程为 $F_A=0$，Hessian 是 $B$ 配对下的 $D_A$，最后的恒等式是线性 Bianchi，用鬼参数换元的对偶识别。于是第 1 节的 $i,p$ 可视为度规复形与
$$
C_A=(\Omega^\bullet(M,\operatorname{ad}A),D_A)
$$
间的链映射。这里只用壳上线性化，离壳不能把 $\iota_\xi F_A$ 删去。

在以 $x$ 为中心的测地凸球 $U$，用背景解的指数映射 $F_s(y)=\exp_x(s\exp_x^{-1}y)$。以平坦输运平凡化系数，定义
$$
H_A\alpha=\int_0^1\iota_{\partial_s}F^*\alpha\,ds,\qquad
D_A H_A+H_A D_A=1-j_x\mathrm{ev}_x .
$$
$\mathrm{ev}_x$ 仅取零形式在 $x$ 的值，$j_x$ 为平行延拓。等式是对带系数 Cartan 公式积分。于是度规侧的显式同伦为
$$
\boxed{h_{\rm Ein}=p H_A i,\qquad
d h_{\rm Ein}+h_{\rm Ein}d=1-pj_x\mathrm{ev}_x i.}
$$
平行参数经逆鬼换元成为 Killing 场及相应标架补偿。它们恰是零次核，维数六。特别地在正次数闭元上 $d h_{\rm Ein}$ 为恒等；在零次只能恢复模 Killing 的参数。这个结论也与 [Calabi 复形的 Killing 层解释](https://arxiv.org/abs/1409.7212) 相容。

**内禀性的准确含义。** 挠率逆映射完全自然，径向同伦对带中心的背景等距映射自然。忘掉中心后可在凸球内连续插值，并对参数单形积分得到高阶同伦。不能要求一个与所有开限制严格交换的无基点投影到平行截面。若有这种投影，支撑在真子球内的截面会投成在某个开集为零的平行截面，因而全零。用局部有限分割统一分解平行截面，按限制局部有限性应用投影，即与投影在平行截面为恒等矛盾。下一节用规范的层拟同构完成粘合，不需要把局部 $H_A$ 强行拼成严格自然算子。

## 3　从切复形到所有形式提升

线性复形同调相同本身不足以比较非线性提升。这里使用两边共有的严格局部模型。记 $\mathfrak k$ 为背景的局部 Killing 李代数层，放在次数零。局部等距图到 $\mathbb H^3$ 将它识别为 $\mathfrak{so}(3,1)$ 的局部系统，换图由等距变换的伴随作用给出。采用使基本向量场保括号的作用符号，若采用左作用的正基本场须乘负号。Cartan 侧同一局部系统就是平行伴随截面。

令 $\mathfrak l_{\rm Ein}$ 为度规解处展开的经典 BV $L_\infty$ 层。这里具体取普通闭合微分同胚代数、度规张量的 Lie 导数作用、Einstein 作用量的标准余切 BV 实现。存在自然的严格箭头
$$
\mathfrak l_{\rm Ein}\ \longleftarrow\ \mathfrak k\
\longrightarrow\ \Omega^\bullet(\operatorname{ad}A).
$$
左箭头把 Killing 场放进鬼参数。其一元微分为零，二元括号为向量场括号。三个及更多零次输入的括号落在负次，故为零；也可从 $Q\xi=\pm[\xi,\xi]/2$ 直接看出。右箭头为平行截面包含。第 2 节证明两箭头在足够小的开集都是拟同构。这里是层拟同构；在大开集上以普通全局 Killing 场替代导出截面会给出错误答案。

对任意有限局部 Artin 微分分次代数 $R$，极大理想 $\mathfrak n$ 幂零。取同伦下降后的导出截面，张量 $\mathfrak n$ 并应用 Maurer–Cartan 单纯集。两箭头仍为等价：也可按 $\mathfrak n^j/\mathfrak n^{j+1}$ 逐层提升，每个小扩张的障碍、提升和自同伦由相同线性纤维复形控制。参见 [Getzler 的幂零高阶 Lie 理论](https://arxiv.org/abs/math/0404003)。故自然地有
$$
\boxed{\widehat{\mathrm{Ein}}_{g_0}(R)\simeq
\operatorname{MC}_\bullet(R\Gamma(M,\mathfrak k)\otimes\mathfrak n)
\simeq\widehat{\operatorname{LocSys}}_{G,\rho}(M)(R),\quad
G=PSL(2,\mathbb C)_{\mathbb R}.}
$$
右端取 Betti 导出映射叠 $\operatorname{Map}(M_B,BG)$ 在指定点的带识别完成，使用整个同伦型。若 $M$ 有高阶同伦，则只记 $\pi_1$ 一般会遗漏导出方向。非退化是开条件，在给定非退化点的幂零提升中自动保持。没有由此得到不同发展映射、大微分同胚或不连通鞍点之间的全局等价。

**有限模型。** 对适配切口的有限三角剖分 $K$，在单形上平行平凡化，用积分 $P$、Whitney 延拓 $I$ 和 Dupont 同伦 $H$ 作分片 de Rham 收缩。面间过渡为常数，故与面限制相容。光滑形式先经分片形式的拟同构。将括号按同伦转移公式传到
$$
C^\bullet(K;\operatorname{ad}\rho).
$$
二元项为 $P[Ia,Ib]$，更高项按根树在内边插 $H$，叶取 $I$，根取 $P$，带标准 Koszul 符号。各 Artin 阶树和有限。底分次向量空间总维数 $6\sum_j\#K_j$，不意味着高括号截断。共同细化经同一导出截面模型比较。相对固定领圈时取限制映射的同伦纤维，线性模型为相对上链。区间两端固定时 $H^1(I,\partial I)=\mathbb R$，提醒我们不能对相对问题直接套绝对 Poincaré 引理。

## 4　相对万有迹与高阶缝合

本节使用仓库总纲第 3 节的**几何**定义。对带指定背景和匹配见证的区域，记 $X_M$ 为形式提升族，$B_i$ 为开领圈提升族。令标记为单位空间族，或从共同 Killing 层模型自然拉回的空间族，例如选定回路和表示后的 holonomy 类函数。对每个 $R$，
$$
K_M=(r_0,r_1)_!\mathcal S_M,\qquad
\mathbb U^{\rm geom}(\check M)=\int^{b\in B}K_M(b,b).
$$
这里 $!$ 是切片中的依赖和。第 3 节的箭头对所有开领圈限制自然，因而首先给出**整个限制图**的等价。两片缝合时
$$
X_{M_1\cup M_2}\simeq X_{M_1}\times^h_{B}X_{M_2}
$$
由层下降得到。指定外部数据时再取纤维，极限交换。空间切片沿等价的拉回仍是等价，依赖和与之交换。于是开核在两种模型中相等价，自缝合对角同伦拉回后的依赖和亦然。多切口同时取极限，任何分组都代表同一极限；其比较的相容性由极限泛性质给出。对核的多重 bar 逐轴实现是同一余极限，故得到全部高阶复合比较。等价对 $R$ 自然，亦可取自由链化，因为它保同伦余极限并对空间乘积有相干 Eilenberg–Zilber 比较。此论证先比较场图后取迹，没有把量子等价列作输入。

对一般标记，若只是把 Einstein 标记沿等价输送到另一侧，所得当然同迹，却不能断言它等于另行选出的标准 Cartan 量子标记。下一节单独核对作用量的经典局部密度及其边界变分。

## 5　经典作用与切口荷

在局部标架中取 $\mathrm{CS}_B=\tfrac12 B(A\wedge dA)+\tfrac16 B(A\wedge[A,A])$。展开得到
$$
\mathrm{CS}_B(A)=\langle E\wedge F_\omega\rangle-
\tfrac16\langle E\wedge[E,E]\rangle-\tfrac12 d\langle\omega\wedge E\rangle.
$$
所以在指定平凡化下两侧作用量的差是明确的边界原函数。对匹配内领圈取向翻转，原函数抵消。固定外领圈时保留同一端点原函数。这个局部公式不解决换标架时的全局相位或任意外部边界条件。经典扩展 BV–BFV 中三标架引力与非退化 BF 在各余维的强等价，含宇宙学项，见 [Canepa–Schiavina §§4–5](https://arxiv.org/abs/1905.09333)。这里区分经典正则变换与量子测度不变。

取切面 $\Sigma$，以取向约定使辛形式为
$$
\Omega_\Sigma(a,b)=\kappa\int_\Sigma B(a\wedge b).
$$
代入 $a=J_{\delta\omega}+P_{\delta E}$ 即为一阶系统的交叉配对。原函数只改变势的恰当变分。闭面上平坦切向量满足 $D_A b=0$，故
$\Omega_\Sigma(D_A\alpha,b)=0$。在 $H^1$ 上得到局部系统的杯积配对，de Rham 比较保持它。具体地，在闭亏格 $g\ge2$ 曲面上若 $H^0=0$，由对偶性 $H^2=0$，按欧拉示性数得实维 $12g-12$，不是零。相对复形的正合三角还给出行列式线
$\det C_M\otimes\det C_{\Sigma}\simeq\det C_{M_1}\otimes\det C_{M_2}$
（在相应匹配背景上）。这是线的比较，不是选定截面、范数或数值积分。

## 6　原命题在自由角点的反例

若 $\partial\Sigma\ne\varnothing$，允许非零边界规范参数，分部积分给
$$
\Omega_\Sigma(D_A\alpha,b)=\kappa\int_{\partial\Sigma} B(\alpha,b)
\quad(D_A b=0).
$$
在平坦圆盘切面用平行标架，令 $B(X,Y)=1$，取边界参数 $\alpha_m=X\cos m\theta,\ \beta_n=Y\sin n\theta$，正整数 $m,n$。它们可用半径的相应幂光滑延拓。于是
$$
\boxed{\Omega_\Sigma(D_A\alpha_m,D_A\beta_n)=
\kappa\pi n\,\delta_{mn}.}
$$
两方向在普通未标架平坦模空间中都为零，但配对无限秩。因此任何只依赖有限维普通平坦模空间的二形式都不能拉回为这个配对。若要求保留这些角点荷，必须保留边界标架或相应电流自由度，或者改变可允许的规范群。对消失于边界的参数此障碍自动为零。对实际固定边界的度规问题，法向移动不属于保边界微分同胚；不能用 $E$ 的可逆性把任意 Cartan 平移自动认作这种规范。这个反例针对自由边界读出，不声称闭切面也有同一障碍。

## 7　可缩、商叠与余纤维的区别

在固定流形上，所有黎曼度规的拓扑空间是凸的。取拓扑同伦型后，投影
$\mathrm{Met}(M)_{h\mathrm{Diff}(M)}\to B\mathrm{Diff}(M)$
的同伦纤维可缩，因而是弱等价。无须存在等变选定的背景度规。在光滑叠上，商由作用群胚的神经作几何实现并叠化。测试点上的态射是等距同构，光滑路径不是自动的同构。闭三维流形上 $g$ 与 $4g$ 的体积相差八倍，不能同构。即使取拓扑同伦型，$B\mathrm{Diff}(M)$ 也一般不是点。

稳定线性化后才出现熟悉的余纤维
$$
\mathbb T_{[\mathrm{Met}/\mathrm{Diff}],g}
\simeq\operatorname{cofib}\bigl(\Gamma(TM)\xrightarrow{\xi\mapsto\mathcal L_\xi g}\Gamma(S^2T^*M)\bigr).
$$
它取无穷小轨道映射的锥，而非先把度规的拓扑同伦型线性化。导出临界问题另有 Hessian 与恒等式。即使 $\mathrm{Met}$ 的拓扑型平凡，其上的函数 $S$、非零变分及临界叠也不由这个拓扑型决定。晶体需要保存各幂零测试对象上的提升与标记。

**复算与限制。** 运行 `python check_cartan_reduction.py` 检查挠率算子、鬼参数变换和角点配对。没有证明全局离壳积分、重整化 BV 拉普拉斯、量子主方程、边界量子中心项或非微扰总振幅相等。手征边界条件、鬼场测度、量子反项、非紧模空间上的积分循环与大规范群权重均需另外控制。
