# 从万有迹的导出连续对偶重构 BV 理论

**研究笔记 · 2026 年 12 月 22 日**

设 $\mathbb U$ 是由相容的联合插入及其关系构成的测试复形，$A=\mathbb U^\vee$ 表示在指定线性范畴中计算的导出连续对偶。问题有三层。对偶是否给出密度复形？它是否给出次数 $+1$ 的 BV 算子？能否从中写出量子主方程并选出作用量？

本文分别回答这些问题。采用上链分次，$k$ 为特征零域，$R=k[[\hbar]]$，$|\hbar|=0$。解析部分取实 Hilbert 空间及固定实数 $\hbar>0$。两种系数的论证分开进行。

| 保留下来的数据 | 内禀结论 | 尚未决定的内容 |
|---|---|---|
| 带边界与局部积分的奇余法丛测试 | 典范半密度算子和主方程，见 §0 | 积分循环与参考平凡化 |
| 普通 $k$ 线性导出对象 | 对偶与映射空间 | 独立的非零 BV 算子、同点乘法 |
| 量子族 $\mathbb U_\hbar$ | 经典对偶上同调的典范 Bockstein 算子 | 该算子是否二阶 |
| 再有经典同点乘法 | 可检验二阶性，成立时得到奇括号 | 一般的高阶量子信息 |
| 再有链级分次余乘法及接触阶数界 | 全部高阶括号和相干主方程 | 参考密度与特定解 |
| 闭 Hilbert 测试复形 | 密度域到连续对偶的显式有界链同伦等价 | 乘法、选态、局域性 |
| 带源的无限晶格模型 | 从矩恢复局域 BV 微分，实际取值与有限区域缝合 | 一般连续时空上的紫外极限 |

## 0　从拉格朗日积分反过来定义算子

先给出最贴近规范固定的证明。同时记下所有局部积分、边界及它们之间的同伦。这使“积分满足 Stokes 公式”变成确定微分的条件。

### 0.1 独立定义测试对象

设 $M$ 为闭、定向、光滑 $n$ 维流形，场的有限维几何模型为 $\mathcal M=T^*[-1]M$。先不选体积形式、作用量或 BV 算子。用光滑奇异单形及通常边界构成

$$
\mathbb U_{\rm Lag}^{n-p}(M)=C_p^\infty(M;\mathbb R),\qquad
d_{\rm Lag}|_{C_p}=(-1)^{p-n}\partial .
$$

每次取以单形为基的局部凸直和，连续对偶为所有实值上链的乘积。它不是赋予单形空间某种测度后的 $L^2$ 完成。面之间的关系由 $\partial^2=0$ 编码。重心细分和棱柱同伦说明可以只用从属于给定开覆盖的小单形计算。因而这是从局部几何探针得到的测试对象。

为何称它为拉格朗日测试？对嵌入的定向 $p$ 维子流形 $C$，取奇余法丛 $L_C=\Pi N^*C$。在适应坐标中，切向坐标及法向的奇动量自由，其余坐标为零。奇辛形式限制为零，且该子空间为拉格朗日子流形。半密度与微分形式之间有标准奇 Fourier 对应 [5]，

$$
\mathcal F:\operatorname{Semidens}^{p-n}(\mathcal M)
\xrightarrow{\sim}\Omega^p(M),\qquad
\int_{L_C}\sigma=\int_C\mathcal F\sigma .
$$

局部看，Berezin 积分恰取所有法向奇动量的系数。统一选取奇积分符号使上式成立。对任意光滑单形 $f:\Delta^p\to M$，定义测试值为 $\int_{\Delta^p}f^*\mathcal F\sigma$。即使 $f$ 的像不是子流形，这个定义也成立。几何上可在 $\Delta^p\times M$ 中取其图的奇余法丛，用对应于 $\operatorname{pr}_M^*\mathcal F\sigma$ 的半密度，得到同一个积分。面由参数单形诱导，在有角点处按分片积分解释。未把有边界的探针当成无边界的规范固定。

### 几何重构定理

令 $J\sigma(f)$ 为上述取值。存在唯一的半密度算子 $\Delta_{\rm can}$ 满足

$$
\boxed{
(J\Delta_{\rm can}\sigma)(f)=(J\sigma)(\partial f).
}
$$

它的次数为 $+1$ 且平方为零。若在 Darboux 坐标 $(x_i,\xi_i)$ 下用坐标半密度平凡化，则
$\Delta_{\rm can}=\sum_i\partial_{x_i}\partial_{\xi_i}$。
而且得到导出连续对偶的比较

$$
\boxed{
(\operatorname{Semidens}(T^*[-1]M),\Delta_{\rm can})
\xrightarrow[\ J\ ]{\ \simeq\ }
\mathbf R\operatorname{Hom}_{\rm cont}(\mathbb U_{\rm Lag}(M),\mathbb R).
}
$$

**证明。** Stokes 公式给出右端为 $\int_f d\mathcal F\sigma$，所以所求算子存在，等于 $\mathcal F^{-1}d\mathcal F$。这里仅使用半密度与微分形式的几何线性识别，算子由边界测试推得。若一个光滑 $p$ 形式在每个充分小的定向单形上积分为零，沿任意 $p$ 个切向量取小单形，将积分除以参数体积并令尺度趋零，得到该形式在这些向量上的值为零。对 $p=0$ 直接取点。因此 $J$ 单射，算子唯一。$\partial^2=0$ 立即给出平方零。

具体地，阶数 $r$ 的奇动量单项式对应 $n-r$ 形式。取局部约定
$\mathcal F(a\xi_{i_1}\cdots\xi_{i_r})=(-1)^{r(r-1)/2}a\,\iota_{i_r}\cdots\iota_{i_1}(dx_1\wedge\cdots\wedge dx_n)$，省去坐标半密度。对 $a$ 求外微分并与内乘交换即给出上述 Darboux 公式。最后，按 $d_{\rm Lag}$ 所选符号，Hom 微分在配对上正好是通常的上链余边界。$J$ 化为 de Rham 积分映射，光滑 de Rham 定理给出拟同构。此处连续模型也可直接核实。单形链在各次为自由直和，可选线性收缩到同调且所有这些链映射连续。转置得到连续收缩。光滑形式在闭流形上由 Hodge 分解连续收缩到调和形式。两端的有限维同调由积分识别，因而比较甚至是连续链同伦等价。证毕。

**哪些数据没有被忘掉？** 内禀性相对于带光滑单形、面映射和局部求积的几何模型。仅保留抽象同调群时，无法再用小单形极限提取点值。若仅用闭循环重构半密度本身，则会漏掉所有恰当微分形式。闭性判定所需的信息较少，见 §0.4。

### 0.2 同伦相干的规范固定与量子主方程

若 $C_1-C_0=\partial B$，则

$$
\boxed{
\int_{L_{C_1}}\sigma-\int_{L_{C_0}}\sigma
=(J\Delta_{\rm can}\sigma)(B).
}
$$

$B$ 给出两次取值之间的链同伦，更高维链的边界给出同伦之间的关系。闭半密度的取值只依赖循环的同调类。对于一般的光滑拉格朗日变形，这个不变性有标准的 BV–Stokes 定理 [5]。对非紧积分要有衰减、紧支撑或适当的相对边界条件，否则可能留下无穷远通量。

选处处非零、$\Delta_{\rm can}$ 闭的参考半密度 $\sigma_0$，写
$\Delta_{\sigma_0} f=\sigma_0^{-1}\Delta_{\rm can}(f\sigma_0)$。采用第 1 节的二阶偏差符号定义括号。对可取指数的偶作用量 $S$ 和非零 $\hbar$，

$$
\begin{aligned}
(J(e^{S/\hbar}\sigma_0))(\partial B)=0\quad(\forall B)
&\iff\Delta_{\rm can}(e^{S/\hbar}\sigma_0)=0\\
&\iff\hbar\Delta_{\sigma_0}S+\tfrac12\{S,S\}=0 .
\end{aligned}
$$

最后一步用二阶乘积公式。这里没有先写下主方程再要求积分满足它。只要求带权半密度杀死所有测试边界，就恢复了主方程。若另有一阶自由微分 $Q$，用相应的总测试微分，公式多出 $QS$，详见 §2。

**直接算例。** 在平直二维环面上加一个次数二且 $z^2=0$ 的辅助参数，取
$S=f(x,y)+z g(x,y)\xi_x\xi_y$，总次数为零。参考半密度取常数。零维探针即点，其取值的 $z$ 系数按上述约定为 $-g e^{f/\hbar}/\hbar$。线段的两个端点给出相同取值当且仅当

$$
d(g e^{f/\hbar})=0\quad\Longleftrightarrow\quad
\hbar\,dg+g\,df=0 .
$$

直接展开主方程得到相同条件。因此 $g=C e^{-f/\hbar}$ 给出实际非平凡解。使用 $z$ 是为了让反场项在整数分次下也合法。

### 0.3 与算符侧万有迹的比较和维数移位

上面定义的是积分测试对象 $\mathbb U_{\rm Lag}$。若原始万有迹来自可观测量，须比较两个源。假设闭半密度 $\sigma$ 处处可逆，算符复形可写成

$$
\mathbb U_{\rm op}=(\operatorname{PV}(M),D_\sigma),\qquad
D_\sigma f=\sigma^{-1}\Delta_{\rm can}(f\sigma).
$$

这里选取去掉非零整体因子 $\hbar$ 的微分约定。则 $f\mapsto f\sigma$ 与 $J$ 给出
$\mathbb U_{\rm op}\simeq\mathbb U_{\rm Lag}^{\vee}$。物理积分是配对 $(L,f)\mapsto\int_L f\sigma$。在闭定向 $M$ 上，两端可连续收缩到有限维对象，反过来有

$$
\mathbb U_{\rm op}^{\vee}\simeq\mathbb U_{\rm Lag}
\simeq\operatorname{Semidens}(T^*[-1]M)[-n].
$$

最后一步是 Poincaré 对偶，$\operatorname{Semidens}^{j-n}\simeq\Omega^j$，移位微分按标准约定调符号。等价地，用 $\omega\mapsto(\alpha\mapsto\int_M\omega\wedge\alpha)$ 实现光滑形式到流的比较。于是对算符源，原猜想可能需要补入维数移位和定向资料。以 $M=S^1$、$S=0$ 为例，半密度的非零上同调在 $-1,0$，算符的对偶在 $0,1$，不移位就不可能等价。在非紧情形还必须区分普通支撑与紧支撑。若原始算符由另一个插入图给出，还需证明该图计算这里的 $\mathbb U_{\rm op}$。

### 0.4 逆向定理，用闭拉格朗日子流形判定闭性

甚至可以不用把有边界的积分作为所给数据。设 $\sigma$ 是任意光滑半密度。则下列三项等价。

1. $\Delta_{\rm can}\sigma=0$。
2. 对每个维数 $p$，紧致无边界定向 $p$ 维子流形在光滑同痕变形下，其奇余法丛积分保持不变。
3. 在每个坐标球中，只测所有点以及所有仿射 $(p+1)$ 维小球的定向边界，$1\le p<n$。点的积分随点移动不变，球面的积分随半径缩小不变。每次只比较同一维数、同一族中的探针。

**证明。** $1\Rightarrow2$ 由 Stokes 公式作用于同痕的棱柱得到。$2\Rightarrow3$ 因为正半径小球面互为同痕。证明逆向时写 $\mathcal F\sigma=\sum_p\omega_p$。点探针给出 $d\omega_0=0$。对任意基点 $x$ 和定向 $(p+1)$ 平面 $P$，在坐标图中取切于 $P$ 的半径 $r$ 小球 $B_r$。对 $p>0$，光滑性使 $\int_{\partial B_r}\omega_p=O(r^p)$，而它按假设为常数，因此恒为零。于是

$$
0=\lim_{r\downarrow0}
\frac{1}{\operatorname{vol}_{p+1}(B_r)}
\int_{\partial B_r}\omega_p
=(d\omega_p)_x(P),
$$

最后用坐标欧氏单位定向多向量表示 $P$。任意 $P$ 给出 $d\omega_p=0$。最高次形式自动闭。故 $d\mathcal F\sigma=0$。证毕。

这个证明只比较正半径的光滑变形，不要求退化到一点时仍是同一个光滑拉格朗日子流形。若要求在同一个非零参考振幅归一化后比较，公共因子不影响判据。若每个探针分别除以自己的积分，判据会失去信息。

**单一规范固定的局限。** 零截面只读出 $\omega_n$ 的积分。给半密度加上一个对应于非常数零形式的分量，不改变零截面的积分，却改变 $\Delta_{\rm can}\sigma$。只在一个固定维数的规范轨道内检查不变性，并没有上述量词。

## 1　从导出对象本身提取哪个次数一算子

### 1.1 一个不能绕开的自然性检验

若只给 $C\in D(k)$，任意对等价自然的 $H^i(C)\to H^{i+1}(C)$ 都为零。事实上在域上任意复形同构于其上同调的直和。取一个只在第 $i+1$ 次乘二、在其他次数为恒等的自同构，自然性要求算子等于自己的二倍。这个反例在有限维已经成立。故仅将 $C$ 换为普通导出对偶也不会自然产生一个具有非零上同调作用的 BV 拉普拉斯算子。

链模型自带的对偶微分仍然存在，但单有微分无法说它相对于什么乘法是二阶的。尤其是 $\mathbf R\operatorname{Hom}(\mathbb U,k)$ 中的线性泛函没有天然的逐点乘法，除非 $\mathbb U$ 还带适当余乘法。

### 1.2 量子参数保留了一个额外的连接态射

现在从完整量子族出发，置

$$
A_R=\mathbf R\operatorname{Hom}^{\rm cont}_R(\mathbb U_\hbar,R),\qquad
A_0=A_R\otimes_R^{\mathbb L}k,\qquad H=H^\bullet(A_0).
$$

在普通导出模中，$A_0$ 与先约化再对偶的结果一致。因为 $k$ 由乘 $\hbar$ 的两项有限自由消解给出，对偶函子对系数变量是正合函子。在其他连续范畴中要求相同的有限余纤维计算成立，或者直接使用上面的 $A_0$。

**定理 1（内禀一阶算子）。** 令 $\beta$ 为下列三角的连接映射在上同调上的作用，

$$
A_0\longrightarrow
A_R\otimes_R^{\mathbb L} R/(\hbar^2)
\longrightarrow A_0\xrightarrow{\beta} A_0[1].
$$

第一箭头用系数嵌入 $1\mapsto\hbar$。则 $\beta^2=0$，且对整个量子族的导出等价自然。若 $H$ 带指定的分次交换乘法，$\beta(1)=0$，则 $\beta$ 成为 BV 生成元的充要条件是

$$
[[[\beta,L_a],L_b],L_c]=0\qquad(a,b,c\in H).
$$

这里用分次交换子，$L_a$ 是左乘。满足时有典范的次数 $+1$ 奇泊松括号

$$
\boxed{
\{a,b\}_H=(-1)^{|a|}
\left(\beta(ab)-\beta(a)b-(-1)^{|a|}a\beta(b)\right).
}
$$

**证明。** 用逐次自由模型提升一个闭代表元 $x$ 到 $\widetilde x$，写 $D\widetilde x=\hbar y$。则 $\beta[x]=[y\bmod\hbar]$。由无扭结性和 $D^2=0$ 得 $Dy=0$，所以第二次连接像为零。改变提升只改变边界。连接态射的定义说明结果与模型无关。三重交换子消失正是二阶条件。二重交换子此时为乘法算子，给出二元偏差的双导子性。将 $\beta^2(abc)=0$ 减去已在一个或两个因子上成立的恒等式，所余三项为奇 Jacobi 恒等式。证毕。

若已知量子插入来自 $BD_0$ 结构，操作本身满足 $d\mu=\hbar\ell$ [1]。连接映射的外积公式便给出上式，故此法确实恢复既有经典括号在上同调上的作用。反方向只需检验三重交换子，无需提前指定 $\ell$。

还有一个重要约束。若量子乘法本身是普通链映射且约化为该乘法，$\beta$ 是导子，上述括号为零。非平凡接触项要求同点乘法对量子微分有偏差。不交支撑时的链级乘法仍然可以保留。

### 1.3 何时一阶信息控制全部线性量子族

**定理 2（线性标准形）。** 假设 $A_R$ 有拓扑自由模型 $(V[[\hbar]],D)$，经典复形可收缩到上同调 $H$。若使用附加拓扑，要求下述两次收缩连续。若 $H(H,\beta)$ 集中在同一个次数或为零，则有 $R$ 线性等价

$$
\boxed{ A_R\simeq(H[[\hbar]],\hbar\beta). }
$$

等价本身依赖选择，右端的 $\beta$ 不依赖选择。无需 $H$ 有限维。

**证明。** 用 $\hbar$ 进微扰引理 [2] 将 $D$ 转移到 $H[[\hbar]]$，其微分为 $D_{\min}=\hbar\beta+\hbar^2 b_2+\cdots$。第一项可由定理 1 的代表元公式直接计算。令 $N=D_{\min}/\hbar$，无扭结性给出 $N^2=0$，且 $N\bmod\hbar=\beta$。

在 $(H,\beta)$ 上选分解 $H=B\oplus P\oplus C$，其中 $B=\operatorname{im}\beta$，$P$ 代表上同调，$\beta:C\to B$ 是次数一同构。将 $N$ 按同一方法转移到 $P[[\hbar]]$。由于 $P$ 集中于一个次数，转移微分为零，得到闭提升 $i_N:P[[\hbar]]\to(H[[\hbar]],N)$。定义线性变换 $U$ 在 $C$ 为恒等，在 $P$ 为 $i_N$，在 $B$ 上规定 $U(\beta c)=Nc$。则 $NU=U\beta$，且 $U\bmod\hbar=1$，形式 Neumann 级数保证可逆。乘回 $\hbar$ 得证。

**限制。** 此结论处理底层复形。一般 $U$ 不保乘法和给定局域图，也不提供一个代数的典范等价。若去掉集中度假设，二项复形 $[R\xrightarrow{\hbar^2}R]$ 与零微分模型的一阶 $\beta$ 都为零，量子上同调却不同。

**无穷多个坐标的直接检验。** 取柱多项式 $H=k[x_i,\xi_i\mid i\ge1]$，$|x_i|=0,|\xi_i|=-1$，以及 $\beta=\sum_i\partial_{x_i}\partial_{\xi_i}$。每个多项式只含有限个坐标。对任意闭多项式 $f$，选未出现的坐标 $j$，即得 $\beta(x_j\xi_j f)=f$。甚至可取统一线性收缩。按各坐标的指数差 $a_i-\epsilon_i$ 分块，其中单项式含 $x_i^{a_i}\xi_i^{\epsilon_i}$。取第一个 $a_j-\epsilon_j\ge0$ 的 $j$，在该块上置

$$
h=\frac{L_{x_j\xi_j}}{1+a_j-\epsilon_j}.
$$

$\beta$ 保持分块，而 $[\beta,L_{x_j\xi_j}]=1+x_j\partial_{x_j}-\xi_j\partial_{\xi_j}$，故 $\beta h+h\beta=1$。仍在柱多项式及其 $\hbar$ 进完成上工作，未对任意无穷系数和作无条件收缩。这个例子也说明，$\beta$ 正合并不意味着 $\hbar\beta$ 正合，后者保留 $\hbar$ 扭结。

## 2　从同点插入得到全部量子主方程

### 2.1 所需的结构可以在测试端表述

在量子测试复形的一个受控链模型上，除微分外，保留分次共结合、余交换、有余单位的连续余乘法

$$
\nabla:\mathbb U_\hbar\longrightarrow
\mathbb U_\hbar\widehat\otimes_R\mathbb U_\hbar.
$$

它记录如何把一个测试分解给同点的两个插入。只要求分次层的运算，暂不要求它与微分交换。假设转置配对在所选完成下有定义。于是 $A_R$ 的代表模型有乘法 $(fg)(t)=(f\otimes g)(\nabla t)$，取 Koszul 符号。相应对偶微分为 $D$。设 $A_R$ 无 $\hbar$ 扭结、完备且 $D1=0$。在无指定乘法的导出对象上不能随意选择一个链模型就断言以下结构典范存在。

定义 $n$ 次偏差

$$
K_n(f_1,\ldots,f_n)
=[\cdots[[D,L_{f_1}],L_{f_2}],\ldots,L_{f_n}](1).
$$

这可以全部在测试端用迭代余乘法及微分的转置计算。检验

$$
K_n(A_R^{\otimes n})\subseteq\hbar^{n-1}A_R\qquad(n\ge1).
$$

这是关于同点插入的可检验阶数界。在幂级数模型中，它表示 $\hbar^j$ 的微分系数至多 $j+1$ 阶，参见 Bandiera [3]。它不会仅由取连续对偶自动成立。

### 定理 3　从偏差重构高阶主方程

在上述假设下，唯一地定义

$$
\ell_n=\hbar^{1-n}K_n.
$$

则 $\ell_n$ 为次数一的分次对称运算，满足全部移位 $L_\infty$ 恒等式。对幂零参数理想 $\mathfrak m$ 中的零次插入 $I$，自然得到

$$
\boxed{
\mathcal Q(I)=\sum_{n\ge1}\frac{\ell_n(I,\ldots,I)}{n!}=0 .
}
$$

当 $K_n=0$ 对 $n\ge3$ 成立，令 $\{a,b\}=(-1)^{|a|}\ell_2(a,b)$，恰好得到

$$
\boxed{DI+\tfrac12\{I,I\}=0.}
$$

若另有选定的分解 $D=Q+\hbar\Delta$，其中 $Q$ 为导子，$\Delta$ 为平方零二阶算子，$Q^2=[Q,\Delta]=0$，这就是通常量子主方程。

**证明。** 在约化余自由对称余代数 $\bigoplus_{n\ge1}\operatorname{Sym}^n(A_R)$ 上把 $D$ 延拓为只含一元部分的余导子 $\widehat D$。取余代数自同构 $E$，其到一次部分的第 $n$ 个 Taylor 分量为 $n$ 重乘法。它按集合分割求和，最高长度部分为恒等，故逐长度可逆。$E^{-1}\widehat D E$ 仍是平方零余导子。投影到一次部分时，按 $D$ 作用的非空子集作容斥，其余各因子移到外侧，得到上述迭代交换子 $K_n$。这就是 Koszul 括号的余代数证明 [3]。

在 $n$ 元 Jacobi 关系中每个复合含 $i+j=n+1$ 的两个运算，因此缩放总因子都是 $\hbar^{1-n}$。先在可逆参数下得到恒等式，再用阶数界和无扭结性降回 $R$。此外

$$
\hbar e^{-I/\hbar}D(e^{I/\hbar})
=\sum_{n\ge1}\frac{\hbar^{1-n}}{n!}K_n(I,\ldots,I).
$$

幂零参数使左边只需有限 Laurent 展开，右边由阶数界在 $R$ 上有定义。逐单形张量多项式微分形式并把外微分加入 $D$，同样的等式给出解及全部相干同伦。非幂零参数时须说明过滤收敛，不能直接将经典作用量指数当成普通 $k[[\hbar]]$ 级数。证毕。

若对偶微分不杀死指定参考密度 $1$，则同一展开要保留常数项 $\hbar D(1)$。此时使用带曲率的方程。由闭密度 $w$ 作 $D^w(f)=w^{-1}D(wf)$ 才恢复杀死单位的微分，前提是 $w$ 可逆且运算有定义。

### 2.2 “内禀”的具体含义

定理 1 对整个线性量子族的等价自然。定理 3 还依赖同点余乘法及其偏差。对严格保持这些数据的同构，重构同时保持所有 $K_n$。在同伦模型中需要携带对应的高阶态射或满足相应转移条件。任意一个线性收缩并不保证转移后仍满足同样的阶数界。得到主方程的形式，也不表示已经找到有物理意义的非零解。

## 3　为什么无法唯一分离出参考拉普拉斯算子

令

$$
A=k[[x,y]]\otimes\Lambda(\xi,\eta),\qquad
|x|=|y|=0,\quad|\xi|=|\eta|=-1,
$$

$$
\Delta_a=\partial_x\partial_\xi+\partial_y\partial_\eta+a\partial_\xi,\qquad
S=x^2 y,\qquad a=0,1 .
$$

所有奇导数均为左导数。两个算子都平方零，生成同一个非退化奇括号，均杀死 $S$。写 $Q=\{S,-\}=2xy\partial_\xi+x^2\partial_\eta$。令 $D_a=Q+\hbar\Delta_a$。

**第一种比较，保留作用量而改变密度。** 有
$D_1=e^{-x}D_0e^x$。作为复形二者同构，这个同构甚至与全部左乘算符交换，却不保单位。取 $v=x\xi-2y\eta$，则

$$
Qv=0,\qquad D_av=\hbar(-1+ax).
$$

所以 $a=0$ 时没有归一化 $R$ 线性 Ward 取值。$a=1$ 时存在这样的取值。令所有负次数取零，零次按下式连续延拓，

$$
\lambda(x^m y^n)=
\begin{cases}
(-\hbar)^n n!/(2n+1-m)!,&m\le 2n+1,\\
0,&m>2n+1 .
\end{cases}
$$

每个 $\hbar$ 阶只读取有限个系数。代入可验证

$$
\lambda(x^{m+2} y^n)=-\hbar n\lambda(x^m y^{n-1}),
$$

$$
2\lambda(x^{m+1} y^{n+1})
=-\hbar\left(m\lambda(x^{m-1}y^n)+\lambda(x^m y^n)\right).
$$

这正是 $\lambda D_1=0$ 的全部非平凡检验，且 $\lambda(1)=1$。它一般不正，例如 $\lambda((x-1)^2)=-1$。这证明忘掉单位后的线性量子模型无法判定归一化问题。

**第二种比较，连总微分和单位也固定。** 改取 $S'=S-\hbar x$，则

$$
\boxed{\{S',-\}+\hbar\Delta_1=\{S,-\}+\hbar\Delta_0.}
$$

两边的主方程都成立，乘法、单位与总量子微分逐字相同。单独拿出的拉普拉斯算子在经典上同调上却不同。事实上

$$
H^0(A,Q)=k[[y]]\oplus kx,\qquad H^{-1}(A,Q)=k[[y]]v.
$$

第一式由雅可比理想 $(xy,x^2)$ 得到，第二式由一次关系生成元 $v$ 及 $Q(\xi\eta)=-xv$ 得到。直接计算

$$
[\Delta_a(f(y)v)]=-f(y)-2yf'(y)+a f(0)x .
$$

单位在 $\Delta_0$ 的像内，在 $\Delta_1$ 的像外。故二者连保单位的混合复形等价也不存在。注意第二种比较中定理 1 恢复的是总量子微分的连接算子。$S'$ 的反项恰好抵消 $\Delta_1$ 的变化。

**结论。** 在同一总微分下，参考密度与量子反项有共同的变换自由度。有限维奇辛几何中，半密度上的典范算子与选取体积之后的函数算子的区别正与此一致 [4]。

### 3.1 一个主方程确实检测到量子修正的例子

再加一对 $|b|=-2, |c|=1$，给 $\Delta_a$ 加 $\partial_b\partial_c$。取

$$
S=c(x\xi-y\eta)+(xy)^2.
$$

直接代入有 $\{S,S\}=0$、$\Delta_0 S=0$，而 $\Delta_1 S=-cx$。固定原作用量时，第二个参考密度下的主方程有非零一阶项。但 $\{S,x\}=-cx$，$\Delta_1 x=\{x,x\}=0$，所以 $S-\hbar x$ 精确消去该项。这里出现了可消除的量子修正，不能将它误判为无量子提升的内禀反常。

## 4　无穷维连续对偶的链同伦定理

下面不假设存在 BV 算子、奇括号、无穷维体积元、谱隙或闭像。测试数据为实 Hilbert 空间 $H^p$ 及稠密定义的闭微分

$$
d_p:\operatorname{Dom}d_p\subset H^p\longrightarrow H^{p+1},
\qquad \operatorname{im}d_p\subseteq\ker d_{p+1}.
$$

测试复形取 $T^p=\operatorname{Dom}d_p$，赋图范数 $\|u\|_T^2=\|u\|^2+\|d_pu\|^2$，微分作为图空间间的映射有界。令

$$
B^{-p}=\operatorname{Dom}d_{p-1}^*,\qquad
\|x\|_B^2=\|x\|^2+\|d_{p-1}^*x\|^2 .
$$

为简洁，用链下标 $p$ 记密度侧，边界 $\delta_p=d_{p-1}^*$。同样把连续对偶记作 $C_p=(T^p)'$，$\partial_p f=f\circ d_{p-1}$。它与标准上链 Hom 的微分约定只差逐次符号。复 Hilbert 版本可用反线性对偶。

### 定理 4（图范数对偶）

自然积分配对

$$
J:B_p\to C_p,\qquad Jx(u)=\langle x,u\rangle_{H^p}
$$

是有界链同伦等价。更精确地，存在有界链映射 $P:C\to B$ 和有界同伦 $H_C,H_B$ 满足

$$
1-JP=\partial H_C+H_C\partial,\qquad
1-PJ=\delta H_B+H_B\delta .
$$

因此在这一连续模型中，密度复形计算了导出连续对偶。这里使用 Hilbert 图空间和连续线性映射，或其有界链同伦模型，避开任意局部凸范畴之间的比较。对于严格短正合列，Hilbert 空间可正交分裂。若使用其他局部凸范畴的导出对偶，必须另外检验比较。

**证明。** 对 $f\in C_p$，由图内积的 Riesz 表示有唯一 $a_f\in T^p$，使得

$$
f(u)=\langle a_f,u\rangle+\langle b_f,d_pu\rangle,\qquad
b_f=d_pa_f,\qquad
\|a_f\|^2+\|b_f\|^2=\|f\|^2.
$$

把任意 $H^p$ 向量看成图空间上的有界泛函，记这个单射为 $j_p$。定义

$$
H_C f=j_{p+1}b_f,\qquad
P f=a_f-b_{\partial f}.
$$

第一式有界。直接代入得

$$
(1-\partial H_C-H_C\partial)f=j_p(Pf).
$$

左侧是链映射。故对一切 $u\in\operatorname{Dom}d_{p-1}$，

$$
\langle Pf,d_{p-1}u\rangle=\langle P\partial f,u\rangle .
$$

这正说明 $Pf\in B_p$ 且 $\delta Pf=P\partial f$。由 $\|\partial f\|\le\|f\|$ 得到 $P$ 的图范数估计，例如 $\|Pf\|_B\le2\sqrt2\|f\|$。于是右侧确为 $JP$。

对于 $x\in B_p$，取 $f=Jx$，Riesz 公式给出

$$
\langle b_{Jx},d_pu\rangle=\langle x-a_{Jx},u\rangle .
$$

所以 $b_{Jx}\in B_{p+1}$，$\delta b_{Jx}=x-a_{Jx}$。置 $H_Bx=b_{Jx}$，图范数有界且 $H_CJ=JH_B$。在第一条同伦上预合成 $J$，利用 $J$ 单射得到第二条。证毕。

**这个结论多做了什么？** 图空间连续对偶含有看似依赖导数的泛函 $\langle b,du\rangle$。证明明确把这部分放入链同伦，并把剩余代表推进伴随域。一般 $J$ 逐次不满射，也不需要每次上同调有限维。构造对幺正交织微分的同构自然。更一般的有界映射未必保持这些固定的 Riesz 选择。

### 4.1 从局域图比较到万有迹

若独立构造的局域万有迹 $\mathbb U$ 与 $T$ 之间有连续链同伦等价，则转置再与 $J$ 复合即可。若用导出连续对偶，足以在指定导出范畴中有等价。不能从忘掉拓扑后的代数拟同构直接推得连续等价。

在无穷多局域探针的情况下，另一种精确规定是先取局域图的代数插入并，再按给定的相容内积与微分完成。对嵌套的有限区域和等距结构映射，其图空间完成是 Hilbert 空间意义的等距归纳极限。该完成是所选解析万有迹的一部分。它不等于在任意目标中都不加约束地交换无限余极限与对偶。

## 5　从源矩重构局域 BV 算子

给定可数指标集 $I$，带标记的源代数为实柱多项式 $\mathcal P=\mathbb R[x_i\mid i\in I]$，每个元素只含有限个坐标。取实际 $\hbar>0$。给定相容的测试一形式 $dx_i$、运动学外微分和一个归一化矩泛函 $\tau$，$\tau(1)=1$。可从保留测试内积和单位的系统中取 $\tau(f)=\langle 1,f\rangle$。取值只是源的零次矩，未指定反场微分、作用量、奇泊松括号或密度相对于何种体积。

### 定理 5（对数导数判据）

设矩配对 $P_\tau(a)(f)=\tau(af)$ 单射。以下条件等价。

1. 每个方向的泛函 $-\hbar\tau\partial_i$ 都落在 $P_\tau(\mathcal P)$ 中。
2. 存在唯一一族柱多项式 $b_i$，使下式给出的局域坐标型算子在所有反场一次插入上满足 Ward 恒等式，

$$
\boxed{
D=\sum_{i\in I}(\hbar\partial_i+b_i)\partial_{\xi_i},\qquad
b_i=P_\tau^{-1}(-\hbar\tau\partial_i),\qquad |\xi_i|=-1 .
}
$$

这里“坐标型”限定 $D$ 在一次反场上具有给定的导数主部，且高阶按上式延拓。若需空间上的有限程局域性，还须检查每个 $b_i$ 的依赖范围。该算子自动平方零、消灭单位、至多二阶，生成标准奇括号乘以 $\hbar$。若系统另给定测试微分 $d_T=-\hbar d_{\rm dR}$ 及相容 $L^2$ 内积，上式在柱核心上就是定理 4 的伴随微分。

**证明。** 一次反场 Ward 等式正是
$\tau(b_i f)=-\hbar\tau(\partial_i f)$。单射给唯一性。再代入乘积 $b_j f$，得到

$$
\hbar\tau((\partial_i b_j)f)
=-\tau(b_i b_j f)+\hbar^2\tau(\partial_j\partial_i f).
$$

右侧对称，故 $\partial_i b_j=\partial_j b_i$。算子 $\hbar\partial_i+b_i$ 两两交换，奇偏导反对易，故 $D^2=0$。每个反场单项式只触发有限项。$b_i\partial_{\xi_i}$ 为导子，二阶偏差全部来自 $\hbar\partial_i\partial_{\xi_i}$，于是

$$
\{x_i,\xi_j\}=\delta_{ij},\qquad
\{x_i,x_j\}=0=\{\xi_i,\xi_j\}.
$$

对柱形式作相同分部积分便得伴随公式。证毕。

**从闭性到作用量。** 对有限坐标集 $U$，固定外坐标 $s$。取

$$
S_U(x_U;s)=\int_0^1\sum_{i\in U}x_i b_i(t x_U,s)\,dt .
$$

利用交叉偏导相等得到 $\partial_i S_U=b_i$。原函数唯一到仅依赖外场的项。于是条件微分为 $\hbar\Delta_U+\{S_U,-\}$，其中 $\Delta_U=\sum_{i\in U}\partial_i\partial_{\xi_i}$。本模型中 $S_U$ 不含反场，故 $\Delta_U S_U=\{S_U,S_U\}=0$。这是无规范标量理论，主方程本身在此较弱。它的非平凡内容在于从取值恢复所有 $b_i$ 及其相容性。一般带反场的主方程见定理 3 和 §3.1。

**为什么这个判据确实有内容？** 设 $\tau$ 是协方差 $\hbar C$ 的中心高斯矩，每个有限主子矩阵正定。则条件 1 等价于存在每行有限支撑的矩阵 $P$ 满足 $PC=1$。充分性取 $b_i=-\sum_jP_{ij}x_j$ 并用 Gaussian 分部积分。必要性在 Ward 公式取 $f=x_\ell$ 得

$$
-\hbar\delta_{i\ell}=\tau(x_\ell b_i)
=\hbar\sum_j C_{\ell j}\tau(\partial_j b_i).
$$

故取 $P_{ij}=-\tau(\partial_jb_i)$ 即可。若 $C_{ij}=\delta_{ij}+1$，每个有限矩阵可逆，但有限支撑行向量 $v$ 产生的行是 $v_j+\sum_i v_i$，不可能等于指定的单位行。全部有限维模型的存在不能保证无穷维柱代数对 BV 微分封闭。

## 6　真正无穷维的相互作用检验

任取时空晶格维数 $d\ge1$，$I=\mathbb Z^d$。每个格点有一个无界实变量。取 $m^2>0$、$\kappa,g>0$、实际 $\hbar>0$。先在边长趋于无穷的周期盒上取

$$
E_N(x)=\sum_i\left(\frac{m^2}2x_i^2+\frac g4x_i^4\right)
+\frac{\kappa}2\sum_{\langle i,j\rangle}(x_i-x_j)^2,
\qquad
d\mu_N=Z_N^{-1}e^{-E_N/\hbar}\prod_i dx_i .
$$

每条无向最近邻边只数一次。用这个独立给出的模型产生测试数据，再检验仅从源矩和微分能否恢复它。以下无须把 $g$ 当成形式变量。

### 定理 6　无限晶格的连续对偶、BV 重构与条件缝合

存在子列给出无限体积概率测度 $\mu$，其全部柱矩收敛。对任一这样的极限，令 $\tau(f)=\int f\,d\mu$。则

1. 测试矩唯一确定第 5 节坐标型算子，且
   $b_i=-m^2x_i-\kappa\sum_{j\sim i}(x_i-x_j)-g x_i^3$。
2. 从有限区域的柱测试形式按图范数完成所得 $\mathbb U_\mu$，其连续对偶与伴随域密度复形有界链同伦等价。该复形负次上同调全零，零次由积分识别为 $\mathbb R$。
3. 有限区域条件积分在包含外部反场时有自然的有效微分，按区域嵌套严格复合。其内部积分沿偶坐标进行，内部反场置零，对应有限区域奇余切模型中的零截面规范固定。

#### 6.1 无限体积极限和源矩

记 $M_{2r}=\int x_i^{2r}\,d\mu_N$，平移对称性使它与 $i$ 无关。用 $x_i^{2r-1}$ 分部积分，邻项由 Hölder 不等式非负，因为 $\mathbb E(x_i^{2r-1}x_j)\le M_{2r}$。于是

$$
m^2 M_{2r}+g M_{2r+2}
\le\hbar(2r-1)M_{2r-2},\qquad
M_{2r}\le(\hbar/m^2)^r(2r-1)!! .
$$

这给出每个坐标一致的小参数高斯指数矩。逐个有限区域取紧性子列并对角化，得到相容有限维分布和无限乘积空间上的概率测度。一致高阶矩保证全部柱矩收敛。

对有限区域 $U$ 和外坐标 $s$，取 $E_U(x_U;s)$ 为所有点在 $U$ 上的势项和至少一个端点在 $U$ 的边项。条件核为

$$
K_U f(s)=
\frac{\int_{\mathbb R^U} f(x_U,s)e^{-E_U(x_U;s)/\hbar}\,dx_U}
{\int_{\mathbb R^U} e^{-E_U(x_U;s)/\hbar}\,dx_U}.
$$

对有界连续柱函数，这是有界连续的有限坐标函数，由局部支配收敛得到。有限盒足够大时其条件期望正是此式。将该等式乘任意有界连续外部柱函数并取极限，由单调类论证得无限体积下同一条件律。每个有限维边缘因而有全支撑，$\tau(f^2)>0$ 对非零实柱多项式成立。

在条件核中沿 $x_i$ 分部积分，或直接取周期盒分部积分的极限，得到

$$
\hbar\tau(\partial_i f)=
\tau\left(f\left(m^2x_i+\kappa\sum_{j\sim i}(x_i-x_j)+g x_i^3\right)\right).
$$

于是定理 5 从 $\tau$ 唯一恢复所述 $b_i$。实际求解时可以取 $\{x_i,x_j\ (j\sim i),x_i^3\}$ 为拟合空间，解相应的正定 Gram 方程，再对其他测试函数检验。若事先不知道拟合空间，则仍可用定理 5 的像条件。整个无限体积作用量之和无需在每条典型构型上有限。

#### 6.2 两种完成与上同调

取 $H^p=L^2(\mu;\Lambda^p\ell^2(I))$。在每个有限区域使用光滑紧支撑系数形式，取其柱拉回以及有限线性组合。先对外微分 $d$ 取图闭包。其形式伴随在这些测试上由分部积分给出且稠密定义，所以 $d$ 可闭。柱外微分保持这个核心，平方零通过图闭包延拓。取 $d_T=-\hbar d$，令 $\mathbb U_\mu$ 为各次图域测试复形。所有柱多项式及其一阶导数有足够的矩，可用截断逼近。

根据定理 4，密度侧微分是 $-\hbar d^*$，在光滑柱多矢量上正好是前面重构的 $D$。这证明了连续对偶比较，不依赖下一段的谱隙。这里没有假设整个 $L^2$ 闭合于逐点乘法。奇括号在共同的柱代数上定义，伴随微分在更大的闭算子域上定义。

还可直接检验全局上同调。记 $a=m^2/\hbar$。每个有限盒的势除以 $\hbar$ 的 Hessian 至少为 $aI$，故每个固定有限区域的边缘密度都具有同一强对数凹常数，见 Prékopa 边缘定理 [6]。这个界在选定的无限体积极限中保持。以下说明边缘的光滑性及通过极限的理由。

将有限区域的条件密度写为
$e^{-E_U(x;0)/\hbar+\ell_s(x)}/Z'_U(s)$，其中只依赖 $s$ 的加项已消掉，$\ell_s$ 是系数线性依赖边界值的线性函数。由偶对称性与 Jensen 不等式，$Z'_U(s)\ge Z'_U(0)>0$。对 $x$ 的任一紧集，条件密度及其每阶 $x$ 导数由边界坐标多项式乘线性指数控制。上面的统一指数矩保证其均匀可积。因此边缘密度及每阶导数逐点收敛到对极限外场取平均的对应表达式，得到光滑正密度 $e^{-V_U}$ 和 $\nabla^2 V_U\ge aI$。

在该有限维边缘中，分部积分及楔乘与内乘的反对易关系给出 $p$ 形式的估计

$$
\|d\omega\|^2+\|d^*\omega\|^2
=\|\nabla\omega\|^2+
\left\langle\sum_{ij}\partial_i\partial_j V_U\,
dx_i\wedge\iota_j\omega,\omega\right\rangle
\ge ap\|\omega\|^2.
$$

先在紧支撑光滑形式上计算，再用大球截断和紧集内平滑化延拓到共同域。由闭像定理，在 $(\ker d_{p-1}^*)^\perp$ 上应用此界得 $d_{p-1}^*$ 和 $d_{p-1}$ 有闭像。正次数联合核为零。故若 $P_p$ 是到闭形式的投影，

$$
\|\omega-P_p\omega\|\le
\frac{\|d\omega\|}{\sqrt{a(p+1)}},\qquad
P_p\omega=d\eta,\quad
\|\eta\|\le\frac{\|\omega\|}{\sqrt{ap}}\quad(p>0).
$$

第一条也适用于零次，$P_0$ 为均值。加权估计的背景见 [7]。

在无限系统中对闭 $\omega$ 取图范数柱近似 $\omega_j$。每个近似用其真实有限维边缘，拉回保范数。有限维原像由光滑形式图逼近，故可拉回到无限域。上式给出有界 $\eta_j$ 且 $d\eta_j\to\omega$。取弱收敛子列，利用闭线性图弱闭得到 $d\eta=\omega$。零次用相同均值估计。于是 $d$ 正次正合且各像闭。对伴随复形用闭像定理得

$$
H^{-p}(B)=0\quad(p>0),\qquad
H^0(B)=L^2(\mu)/\ker\tau\simeq\mathbb R .
$$

特别地，所有这些不同势的无标记测试复形在导出意义下都只剩一维。相互作用的区别保存在源、范数和局域操作中。仅以最终的导出等价类重构全部耦合是不可能的。

#### 6.3 规范固定与条件 BV 推前

把 $K_U$ 扩到多矢量，含任一内部反场的项送零，其余项只对系数作条件期望。对外部 $j$ 定义

$$
b_j^U=K_U b_j,\qquad
D^U=\sum_{j\notin U}
(\hbar\partial_{s_j}+b_j^U)\partial_{\xi_j}.
$$

对内部变量先分部积分得 $K_U(\hbar\partial_i f+b_i f)=0$。对外部变量对分子分母同时求导，

$$
\hbar\partial_{s_j}K_U f=
K_U(\hbar\partial_j f+b_jf)-(K_Ub_j)(K_Uf).
$$

$b_j$ 中只依赖外场的部分在右侧相消。于是

$$
\boxed{K_U D=D^U K_U.}
$$

这一式可在光滑、各导数至多多项式增长的有限坐标系数上使用。为核查封闭性，在条件密度中以 $x_i^{2r-1}$ 分部积分并对内部求和。内部边项由单调性非负，跨边项用 Young 不等式吸收进正质量项并留下外场的多项式界。归纳给出每阶条件矩的多项式增长，反复使用上面的求导公式就得到各阶导数的同类界。因此 $K_U$ 的目标不必局限为多项式。外部多矢量可原样提升，故 $K_U$ 满射并推出 $(D^U)^2=0$。

若 $U\subset V$，令 $K_{V|U}$ 为 $K_V$ 限制在 $U$ 的外部系数及反场上的映射。条件期望塔律及内部反场规则给

$$
K_{V|U}K_U=K_V,\qquad
K_{V|U}D^U=D^V K_{V|U}.
$$

第二式由第一式和满射性得到。对无跨边的两个区域，条件核分解，消元可交换。所有有限区域嵌套的复合严格相容。这里证明了真实的局域推前，不以无穷多个变量的平移不变 Lebesgue 体积为前提。没有声称所有无限维拉格朗日变形都可积，或晶格间距趋零的极限已经存在。

#### 6.4 无限系统的局域拉格朗日判据

下面将 §0 的逆向定理用于无限系统。取含有限个坐标和反场的总次数零的偶插入 $I$，可带有限维幂零分次参数，以容纳反场项。要求指数有定义。只做紧致的局部变形时无需假设它全局可积。选取任一有限 $U$ 包含所有出现的反场指标，固定外坐标 $s$。令 $\sigma_{\rm flat}$ 为内部标准坐标半密度，置

$$
\sigma_{U,I}(s)=
Z_U(s)^{-1}e^{-E_U(x_U;s)/\hbar}e^{I(x_U,\xi_U;s)/\hbar}
\sigma_{\rm flat},
\quad
Z_U(s)=\int_{\mathbb R^U} e^{-E_U(x_U;s)/\hbar}\,dx_U.
$$

这里 $Z_U$ 只归一化背景，不依赖所选的拉格朗日探针。固定 $s$ 后它是常数。记内部平直拉普拉斯算子为 $\Delta_U$。直接计算得

$$
\boxed{
\hbar^2\Delta_{\rm can}\sigma_{U,I}
=\left(D I+\tfrac12\{I,I\}\right)\sigma_{U,I}.
}
$$

这是因为 $\partial_i(-E_U)=b_i$ 对 $i\in U$ 成立，外部项 $\partial_{\xi_j}I$ 对 $j\notin U$ 为零。因此右侧确实使用无限系统的 $D$。在每个坐标盒内用 §0.4 的缩球论证，无需内部坐标空间紧，便得到

$$
DI+\tfrac12\{I,I\}=0
\quad\Longleftrightarrow\quad
\text{all local conormal tests are invariant}.
$$

右边要求每个外场下的点和各维小球面测试满足 §0.4 的不变性。对给定插入，只需一个包含全部反场方向的有限区域，成立后任意扩大区域仍成立。如只知道积分后的数据，可将每个内部测试乘以任意外部紧支撑光滑柱函数再比较。两边只涉及有限个外部坐标，外部边缘满支撑及测试值的连续性使这一弱条件恢复逐外场条件。

这个判据没有通过一个无穷维的裸拉普拉斯求和定义主方程。它使用真实条件分布和所有有限方向的局部变形。对具有无限反场尾部的插入，只有另证核心稠密性、指数和测试的连续性后才可扩展。

## 7　为什么不能简单把 Connes 算子当成这里的拉普拉斯算子

若万有迹具体取为 $\mathbb U=HH_*(\mathcal C)$，圆作用给出 Connes 算子 $B$。写上链次数 $C^{-r}=C_r$，则 $|b|=1$、$|B|=-1$，转置不会把这个一元算子变成 $+1$ 次。若可对偶线性范畴带有非退化的右 Calabi–Yau 取向，封顶给出

$$
HH^\bullet(\mathcal C)\simeq
\mathbf R\operatorname{Hom}(HH_*(\mathcal C),k)[-d].
$$

循环 Deligne 定理给 Hochschild 上链以带标架 $E_2$ 结构 [8]，在上同调上得到次数 $-1$ 的 BV 运算。这个结果需要非退化取向。统一移位没有改变一元算子次数。连续情形尤其要小心，光滑函数的连续对偶通常允许所有分布。一个光滑密度的积分配对即使分离点，也未必表示点分布。Connes 的流模型见 [9]。

有一条通向量子主方程的具体路线。Căldăraru–Tu 在满足其假设的光滑、有限维、含幺、具有 Hodge–de Rham 退化的循环 $A_\infty$ 代数上，使用 $\mathbb Z/2$ 分次，加入链级 Mukai 配对及 Fock 空间。二阶算子由
$\Delta_F(xy)=\langle Bx_0,y_0\rangle$ 和在零、一次部分为零确定。总微分为 $b+uB+\hbar\Delta_F$，其闭指数给出主方程 [10]。这说明从具体的圆作用和缝合配对可以产生额外的二阶运算，不能仅凭一个线性对偶就假设这些配对已经存在。

## 8　结论与复核

对带拉格朗日探针的源，§0 给出精确的连续对偶模型和一个从规范固定不变性反推主方程的证明。对普通算符源，可能必须改移位、支撑和定向。对无穷维闭算子，§4 的图范数论证不假设任何维数或谱隙，§6 则独立验证了具有任意正四次耦合的一个无限系统。不能将这些结论直接外推到所有导出叠、相互作用量子引力或任意非紧积分路径。

已用精确有理数和符号计算复核 §3 的两组矩关系共 1722 项、§4 的 8 个有限维链同伦样例和 §6.3 的 16 个二变量高斯消元恒等式。一般结论由各节证明给出。

## 参考文献与证明位置

1. Owen Gwilliam, Rune Haugseng, [Linear Batalin–Vilkovisky quantization as a functor of ∞-categories](https://arxiv.org/pdf/1608.01290)，定义 2.3.6、2.3.9。$P_0$ 与 $BD_0$ 的分次和二元关系。
2. Marius Crainic, [On the perturbation lemma, and deformations](https://arxiv.org/pdf/math/0403266)，Main Perturbation Lemma。§1.3 仅在收缩和形式收敛已经给定时使用。
3. Ruggero Bandiera, [Cumulants, Koszul brackets and homological perturbation theory for commutative BV∞ and IBL∞ algebras](https://arxiv.org/pdf/2012.14812)，§1–2。余代数的 Koszul 括号与阶数界。
4. Alberto S. Cattaneo, [The canonical BV Laplacian on half-densities](https://arxiv.org/pdf/2212.00451)，命题 4.2、引理 4.3、定理 5.12。密度变化与函数拉普拉斯算子。
5. 同上，命题 6.1、附录 B，特别是定理 B.3 及其后奇余法丛的积分公式。另参见 Andrei Mikhailov, [Integration over families of Lagrangian submanifolds in BV formalism](https://arxiv.org/abs/1611.04978)。[光滑 de Rham 定理](https://people.math.harvard.edu/~pspark/derham.pdf)用于 §0 的全局拟同构。逆向缩球检验在正文直接证明。
6. Adrien Saumard, Jon A. Wellner, [Log-concavity and strong log-concavity](https://arxiv.org/pdf/1404.5886)，定理 3.8。有限维边缘保强对数凹性。
7. Jon Johnsen, [On the spectral properties of Witten-Laplacians, their range projections and Brascamp–Lieb's inequality](https://arxiv.org/pdf/1703.10011)。Gibbs 测度与分部积分的背景另见 [A-priori Estimates and Existence for Quantum Gibbs States](https://arxiv.org/pdf/math/0512462)，§4。
8. Christopher Brav, Nick Rozenblyum, [The cyclic Deligne conjecture and Calabi–Yau structures](https://arxiv.org/pdf/2305.10323)，定理 1.0.1、§4.3.1 与定理 4.3.4。
9. Alain Connes, [Non-commutative differential geometry](https://alainconnes.org/wp-content/uploads/noncommutative_differential_geometry.pdf)，引理 45。
10. Andrei Căldăraru, Junwu Tu, [Effective Categorical Enumerative Invariants](https://arxiv.org/pdf/2404.01499)，§1.2、§4.1、引理 6.11 与 7.2。

---

[第 2 卷 · 从主方程到取值障碍](../proofs/02-quantization.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[万有迹的缝合与 BV 接触项](bv-contact-sewing.md)
