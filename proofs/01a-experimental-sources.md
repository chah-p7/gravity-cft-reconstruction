# 1A　局域源、实验商与部分路径积分

[总纲](../README.md) · [局域决定性](01-local.md) · [标量场的点源检验](../notes/scalar-axioms.md) · [相对模类](03b-relative-anomaly.md)

哪些随位置变化的关系在所有探针下成立？哪些已经涂抹的插入在所有外部背景下为零？第二个核可能严格更大。下文给出判据和反例，再转向场构型方向的分部积分。

相干插入图 $B_M$ 对应[详证 §1](../notes/universal-trace-theory.md) 中的 $E_M$。每个位置类型有自己的参数空间 $X$，例如 $M^n$。采用上链次数。保留时空结构、允许的源及生成场标签。

## 1　实验商与消解

设 $C[-]$ 遍历允许的单孔外部背景。令 $f\sim g$ 当且仅当 $Z(C[f])=Z(C[g])$ 对每个背景成立。若背景对复合和并置封闭，则不可见过程组成张量理想 $N$。把 $bfa$ 或 $f\otimes h$ 放入背景，仍得到一个关于 $f$ 的背景。记线性商为 $q:\mathcal P\to\mathcal P/N$。

**求逆的限度。** $W=q^{-1}(\mathrm{Iso})$ 是饱和类，因为 $q$ 经过局部化。单独倒置 $W$ 可能保留不可见箭头。以对偶数代数和读出 $a+b\epsilon\mapsto a$ 为例，允许任意左右乘子。$W$ 已由单位组成，但 $\epsilon$ 仍非零。若在加性范畴内每个不可见箭头都经实验零对象分解，则加性局部化恢复实验商。因为倒置每个 $K\to0$ 的加性函子都消掉这些分解。

**高阶剩余。** 在两个对象 $X,K$ 的线性范畴取 $a:X\to K,b:K\to X$，$ab=ba=0$，其余仅有恒等与线性组合。在 [Drinfeld 商](https://arxiv.org/abs/math/0210114) 中添加 $|h|=-1,dh=1_K$。此时 $bha$ 闭，唯一可能贡献边界的 $bh^2a$ 微分为零，故 $H^{-1}(X,X)$ 多出一维。只看普通实验商不能决定该类。这个算例只处理串行复合。

## 2　有限阶微分模的精确判据

固定 $r$ 个局域场标签。令 $u_P$ 为外探针读出的分布列，$\mathcal J$ 为在所有这些分布上消失的微分算子行构成的关系层。定义左模 $\mathcal M=\mathcal D_X^r/\mathcal J$。外探针保持固定，或已指定其运输。将插入对函数乘法和导数封闭后，点场实验商就是这个模，因为 $D\mapsto(Du_P)_P$ 的核为 $\mathcal J$。

选局部有限秩自由消解，假定它在所用开集计算导出张量与紧支撑截面。记

$$
C(U)=R\Gamma_c(U,\mathrm{Dens}_X\otimes_{\mathcal D_X}^{\mathbf L}\mathcal M),
\qquad C^{-1}\xrightarrow{T} C^0=\Gamma_c(U,\mathrm{Dens}_X^r).
$$

$T$ 由分部积分给出。设 $N_U=\{f:\langle u_P,f\rangle=0\ \forall P\}$，$B^0_{\rm op}=C^0/N_U$。涂抹后的外部操作不得再访问源的内部制作步骤。于是

$$
0\to N_U/\operatorname{im}T\to H^0 C(U)\to B^0_{\rm op}(U)\to0.
$$

**判据。** 最后一箭是同构，当且仅当以下两项都成立。

1. $\operatorname{im}T$ 在通常测试密度拓扑下闭。
2. 探针响应的线性包在 $\ker T'$ 中弱星稠密，$T'$ 为分布转置。

**证明。** 分部积分给 $\operatorname{im}T\subset N_U$。两边取连续零化子，分别得到 $\ker T'$ 和探针线性包的弱星闭包。Hahn–Banach 分离给出等价。若只取 Hausdorff 商，第一项由取闭包替代。探针能分离已制备的态，不保证它们能逼近所有分布解。

**支撑表述。** 允许任意局域线性辅助源操作 $R$，要求不扩大支撑、与限制相容且对每个输入都产生不可见源。要求不可见性在各子开集和外部背景中成立。则这些操作的紧支撑像的有限和恰为 $\operatorname{im}T$。由 [Peetre 定理 3.1](https://arxiv.org/abs/1411.7499)，$R$ 局部有限阶，故其形式转置给出 $\mathcal J$ 的关系，由所选消解局部分解。对输入作有限单位分解即可。反向取 $T$ 本身。逐级对闭源重复此论证，若每级关系均能这样生成，则 $C$ 无负次上同调。这要求对辅助关系再作检验。

若独立物理图在基底上是 $B^0_{\rm op}$ 的纯消解，且上述逐级生成性成立，零次识别给出逐项等价。升级为 $B_M$ 的比较还需联合插入及所有缝合面的相容识别。两边满足相同 Weiss 余下降时，可调用[第 1 篇 §4](01-local.md)延拓。已有相干比较时，其纤维图取余极限就是全局比较的纤维，因为稳定范畴中余极限正合。

## 3　两个非共形检验

**单质量。** 在 Minkowski 空间的因果凸双锥 $U$ 中，取 $P=\Box+m^2$，$E=G_{\rm ret}-G_{\rm adv}$。允许的线性探针能测 $\langle g,Ef\rangle$，例如比较场的两种次序。若 $Ef=0$，则 $h=G_{\rm ret}f=G_{\rm adv}f$ 的支撑包含于 $\operatorname{supp}f$ 的因果菱形，故 $h$ 紧支于 $U$ 且 $f=Ph$。反向由 Green 恒等式得到。紧支撑齐次解为零，参见 [Bär 定理 3.22](https://arxiv.org/abs/1310.0738)。

还须检验未涂抹关系。空间紧的齐次解 $u$ 可由过渡于两个 Cauchy 面之间的截断 $\chi$ 制备，$E P(\chi u)=u$，这里 $\chi$ 由零变一。用时间微分右除 $P$，消去所有解的算子写成 $RP+A+B\partial_t$，后两系数为纯空间微分算子。任意两组紧支撑初值迫使 $A=B=0$。因此实验左模为 $\mathcal D/\mathcal DP$，涂抹复形 $[C_c^\infty(U)\xrightarrow P C_c^\infty(U)]$ 消解线性在壳源商。这不决定 CCR 和真空。

**稀疏无限质量谱。** 取独立自由标量场 $\phi_n$，聚合标签 $\Phi=\sum c_n\phi_n$，非零 $c_n$ 充分迅速衰减，使之为温和广义自由场。外部可分别检验各质量，内部标签限于聚合场及其有限阶微分。任何消去全部响应的微分算子在每点的全符号都消去各质量壳上的平面波。固定空间动量，时间动量有无限多个不同根，故多项式恒为零。于是 $\mathcal M_\Phi=\mathcal D$。

取紧支撑 $f_0$，积分为一。递归选严格递增的 $m_n$ 充分大，使

$$
f_n=(1+\Box/m_n^2)f_{n-1},\qquad
\|f_n-f_{n-1}\|_{C^n}<2^{-n}.
$$

支撑不扩大，故 $f_n\to f_\infty$ 于测试函数空间，且积分仍为一。对每个 $k$，从 $n\ge k$ 开始 $f_n$ 都含 $\Box+m_k^2$ 因子。分布连续性给 $\phi_k(f_\infty)=0$，故 $\Phi(f_\infty)=0$，但自由微分模的零次涂抹仍保留这个源。可取可数个逐渐缩小支撑的初值，在第 $n$ 步同时控制前 $n$ 个初值，得到同一谱在任意小盘上的例子。这里用在壳算符复合，不把重合的时序接触项一并置零。

## 4　欧氏路径积分下的实验商

给定概率测度 $\mu$，$\mathscr H=L^2(\mu)$，外部数据生成 $\mathscr F_{U^c}$。若外探针在 $L^2(\mathscr F_{U^c})$ 稠密，则全部不可见量等于条件期望 $Q_U$ 的核。对 $U\subset V$，塔式律给 $Q_VQ_U=Q_V$。把内部量的外部条件期望降为边界函数，还需要区域 Markov 性。内部插入空间 $\mathscr A_U$ 的实验商是 $Q_U(\mathscr A_U)$。

设 $\nabla_U$ 是稠密定义的闭内部场导数。则

$$
\ker Q_U=\overline{\operatorname{im}\nabla_U^*}
\quad\Longleftrightarrow\quad
\ker\nabla_U=L^2(\mathscr F_{U^c}).
$$

两边取正交补即证。若有条件 Poincaré 界 $\|A-Q_UA\|\le c\|\nabla_U A\|$ 且外部量均在导数核中，则值域闭。令 $L_U=\nabla_U^*\nabla_U$，在核的正交补上取逆，对不可见 $A$ 有 $A=\nabla_U^*\nabla_U L_U^{-1}A$。原像未必是局域多项式。若只用圆柱泛函，还须检验伴随算子的核心。

若有限维坐标下密度正比于 $e^{-S/\hbar}$，常方向 $h$ 给 $\hbar\nabla_U^*(A h)=A\partial_h S-\hbar\partial_h A$。这是场空间的 Schwinger–Dyson 关系。若探针也随 $h$ 变化，分部积分须保留探针导数。

**高斯全次数模型。** 对条件均值中心化并标准化后的独立高斯坐标 $\eta_i$，取 $a_i=\partial_i$、$a_i^\dagger=\eta_i-\partial_i$，$b_i^\dagger,b_i$ 分别为外乘、收缩。置 $d=\sum a_i^\dagger b_i$、$s=\sum a_i b_i^\dagger$。由交换与反交换关系，$ds+sd=N$ 为 Hermite 次数与外次数之和。令 $H=sN^{-1}$ 于正次数并在零次数取零，得

$$
dH+Hd=1-Q_U.
$$

此处 $Q_U$ 在正外次数取零。有限维多项式上逐项成立，在标准高斯 chaos 的 Hilbert 完成中，$\|s v\|\le\sqrt n\|v\|$ 对 $Nv=nv$ 成立，故 $H$ 有界，取闭微分后仍为收缩。得到无规范退化的相对散度消解。对一般作用量或规范理论，零次闭值域不能推出全部高阶消失。

**同一反例的欧氏解释。** 取球 $U$，$P_n=-\Delta+m_n^2$。将 §3 的递推换为 $1-\Delta/m_n^2$。对固定 $k$，$P_k^{-1}f_n$ 从第 $k$ 步起支撑于初值的紧支撑，极限仍如此。故 $h_k=c_kP_k^{-1}f_\infty$ 是内部场变分。若实系数满足 $\sum c_k^2/m_k^2<\infty$，则 $\sum\langle h_k,P_k h_k\rangle<\infty$。独立高斯积分的分部积分给 $\Phi(f_\infty)=\sum\langle P_k h_k,\phi_k\rangle$，属于完整场空间的散度像。对重叠探针则有接触项 $\mathbb E[\phi_k(P_k h)\phi_k(g)]=\langle h,g\rangle$，这里取 $\hbar=1$。

## 5　保留切口再取迹

有限切口配置 $Y$ 给 $A=\mathbb C^Y$。若给定 $y$ 后内外条件独立，边界函数可作用于制备，外探针分离，则内部部分积分的像为右模 $K$。任意左模 $E$ 的系数值有限叠加制备给 $\bigoplus_y K e_y\otimes e_y E=K\otimes_A E$，因为正交幂等元消掉不同 $y$ 的配对。最后才对 $y$ 求和。一般代数需要检验系数函子的正合性与余极限或 bar 实现。只有闭合切口的比较也成立时，才得到有系数 Hochschild 链。

## 6　碰撞数据的独立检验

对整数权、互相局域的圆周 Möbius Wightman 场，[Carpi 等引理 3.13–3.14](https://arxiv.org/abs/2409.08454) 给 $(z-w)^{h_A+h_B}[A(z),B(w)]=0$。固定场后极点上界与连续外探针无关。有限能量矩阵元乘去全部二点分母后与径向次序无关。将任一场移至最右，由正能量得到各变量幂次的下界，再由总权次固定得到 Laurent 多项式。一般连续外探针在真空圆盘上给全纯分子，需多点分布连续性。一般有质量 QFT 不享有此亚纯性。

在亚纯局部模型令 $t=z-w$，主部为 $\mathcal H^1_\Delta(\mathcal O)=\mathcal O(*\Delta)/\mathcal O$，且 $[t^{-n-1}]=(-1)^n\partial_t^n[t^{-1}]/n!$。这里取代数、形式或有限极点的亚纯约定。若带权小轮廓可在内部制备，任意探针下的缝合把轮廓积分化为标量留数。将围绕 $0,y$ 的大 $x$ 圈拆开，对 $x^my^n\langle PA(x)B(y)C(0)\rangle$ 取两次留数。在 $x=y$ 处以 $x=y+(x-y)$ 展开，探针分离给

$$
[A_{(m)},B_{(n)}]C=\sum_{j=0}^m\binom mj(A_{(j)}B)_{(m+n-j)}C,\qquad m,n\ge0 .
$$

若所有带法向 jet 的读出均嵌入几何 Cousin 项且对留数封闭，实验微分是限制微分。余维差二的两对独立碰撞因方向相反相消，三个点的碰撞由上式相消。故 $d^2=0$。零阶乘积在场空间先给 Leibniz 恒等式，有斜对称关系后在模去总导数的商上给 Lie 括号。参见 [Beilinson–Drinfeld §3.1.5](https://www.math.uchicago.edu/~drinfeld/langlands/chiral/cha_ch3.pdf)。仅凭这些恒等式仍不能证明完整的链级手征消解、接触项唯一性或一般量子引力的缝合定理。
