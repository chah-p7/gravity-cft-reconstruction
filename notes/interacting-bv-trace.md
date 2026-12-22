# BV 消解与万有迹的障碍理论

**研究笔记 · 2026 年 12 月 22 日**

问题是，能否把路径积分理解为从万有迹到特征零域的映射，把 BV 理论理解为构造这张映射的障碍理论？以下分清固定对象上的取值、随量子参数变化的提升、局域作用量的量子化。全文采用上链分次，$C[1]^j=C^{j+1}$，$k$ 为特征零域。所有映射空间及余极限取导出意义。

| 结论 | 可得到的范围 |
|---|---|
| 定理 1、2 | 指定部分取值的延拓有典范障碍类，归一化形式迹的每一阶障碍可具体计算 |
| 定理 3 | 给定相容消解时，先 BV 消解再取万有迹与直接取导出万有迹等价 |
| 定理 4 | 在密度与取值的链级配对下，主方程障碍映到取值障碍，配对为拟同构时二者相同 |
| 定理 5 | 无穷维局域经典相互作用及其符合条件的量子变形满足同伦余下降 |
| §6 | 一个保留高阶同伦仍无法量子化的奇辛例子，以及已量子化却无法归一化的例子 |
| 定理 6、7 | 连续路径空间的非微扰 BV 复形、上同调、正取值与振幅缝合 |

## 1　真正的延拓问题

设 $\mathbb U$ 是带有联合插入、Ward 关系及相容同伦的万有迹复形。一个线性取值是 $\lambda:\mathbb U\to k$。零映射永远存在。物理上往往已经指定了部分振幅，要求在真空、边界或较低阶数据上保持这些值。记指定部分为

$$
J\xrightarrow{u}\mathbb U,\qquad a:J\to k.
$$

例如要求真空归一化时，取 $J=k$，$u(1)=\mathbf1$，$a=\mathrm{id}_k$。$u$ 本身必须是相干的闭插入。写

$$
C=\operatorname{cofib}(u),\qquad
\mathcal W=\mathbf R\operatorname{Hom}(C,k).
$$

### 定理 1　相对取值的存在性与全部同伦

定义

$$
\mathcal Z_a(\mathbb U)=
\operatorname{hofib}_{a}\left(
\operatorname{Map}(\mathbb U,k)\longrightarrow\operatorname{Map}(J,k)
\right).
$$

存在典范障碍

$$
\boxed{
o(a)=[C\longrightarrow J[1]\xrightarrow{a[1]}k[1]]
\in H^1\mathcal W.
}
$$

其消失等价于 $\mathcal Z_a(\mathbb U)$ 非空。选一个解后，此空间等价于 $\operatorname{Map}(C,k)$。因此解的同伦类是 $H^0\mathcal W$ 上的挠集，在任一解处 $\pi_i=H^{-i}\mathcal W$，$i\ge1$。

**证明。** 对余纤维三角 $J\to\mathbb U\to C\to J[1]$ 施加 $\mathbf R\operatorname{Hom}(-,k)$。长正合列中 $[a]$ 的连接像即所写障碍。取映射空间的同伦纤维同时保留延拓与指定相容同伦。用一个解平移到零纤维得到余下断言。证毕。

在普通 $D(k)$ 中，任意向量空间短正合列分裂，故

$$
H^j\mathcal W=\operatorname{Hom}_k(H^{-j}(C),k).
$$

归一化解存在当且仅当 $[\mathbf1]\ne0\in H^0(\mathbb U)$。若单位为边界，闭泛函必须杀死它。反之可在零次上同调上扩充单位成一组基并定义泛函。这个结论对无限维代数向量空间也成立，但没有推出连续性、局域性或正性。对于连续对偶、同变对象或层，必须在相应目标中计算导出 Hom。

还要区分归一化期望与原始配分函数。对给定时空 $M$，未归一化振幅可能满足 $\lambda_M(\mathbf1)=Z(M)$，甚至可能为零。通常只有空时空的单位先被规定为一。对每个 $M$ 都规定归一化会丢掉整体真空因子。

## 2　把路径积分看成逐阶取值的提升

令 $R=k[[\hbar]]$，$R_n=R/(\hbar^{n+1})$。设 $J_R\to\mathbb U_\hbar$ 是给定的量子族，部分取值 $a_R:J_R\to R$ 已指定。下标 $n$ 表示与 $R_n$ 作导出张量，特别地 $0$ 表示经典约化。置 $C_R=\operatorname{cofib}(J_R\to\mathbb U_\hbar)$。先固定经典取值和它对 $a_0$ 的相容同伦。

### 定理 2　逐阶障碍及自动提升的情形

若已构造模 $\hbar^{n+1}$ 的相对取值 $\lambda_n$，则提升到下一阶的唯一障碍是

$$
\boxed{
o_{n+1}(\lambda_n)\in
H^1\mathbf R\operatorname{Hom}_k(C_0,k)
\otimes_k(\hbar^{n+1}/\hbar^{n+2}).
}
$$

消失时，提升的同伦类受同一复形的 $H^0$ 张量该理想自由传递作用。更高自同伦由负次上同调给出。

**证明。** 在 $D(R)$ 内记 $A_n=\mathbf R\operatorname{Hom}_R(\mathbb U_\hbar,R_n)$，$B_n=\mathbf R\operatorname{Hom}_R(J_R,R_n)$。提升等于把指定点提升过

$$
A_{n+1}\longrightarrow A_n\times^h_{B_n} B_{n+1}.
$$

方块的全纤维可沿两个方向依次计算。先对系数取纤维得 $I=\hbar^{n+1}/\hbar^{n+2}$，再对插入取纤维得 $\mathbf R\operatorname{Hom}_R(C_R,I)$。由于 $\hbar I=0$，由导出伴随这就是 $\mathbf R\operatorname{Hom}_k(C_0,k)\otimes I$。取连接映射得到所述判据。若逐阶相容地选择解，则映入 $R\simeq\lim R_n$ 的泛性质给出真正的形式解。这里要求相容选择，不能只知道每层各自有某个解。证毕。

**可计算形式。** 在分次上已分裂、单位固定且闭的归一化模型中，写 $D=\sum_{j\ge0}\hbar^jD_j$，$\lambda=\sum_{j\ge0}\hbar^j\lambda_j$。取 $\lambda_0(\mathbf1)=1$，高阶修正杀死单位。第 $N$ 阶所需方程是

$$
\lambda_ND_0=-\sum_{j=1}^N\lambda_{N-j}D_j.
$$

右边杀死单位且对 $D_0$ 闭。这由低阶方程及 $D^2=0$ 展开得到。在商掉单位的对偶复形中，它的类就是障碍，整体符号随连接映射的约定而定。第一阶在 $D_0$ 闭的 $x$ 上检测 $\lambda_0(D_1x)$。

**推论。** 若 $H^{-1}(C_0)=0$，每个已指定的经典相对取值均可提升到所有阶。特别地，若 $\mathbb U_0$ 真的是集中在零次的非零含幺代数的消解，且单位类非零，则归一化取值没有逐阶线性障碍。这不要求相互作用很小，也不要求场空间有限维。所需前提是量子族本身已存在。若另有 $H^0(C_0)=0$，固定前一阶后，下一阶提升的同伦类唯一。若 $\mathbf R\operatorname{Hom}(C_0,k)$ 在全部非正次数也无上同调，则逐阶选择空间可缩。

### 2.1 局部没有障碍而全局有障碍

取只有一个对象、对称群为 $\mathbb Z$ 的索引群胚。该对象上的代数是 $R[x]$ 的 $\hbar$ 进完成，零微分，生成元作用为 $g(x)=x+\hbar$。每个单独对象都能用 $x=0$ 归一化取值。经典极限中群作用恒等，故有全局经典取值。

有对称性的万有迹为同伦余不变量，可由群环的两项自由消解写成

$$
\mathbb U_\hbar=
[\,R[x]^\wedge\xrightarrow{g-1}R[x]^\wedge\,]
\qquad (\deg=-1,0).
$$

左侧的 $x$ 变成右侧的 $\hbar\mathbf1$。因此 $o_1$ 在经典负一次类 $[x]$ 上取非零值。不存在归一化的相容提升。这恰好解释了为何应在取完相干万有迹后检验消解的负次数。即使每个局域对象都集中在零次，取同伦余极限仍可产生负次类。

### 2.2 直接在 Hochschild 链上看到同一障碍

设算符代数的有序生成元满足 $px-xp=\hbar\mathbf1$，取其 $\hbar$ 进完成的代数 $A_\hbar$。按有序单项式的 PBW 基，它是 $k[x,p]$ 的形式变形。令 $\mathbb U_\hbar$ 为相对 $R$ 的完成 Hochschild 链，链次数一写作上链次数 $-1$。则

$$
b(p\otimes x)=px-xp=\hbar\mathbf1 .
$$

经典时原点取值是归一化迹，量子化后没有 $R$ 线性的归一化循环迹。这个计算只用一个 Hochschild 边界。物理真空期望常满足指定的有序插入关系，未必满足任意两个算子的循环交换。若换成普通 Hochschild 链，可能已经把不适用的条件放进了源。

上述所有 $\operatorname{Map}$ 都指线性映射空间。若要求角色 $\mathbb U\to k$ 保乘法，应在代数范畴中工作，通常另有余切复形给出的变形理论。若要求反射正性，需要实结构、反射和一个正锥。单独指定代数闭域或特征零不能规定这些条件。

## 3　消解、相干余端与带系数 Hochschild 链

给定小的局域插入范畴 $\mathcal C$、左模 $F$ 与右模 $W$。前者容纳局域算符及其关系，后者描述背景、支撑与允许的嵌入。定义

$$
\mathbb U_W(F)=\int^{c\in\mathcal C}_{\mathbb L}W(c)\otimes F(c)
\simeq |\,\operatorname{Bar}_\bullet(W,\mathcal C,F)\,|.
$$

在 $k$ 线性 dg 模型中，取导出 bar 的一个分辨模型，其 $p$ 阶按对象链求和，项为

$$
W(c_p)\otimes\mathcal C(c_{p-1},c_p)\otimes\cdots
\otimes\mathcal C(c_0,c_1)\otimes F(c_0).
$$

令 $M(c,d)=W(c)\otimes F(d)$。带系数 Hochschild 链的第 $p$ 层正是在这条链的两端放入 $M(c_p,c_0)$。两个端面分别作用于 $W,F$，内部面作复合，退化插入单位，带分次交换符号。于是

$$
\boxed{\mathbb U_W(F)\simeq \mathbb{HH}(\mathcal C;W\boxtimes F).}
$$

这是带指定系数的比较。它不把任意 BV 理论等同于某个独立给定的结合代数的普通 Hochschild 同调，也没有自动加入圆周等变结构。一般的无穷范畴版本直接使用导出余端。若 $W$ 是空间值预层，先作自由线性化。

### 定理 3　与任意相互作用消解的相容性

设 $P_\bullet\to F$ 为相干的增广消解，满足对每个 $c$，$|P_\bullet(c)|\simeq F(c)$。则

$$
\boxed{
\left|\mathbb U_W(P_\bullet)\right|
\simeq
\mathbb U_W(|P_\bullet|)
\simeq\mathbb U_W(F).
}
$$

若 $P\to F$ 已经是对象逐点的拟同构，直接得到 $\mathbb U_W(P)\simeq\mathbb U_W(F)$。比较若保留 $J$ 及指定部分取值，则定理 1、2 的延拓空间、障碍类及全部高阶同伦一并保留。

**证明。** 取插入 bar 次数 $p$ 与消解次数 $q$ 构成的双单纯图。张量分别保余极限，两个方向的实现都计算共同的导出余极限。先沿 $q$ 实现用消解，先沿 $p$ 实现得每层的万有迹。相干性来自余极限泛性质，任意有限个消解方向同理。相对结论由余纤维和导出 Hom 的自然性得到。证毕。

这个证明对相互作用的次数和维数都没有限制。它要求沿着插入、坐标变换和接触关系给出相干比较。若只在每个开集分别构造拟同构，未得到图之间的映射，定理便没有比较对象。对于一般双向无界双复形，证明也没有擅自将直和全复形换成直积全复形。

**BV 的哪一部分是消解？** Koszul–Tate 部分通过反场及更高生成元处理运动方程与方程间的关系。BRST 部分还要计算规范对称性的导出不变量。对奇异临界轨迹，自然目标本身可能是导出对象。Felder–Kazhdan 的经典构造明确从 Jacobian 环的 Tate 消解出发 [1]。完整 BV 复形可以保留真实的高阶上同调，故不能先截到 $H^0$ 再援引定理 3。

## 4　量子主方程什么时候恰好控制取值障碍

### 4.1 两个不同的障碍群

设 $\mathcal L$ 是允许的局域作用量空间，$Q$ 为次数一微分，奇括号次数一，$\Delta$ 是已有定义的 BV 算子。此处先用严格模型，$Q^2=\Delta^2=[Q,\Delta]=0$，$Q$ 为导子，$\Delta$ 二阶且二者杀死单位。取

$$
\{a,b\}=(-1)^{|a|}
\big(\Delta(ab)-(\Delta a)b-(-1)^{|a|}a\Delta b\big).
$$

设 $S_0$ 满足经典主方程，$s=Q+\{S_0,-\}$。记量子曲率和扭曲算子为

$$
\mathcal A(S)=QS+\tfrac12\{S,S\}+\hbar\Delta S,\qquad
D_S=Q+\{S,-\}+\hbar\Delta .
$$

由二阶性和 Jacobi 恒等式，

$$
D_S^2=\{\mathcal A(S),-\},\qquad D_S\mathcal A(S)=0.
$$

注意第一式只检测曲率的哈密顿作用，若有中心则 $D_S^2=0$ 本身未必推出主方程。令 $S=S_0+\sum_{n>0}\hbar^n S_n$。第 $N$ 阶需要解

$$
sS_N=-B_N,\qquad
B_N=\Delta S_{N-1}+\frac12
\sum_{\substack{i+j=N\\i,j>0}}\{S_i,S_j\}.
$$

较低阶已解时，第二个恒等式给出 $sB_N=0$。若所有项属于指定的局域变形复形，则 $[B_N]\in H^1(\mathcal L,s)$ 是这一阶的量子化障碍。反项必须属于指定空间。无限维时裸 $\Delta$ 可能不存在，应使用经重整化的变形复形和对应的主方程。

定理 2 的障碍在 $H^1\mathbf R\operatorname{Hom}(C_0,k)$。单有相同的上同调次数，不能认定两个群之间存在自然同构。

### 定理 4　以密度为坐标的相对重构

给出让两种障碍真正对应的一套充分条件。为避免除以形式上不可逆的参数，固定 $K=k((\hbar))$ 或固定非零 $\hbar\in k$ 且 $K=k$。以下变形参数是独立的幂零参数。设

- $(B,D)$ 是含幺分次交换的密度坐标模型，$D=Q+\hbar\Delta$ 满足以上恒等式，取参考元 $1$。
- $(T,u)$ 是带闭真空插入 $u:K\to T$ 的测试复形，可取为前面的万有迹。给定链映射 $\Phi:B\to T^\vee=\mathbf R\operatorname{Hom}_K(T,K)$，表示把密度送到取值。写 $\varepsilon=u^*\Phi$，要求 $\varepsilon(1)=1$。链映射条件就是所用的分部积分恒等式。
- $A$ 为剩余域 $K$ 的局部 Artin 代数，极大理想 $\mathfrak m$ 幂零。令 $I\in(B\otimes\mathfrak m)^0$，以 $w=e^{I/\hbar}$ 表示扰动密度。要求 $\varepsilon(w)=1$。

则存在从归一化量子主方程解到以 $\Phi(1)$ 为基点的归一化相干取值变形的自然映射

$$
\boxed{\quad I\longmapsto \Phi(e^{I/\hbar}).\quad}
$$

若 $\Phi$ 是拟同构，这个映射在所有这些 Artin 测试环上都是空间等价，且对小扩张的障碍、选择及高阶自同伦相容。若只给出较小的局域作用量子空间，还须单独检验在该限制下的比较。

**证明。** 幂零性使指数和对数互逆，均为有限和。由二阶偏差逐项计算

$$
D e^{I/\hbar}
=\hbar^{-1}e^{I/\hbar}
\left(QI+\hbar\Delta I+\tfrac12\{I,I\}\right).
$$

于是归一化解在 $w-1$ 坐标中恰好是 $\ker(\varepsilon)\otimes\mathfrak m$ 的零次闭元。对每个单形张量多项式微分形式 $\Omega^\bullet(\Delta^p)$，把外微分计入总微分，公式逐字成立。这保留规范同伦及所有更高单形。该闭元单纯空间是相应复形的导出映射空间模型，可由多项式形式到单纯上链的收缩或阿贝尔 Maurer–Cartan 比较得到 [2]。

$\Phi(1)$ 为评价映射 $u^*$ 给出链级截面，$1$ 为 $\varepsilon$ 给出截面。两边的相对纤维分别由其核计算。若 $\Phi$ 拟同构，取纤维得到

$$
\ker\varepsilon\xrightarrow{\sim}
\mathbf R\operatorname{Hom}_K(\operatorname{cofib}u,K).
$$

张量有限维 $\mathfrak m$ 并取闭元单纯空间仍是等价。对小扩张 $A'\to A$，令核 $J$ 被极大理想杀死。取满足归一化的分次提升 $\widetilde w$，左侧障碍是 $[D\widetilde w]$，右侧是 $[d\Phi(\widetilde w)]$。二者由同一链映射联系。在作用量坐标中前者为 $\hbar^{-1}[\mathcal A(\widetilde I)]$，因为 $\widetilde w$ 在 $J$ 上作用为一。证毕。

**适用边界。** 这个等价在指定的参考态附近成立。若 $\Phi$ 在链级单射而不满，主方程可描述一类密度型取值。若配对看不到部分密度，闭取值未必推出密度方程。没有额外证明，不能把 $k((\hbar))$ 上的指数比较降回 $k[[\hbar]]$。一般的 $S_0/\hbar$ 指数甚至不属于该 Laurent 级数域。定理 2 完全在 $k[[\hbar]]$ 上成立，无需使用指数。

给定任意兼容基变换的密度至取值比较 $\Psi:L\to\mathcal W$，其余纤维衡量遗漏的取值。一个给定闭取值来自密度当且仅当它在 $H^0\operatorname{cofib}\Psi$ 中为零。对于受限的非线性相互作用，先在切复形上作此检验，再逐阶比较高阶障碍。

### 4.2 在 $k[[\hbar]]$ 上先构造密度复形

下面的形式对反常问题更直接。无需假设已经找到量子主方程解。假设经典 $S_0$、$Q$ 和 $\Delta$ 都在同一个含幺严格 BV 模型中有定义。令 $B$ 为对应的系数代数。若用完成模型，要求以下运算连续。令

$$
\alpha=\Delta S_0,\qquad
D_0'=s+\hbar\Delta,\qquad
\boxed{\ \mathcal D_{S_0}=s+\hbar\Delta+m_\alpha\ },
$$

其中 $m_\alpha$ 是乘以 $\alpha$。最后一项保留经典作用量的测度反常。这个算子作用于密度系数，不要求杀死常数。

**定理 4 的整系数版本。** 对任意满足经典主方程的上述相互作用，$\mathcal D_{S_0}^2=0$。并且对 $S=S_0+\hbar F$，只要 $e^F$ 有定义并可逆，就有

$$
\boxed{
\mathcal A(S_0+\hbar F)=
\hbar e^{-F}\mathcal D_{S_0}(e^F).
}
$$

若系数无 $\hbar$ 扭结，求这种形式的量子修正等价于求指数型的可逆闭密度。对闭的 $w=e^F$，乘以 $w$ 将量子可观测量复形与密度复形识别，

$$
\mathcal D_{S_0}(wf)=wD_{S_0+\hbar F}(f).
$$

**证明。** 经典主方程和 Bianchi 恒等式给出 $(D_0')^2=\hbar\{\alpha,-\}$、$D_0'\alpha=0$。后者也可由对经典主方程作 $\Delta$ 得出。$\alpha$ 为奇元，$\alpha^2=0$。由二阶乘积公式，

$$
D_0'm_\alpha+m_\alpha D_0'
=m_{D_0'\alpha}-\hbar\{\alpha,-\}.
$$

故平方严格为零。再展开
$\mathcal D_{S_0}(e^F)=e^F(\alpha+sF+\hbar\Delta F+\frac{\hbar}{2}\{F,F\})$
便得曲率公式。对 $wf$ 作同一乘积展开，使用 $\mathcal D_{S_0}w=0$ 即得最后一式。证毕。

特别地，$\mathcal D_{S_0}(1)=\alpha$。若坚持把 $1$ 作为不经修正的密度，首阶障碍便是 $\alpha$ 本身是否能由 $sF_0$ 抵消。需要先在允许的零阶函数类内寻找 $F_0$ 并规定 $w_0=e^{F_0}$。一旦固定可逆的 $w_0$，后续 $w/w_0\in1+\hbar B[[\hbar]]$ 的对数总是逐阶有定义。全程未取 $e^{S_0/\hbar}$。

**从密度提升到指定的取值提升。** 设有独立构造的 $R$ 线性链映射

$$
\Phi_R:(B[[\hbar]],\mathcal D_{S_0})
\longrightarrow\mathbf R\operatorname{Hom}_R(\mathbb U_\hbar,R),
\qquad \varepsilon_R=u_R^*\Phi_R .
$$

令 $w_0$ 为已选的闭密度模 $\hbar$，满足 $\varepsilon_0(w_0)=1$。若 $\Phi_0$ 在经典约化上是拟同构，则给定 $w_0$ 后，所有阶的归一化密度提升与 $\Phi_0(w_0)$ 的归一化取值提升具有等价的同伦空间。证明是逐阶取相对纤维，再对完备塔取极限。具体地，$R_n$ 有两项有限自由消解，故即使 $\mathbb U_\hbar$ 不完美，仍有

$$
\mathbf R\operatorname{Hom}_R(\mathbb U_\hbar,R)\otimes_R^{\mathbb L} R_n
\simeq
\mathbf R\operatorname{Hom}_{R_n}(\mathbb U_n,R_n).
$$

两侧都由对 $\hbar^{n+1}$ 取余纤维计算。$\Phi_0$ 为等价则各阶比较由有限过滤归纳为等价，并且与评价映射交换。因而定理 2 的障碍在密度模型中可直接计算为对任一归一化提升 $\widetilde w$ 施加 $\mathcal D_{S_0}$ 后取下一阶。若只允许局域对数反项，这个结论限于相应子问题，需要证明解的对数仍在允许类中。

**有时无需额外的对偶性猜想。** 设一个密度复形 $B_0$ 逐次是有限维向量空间的逆极限，过渡满射，拓扑为逆极限拓扑，微分连续。令 $T_0$ 为逐次连续对偶，取对偶微分。每个连续线性泛函都经某个有限维商分解，所以 $T_0$ 逐次是这些商的对偶的过滤并。再取代数对偶得到 $B_0\simeq\operatorname{Hom}_k(T_0,k)$。这给出线性紧情形的充分条件。要应用于独立定义的局域万有迹，还须将它与此测试复形比较。一般分布空间并不自动具有这种双对偶性质。

## 5　无穷维相互作用下的局域比较

### 5.1 需要比较的两种构造

设 $M$ 是第二可数光滑流形，$\mathcal B$ 是有限个不交坐标球之并组成的满子范畴，含空开集。$B(U)$ 由独立的 BV 构造给出，开集包含对应推前。只从小区域算符定义

$$
\mathbb U_B(U)=
\operatorname*{colim}_{W\in\mathcal B,\ W\subset U}B(W),
\qquad \eta_U:\mathbb U_B(U)\to B(U).
$$

这里索引为开集包含偏序。Weiss 覆盖要求每个有限点集同时包含于一个成员，空点集也计算在内。若 $B$ 满足 Weiss 同伦余下降，则 $\eta_U$ 为等价。事实上 $\operatorname{Map}(B(-),R)$ 对任意目标 $R$ 是空间值层。每个有限配置都能取两两不交的小球邻域，在有限交中同样能这样做，故 $\mathcal B$ 是这套拓扑的基底。层的基底比较与 Yoneda 给出

$$
\operatorname{Map}(B(U),R)\simeq
\lim_{W\in(\mathcal B/U)^{op}}\operatorname{Map}(B(W),R).
$$

在任意 Grothendieck 无穷拓扑斯 $\mathcal X=L\mathcal P(\mathcal C)$ 中，对预层 $P$ 取 $W(c)=P(c)$ 的自由线性化。若第 3 节的余端反演生成普通局部化 $L$ 的关系，即得到 $\mathcal X$ 上的保余极限延拓 [3]。以下过滤论证可逐一应用到这些关系，不要求拓扑斯有足够多的点。任意拓扑斯本身并未指定物理的局域插入图。

### 5.2 完成目标

在可呈示稳定无穷范畴中采用递减过滤 $F^0\leftarrow F^1\leftarrow\cdots$。完备意为 $\lim_p F^p=0$，等价于 $F^0\simeq\lim_p(F^0/F^p)$。令

$$
\operatorname{gr}^pF=\operatorname{cofib}(F^{p+1}\to F^p),\qquad
(\widehat F)^p=\operatorname{cofib}(\lim_q F^q\to F^p).
$$

**完备比较引理。** 关联分次在完备过滤对象范畴内保余极限并联合检测等价。

从常值过滤对象到完备对象的映射谱为零，从而上述完成是包含的左伴随，取极限验证其像完备。它不改任何分次，故可逐层算余极限再完成。若比较的余纤维分次全零，其过滤过渡全为等价，完备性迫使它为零。关于幺半完成见 [4]。

$\bigoplus_i k[[t]]$ 不包含序列 $(t^i)_{i\ge0}$，它却属于 $\lim_n\bigoplus_i k[t]/t^n$。因此“每个固定阶仅有限项”不能替代完成。相干取值也必须在同一范畴中比较。若只允许连续映射，应选择相应的拓扑或过滤目标。

### 定理 5　任意局域经典相互作用及其量子变形的下降

取有限秩、有界分次光滑丛 $E$，其光滑截面空间一般是无穷维的。设场在一个经典解附近展开，给出次数一的对称多微分运算

$$
q_s:\Gamma(U,E)^{\otimes s}\to\Gamma(U,E),\qquad s\ge1,
$$

满足移位 $L_\infty$ 恒等式，紧集上各为有限阶。允许任意高的 $s$，无常数项。定义

$$
K_r(U)=\big(\Gamma^\infty(U^r,E^{\boxtimes r})'\big)_{\Sigma_r},
\quad K_0(U)=k,\qquad B_{\rm cl}(U)=\prod_{r\ge0} K_r(U).
$$

连续对偶给出紧支撑分布核，允许对角接触项。先取这些实际核，再在向量空间复形中证明下降。没有将核空间的完成张量积当成抽象代数张量积。

1. $B_{\rm cl}$ 带 Chevalley–Eilenberg 微分，在按场次数完备的过滤目标中满足 Weiss 同伦余下降。
2. 已有的量子相干开集图若在下述形式系数塔中约化到这个经典图，也满足同伦余下降。更一般地，若量子图在完备过滤目标中有下述自由关联分次，亦成立。故两类量子模型均有 $\eta_U$ 等价。此结论对相互作用的次数没有上界。

**经典证明。** 把 $q_s$ 代入一个槽的转置将 $r$ 变为 $r+s-1$。先在光滑测试截面上求导并限制到部分对角，随后由分布作用。未在奇异分布间直接相乘。每个输出次数只有有限个来源。移位 $L_\infty$ 恒等式保证平方为零，局域性保证与延零相容。

在第 $r$ 个关联分次只剩 $q_1$ 的转置。Weiss 覆盖 $\{U_i\}$ 给出 $U^r$ 的普通覆盖 $\{U_i^r\}$。取局部有限光滑单位分解 $\chi_i$，在增广 Čech 链上把核乘 $\chi_i$ 并在指标前插入 $i$，再求和。支撑紧，和有限。该算子与 Čech 边界的反对易和为恒等。对有限置换群平均，取余不变量正合。零次核用非空指标集的单形。固定 $r$ 后内部次数有界，先算 Čech 同调即可，无需截断与内部微分交换。由完备比较引理得证。

**量子证明之一。** 在任意可呈示稳定 $k$ 线性背景中取相容系统

$$
\mathcal V_{\rm ad}=\lim_n\operatorname{Mod}_{R_n}(\mathcal V),\qquad
R_n\otimes^{\mathbb L}_{R_{n+1}}B_{n+1}\simeq B_n.
$$

可取 $\mathcal V$ 为经典部分的完备过滤目标，前提是该过滤确实被提升。过渡由扩张标量给出，保余极限，故系统余极限逐层算。对任意覆盖，设比较的余纤维为 $C_n$。经典结论给 $k\otimes^{\mathbb L}_{R_n}C_n=0$。$R_n$ 的有限幂次过滤各商均为 $k$，逐次取三角得 $C_n=0$。这不要求上同调平坦或有界。这里的经典约化必须是导出约化。

**量子证明之二。** 裸场次数往往不被量子微分保持。给 $\hbar$ 权重二，给一个场权重一，用总权 $p=r+2g$。若每个非自由顶点 $\hbar^g I_r$ 满足 $2g+r\ge3$，它在哈密顿作用中提权 $2g+r-2$。自由 $Q$ 和 $\hbar\Delta$ 保权。假设所有核收缩已正则化且有定义，完整开集图及其相干操作保过滤，关联分次为自由量子图。固定 $p$ 再按 $\hbar$ 阶数过滤，只有 $0\le g\le\lfloor p/2\rfloor$。$\hbar\Delta$ 严格提升这一过滤，各商为经典线性核 $\hbar^gK_{p-2g}$。有限次三角加上完备比较引理给出所需等价。证毕。

这里没有把某个满足主方程的 $I$ 生硬替换成 $tI$。不同顶点之间的抵消可能因此失效。对有曲率、非局域顶点或缺少相干开集图的理论要重新论证。

**重整化群检验。** 若尺度间有 $d_bU_{ba}=U_{ba}d_a$ 和 $U_{cb}U_{ba}=U_{ca}$，且可逆权重 $w_a$ 满足 $d_aw_a=0$ 和 $U_{ba}w_a=w_b$，则以 $m_w$ 表示乘法，

$$
D_a=m_{w_a}^{-1}d_am_{w_a},\qquad
R_{ba}=m_{w_b}^{-1}U_{ba}m_{w_a}
$$

给出平方零微分、链映射及复合律。这只在这些运算有共同定义域时使用，在不同区域间还须单独构造不交插入操作。对已经构造的领圈 bar 比较，若完成张量与分次相容，则同一引理从分次等价提升切除。单靠 Weiss 下降无法假设任意方向的领圈都是拓扑的。

**已知结果校验。** Costello–Gwilliam 的欧氏微扰 BV 框架中，一旦选定量子化，量子可观测量确实组成经典因子化代数的平坦形变 [5]。Wang–Williams 对其指定的平坦 $\mathbb R^{d'}\times\mathbb C^d$ 拓扑–全纯理论证明，当 $d'\ge2$ 时，符合其场与相互作用假设的经典主方程解可全阶量子化 [6]。这类结论实质性地检验了量子化存在。Costello–Francis–Gwilliam 的三维 Chern–Simons 模型用上述总权得到局部常值过滤 $E_3$ 代数，完美模给出线缺陷的 Hochschild 迹 [7]。这些例子各有几何前提。

## 6　两个无法由更换消解排除的反例

### 6.1 非退化奇辛的相互作用也可能没有量子提升

这里量子提升要求保留经典二元泊松运算，即 $BD_0$ 意义的提升。若只要求一个线性复形，经典复形作常值延拓总能存在。$BD_0$ 的二元乘法满足 $d\mu=\hbar\ell$，其中 $\ell(a,b)=(-1)^{|a|}\{a,b\}$ [8]。

任何这样的导出提升都在经典上同调上诱导次数一的 Bockstein $\beta$，满足

$$
\beta(ab)=(\beta a)b+(-1)^{|a|}a\beta b+\ell(a,b).
$$

**理由。** 对导出 $R$ 模张量系数扩张 $k\to R/(\hbar^2)\to k$ 取连接映射。Bockstein 对映射自然，对外张量满足分次 Leibniz 公式，可用逐次自由替换后提升代表元并对乘积求微分来验证。对二元结构映射 $\mathrm{BD}_0(2)\otimes^{\mathbb L} B^{\otimes^{\mathbb L}2}\to B$ 使用自然性，操作本身的连接像为 $\beta(\mu)=\ell$。故该必要条件只依赖经典上同调的乘法和括号，保留二者的拟同构无法绕过它。

取三对规范奇辛坐标

$$
A=k[b_1,b_2,b_3]\otimes\Lambda(c_1,c_2,c_3),\quad
|b_i|=-2,\quad |c_i|=1,\quad
\Delta=\sum_i\partial_{b_i}\partial_{c_i}^{L},
\qquad S=b_2c_1c_2+b_3c_1c_3.
$$

写 $Q=\{S,-\}$，$u_i=b_ic_i$，$v=b_2c_3$，$w=b_3c_2$。直接用左导数得到

$$
Qb_1=u_2+u_3,\quad Qc_1=0,\qquad
Qb_i=-b_ic_1,\quad Qc_i=c_1c_i\quad(i=2,3).
$$

故 $\{S,S\}=0$，$\Delta S=-2c_1$。经典向量场提高一次多项式总次数，因而线性项 $c_1$ 不能是边界。这已经说明固定模型的首阶反常。与模类的关系见 [9]。

还有更强的检验。$v,w$ 都是闭的，且

$$
vw=-u_2u_3=Q(b_1u_2),\qquad
\ell(v,w)=\Delta(vw)=u_2-u_3 .
$$

由于 $[v][w]=0$，前面的 Bockstein 公式要求 $[u_2-u_3]$ 落在 $[v]H^0+[w]H^0$ 中。投影到多项式二次部分，右侧至多是 $v,w$ 的常数线性组合。次数 $-1$ 且多项式二次的边界只由 $Qb_1,Qb_2,Qb_3$ 张成，其张成空间加上 $v,w$ 仍不含 $u_2-u_3$。矛盾。

**真正的无穷维版本。** 在分次实 Hilbert 坐标上取可数个这样的块，偶、奇坐标均为 $\ell^2$，用逐坐标奇配对。限制到各多项式次数的有序单项式系数绝对可和的函数。乘法满足卷积估计，$\Delta$ 在多项式次数 $r$ 上的算子范数至多 $r(r-1)$，因为每个单项式只可能收缩有限对变量。有限和稠密，故奇括号和二阶恒等式连续延拓。可取次数直和的实际多项式或按次数完成的形式函数。令 $S_\infty=\sum_{j\ge1}2^{-j}S^{(j)}$，它是连续三次多项式。不同块互不收缩，经典主方程仍成立。第一块中 $vw=Q_\infty(2b_1u_2)$。把其余变量置零是保乘法的经典链映射，若上同调上存在前述关系，投影便产生原矛盾。此例无须使用形式的 $\delta(0)$，也未声称涵盖一切椭圆局域理论。

### 6.2 量子主方程成立，归一化取值仍不存在

取 $|x|=|y|=0$，$|\xi|=|\eta|=-1$，$\Delta=\partial_x\partial_\xi+\partial_y\partial_\eta$，令 $S=x^2y$。没有反场项，故 $\Delta S=\{S,S\}=0$，$D=\{S,-\}+\hbar\Delta$ 确为量子微分。然而

$$
F=2y\eta-x\xi,\qquad
D F=2yS_y-xS_x+\hbar(2-1)=\hbar\mathbf1.
$$

任意归一化 $R$ 线性链映射到 $R$ 都会给 $0=\hbar$。模 $\hbar$ 时在原点取值给出归一化经典解，第 1 阶障碍在 $[F]$ 上取一。反例说明，即使量子化障碍消失，路径积分取值障碍也可能非零。若允许非归一化、改变目标或插入吸收零模，所问的延拓问题随之改变。

## 7　连续路径空间上直接构造相互作用 BV 积分

本节取实际的 $\hbar>0$。时空是一维圆周 $M=\mathbb R/T\mathbb Z$，场空间为无穷维 $C(M,\mathbb R)$。令 $L=-\partial_t^2+m^2$，$m>0$，$\gamma$ 为协方差 $\hbar L^{-1}$ 的中心高斯概率。其连续版本可由 Fourier 展开和增量估计得到。具体地，增量方差受常数倍的 $|t-s|$ 控制，用高斯高阶矩和连续性定理即可。取光滑有下界的实势 $V$，它及每阶导数均至多按某个多项式增长。令

$$
d\mu_V(x)=Z_{\rm rel}^{-1}
\exp\left(-\hbar^{-1}\int_M V(x(t))\,dt\right)d\gamma(x).
$$

密度处处严格正且有上界，$0<Z_{\rm rel}<\infty$。没有假设耦合很小。高斯连续路径的上确界范数有所有有限矩，足以支配下面的微分和积分。

### 定理 6　局域 BV 取值、同伦下降与正性

令 $\mathcal P$ 为零点取零、所有导数至多多项式增长的光滑函数空间，包括函数本身的增长条件。置 $\mathcal D(U)=C_c^\infty(U)$，考虑

$$
B(U)=
\operatorname{Sym}(\mathcal D(U)\otimes\mathcal P)
\otimes\Lambda(\mathcal D(U)).
$$

第一个因子为零次，生成元表示 $X_{f,p}(x)=\int f(t)p(x(t))\,dt$。第二因子的生成元为 $-1$ 次反场 $\theta_h$。张量积取代数意义。常数项单独使用单位。以下运算可直接在自由生成元上定义，因而不需要假设所有路径泛函都能这样表示。

记 $\partial_h$ 为沿 $h$ 的方向导数。它将 $X_{f,p}$ 送到 $X_{fh,p'-p'(0)}+p'(0)\int fh$。令

$$
J_h(x)=\int_M ((Lh)(t)x(t)+h(t)V'(x(t)))\,dt,\qquad
A_h=\hbar\partial_h-J_h .
$$

定义

$$
D(F\theta_{h_1}\cdots\theta_{h_r})=
\sum_{i=1}^r(-1)^{i-1}(A_{h_i}F)
\theta_{h_1}\cdots\widehat{\theta_{h_i}}\cdots\theta_{h_r}.
$$

则 $D^2=0$，单位闭，$D$ 的阶数至多二，$B$ 满足 Weiss 同伦余下降。对零次取 $\lambda(F)=\int F\,d\mu_V$，其余次数取零，得到通过第 5 节局域万有迹的归一化链映射，且在复化后 $\lambda(\bar F F)\ge0$。

**证明。** 在生成元上有

$$
\partial_hJ_g=\int_M h Lg+\int_M hg\,V''(x)
=\partial_gJ_h .
$$

故 $[A_h,A_g]=0$，外代数反对称化给出平方零。$-J_h$ 部分与移除一个反场合起来是一阶导子，方向导数与移除一个反场合起来为二阶，接触项为 $\hbar\partial_hF$。不交支撑上接触项消失，延零保留全部公式。因此获得相干的不交插入图。

为证明同伦下降，给生成元权重一，按总生成元数作向上穷尽的过滤。$D$ 不增加该数，因为 $J_h$ 至多是一个生成元加常数。每个固定总次数的关联分次内部有界，其底层为有限个 $\mathcal D(U)^{\otimes r}$ 与常系数标签的张量及有限群的分次对称商。这里不能随意将代数张量替换成所有光滑核。对增广 Čech 循环中出现的有限多个纯张量，将各槽的紧支撑并入紧集 $K$。Weiss 条件保证 $K^r$ 由 $U_i^r$ 覆盖。用 Lebesgue 数在 $K$ 附近取足够细的有限光滑截断分解。分别在各槽乘截断，每个固定多指标的非零支撑积落在某个 $U_i^r$ 中。逐槽相乘与 Čech 边界交换，对该多指标插入同一个 $i$ 即给出原像。有限求和复原原循环。对称商正合，按有限过滤归纳再取过滤余极限，得到下降。由第 5 节基底比较得到 $\eta_U$ 等价。

最后对高斯测度沿光滑方向 $h$ 作分部积分，先对柱函数验证，再用高斯平移公式及支配收敛处理上述插入。得到

$$
\hbar\int\partial_h F\,d\mu_V=\int FJ_h\,d\mu_V.
$$

故 $\lambda D=0$。常数和正性由概率测度给出。证毕。这里 $L$ 只作用在光滑的 $h$ 上，不要求随机路径有二阶导数。

### 7.1 与通常配分函数的关系

在粒子质量取一的约定下令
$H_V=-\frac{\hbar^2}2\partial_x^2+\frac{m^2}2 x^2+V(x)$，取半有界二次型对应的自伴实现。记 $p_{\hbar t}$ 为自由热核。Feynman–Kac 公式 [10] 给出

$$
K_t^V(a,b)=p_{\hbar t}(a,b)\,
\mathbb E^{a,b}_t\left[
\exp\left(-\frac1\hbar\int_0^t
\left(\tfrac{m^2}2 x(s)^2+V(x(s))\right)ds\right)\right],
$$

其中桥的扩散方差率为 $\hbar$。若 $V\ge-C$，核受 $e^{Ct/\hbar}K_t^0$ 控制。自由振子 Mehler 核为

$$
K_t^0(a,b)=
\sqrt{\frac{m}{2\pi\hbar\sinh(mt)}}
\exp\left(
-\frac{m((a^2+b^2)\cosh(mt)-2ab)}
{2\hbar\sinh(mt)}
\right).
$$

它对每个正时间均平方可积，故把 $t$ 分成两半就得到迹类算子。由桥的条件独立性，

$$
K_{s+t}^V(a,b)=\int_{\mathbb R}K_s^V(a,c)K_t^V(c,b)\,dc .
$$

把端点闭合并积分，半时间分解与 Hilbert–Schmidt 公式给出通常的算子迹。自由闭合测度经归一化后正是 $\gamma$。可将各分段 Mehler 核相乘，其指数是在每段上以给定端值解 $Lx=0$ 的最小二次作用量之和。按零端值涨落与这组分段解正交分解 Cameron–Martin 空间，得到同一有限点联合高斯律。因而

$$
\boxed{
\operatorname{Tr}(e^{-TH_V/\hbar})
=\frac{Z_{\rm rel}}{2\sinh(mT/2)} .
}
$$

任意有限个切口对应迭代上述积分。正核用 Tonelli，带多项式增长插入的闭合积分用高斯矩控制绝对可积性。将圆周等分为两半，对一半上的插入 $F$ 令 $K_{T/2}^{V,F}$ 为插入后的桥核。时间反射并复共轭得到另一半，故

$$
\lambda((\Theta F)F)=
\frac{\int_{\mathbb R^2}|K_{T/2}^{V,F}(a,b)|^2\,da\,db}
{\operatorname{Tr}(e^{-TH_V/\hbar})}\ge0.
$$

对内部反场方向取紧支撑，条件桥上的高斯分部积分无端点项。该论证给出振幅及内部 Ward 关系的缝合，没有将所有边界 BV–BFV 数据一并宣称为已构造。

## 8　无穷维 Hilbert 复形何时真的是消解

第 7 节只用了积分恒等式。现在可以独立计算一个明确的解析实现的全部上同调。

令 $H=H^1_{\rm per}(M)$ 取内积 $\hbar^{-1}\int(h'g'+m^2hg)$。这是 $\gamma$ 的 Cameron–Martin 空间。选实 Fourier 本征函数归一化得到 $H$ 的正交基，记对应的标准高斯坐标为 $y_i$。以可数个此类坐标生成整个路径的概率信息。令

$$
\mathcal H^r=L^2(\mu_V;\Lambda^r H),\qquad
d_r:\mathcal H^r\to\mathcal H^{r+1}
$$

为光滑柱形式的外微分的闭包。柱形式取有限个坐标和方向，系数可取光滑紧支撑函数及其线性张成。各坐标分部积分给出稠密定义的形式伴随，故可闭。将极限用图范数逼近可知 $d^2=0$。取

$$
\mathcal B^{-r}=\mathcal H^r,\qquad
D|_{\mathcal B^{-r}}=-\hbar\,d_{r-1}^*,\quad r\ge1,
\qquad D|_{\mathcal B^0}=0.
$$

复形的各次取相应闭算子的定义域，讨论代数的核模像。第 7 节的插入把 $\theta_h$ 送到常向量 $h$。对柱测试形式分部积分，恰得同一 $D$ 公式，故插入落在这些定义域内并给出链映射。这里没有假定代数插入的图闭包必为最大伴随域。

### 定理 7　稳定势下的非微扰消解

若 $V=V_c+W$，$V_c$ 凸且有下界，$W$ 有界，两部分均光滑，各阶导数至多多项式增长，则

$$
\boxed{
H^{-r}(\mathcal B,D)=0\ (r>0),\qquad
H^0(\mathcal B,D)\xrightarrow[\ \lambda\ ]{\ \sim\ }\mathbb R .
}
$$

所有像均闭，零次的同构由 $\mu_V$ 积分给出。本类包括每个有下界的实单变量多项式。对于非常数多项式，可在足够远的两端保留原函数，中间作凸延拓再光滑化。具体可先将 $V''$ 在中间的负部用光滑正修正盖住，再在两侧 $V''>0$ 的远处各减去一个非负光滑函数，调节两侧的权重使修正的零阶矩与一阶矩同时为零。多项式两端的正曲率总量足够大。二次积分给出紧支撑修正。常数或本来凸的势无需修正。

### 8.1 有限维估计与无限维极限

**第一步，各有限维边缘有共同的曲率界。** 先取 $V=V_c$。前 $N$ 个标准坐标的边缘密度写成

$$
e^{-U_N(y)}
=\mathrm{const}\ e^{-|y|^2/2}
\mathbb E_z\exp\left(
-\hbar^{-1}\int V_c\big(\sum_{i\le N}y_i h_i(t)+z(t)\big)\,dt
\right)
$$

其中 $z$ 是独立高斯余项，$h_i$ 是对应的 Cameron–Martin 基。将积分换成带正权重的 Riemann 和。此时只涉及有限个 $z(t)$，其高斯向量可表示为有限个独立标准高斯的线性像。对这些变量和 $y$，指数因子乘高斯密度联合对数凹。由 Prékopa 边缘定理 [11]，期望仍对数凹。由连续路径和下界用支配收敛，逐点极限仍对数凹。所有有限阶微分均可在紧 $y$ 集上一致地用高斯矩控制。因此 $U_N$ 光滑，且对所有 $N$，

$$
\nabla^2 U_N\ge I .
$$

这里处理的是原相互作用测度的实际边缘，无需将不同截断测度下的原像直接互相比对。

**第二步，一条与坐标数无关的估计。** 在 $\mathbb R^N$ 的加权空间，写 $\delta=d^*$。对紧支撑光滑 $r$ 形式，分部积分得

$$
\|d\omega\|^2+\|\delta\omega\|^2
=\|\nabla\omega\|^2+
\left\langle\sum_{ij}
(\partial_i\partial_j U_N)\,dy_i\wedge\iota_j\omega,\omega\right\rangle
\ge r\|\omega\|^2.
$$

这是把 $d=\sum dy_i\wedge\partial_i$ 和 $\delta=\sum \iota_i(-\partial_i+\partial_i U_N)$ 展开，用楔乘与内乘的反对易关系后得到。对角化 Hessian，每个基 $r$ 形式得到 $r$ 个特征值之和。先乘大球截断，再在紧集内平滑化，估计延拓到两个算子的共同域。截断的交换误差由截断梯度控制，紧集内权重与普通测度等价，零阶光滑系数与平滑化的误差趋零。

在 $(\ker\delta_r)^\perp=\overline{\operatorname{im}d_{r-1}}$ 上 $d_r=0$，故 $\delta_r$ 有下界 $\sqrt r$，从而 $\delta_r$ 和 $d_{r-1}$ 的像均闭。联合核为零，任一闭 $r>0$ 形式有原像，最小原像范数至多 $\|\omega\|/\sqrt r$。同理对任意 $\omega\in\operatorname{Dom}d_r$，正交投影 $P_r$ 到 $\ker d_r$ 满足

$$
\|\omega-P_r\omega\|\le
\frac{\|d_r\omega\|}{\sqrt{r+1}}.
$$

这是上一次数闭像估计的对偶形式，对 $r=0$ 也成立，此时 $P_0$ 为取均值。背景参见 [12]。

**第三步，过到无穷维。** 给定闭的 $r>0$ 形式 $\omega$，按 $d$ 的图范数取柱近似 $\omega_j$。每个近似在一个有限坐标空间中，使用的是第一步的真实边缘，拉回保范数。第二步给出

$$
d\beta_j=P_r^{(j)}\omega_j,\qquad
\|\beta_j\|\le \|\omega_j\|/\sqrt r,\qquad
\|d\beta_j-\omega_j\|\le \|d\omega_j\|/\sqrt{r+1}.
$$

有限维原像可由光滑紧支撑形式作图范数逼近，拉回后在无限维闭包域中。取弱收敛子列 $\beta_j\rightharpoonup\beta$，而 $d\beta_j\to\omega$ 强收敛。闭线性算子的图是弱闭的，所以 $d\beta=\omega$。零次用同一均值估计得到闭函数仅为常数。每个 $d$ 的像等于下一个核，因此闭。

**第四步，允许非凸相互作用。** 当 $W$ 有界时，$\mu_V$ 与 $\mu_{V_c}$ 的密度比上下有严格正界。所有次数的 $L^2$ 范数和 $d$ 的图范数等价，故 $d$ 的域、核、像和闭像性质保持。伴随算子随测度变化，不能直接说它相同。但闭像定理给出 $\operatorname{im}d_{r}^*=(\ker d_r)^\perp$。因此在 $r>0$ 上伴随复形正合，在零次其像恰为均值零子空间。乘以 $-\hbar$ 不改变核与像。证毕。

**解释。** 对这个全局 Hilbert 实现，连续归一化的零次线性 Ward 取值唯一，原始振幅的整体因子仍由第 7.1 节的标度确定。取测试复形为 $(\mathcal H^\bullet,\hbar d)$，在闭算子域上用 $L^2$ 配对，第 $r$ 阶乘 $(-1)^{r(r+1)/2}$，伴随恒等式给出到测试复形对偶的链映射。两边都只剩常数类，配对在其上为一，故对代数导出对偶得到拟同构。这个结论验证了密度与取值比较的线性部分。这不自动证明第 7 节的局域代数与第 8 节的解析实现拟同构。整个 $L^2$ 不是逐点乘法代数，不能据此在它上面随意取指数或断言所有局域量子理论都满足定理 4 的乘法条件。

## 9　结论与核验

最直接的表述是把给定部分取值的延拓空间作为待研究的对象，用相对万有迹的导出对偶计算其线性障碍。消解负责正确计算源，量子主方程负责使密度或量子可观测量的结构成立。满足第 4 节的比较条件时，BV 密度复形可以直接计算相对取值的提升问题。

对于独立的相互作用模型，最需验证的是从允许的局域密度到全部相干插入之对偶的分部积分映射，包括其连续性、对背景的自然性和同伦纤维。仅检查零次期望不能完成这一比较。

用分次多项式的精确运算复核了第 6.1 节的左导数、经典主方程、乘积边界和括号。权重二的五列及添加目标后的六列秩分别为 5、6。另对总多项式次数至多五的 210 个基单项式逐一检验经典微分和保留反常的密度微分平方为零，并符号核验 $D(2y\eta-x\xi)=\hbar$。有限检查只用于核对符号，一般证明见正文。

## 参考文献与用途

1. Giovanni Felder, David Kazhdan, [The classical master equation](https://arxiv.org/pdf/1212.1631)，§4.1。经典 BV 与 Tate 消解。
2. Vasily Dolgushev, Christopher Rogers, [A Version of the Goldman–Millson Theorem for Filtered L-infinity Algebras](https://arxiv.org/pdf/1407.6735)，命题 2.4。阿贝尔情形的单纯 Maurer–Cartan 比较。
3. Jacob Lurie, [Higher Topos Theory](https://www.math.ias.edu/~lurie/papers/HTT.pdf)，定理 5.1.5.6、命题 5.5.4.20。预层与局部化。Hochschild 链的 bar 模型可参照 Christopher Brav, Tobias Dyckerhoff, [Relative Calabi–Yau structures](https://arxiv.org/pdf/1606.00619)，第 6 页。
4. Owen Gwilliam, Dmitri Pavlov, [Enhancing the filtered derived category](https://arxiv.org/pdf/1602.01515)，定理 2.25、命题 2.26。完成、Day 卷积与关联分次。
5. Kevin Costello, Owen Gwilliam, [Factorization algebra](https://arxiv.org/pdf/2310.06137)，§4.2 定理 2。洛伦兹版本的不同假设见 Owen Gwilliam, Kasia Rejzner, [The observables of a perturbative algebraic quantum field theory form a factorization algebra](https://arxiv.org/pdf/2212.08175)，定理 1.3 与 §6。
6. Minghao Wang, Brian R. Williams, [On the renormalization and quantization of topological-holomorphic field theories](https://arxiv.org/pdf/2407.08667v3)，定理 1.2、3.27。至少两个拓扑方向的平坦模型。
7. Kevin Costello, John Francis, Owen Gwilliam, [Chern–Simons factorization algebras and knot polynomials](https://arxiv.org/pdf/2602.12412)，定理 1.1、2.5 与引理 4.7。完美模的迹和三维相互作用模型。
8. Owen Gwilliam, Rune Haugseng, [Linear Batalin–Vilkovisky quantization as a functor of ∞-categories](https://arxiv.org/pdf/1608.01290)，定义 2.3.9。二元运算的微分。第 6 节的 Bockstein 检验由该关系推导。
9. Andrew James Bruce, [Modular classes of Q-manifolds](https://arxiv.org/pdf/1705.03323)，定义 3.3。模类与改变体积元。
10. Barry Simon, [A Feynman–Kac Formula for Unbounded Semigroups](https://arxiv.org/pdf/math-ph/9907022)，定理 1.1。这里只使用势连续且有下界的情形。
11. Adrien Saumard, Jon A. Wellner, [Log-concavity and strong log-concavity](https://arxiv.org/pdf/1404.5886)，定理 3.3、3.8。对数凹性与取边缘。
12. Jon Johnsen, [On the spectral properties of Witten-Laplacians, their range projections and Brascamp–Lieb's inequality](https://arxiv.org/pdf/1703.10011)。Yuxin Yang, [Itô–Wiener chaos and the Hodge decomposition on an abstract Wiener space](https://arxiv.org/pdf/1111.1295)。分别作为有限维加权估计和自由高斯情形的背景，第 8 节给出本文所用的极限论证。

---

[第 2 卷 · 从主方程到取值障碍](../proofs/02-quantization.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从万有迹的导出连续对偶重构 BV 理论](bv-dual-trace-reconstruction.md)
