# 任意维 Einstein 线性 BV 复形的环相消

这里把[相对环迹定理](elliptic-loop-bv.md)应用于一个具体的连续变形问题。我们检查混合阶微分、边界实现以及正定 Hodge 内积，并用一个四维例子区分辅助环的挠率和通常的引力一圈积分。

## 1. 结论

设 $(M^n,g)$ 是光滑紧致连通黎曼流形，$n\ge3$，满足

$$
F(g)=\operatorname{Ric}(g)-\tfrac12R(g)g+\Lambda g=0 .
$$

允许任意固定的 $\Lambda$。若有光滑边界，固定边界诱导度规的共形类和平均曲率函数，规范微分同胚逐点固定边界。写 $KX=\mathcal L_Xg$，$P=F'_g$。用背景度规和体积元识别密度对偶，以正定 $L^2$ 内积取伴随。记 $X_0=L^2(TM)$，$Y=L^2(S^2T^*M)$。

**定理。** 下文定义的实线性 BV 复形

$$
E_g=\left[
X_0\xrightarrow{K}Y\xrightarrow{P_Y}Y\xrightarrow{K^*}X_0
\right],\qquad\deg=(-1,0,1,2)
$$

具有 Hodge 分解、紧预解和迹类热核。对保持边界问题的任意紧等距群 $G$，有

$$
H^{-1}(E_g)\cong H^2(E_g),\qquad
H^0(E_g)\cong H^1(E_g)
$$

作为实 $G$ 表示成立。故每个 $u\in G$ 都满足

$$
\operatorname{Ind}_G E_g=0,\qquad
L_m(u)=0,\qquad
\mathcal B_{E_g}(u,z)=1,\qquad
T(C_z)=1,\qquad
T_{\rm circle}=1 .
$$

这里的 $T$ 是辅助环自由余切 BV 推前按约定的**删零模长**，包括共振点的首项。$\mathcal B$ 在共振点按有理延拓解释。实际的相对环点还要求 $u$ 为指定模问题的自同构。若边界已逐点标记，非平凡边界等距变换通常只能作为外部对称插入。

四项分别是无穷小规范变换、度规扰动、度规反场和鬼场反场所对应的切向次数。最后一项是极小 BV 复形中的鬼场反场。规范固定时另引入的反鬼场不参与本定义。

## 2. 内部与边界

自然性给 $PKX=\mathcal L_XF(g)=0$。线性化 Bianchi 恒等式给 $K^*P=0$。在壳上，$P$ 是作用量的 Hessian，差一个无关的常数或符号，因此内部形式对称。

固定单位协向量 $\xi=e^1$。$\sigma(K)$ 单射，每个对称张量模其像有唯一代表满足 $h_{1j}=0$。$2\sigma(P)$ 在横向部分的作用为

$$
h_{ab}\longmapsto h_{ab}-\delta_{ab}\operatorname{tr}_{\perp}h
$$

（可差整体符号）。在无迹和纯迹方向的特征值为 $1$ 和 $2-n$。因此当 $n\ge3$ 时，符号序列正合。二维时纯迹方向退化，本论证在此停止。

设 $d=n-1$，在有边界的情形记

$$
B_Yh=\left((h^T)_0,H'_g(h)\right),
$$

即切向限制的无迹部与平均曲率的一阶变分。$X|_{\partial M}=0$ 蕴含 $B_YKX=0$，因为其流在边界上为恒等。采用 Einstein–Hilbert 作用量加通常 GHY 边界项的 $1/d$ 倍。其一阶边界变分仅与边界共形类和 $H$ 的变分配对。对该边界一形式取外微分，在两个满足 $B_Y=0$ 的切向量上为零。在壳上体积分的反对称二次变分因而给

$$
(P h,k)=(h,P k)\qquad(B_Yh=B_Yk=0).
$$

这一步及通常 de Donder 规范下的补条件见 [Witten §3.3](https://arxiv.org/pdf/1805.11559)。固定整个诱导度规一般不能给出同样的椭圆边值问题，参见 [Anderson](https://arxiv.org/abs/math/0612647)。

## 3. 正定内积下的辅助算子

$K$ 取定义域 $H^1_0(TM)$，无边界时取 $H^1$。Korn 估计给出闭性，$K^*$ 是最大定义域的 $-2\operatorname{div}$，自身没有额外边界条件。令

$$
A=K^*K,\qquad L=P+KK^*,\qquad
\mathcal D(L)=\{h\in H^2:B_Yh=0,\ \gamma K^*h=0\}.
$$

$\gamma$ 是边界取迹，闭流形上删去所有边界式。$A$ 是正的 Dirichlet 型椭圆系统，允许有限维零空间。若边界非空，边界消失的 Killing 场在边界所有切向导数为零，Killing 方程继而给法向导数为零。Killing 场由一点的一阶 jet 决定，故此时核为零。由 $A$ 的谱隙知 $\operatorname{im}K$ 闭。

$L$ 在规范符号方向由 $KK^*$ 控制，在其正交补由 $P$ 控制，故内部椭圆。符号行列式由旋转不变性为非零常数乘 $|\xi|^{2N}$，$N=n(n+1)/2$，因而正常椭圆边值分析所需的上下半平面根数各为 $N$。$L$ 未必半正定。这里 $K^*$ 与常用的 de Donder 条件不同，需重新验证边界符号。

### 补条件的证明

冻结系数，在半空间取非零切向频率 $\xi$，$t=|\xi|$，仅保留各算子的主部。设 $h$ 是满足齐次边界条件的衰减解 $Lh=0$。作用 $K^*$ 得 $A(K^*h)=0$，且 $K^*h$ 的 Dirichlet 值为零。对法向变量分部积分，得到 $\|K(K^*h)\|^2=0$，衰减解只能有 $K^*h=0$。故 $Ph=0$。

设 $Bh=\operatorname{div}h-\tfrac12 d_{\rm dR}\operatorname{tr} h$。解 $BKX=-Bh$，规定 $X$ 在边界为零、在无穷远衰减。这可行，因为此处 $BK$ 是逐分量的 $\partial_n^2-t^2$。令 $\tilde h=h+KX$，则 $B\tilde h=0$，$P\tilde h=0$，$B_Y\tilde h=0$。在此规范下 $P$ 是标量 Laplace 主部复合迹反转，后者在 $n\ne2$ 可逆。故每个分量都正比于 $\exp(i\xi\cdot y-t x_n)$，$x_n$ 向内。去掉这个共同因子，记

$$
\tilde h_{ab}=c\delta_{ab},\qquad
\tilde h_{an}=\alpha_a,\qquad \tilde h_{nn}=\beta .
$$

平均曲率条件、法向与切向 de Donder 方程依次为

$$
\begin{aligned}
-tdc-2i\xi\cdot\alpha&=0,\\
i\xi\cdot\alpha-t\beta/2+tdc/2&=0,\\
-t\alpha_a+i\xi_a((2-d)c-\beta)/2&=0 .
\end{aligned}
$$

前两式给 $\beta=0$，再代入第三式得 $2(d-1)tc=0$。因 $d\ge2$，所有分量为零。于是 $h=-KX$ 且 $AX=0$，由 Dirichlet 唯一性得 $h=0$。这验证了补条件。

边界条件是正规系统。切向无迹 Dirichlet 条件有 $d(d+1)/2-1$ 个，$H'$ 控制切向迹的法向导数，$\gamma K^*$ 控制有法向指标的 $n$ 个分量的法向导数，共 $N$ 个独立条件。$P$ 的 Green 形式由第 2 节消失，$KK^*$ 的边界项由 $\gamma K^*h=0$ 消失。故该边界系统对称。更具体地，非特征的法向主系数使 Green 配对在两组 Cauchy 数据上非退化。自由的零阶数据有 $n+1$ 个，另外自由的法向导数有 $N-n-1$ 个。对切向导数分部积分后，检验任意这些自由数据给出的伴随条件恰有 $N$ 个，原条件已蕴含全部伴随条件，故两者相同。由椭圆边值问题的伴随正则性，$L$ 自伴且有紧预解。其图范数控制 $H^2$ 范数。由紧流形的 Sobolev 嵌入奇异值估计，$L^2$ 的热核迹类。$A$ 的同一结论由二阶正椭圆估计得到。

## 4. 由自伴算子构造 Hilbert 复形

正交分解 $Y=\mathcal G\oplus\mathcal S$，其中 $\mathcal G=\operatorname{im}K$，$\mathcal S=\ker K^*$。若 $AX=\lambda X$ 且 $\lambda>0$，则 $KX\in\mathcal D(L)$，因为 $B_YKX=0$ 且 $\gamma K^*KX=\lambda\gamma X=0$。还有

$$
L(KX)=KAX=\lambda KX.
$$

取 $A$ 的规范正交正谱基，向量 $KX/\sqrt\lambda$ 构成 $\mathcal G$ 的规范正交基。这说明 $\mathcal G$ 和 $\mathcal S$ 约化 $L$。写 $L_\mathcal S$ 为限制，令

$$
P_Y=0_\mathcal G\oplus L_\mathcal S.
$$

这正是 $P$ 在光滑 York 张量上的图闭包。事实上对任意这样的 $h$ 解 $AX=K^*h$，取 Dirichlet 边界值，在闭流形上取与核正交的解。右端自动垂直于 $\ker K$。椭圆正则性使 $X$ 光滑。$h-KX$ 仍满足 York 条件并且属于 $\mathcal S$，所以 $P_Yh=Ph$。反过来，规范方向的上述光滑基与 $L_\mathcal S$ 的光滑特征基的有限线性组合在 $P_Y$ 图范数下稠密，故得所称闭包。在闭包内，整个 $L^2$ 规范方向均被允许，无须对低正则的规范张量另取逐点边界值。

现在相邻微分的复合为零。两个端点的 Hodge 算子均为 $A$，中间两项均为

$$
(KK^*)|_\mathcal G\oplus (L_\mathcal S)^2.
$$

这是从正交直和逐块得到的算子等式，也规定了相应定义域。所有非零部分均有谱隙，热核迹类。由此得到

$$
H^{-1}=H^2=\ker K,\qquad
H^0=H^1=\ker L_\mathcal S .
$$

所有构造都与保背景及边界条件的等距变换对易。偶次与奇次表示逐块相同，由[环相消定理](elliptic-loop-bv.md)得到开头的结论，包括 $\kappa=0$，即对辅助圆的长度也没有依赖。$\square$

## 5. 四维检验与适用范围

同一个平直 $T^n$ 背景上，取 $\Lambda=0$，在通常 Einstein 路径积分中作 de Donder 规范固定，删去零模，固定共形因子的积分轮廓，只比较随非零标量 Laplace 谱变化的模长。由[二次作用量 (2)–(3)](https://arxiv.org/pdf/2305.06650)可直接计数。每个非零标量模有 $n(n+1)/2$ 个实对称张量分量和 $n$ 对独立的 Faddeev–Popov 鬼变量。把与特征值无关的单模常数另行归一后，

$$
|Z'_{\rm EH,1-loop}|\ \propto\
(\det{}'\Delta_0)^{-n(n+1)/4+n}
=(\det{}'\Delta_0)^{-n(n-3)/4}.
$$

在三维指数为零，在四维为 $-1$。另一方面，以上辅助环的删零模长在两个维数都等于一。两种计算的场、积分循环及次数权不同。在自由环上另加余切场是一项选择，Einstein 作用量本身尚未给出这一步。

结论没有用到 AdS 渐近条件，也没有涵盖共形无穷远、Lorentz 传播子、残余场积分、反常相位或相互作用。即使线性环因子恒为一，仍须从实际体理论导出边界所需的迹与缝合。

---

[第 6 卷 · 从边界数据检验体理论](../proofs/06-gravity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[相对形式谱、焊接与三维引力的分类](relative-spf.md)
