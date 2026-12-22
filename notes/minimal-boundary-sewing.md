# 从切口振幅重建最小边界态空间

**研究笔记 · 2026-12-22**

沿时间方向把圆柱切开，两个半圆柱各制备一个态。缝合的结果是两态的配对。如果知道全部这样的配对，能否确定中间态空间？如果只给一个固定宽度的圆柱，能否继续切成任意宽度？对于有相互作用的场，能否只用少数几种插入就锁定整个模型？

本文分别证明以下结论。

| 给定的数据 | 可恢复的内容 | 需要的条件 |
|---|---|---|
| 半片的正核 | 最小 Hilbert 实现及有界插入 | 插入满足反射伴随和范数界 |
| 两张相距固定的切片上任意源的联合特征泛函 | 归一化时间演化、时间零乘法代数、全部有序圆柱振幅 | 时间零可观测量作用于真空生成稠密空间 |
| 同一数据再加一倍间距的数据 | 检测时间演化是否离开已制备的空间 | 已有自伴热半群实现 |
| 一张切片上的有限个 Wick 平均值 | 圆上多项式相互作用的全部未知非常数耦合 | 已知自由部分、Wick 方案和候选势的次数 |
| 完美制备对象及其链级配对 | 判断最小商函子是否由完美对象表示 | 配对在同伦范畴中有广义逆 |

其中第四项是一个连续空间、非微扰例子。它是指定模型族内的逆问题。前面三项允许更大的模型族，输入也相应更多。本文只处理圆柱切割和明确写出的代数缝合，不声称从一个圆柱决定任意拓扑上的振幅。

[无穷范畴总纲](infinity-framework.md) · [研究索引](../README.md)

## 1. 最小表示的定义

固定一个切口 $\Sigma$。用 $\mathcal P$ 表示一侧允许的制备，包括几何、外源及插入。令

$$
K(X,Y)=\zeta(X^\dagger\#_\Sigma Y)
$$

是缝合后的闭振幅，约定第一槽反线性。假设每个有限 Gram 矩阵都半正定。令 $P=\mathbb C[\mathcal P]$ 为自由向量空间，$N=\{p:K(p,p)=0\}$。

**定理 1。** 存在最小实现

$$
\mathcal H_{\min}=\overline{P/N},\qquad
\Psi_X=[X],\qquad K(X,Y)=\langle\Psi_X,\Psi_Y\rangle .
$$

在任何保持制备标签的实现中，都有从 $\mathcal H_{\min}$ 出发的唯一等距映射，像是所有制备态的闭线性包。两个最小实现唯一幺正等价。

**证明。** 半正定型的 Cauchy–Schwarz 不等式保证 $N$ 恰为与全部制备正交的子空间。将 $[X]$ 送到另一实现中的同名向量，所有有限线性组合的平方范数都保持。因此映射在商上良定义，连续延拓并由稠密性唯一确定。

若带标记的圆柱 $A$ 作用于制备，满足

$$
K(X,AY)=K(A^\dagger X,Y),\qquad
K(Ap,Ap)\le C_A^2 K(p,p),
$$

则 $A$ 下降为有界算子，镜像变为伴随，串接变为复合。这一步是附加的可检验条件。一个没有插入标签的 Gram 矩阵不指定全部边界算子。

对于两个切口，不交并乘法性给出等距映射 $\mathcal H_{\min}(\Sigma)\widehat\otimes\mathcal H_{\min}(\Gamma)\to\mathcal H_{\min}(\Sigma\sqcup\Gamma)$。满射等价于积态的线性组合稠密。例如二维拓扑场论取 $A=\mathbb C^n$，正交幂等元 $e_i$ 的迹均为一。无标记的单圈曲面只制备 $u=\sum e_i$ 的倍数。双圈还能制备 $\sum e_i\otimes e_i$，当 $n>1$ 时它与 $u\otimes u$ 线性无关。这说明单切口最小性和全体切口的强幺半性需要分别检验。参见 [Im–Khovanov–Ostrik，§4.1](https://arxiv.org/pdf/2303.02696)。

## 2. 一段固定宽度的圆柱

令 $\mathcal H$ 上有自伴非负算子 $H$，单位真空 $\Omega$ 满足 $H\Omega=0$。令 $T_s=e^{-sH}$。时间零实标量的有界插入记作 $W(f)=e^{i\phi(f)}$，$f$ 为实光滑空间测试函数。只用到 $W(f)W(g)=W(f+g)$、$W(f)^*=W(-f)$ 及 $W(0)=1$。空间位置由测试函数标签保留。

取固定的两层间距 $t>0$，只观察

$$
K_t(f,g)=\langle W(f)\Omega,T_tW(g)\Omega\rangle .
$$

几何上两张切片在 $-t/2,+t/2$。这里的数据包括所有 $f,g$，蕴含任意阶插入，远多于普通场的二点函数。令

$$
G(f,g)=K_t(0,g-f)
=\langle W(f)\Omega,W(g)\Omega\rangle.
$$

**定理 2。** 若 $W(f)\Omega$ 的线性包稠密，则 $K_t$ 决定保持所有源标签和真空的最小实现、时间零代数以及整个强连续自伴热半群。只用相距 $t$ 的两层即可。

**证明。** 用 $G$ 作第 1 节的商并完备化，记元素为 $u_f$。真空为 $u_0$，时间零插入为 $W(h)u_f=u_{f+h}$，保持 $G$ 因而酉。若需要空间区域 $O$ 的时间零代数，就取 $\operatorname{supp}f\subset O$ 的这些算子生成的 von Neumann 代数。

在这个空间上，$0\le K_t\le G$ 作为二次型，故唯一确定一个正收缩 $R$，满足

$$
\langle u_f,Ru_g\rangle=K_t(f,g).
$$

由循环性，$u_f\mapsto W(f)\Omega$ 酉，$R$ 在这个酉识别下就是 $T_t$。谱定理给出

$$
\boxed{\quad T_s=R^{s/t}\quad(s>0),\qquad H=-t^{-1}\log R.\quad}
$$

$R$ 单射，零可以是连续谱点。对数取自然谱定义域 $\{v:\int_{(0,1]}|\log r|^2\,d\langle v,E_R(r)v\rangle<\infty\}$。不能假设热核有有界逆。对 $s_1<\dots<s_n$，所有有序振幅随即由

$$
\langle\Omega,W(f_1)R^{(s_2-s_1)/t}W(f_2)
\cdots R^{(s_n-s_{n-1})/t}W(f_n)\Omega\rangle
$$

给出。实时间演化由同一 $H$ 的谱演算确定。若热核为迹类，则相应正长度闭柱的真空能归一化配分函数为 $\operatorname{Tr} R^{s/t}$。

最后，用 $K_t$ 自己作商得到的态向量映到 $R^{1/2}u_f$。因 $R^{1/2}$ 自伴且单射，其像稠密，故这也是同一个最小空间。特别要区分两个坐标系。标签平移直接作用于 $G$ 的制备态，通常不能把这个平移照抄到已经热演化的 $K_t$ 制备态上。证毕。

### 2.1. 两个宽度足够检测遗漏的动力学

取消循环性。设 $U:\mathcal H_G\to\mathcal H$ 是制备等距嵌入，$P=UU^*$，$R_s=U^*T_sU$。从 $K_t,K_{2t}$ 的矩阵元能构造

$$
\boxed{
D_t=R_{2t}-R_t^2
=\big((1-P)T_tU\big)^*\big((1-P)T_tU\big)\succeq0 .
}
$$

这由在两个 $T_t$ 间插入 $P+(1-P)$ 立即得到。对任意 $u$，$\langle u,D_tu\rangle$ 等于演化到切口后，积累在制备子空间正交补中的平方范数。

**从标量振幅直接算。** 取有限个中间源 $F=(f_1,\dots,f_n)$，写 $G_F=(G(f_i,f_j))$、$v_F(g)=(K_t(f_i,g))_i$，用 $G_F^+$ 表示 Moore–Penrose 逆。则

$$
\langle u_g,D_tu_g\rangle
=K_{2t}(g,g)-\sup_F v_F(g)^\dagger G_F^+v_F(g).
$$

因为二次项是 $T_tUu_g$ 在 $\operatorname{span}\{Uu_{f_i}\}$ 上正交投影的平方范数，增大列表就趋于在整个制备子空间上的投影。任意有限列表给出遗漏量的上界。若每个标签 $g$ 的遗漏量都为零，正性和稠密性给出 $D_t=0$。这和[此前用一个环面热迹检验源完备性](ads-sources.md)所回答的问题不同。这里检验可见态经演化会不会进入其他扇区，不需要先知道总热迹。

**等号判据。** 对某一个 $t>0$ 有 $D_t=0$，当且仅当制备子空间约化全部 $T_s$。事实上等号先给 $T_t$ 的不变性，自伴性给约化性，再由 $T_s=T_t^{s/t}$ 得结论。由于该子空间也约化所有 $W(f)$，它就包含了用这些源和任意正时间段所能生成的全部真空态。若原实现对这些词循环，这等价于制备子空间已经是全空间。始终与真空及所有插入解耦的直和扇区不能由这些数据排除。

例如在一个可见方向上混合两种能量，$R_s=p e^{-sE_1}+(1-p)e^{-sE_2}$。则

$$
D_t=p(1-p)(e^{-tE_1}-e^{-tE_2})^2 .
$$

这正是两个传播模式压成一个模式时的缝合误差。一个宽度的数据可以拟合单指数；第二个宽度能否定这个拟合。

### 2.2. 什么条件保证可以不断细分

在没有预先给定理论的逆问题里，假设 $G$ 正、$G(0,0)=1$、按源标签平移不变，$0\le K_t\le G$，$K_t(0,g)=G(0,g)$。构造出的 $R$ 固定真空。存在上述循环的自伴非负生成元实现，当且仅当 $\ker R=0$。充分性由谱演算及 $r^{s/t}\to1$ 对 $r>0$ 成立得到，必要性来自指数函数严格为正。这只解决 Hilbert 空间意义下的传播。

若进一步给定标准 Borel 构型空间上的对称两层联合概率律 $\pi$，以 $\mu$ 为共同边缘，$R$ 是 $L^2(\mu)$ 上的条件期望转移算子。要在同一个构型空间上实现平稳可逆 Markov 缝合，还要求

$$
R\succeq0,\qquad \ker R=0,\qquad
R^{1/2^k}f\ge0\quad(f\ge0,\ k\ge1).
$$

前两条是 Hilbert 空间条件，第三条是函数序的保正性。必要性由正平方根唯一性得到。充分性先在二进有理倍时间上复合，再由强连续和非负函数锥闭性延拓。因 $R1=1$，各次幂均保持常数，因而是 Markov 算子。有限状态的可逆嵌入问题参见 [Jia，定理 1–2](https://arxiv.org/pdf/1605.03502)。

以三点均匀分布为例，

$$
R=\begin{pmatrix}
3/4&1/4&0\\
1/4&1/2&1/4\\
0&1/4&3/4
\end{pmatrix}
$$

的本征值为 $1,3/4,1/4$，但 $(R^{1/2})_{13}=5/12-\sqrt3/4<0$。它允许自伴 Hilbert 半群分解，却没有同一三点空间上的可逆 Markov 半步。

## 3. 连续相互作用模型上的验证

取欧氏圆柱 $\mathbb R\times S_L^1$，空间圆周长 $L$，质量 $m>0$，取 $\hbar=1$。记

$$
b=\sqrt{-\partial_x^2+m^2},\quad
\nu=\mathcal N(0,(2b)^{-1}),\quad
\mathcal H=L^2(\mathcal D'(S_L^1),\nu),\quad H_0=d\Gamma(b).
$$

自由真空是常数 $1$。Wick 约定始终相对于 $\nu$。令

$$
Y_j=\int_{S_L^1}:\!\phi(x)^j\!:\,dx,\quad
V_c=\sum_{j=1}^d c_jY_j,\quad H_c=\overline{H_0+V_c}.
$$

取实系数，使普通多项式 $\sum c_j u^j$ 在实轴有下界。常数项另计，因为它只把 Hamiltonian 平移一个常数。$Y_j$ 是先平滑、Wick 减除、空间积分再取极限的随机变量。整个证明都不要求未涂抹场存在点值。

### 3.1. 引用的构造性场论结果

以下使用 [Gérard–Jäkel，§4.1、引理 5.1、§5.2、命题 5.4 以及式 (5.10)](https://arxiv.org/pdf/math-ph/0403048)。取该文空间为圆、温度为零的方向。$Y_j$ 属于每个有限 $L^p(\nu)$，对所有 $s>0$ 有 $e^{-s V_c}\in L^1(\nu)$。$H_c$ 有下界、紧预解式和唯一的基态射线。记基态能量为 $E_c$。相应的自由平稳高斯过程 $X_s$ 的半群是 $e^{-sH_0}$，Feynman–Kac–Nelson 公式给出

$$
\begin{aligned}
\langle f,e^{-sH_c}g\rangle
&=\mathbb E_0[\overline{f(X_0)}\,G_s\,g(X_s)],\\
G_s&=\exp\left(-\int_0^s V_c(X_u)\,du\right)>0 .
\end{aligned}
$$

由 Jensen 不等式，$G_s$ 属于所有有限 $L^p$。算子和在 $D(H_0)\cap D(V_c)$ 上本质自伴；自由半群在 $e^{-ms}\le\sqrt{(p-1)/(q-1)}$ 时从 $L^p$ 到 $L^q$ 收缩，$1<p\le q$。参见 [Gérard–Panati，定理 2.6 和 2.7](https://www.imo.universite-paris-saclay.fr/~christian.gerard/publis/p-phi-2-variable.pdf)。

### 3.2. 正基态及共同定义域

**引理。** 可取归一化基态 $\Omega_c>0$ 几乎处处，且 $\Omega_c\in L^4(\nu)\cap D(H_0)$。特别地，对任意两个允许的耦合 $c,c'$，$\Omega_c\in D(H_{c'})$。

**证明。** 由 FKN 公式，半群保持非负函数。大时间极限的基态投影也保正，选正相位后基态非负。若它在正测度集 $A$ 上为零，选 $\epsilon>0$ 使 $B=\{\Omega_c>\epsilon\}$ 有正测度。自由半群强收敛到常数投影，故充分大的 $s$ 下，$X_0\in A,X_s\in B$ 的自由联合概率为正。因 $G_s>0$，

$$
0=\langle1_A,e^{-sH_c}\Omega_c\rangle
\ge\epsilon\langle1_A,e^{-sH_c}1_B\rangle>0 ,
$$

矛盾。

取 $s$ 充分大，使自由半群从 $L^{5/3}$ 到 $L^{10}$ 收缩。对有界 $f$，先对 $G_s$ 用 Hölder 不等式，再用自由半群估计，得

$$
\begin{aligned}
|\langle f,\Omega_c\rangle|
&\le e^{sE_c}\|G_s\|_6
\langle |f|^{6/5},e^{-sH_0}\Omega_c^{6/5}\rangle^{5/6}\\
&\le e^{sE_c}\|G_s\|_6\|f\|_{4/3}\|\Omega_c\|_2 .
\end{aligned}
$$

第一行可先截断 $\Omega_c$ 再用收敛得到。第二行用到 $|f|^{6/5}\in L^{10/9}$ 及 $\Omega_c^{6/5}\in L^{5/3}$。对偶性给出 $\Omega_c\in L^4$。于是对每个 $c'$ 有 $V_{c'}\Omega_c\in L^2$。

取有限 Fourier 模的 Hermite 多项式 $F$。它们是自由能量本征基的有限线性组合，在 $D(H_0)$ 的图范数下稠密，并在所有 $D(V_{c'})$ 中。基态方程给出

$$
\langle H_0 F,\Omega_c\rangle
=\langle F,(E_c-V_c)\Omega_c\rangle.
$$

右侧由 $L^2$ 向量表示，故 $\Omega_c\in D(H_0^*)=D(H_0)$。由上面的算子和定义，得到共同定义域结论。证毕。

### 3.3. 最小空间及全部正宽圆柱

令 $d\mu_c=\Omega_c^2d\nu$。乘以 $\Omega_c$ 给出 $L^2(\mu_c)\to L^2(\nu)$ 的酉算子 $U_c$。设 $W(f)$ 为乘以 $\exp(i\phi(f))$ 的算子。若 $u\perp W(f)\Omega_c$ 对所有实光滑 $f$ 成立，则有限复测度 $\bar u\Omega_c\,d\nu$ 的所有有限维 Fourier 变换都为零。可数 Fourier 模生成构型的可测结构，故该测度为零，严格正性给 $u=0$。

所以对任意固定 $t>0$ 都有

$$
\boxed{
\overline{\operatorname{span}}\{e^{-t(H_c-E_c)/2}W(f)\Omega_c:f\in C^\infty(S_L^1,\mathbb R)\}
=L^2(\nu).
}
$$

按定理 2，用两层任意源的联合振幅可以恢复全空间与 $H_c-E_c$。共轭后的半群 $U_c^{-1}e^{-s(H_c-E_c)}U_c$ 保正、固定 $1$ 且自伴，给出平稳可逆 Markov 过程。这里空间是连续的，耦合无需微小。

由上述文献的式 (5.10) 有 $H_0+1\le C(H_c+C')$ 的型不等式。min–max 原理给出

$$
Z_c(s)=\operatorname{Tr} e^{-s(H_c-E_c)}
\le
e^{s(C'+E_c-1/C)}
\prod_{k\in\mathbb Z}
\left(1-e^{-s\sqrt{m^2+(2\pi k/L)^2}/C}\right)^{-1}<\infty .
$$

这也证明了第 2 节的闭柱公式在此处有定义。归一化真空振幅不区分 $H_c$ 与 $H_c+\text{const}$。若要绝对热迹，还需选定该常数。

## 4. 一张切片上的有限个数已能确定耦合

固定 $m,L,H_0$ 和 Wick 约定，固定允许出现的非零次数。以下用 $1,\ldots,d$ 书写；若仅有某些未知耦合，限制到相应指标即可，已知项在两次比较中抵消。令

$$
y_j(c)=\langle\Omega_c,Y_j\Omega_c\rangle,\qquad
y(c)=(y_1(c),\ldots,y_d(c)).
$$

这些数是同一切片上已重整化的局域插入积分。与两层任意源相比，输入减少的代价是预先指定了模型族。

**定理 3（有限个等时矩的识别）。** 对任意两个不同的允许耦合 $c,c'$，

$$
\boxed{\quad (c'-c)\cdot\big(y(c)-y(c')\big)>0 .\quad}
$$

因而 $y$ 单射。对只含 $\lambda Y_4$ 的模型，单独一个 $y_4(\lambda)$ 在 $\lambda\ge0$ 上严格递减。

**证明。** 记 $r=c'-c$。由共同定义域，可交换两边的基态作试探向量。变分原理给

$$
E_{c'}\le E_c+r\cdot y(c),\qquad
E_c\le E_{c'}-r\cdot y(c').
$$

相加得到非严格不等式。若取等号，则两条变分不等式都取等号，两个归一化正基态相同。相减得到

$$
\left(\sum_j r_jY_j-(E_{c'}-E_c)\right)\Omega_c=0 .
$$

因 $\Omega_c>0$ 几乎处处，括号内是 $\nu$ 下的零随机变量。常数和不同阶的 $Y_j$ 在自由高斯测度下属于彼此正交的 Wiener chaos。每个 $Y_j$ 非零，因为令 $X=\phi(1)$ 有

$$
\langle :\!X^j\!:,Y_j\rangle_{L^2(\nu)}
=j!\,L(2m)^{-j}>0 .
$$

此式来自 $\operatorname{Cov}_\nu(X,\phi(x))=1/(2m)$，可先涂抹再取极限。因此 $r=0$，矛盾。证毕。

这与 Hohenberg–Kohn 型论证共用变分思路。这里还需证明各模型允许交换试探态，以及不同的重整化局域势不可能只在真空支撑上相差常数。相关逻辑对照可见 [Penz 等，§IV](https://arxiv.org/pdf/2211.16627)。

### 4.1. 如何反演

若测得的 $y$ 确实来自该族，则

$$
c=\underset{a\ {\rm admissible}}{\operatorname{argmax}}
\big(E_a-a\cdot y\big)
$$

且最大点唯一，直接由变分不等式及严格等号条件得到。此处 $E_a$ 取相同的自由真空能约定。这个公式需要能求解正向基态能量，并不提供任意输入 $y$ 可实现的保证。

若知道完整的单层概率律 $\mu_c$，有更直接的反演。由 $\Omega_c=\sqrt{d\mu_c/d\nu}$，在第 3.2 节已证的定义域中，

$$
U=-\frac{H_0\Omega_c}{\Omega_c}
=V_c-E_c,\qquad
c_j=\frac{\langle Y_j,U\rangle_\nu}{\|Y_j\|_\nu^2}.
$$

等式几乎处处成立。右端属于 $L^2(\nu)$ 由模型假设保证，不能对任意噪声扰动后的密度直接相除。

反向也有检验。给定单层概率测度 $\mu$，若 $\Omega=\sqrt{d\mu/d\nu}>0$ 几乎处处，$\Omega\in D(H_0)\cap L^4$，且 $-H_0\Omega/\Omega$ 等于一个允许的 Wick 多项式势加常数，那么 $\Omega\in D(H_c)$ 并且是其本征向量。它与已知正基态的内积严格为正，故本征值必为基态能量，$\mu$ 正是该模型的时间零律。这给出本模型族内的充要条件。

### 4.2. 误差如何从等时矩传到耦合

下面给出固定参照点 $c$ 的定量估计。所有参数采用同一套固定单位，向量范数取 Euclidean 范数。令 $\Omega=\Omega_c$，取一个有限维试探子空间

$$
F\subset\Omega^\perp\cap D(H_0)\cap L^4(\nu)
$$

使得下列第一个数严格为正。记 $\Pi_F$ 为正交投影，并定义

$$
\begin{aligned}
\sigma&=\inf_{|u|=1}\left\|\Pi_F\sum_j u_jY_j\Omega\right\|,\\
B&=\max_{f\in F,\ \|f\|=1}\langle f,(H_c-E_c)f\rangle,\\
L_F&=\max_{f\in F,\ \|f\|=1}
\left|\big(\langle f,Y_j f\rangle-y_j(c)\big)_j\right|.
\end{aligned}
$$

这样的 $F$ 存在。向量 $(Y_j-y_j(c))\Omega$ 由严格正性和不同 chaos 正交性线性无关。用有限个 Hermite 多项式逼近这些向量，再减去沿 $\Omega$ 的分量。充分精确的逼近保持满列秩。由第 3.2 节，所得试探向量满足要求。

**命题 4。** 令 $w=|y(c')-y(c)|$。若 $\sigma^2-L_F w-w^2>0$，则

$$
\boxed{\quad |c'-c|\le
\frac{B w}{\sigma^2-L_F w-w^2} .\quad}
$$

**证明。** 设 $S=H_{c'}-E_{c'}\ge0$，$r=c'-c$，$D=\langle\Omega,S\Omega\rangle$。上面的两条变分界给出 $0\le D\le |r|w$。因 $F\perp\Omega$，

$$
\|\Pi_F S\Omega\|\ge\sigma |r|,\qquad
\langle f,Sf\rangle\le B+L_F|r|+D
$$

对所有 $F$ 中的单位向量成立。对 $S$ 的正型用 Cauchy–Schwarz，再对 $f$ 取上确界，得到

$$
\sigma^2|r|^2\le D(B+L_F |r|+D)
\le |r|w\,(B+L_F|r|+|r|w).
$$

若 $r\ne0$，相除移项即得。此界的常数依赖参照理论及试探空间，未假设整个耦合族存在统一谱隙。

**可精确计算的例子。** 对 $H_\lambda=H_0+\lambda Y_4$，取参照点 $\lambda=0$，试探方向为零空间动量上恰有四个粒子、其他模处于真空的归一化向量。将 $Y_4$ 夹在其他模的真空之间，因 Wick 正规序只留下

$$
\frac{1}{4m^2L}:\!(a+a^\dagger)^4\!:\ .
$$

从真空到四粒子态的矩阵元为 $\sqrt{4!}/(4m^2L)$。四粒子对角项为 $6\cdot4\cdot3/(4m^2L)$。所以

$$
\sigma^2=\frac{3}{2m^4L^2},\qquad B=4m,\qquad L_F=\frac{18}{m^2L}.
$$

自由真空下 $y_4(0)=0$，故取 $w=-y_4(\lambda)$，当分母为正时

$$
0\le\lambda\le
\frac{4m w}{3/(2m^4L^2)-18w/(m^2L)-w^2}.
$$

这里只把试探方向选在单个动量模上。变分不等式中的 Hamiltonian 和真空仍属完整的连续场论。

## 5. 由切口配对到 Hochschild 缝合

在第 3 节的可逆 Markov 实现里，令 $A=L^\infty(\mu_c)$ 是时间零的有界乘法代数。暂按普通复代数处理。正、负半柱上的有界可测函数允许包含时间零插入，分别记为 $P_+,P_-$，通过时间零乘法成为左、右 $A$-模。条件期望

$$
q_\pm(F)=\mathbb E[F\mid X_0]
$$

分别是满的模映射，因为每个边界函数都能原样插入。给定 $X_0$ 后两侧条件独立，所以

$$
\mathbb E[F_-F_+]=
\int q_-(F_-)q_+(F_+)\,d\mu_c .
$$

这个等式也能仅用有序插入半群公式验证，再由单调类定理推广。取 $F_-=\Theta F_+$ 得到 $\|q_+(F_+)\|_2^2$。和另一侧所有有界插入配对都为零的根基正好是 $\ker q_\pm$，可用共轭边界函数直接检验。于是

$$
N=P_-/\ker q_-\simeq A,\qquad
M=P_+/\ker q_+\simeq A.
$$

应用[双边 bar 的循环缝合](bv-contact-sewing.md)，

$$
\boxed{
\mathbb{HH}(A,M\otimes_{\mathbb C}N)
\simeq N\otimes_A^{\mathbb L}M
\xrightarrow[\sim]{\rm mult} A
\xrightarrow{\int d\mu_c}\mathbb C .
}
$$

第一个等价来自双边 bar 的循环换位，第二个等价来自商后两侧都是秩一自由模。正型的 Hilbert 完备化得到 $L^2(\mu_c)$。这给出在这个相互作用模型中经过物理商的具体迹分解。

这里有三点限制。

- 这只说明特殊系数 $M\otimes_{\mathbb C}N$ 的代数 Hochschild 链在商后集中于零次。没有计算 $\mathbb{HH}(A,A)$、拓扑完备张量积或全部原始 BV 链。
- 允许时间零插入是两个模满射到 $A$ 的理由。若只允许离切口固定距离的插入，第 3 节给的是 $L^2$ 稠密性，不能直接改称代数满射。
- 多次切割必须保留每段的转移算子。不能把中间一段的两个端点先独立取平均。先后对相邻端点积分给同一个结果，由条件期望的塔式性质及半群律保证。

## 6. 导出层面的最小可表性判据

Hilbert 空间的零范数商不能逐项照搬到复形。现在单独给出判断何时能在完美对象中完成类似构造的定理。

设 $\mathcal C$ 为幂等完备的稳定 $\infty$-范畴，带正合共轭对偶 $D$ 及相容的 $D^2\simeq1$。例如取合适的带对合环上的完美复形。记 $[X,Y]$ 为同伦范畴中的态射群。固定制备对象 $P$ 和 Hermitian 缝合型 $b:P\to DP$，即在同伦范畴中 $Db=b$。定义

$$
G_b(X)=\operatorname{im}\big([X,P]\xrightarrow{b_*}[X,DP]\big).
$$

这把每种外部探针 $X$ 的制备类按其在全部对偶测试下的可见像取商。

**定理 5。** 下列条件等价，等式先在同伦范畴中理解。

1. 存在 $H\in\mathcal C$，使得 $G_b(X)\cong[X,H]$ 自然成立。
2. $G_b$ 是上同调函子，即每个三角都给出相应长正合列。
3. 存在 $s:DP\to P$ 使 $b s b=b$。
4. 存在分裂满射 $p:P\to H$ 和非退化 Hermitian 型 $h:H\xrightarrow{\sim}DH$，满足 $b=(Dp)h p$。

**证明。** $1\Rightarrow2$ 由可表函子的正合性。取纤维三角

$$
K\xrightarrow{k}P\xrightarrow b DP\longrightarrow K[1].
$$

因为 $b\in G_b(P)$ 且 $bk=0$，条件 2 仅在这个三角上就给出 $x\in G_b(DP)$ 使 $xb=b$。写成 $x=bs$，得到条件 3。

若有条件 3，$e=sb$ 是幂等元。分裂 $e=ip$、$pi=1_H$。由 $be=b$ 和 $(De)b=b$ 知

$$
h=(Di)b i,\qquad h^{-1}=p s(Dp),\qquad
b=(Dp)h p .
$$

相乘并用 $bsb=b$ 即可逐项验证。这给出条件 4。最后，$p$ 为分裂满射而 $(Dp)h$ 为分裂单射，所以 $G_b(X)$ 自然同构于 $[X,H]$。证毕。

另一个这样的分解 $p',i',h'$ 给出唯一保持制备映射的等距同构 $u=p'i$。事实上从 $b(1-ip)=0$ 及 $(Dp')h'$ 可左消去得到 $p'(1-ip)=0$，故 $up=p'$。由 $p$ 分裂满射得唯一性和等距性。若插入 $L:P\to P'$ 满足 $b'L=D(L^\dagger)b$，则 $p'L$ 消去 $1-ip$，因而插入下降为 $p'Li$，并且与复合相容。

### 6.1. 映射谱上的陈述

记 $\mathcal Y_B(X)=\operatorname{map}_{\mathcal C}(X,B)$ 为映射谱。若要求有一个**正合的谱值函子** $\mathcal F$，使得

$$
\mathcal Y_P\longrightarrow\mathcal F\longrightarrow\mathcal Y_{DP}
$$

分解 $\mathcal Y_b$，且在每个探针、每个同伦群上第一箭头满、第二箭头单，则存在的充要条件仍为 $bsb=b$。必要性由 $\pi_0\mathcal F=G_b$ 和正合性得到。充分性取 $\mathcal F=\mathcal Y_H$。对任一这样的 $\mathcal F$，复合 $\mathcal Y_H\to\mathcal Y_P\to\mathcal F$ 在所有同伦群上都是同构，故为等价。

这证明了表示对象层面的提升。给定的高阶同伦、相干对偶结构及全部几何缝合选择是否构成可缩空间，是更强的问题。

### 6.2. 三个障碍

**链级取像会制造不存在的态。** 取 $P^{-1}=\mathbb C e$、$P^0=\mathbb C u\oplus\mathbb C v$、$P^1=\mathbb C w$，$de=u,dv=w$。只令 $b(v,v)=1$，其他配对为零。这是闭的链配对，严格除去根基得到 $\mathbb C[0]$，而 $P$ 可缩，所以导出最小对象为零。

**逐点正性容许变秩。** 对 $R=\mathbb C[t]$，$t^*=t$，取 $P=R$、$b=t^2$。实参数上的每个纤维都半正定，但不存在多项式 $s$ 使 $t^4s=t^2$。逐纤维最小对象的 Euler 特征在零点发生跳变，不能由连通参数空间上的一个完美复形给出。

**无限维热核有稠密像也不一定分裂。** 在第 3 节的圆柱模型里，$R=e^{-t(H_c-E_c)}$ 在无限维空间上紧、单射、像稠密。若存在有界 $s$ 使 $RsR=R$，单射性将给出 $sR=1$，与恒等算子不紧矛盾。这里是在有界 Hilbert 算子中作类比，不把它当作完美复形的实例。取能量投影 $P_\Lambda=\mathbf1_{[0,\Lambda]}(H_c-E_c)$，则

$$
s_\Lambda=e^{t(H_c-E_c)}P_\Lambda,\qquad
\|s_\Lambda\|\le e^{t\Lambda},\qquad
\|R-Rs_\Lambda R\|\le e^{-t\Lambda}.
$$

这说明有限能量上可以分裂，升高截断时广义逆的范数却可能发散。Hilbert 完备化与完美范畴中的分裂最小化确实有不同的存在条件。

## 7. 结论与尚未解决的问题

圆柱上的相互作用例子给出了从少数切口矩到耦合、从耦合到时间演化、再到带源缝合与归一化闭柱热迹的链条。只在已知候选族内，少数矩才有这种决定力。若允许改变自由动能，连同一个时间零概率分布也可以支持不同的半群，例如把生成元乘以任意正数。

普通零次振幅仍然不足以识别高阶信息。例如 $\mathbb C$ 与外代数 $\Lambda(\eta)$，$|\eta|=-1$，微分为零，均用增广到 $\mathbb C$ 作取值。它们的零次插入及取值相同，但后者 Hochschild 链的长度零部分含有非零的负一次类 $\eta$。由于分次交换，长度一边界在长度零上的投影为零，因此该类不会消失。

要从这里走到一般 BV 理论，需要让实际的边界复形给出第 6 节的配对，并证明几何切割与导出最小化相容。要进一步讨论引力与 CFT，还要证明选定的边界源确实能探测所有目标扇区，并构造对任意几何切割相容的字典。这里没有假定这些步骤自动成立。

---

[第 5 卷 · 振幅究竟能恢复什么](../proofs/05-reconstruction.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从闭振幅构造量子缝合理论](reconstruction.md)
