# 从导出对偶到反射正性

**研究笔记 · 2026-12-22**

设想沿一条反射面把两个插入缝合。在什么条件下，可以直接在上同调上判断缝合产生的平方范数是否非负？

本文先处理平直欧氏空间中有限个标量分量的有理二点函数。主要结论是，固定欧氏变量 $z=p_E^2$ 及其正方向后，反射正性等价于一个有限维上同调空间上的留数型正定。该空间只保留能传播的部分。给它加上乘以 $z$ 的作用，就能恢复二点函数模去接触项后的全部信息。第 4 节把这个型解释为导出对偶，第 5 节用质量壳上的一阶变形计算它，第 7 节处理无有理性假设的解析多点函数。

[无穷范畴总纲](infinity-framework.md) · [研究索引](../README.md)

## 1. 哪些数据决定正性

沿用[点源上同调的可表性](point-source.md)中的上链约定。$D$ 是 Weyl 代数，$K_y$ 是点 $y$ 处有限阶分布，$Q_y=\mathbf R\operatorname{Hom}_D(K_y,D)$。对方阵算子 $P$，令 $E_P$ 是次数 $0,1$ 上由左乘 $P$ 定义的右模复形。于是

$$
[Q_y[-1],E_P]\cong H^1(E_P\otimes_D^{\mathbb L}K_y)
=K_y^r/P K_y^r .
$$

**限制。** 只给上式中的对象和态射，不能指定非零且在所有自同构下不变的 Hermitian 型。自同构 $2\,\mathrm{id}$ 会把这样的型乘以四。更具体地，$E_P\to E_{-P}$ 在次数 $0,1$ 分别取 $-1,1$ 就是同构，在点源商上诱导恒等映射，但按同一单位源归一化的 Green 逆互为相反数。此处比较的是两个形式二次系统，并未断言两个逆都给出正的概率测度。

因此固定共轭、反射 $\theta(t,\mathbf x)=(-t,\mathbf x)$ 和二次系统的对偶归一化。正文取 $d\ge 2$，$z=p_E^2$ 对应 $-\Delta_E$，所有分量都按反射偶标量变换。取

$$
R=\mathbb C[z],\qquad F=\mathbb C(z),\qquad
A^\sharp(z)=\overline{A(\bar z)}^{\,t}.
$$

设 $C=C^\sharp\in\operatorname{Mat}_r(F)$ 在 $[0,\infty)$ 无极点，记 $S=\mathcal F^{-1}C(|p|^2)$。用 $C$ 表示完整二点乘子，可把正实数 $\hbar$ 吸收进去。若要求实高斯概率实现，还要取实对称乘子且 $C(s)\succeq0$ 对每个 $s\ge0$ 成立。以下二点结论只用 Hermitian 条件。排除零极点是为了统一避开红外问题。

令 $U=\{t>0\}$。二点反射正性 $\mathrm{OS}_2$ 指对任意 $f\in C_c^\infty(U,\mathbb C^r)$，

$$
B(f,f)=\int_{U^2} f(x)^\dagger S(\theta x-y)f(y)\,dx\,dy\ge0 .
$$

多项式矩阵对 $S$ 的贡献支撑于原点。正时间紧支撑与其镜像严格分离，所以这个检验看不到这些接触项。普通欧氏协方差的正型条件仍可能受它们影响。

## 2. 留数型与一个点的有限检验

定义一个有限维的 $R$-模和一个取值于 $F/R$ 的配对

$$
N_C=\{g\in R^r\mid Cg\in R^r\},\qquad
M=R^r/N_C,\qquad
\ell([f],[g])=f^\sharp Cg\bmod R .
$$

在 $M$ 上记 $T[g]=[zg]$，并定义

$$
\boxed{\quad h([f],[g])=\tau\ell([f],[g]),\qquad
\tau(r)=[z^{-1}]_{\infty} r(z)=
\sum_{\lambda\in\mathbb C}\operatorname{Res}_{z=\lambda}r(z)\,dz .\quad}
$$

这里 $\tau$ 取无穷远展开中 $z^{-1}$ 的系数，等于无穷远处微分留数的相反数。它在 $R$ 上为零。$\ell$ 是 Hermitian 链接配对（linking pairing）。下文只用 $F/R$ 的模结构，无须在这个商上定义乘法。

取 $C$ 最简首一公分母 $q$，令 $n=\deg q$。因 $qR^r\subset N_C$，$M$ 由 $z^j e_i$ 生成，$0\le j<n$，$1\le i\le r$。在这个生成系下，$h$ 的矩阵就是由无穷远展开 $C(z)=D(z)+\sum_{k\ge0}C_k z^{-k-1}$ 得到的分块 Hankel 矩阵 $(C_{i+j})_{0\le i,j<n}$。$D$ 是多项式部分。

**定理 A。** 以下四条等价。

1. $\mathrm{OS}_2$ 成立。
2. 任取一个固定 $a>0$，只在 $y=(a,\mathbf 0)$ 检验上述 $nr$ 个源 $(-\Delta_E)^j\delta_y e_i$，所得反射 Gram 矩阵半正定。存在一个这样的 $a$ 也足够。
3. $h$ 在 $M$ 上正定。等价地，未除去冗余生成元前的分块 Hankel 矩阵半正定。
4. 存在有限分解
   $$
   C(z)=D(z)+\sum_j\frac{R_j}{z+m_j^2},
   \qquad m_j^2>0,\quad R_j\succeq0 .
   $$

更强地，在上述同一组生成元上，反射 Gram 矩阵与 Hankel 矩阵有相同的正、负、零惯性指数。若 $C$ 纯为多项式，则 $M=0$，没有传播自由度。标量情形第 1、4 条的等价见 [Arici 等，定理 3.7](https://arxiv.org/pdf/1712.04308)。下面给出包含有限点源检验的证明。

### 2.1. 有限型为什么记录了全部非局域二点数据

$h$ 良定义是因为 $C=C^\sharp$。若 $h([f],[g])=0$ 对所有 $f$ 成立，依次代入 $z^k e_i$，得到 $Cg$ 的所有负幂系数为零，所以 $Cg$ 为多项式。故 $h$ 非退化，即使它不正定。并且 $h(Tu,v)=h(u,Tv)$。

令 $u_i=[e_i]$。逐项比较无穷远 Laurent 系数，得到有理函数恒等式

$$
(C-D)_{ij}(z)=h(u_i,(zI-T)^{-1}u_j).
$$

右边先在无穷远展开，系数为 $h(u_i,T^k u_j)$。两边都严格真分式，因此没有未确定的多项式。若 $h$ 正定，有限维谱定理给出 $T=\sum_j\lambda_j\Pi_j$。又 $q(T)=0$，所以 $\lambda_j$ 都是负实数。每个留数是投影后的 Gram 矩阵 $(h(\Pi_j u_k,\Pi_j u_l))_{kl}$，得第 4 条。

反之第 4 条给出反射平方和。记 $\omega_j=\sqrt{|\mathbf p|^2+m_j^2}$，$\hat f$ 只对空间坐标作 Fourier 变换，则

$$
B(f,f)=\sum_j\int
\left\|R_j^{1/2}\int_0^\infty e^{-t\omega_j}
\hat f(t,\mathbf p)\,dt\right\|^2
\frac{d^{d-1}\mathbf p}{(2\pi)^{d-1}2\omega_j}\ge0 .
$$

这证明 $3\Rightarrow4\Rightarrow1$。反射核在测试点对附近光滑，磨光每个点源并取极限即得 $1\Rightarrow2$。

### 2.2. 从一个点反推留数型

在割平面 $\Lambda=\mathbb C\setminus[0,\infty)$ 上定义

$$
G_w=\mathcal F^{-1}\frac{1}{|p|^2-w},
\qquad F_a(w)=G_w(2a e_0)
=\int\frac{e^{-2a\sqrt{|\mathbf p|^2-w}}}
{2\sqrt{|\mathbf p|^2-w}}
\frac{d^{d-1}\mathbf p}{(2\pi)^{d-1}} .
$$

平方根取实部为正的分支。此式由时间动量积分得到，在紧子集上可逐次求导，故 $F_a$ 全纯，在负实轴严格为正。

**关键引理。** $F_a$ 在整个 $\Lambda$ 无零点。否则由径向性，$G_w$ 在半径 $2a$ 的球面上恒为零。在球外用 $\overline{G_w}$ 乘方程 $-\Delta G_w=wG_w$ 并分部积分得到

$$
\int_{|x|>2a}|\nabla G_w|^2=w\int_{|x|>2a}|G_w|^2 .
$$

无穷远边界项为零，因为上面的指数积分把 $2a$ 换成任意正半径后，也给出径向函数及其一阶导数的指数衰减。$w\notin[0,\infty)$ 强迫外部解为零。径向常微分方程的唯一性于是使它在所有正半径为零。点支撑分布的 Fourier 变换是多项式，与 $1/(|p|^2-w)$ 矛盾。

记 $J_y(f)=f(-\Delta_E)\delta_y$。对 $f^\sharp Cg$ 做部分分式展开。由于 $-\Delta_E$ 在反射下不变，且每个 $(z-\lambda)^{-k}$ 对应 $(k-1)$ 次参数导数除以 $(k-1)!$，有

$$
\begin{aligned}
B(J_y(f),J_y(g))
&=\sum_{\lambda\ \mathrm{pole\ of}\ C}
\operatorname{Res}_{w=\lambda}
F_a(w)f^\sharp(w)C(w)g(w)\,dw\\
&=h([f],F_a(T)[g]).
\end{aligned}
$$

第二步只需用一个多项式，在 $q$ 的每个根处按重数插值 $F_a$，代回有限留数公式。这里允许重极点与复极点。

割平面单连通，存在在负实轴取正值的全纯平方根 $s_a^2=F_a$。由共轭对称性，它模 $q$ 的 Hermite 插值多项式系数为实数。$s_a(T)$ 可逆且对 $h$ 自伴，故

$$
\boxed{\ B(J_y(f),J_y(g))=h(s_a(T)[f],s_a(T)[g])\ } .
$$

这就得到惯性指数相等和 $2\Rightarrow3$。具体地，在生成元空间上两个型的根基都是到 $M$ 的投影核，在商上它们由上式合同。若已找到 $h(v,v)<0$，选 $s_a(T)^{-1}v$ 的任意多项式代表就得到实际的单点负范数源。证毕。


## 3. 这个有限模在点源上同调中的位置

若 $C=P^{-1}$，$P=P^\sharp$ 为多项式矩阵，则

$$
M=\operatorname{coker}_R P,\qquad
\dim_{\mathbb C}M=\deg\det P .
$$

第一式由 $P^{-1}g\in R^r\iff g\in PR^r$ 得到，第二式由 $R$ 上的 Smith 标准形得到。对这个系统，有限检验在点源上同调内有明确位置

$$
M\hookrightarrow [Q_y[-1],E_{P(-\Delta_E)}],
\qquad [f]\longmapsto [f(-\Delta_E)\delta_y].
$$

事实上，把 $R$ 通过 $z\mapsto-\partial_0^2-\sum_{i>0}\partial_i^2$ 嵌入 $S_0=\mathbb C[\partial_0,\ldots,\partial_{d-1}]$。关于 $\partial_0$ 的首一二次关系给出

$$
S_0=R[\partial_1,\ldots,\partial_{d-1}]
\oplus\partial_0 R[\partial_1,\ldots,\partial_{d-1}] .
$$

所以 $S_0$ 作为 $R$-模含 $R$ 为直和因子，点源商正是 $S_0\otimes_R M$。定理 A 说明只检验这个小直和因子已经足够。它一般不等于全部点源空间，也不等于完备化的单粒子空间。

## 4. 不选传播子表示，直接使用导出对偶

令 $E$ 为有界有限自由 $R$-复形，$E_F=F\otimes_R E$ 正合。采用 $E[k]^i=E^{i+k}$。给定完美链配对

$$
b:\overline E\otimes_R E\longrightarrow R[-1],
\qquad b(x,y)=-(-1)^{|x||y|}\overline{b(y,x)} .
$$

完美是指伴随映射 $\overline E\to\mathbf R\operatorname{Hom}_R(E,R)[-1]$ 为准同构。此处固定这一符号约定，配对在次数和为一时才可能非零。

**定理 B。** 对 $x,y\in Z^1(E)$，取 $v\in E_F^0$ 满足 $dv=x$，定义

$$
\ell_E([x],[y])=b(v,y)\bmod R,\qquad h_E=\tau\ell_E .
$$

这是 $M_E=H^1(E)$ 上非退化的 Hermitian 链接配对及其非退化标量型。在 $R$ 上保持配对至链同伦的准同构保持二者。

**证明。** 更换 $v$ 的差在 $E_F$ 中为边界，与闭元 $y$ 配对为零。把 $x$ 或 $y$ 各自加上 $d\alpha$ 或 $d\beta$，配对的变化分别是 $b(\alpha,y)$ 或 $-b(x,\beta)$，都是多项式。若 $dw=y$，则

$$
b(v,dw)=-b(dv,w)=\overline{b(w,dv)} .
$$

若 $u:E\to E'$ 保持配对至 $R$ 上同伦 $H$，将配对之差代入 $(v,y)$ 后只剩下 $H(x,y)$，在 $F/R$ 中为零。只在 $F$ 上存在同伦不够。

为证完美性，$F/R$ 在主理想整环 $R$ 上可除，因而内射。由 $0\to R\to F\to F/R\to0$、$E_F$ 正合及完美性得到

$$
\operatorname{Hom}_R(H^1 E,F/R)
\simeq H^{-1}\operatorname{Hom}_R(E,F/R)
\xrightarrow[\sim]{\delta}
H^0\operatorname{Hom}_R(E,R)
\simeq \overline{H^1 E}.
$$

在 $d_{\mathrm{Hom}}\phi=d\phi-(-1)^{|\phi|}\phi d$ 的约定下，$\delta(\ell_E(x,-))=-[b(x,-)]$，故配对非退化。若 $h_E(x,-)=0$，代入所有 $z^k y$ 抽出 $\ell_E(x,y)$ 的每一个负幂系数，故 $\ell_E(x,-)=0$。证毕。

**校准符号。** 对 $E=[R^r\xrightarrow P R^r]$，取 $b(v,y)=v^\sharp y$、$b(x,w)=-x^\sharp w$，其中 $v,w$ 次数为零，$x,y$ 次数为一。链条件恰由 $P=P^\sharp$ 保证。取 $v=P^{-1}x$ 得 $\ell_E(x,y)=x^\sharp P^{-1}y\bmod R$，这就是第 2 节的型。

**范畴上的结论。** 设 $H^1(E)$ 的支撑避开 $[0,\infty)$。任取一族有限 $R$-生成元 $u_i$，用 $\ell_E(u_i,u_j)$ 的严格真分式代表作二点函数。配对的非退化性保证生成映射 $R^r\to M_E$ 的核恰好是 $N_C$，所以定理 A 逐字适用。此时

$$
\mathrm{OS}_2\quad\Longleftrightarrow\quad h_E>0 .
$$

在只保留 $(M_E,\ell_E)$ 和等距同构的层次，这些正对象的群胚等价于由有限个正质量平方分级的有限维正定 Hermitian 空间及逐级幺正同构构成的群胚。一个方向取 $T$ 的正交谱分解，另一个方向取 $T|_{V_m}=-m^2 I$，令

$$
\ell(u,v)=\sum_m\frac{h_m(u_m,v_m)}{z+m^2}\bmod R .
$$

第 2.1 节的预解式恒等式说明这两个构造互逆。每个这样的对象都有两项复形实现，例如逐块取 $(z+m^2)I$ 并用 $h_m$ 作对偶。这里分类的是带链接配对的 $H^1$。其他次数的上同调、高阶乘积、具体场的生成元和态都可能包含额外信息。

## 5. 质量壳上的一阶导出检验

对于 $C=P^{-1}$，可以绕过 Laurent 展开。固定 $\lambda\in\mathbb R$ 为 $\det P$ 的根。在 $\mathbb C[\varepsilon]/(\varepsilon^2)$ 中令 $z=\lambda+\varepsilon$。记 $E_\lambda=E\otimes_R^{\mathbb L} R/(z-\lambda)$。短正合列给出的 Bockstein 同态为

$$
\beta_\lambda:H^0(E_\lambda)=\ker P(\lambda)
\longrightarrow H^1(E_\lambda)=\operatorname{coker}P(\lambda),
\qquad v\longmapsto[P'(\lambda)v].
$$

这可直接由 $P(\lambda+\varepsilon)v=\varepsilon P'(\lambda)v$ 看出。用 Hermitian 对偶将它变成核上的型

$$
b_\lambda(u,v)=u^\dagger P'(\lambda)v .
$$

**推论 C。** 在 $\det P$ 于 $[0,\infty)$ 不为零的假设下，$\mathrm{OS}_2$ 等价于 $\det P$ 的所有根都是负实数，且每个根处 $b_\lambda$ 正定。

**证明。** $\det P$ 的每个零点都是 $P^{-1}$ 的极点，否则将 $P P^{-1}=I$ 在该点取值即矛盾。实根处按 $W=\ker P(\lambda)$ 和 $W^\perp$ 分解。右下块在 $\lambda$ 可逆，非对角块在那里为零。记 $s=z-\lambda$，对右下块取 Schur 补得到

$$
S(s)=s B_\lambda+O(s^2),\qquad B_\lambda=P'(\lambda)|_{W\times W}.
$$

若 $B_\lambda$ 可逆，则 $P^{-1}$ 只有单极点，留数为 $\iota_W B_\lambda^{-1}\iota_W^\dagger$。反过来，若逆只有单极点，$S(s)^{-1}$ 是逆的左上块，写成 $s^{-1}A+O(1)$，相乘得 $B_\lambda A=I_W$。因此留数半正定恰好等价于 $B_\lambda$ 正定。用定理 A 即得结论。

注意 $\det P$ 可以有重根。例如 $P=(z+1)I_2$ 的行列式有二重根，核上的型为 $I_2$，两个相同质量的粒子完全允许。$P=(z+1)^2$ 的核只有一维，型为零，传播子却有二阶极点，故失败。

若 $P\mapsto U^\sharp P U$，其中 $U$ 在 $R$ 上可逆，求导时含 $U'$ 的两项限制到新核后均消失。这直接验证了质量壳上的判据对该类场重定义不变。导数所用的方向由物理变量 $z=p_E^2$ 固定，任意反转参数方向会改变符号。


## 6. 两个可以直接核对的例子

### 6.1. 单标量的精确负方向计数

令 $C=1/q$，$q\in\mathbb R[z]$ 在 $[0,\infty)$ 上严格为正，次数 $n\ge1$，首项系数 $c>0$。在 $M=R/(q)$ 的基 $1,z,\ldots,z^{n-1}$ 中，

$$
h_{ij}=[z^{-1}]_\infty\frac{z^{i+j}}{q(z)}
=\begin{cases}
0&i+j<n-1,\\
1/c&i+j=n-1 .
\end{cases}
$$

这里仅列出反对角线及其一侧的值。将另一侧所有项连续缩放到零，行列式始终为 $(-1)^{n(n-1)/2}c^{-n}$。末端是反序矩阵乘 $1/c$。每对互换的基向量给一个正方向、一个负方向，奇数维剩下一个正方向。由定理 A，

$$
\boxed{\ (n_+,n_-,n_0)=
(\lceil n/2\rceil,\lfloor n/2\rfloor,0)\ } .
$$

这精确计算了任一固定正时间点处 $n$ 个拉普拉斯幂源的反射型惯性。它没有给完整无限维空间的负指标作有限性断言。对于 $n\ge2$，普通欧氏高斯协方差存在，反射正性却必然失败。

例如 $q=(z+1)(z+4)$。取 $J=(-\Delta_E+1)\delta_y$，则 $(z+1)^2/q=1-3/(z+4)$。常数项被反射分离消去，留下 $B(J,J)=-3G_{-4}(2ae_0)<0$。

### 6.2. 多分量系统可以有高阶项

取

$$
P(z)=\begin{pmatrix}z^2+z+1&z\\z&1\end{pmatrix},
\qquad
P(z)^{-1}=\begin{pmatrix}0&-1\\-1&z\end{pmatrix}
+\frac1{z+1}\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

$\det P=z+1$，在 $-1$ 处的核由 $v=(1,1)^t$ 生成，$v^\dagger P'(-1)v=1$。虽然矩阵含四阶微分项，传播部分只有一个正模式。其余项贡献接触分布。这个例子说明对多分量系统仅检查最高微分阶会误判。

## 7. 超出有理二点函数后还能检验什么

### 7.1. 解析反射核的单点检验

设 $U$ 是正时间半空间，$K(x,y)=S(\theta x-y)$ 在 $U\times U$ 上联合实解析且 Hermitian。取一个固定点 $p\in U$。对每个多重指标令 $J_\alpha=\partial^\alpha\delta_p$。下列条件等价

$$
\mathrm{OS}_2
\quad\Longleftrightarrow\quad
\left((-1)^{|\alpha|+|\beta|}
\partial_x^\alpha\partial_y^\beta K(p,p)\right)_{|\alpha|,|\beta|\le L}
\succeq 0\quad(\forall L\ge0).
$$

这里导数先分别对两槽求，再在 $(p,p)$ 取值。方程若在两槽离开对角线后成立，反射又与方程相容，型便下降到对应点源商。全纯多扇区版本可参照 [Bros、Epstein 与 Moschella 所述 Glaser 定理 1，特别是 (G.1) 与 (G.4)](https://arxiv.org/pdf/gr-qc/9801099)。

**证明。** 必要性仍用磨光。为证充分性，固定 $N$，在 $U^N$ 中考虑使全部有限阶导数的联合 Gram 矩阵半正定的点组。这个集合包含 $(p,\ldots,p)$，由连续性是闭集。它也是开集。对有限个点对 $(x_i,x_j)$ 选共同收敛半径，在略小的多圆盘内原级数和各阶导数的展开都收敛。把每个点从 $x_i$ 平移 $h_i$，用有限和

$$
\partial^\alpha\delta_{x_i+h_i}
\ \leadsto\
\sum_{|\gamma|\le L}\frac{(-h_i)^\gamma}{\gamma!}
\partial^{\alpha+\gamma}\delta_{x_i}
$$

在反射配对中计算。左右两槽分别截断，所得矩阵是旧有限 Gram 矩阵的合同变换。双重 Taylor 级数绝对收敛，取极限保半正定。这里没有主张点分布自身的 Taylor 级数在一般分布拓扑中收敛。由 $U^N$ 连通，所有点组都通过检验。取零阶后用 Riemann 和即可得到测试函数的反射正性。证毕。

若仅有光滑性，取实径向光滑函数 $\rho$，恰在半径 $R$ 的开球内为正，球外为零。$S=\rho*\widetilde\rho$ 是普通正型协方差，恰在半径 $2R$ 内为正。选 $p_t>R$，单点全部导数为零。但取空间坐标为零的两个时间 $3R/2$ 与 $R/4$，反射矩阵的第一个对角元为零，非对角元严格为正，行列式为负。

**阶数上界不能与系统无关。** 任给 $L\ge0$ 并固定 $p$，取 $N=L+1$，考虑

$$
C_\eta(z)=\sum_{j=1}^{N}\frac{1}{z+j}
-\frac{\eta}{z+N+1},\qquad 0<\eta<1 .
$$

它在非负实轴为正。$\eta=0$ 时，阶数至多 $L$ 的单点导数型严格正定。事实上，对源 $A(\partial)\delta_p$，反射平方是各质量壳上 $|A(\sqrt{|\mathbf k|^2+j},i\mathbf k)|^2$ 的正权积分之和。若为零，连续性给出每个实 $\mathbf k$ 处的全部 $N$ 个值都为零。固定 $\mathbf k$ 时，这是一个次数至多 $L$ 的时间变量多项式，却有 $L+1$ 个不同根，所以恒为零，进而 $A=0$。由有限维连续性，充分小的正 $\eta$ 仍通过这组检验。但最后一个极点的留数为负，定理 A 排除反射正性。这也解释了定理 A 中阶数为何随公分母变化。

### 7.2. 高斯闭包及相互作用的界限

中心实高斯场中，若通常的协方差存在，则用同一协方差作 Wick 正规序。两个正规序单项式反射配对时，只有跨反射面的收缩保留，不同次数正交。第 $n$ 次上的型是二点型的对称张量幂乘以 $n!$，这里对称化取平均。Wick 单项式张成所有涂抹多项式。因此二点判据等价于高斯多项式代数上的完整反射正性。正留数分解还给出有限个普通自由场的线性组合，分离点关联函数由此有标准的自由 Wightman 实现。接触项的原始分布延拓须另外说明。

对于一般标量 Schwinger 函数，令 $U_n=\{0<t_1<\cdots<t_n\}$，保留各点的全部空间坐标，并置 $U_0=*$。定义

$$
K_{mn}(x,y)=S_{m+n}(\theta x_m,\ldots,\theta x_1,y_1,\ldots,y_n).
$$

若这些块联合实解析、彼此 Hermitian 相容，则在每个 $U_n$ 选一个基准构型 $p_n$，把真空也计入。严格有序测试域上的反射正性等价于所有有限的跨扇区联合矩阵

$$
\left((-1)^{|\alpha|+|\beta|}
\partial_x^\alpha\partial_y^\beta K_{mn}(p_m,p_n)\right)_{(m,\alpha),(n,\beta)}
$$

半正定。证明只须对任意有限的扇区列表（允许重复），在对应 $U_{n_1}\times\cdots\times U_{n_k}$ 上重复开闭论证。单独检验每个对角块不够。这个判据没有假设 Wick 分解，也没有把多个插入放到同一重合点。

**接触项的实际限制。** 严格有序检验不会决定同侧碰撞处的全部延拓。举一维概率例子，令 $A$ 在 $[0,2\pi]$ 上均匀，给定 $A$ 后取强度 $1+\epsilon\cos(t+A)$ 的中心高斯白噪声，$0<\epsilon<1$。混合后平移、反射不变，二点函数为 $\delta$。所有正阶矩都支撑在部分对角线上，严格有序构型上的数据与常强度白噪声一致。但取支撑在 $\pi/2$ 附近的非零实测试函数 $f$，置 $X=\phi(f)^2-\int f^2$，由给定 $A$ 后正负半轴独立，

$$
\mathbb E[(\theta X)X]
=\frac{\epsilon^2}2\iint f(s)^2 f(t)^2\cos(s+t)\,ds\,dt<0 .
$$

因而涉及同侧碰撞的完整多项式正性需要额外的分布数据。这个例子只检验两种正性条件的逻辑差别。

## 8. 对万有迹的含义

这里有一条严格成立的分解

$$
\overline{H^1E}\otimes_{\mathbb C}H^1E
\xrightarrow{\ \ell_E\ } F/R
\xrightarrow{\ \tau\ }\mathbb C .
$$

$\ell_E$ 保留传播的主部，$\tau$ 取出标量型。保留 $z$ 作用以后，全部主部由这个标量型的矩恢复。若只保留一个配分函数数值，上面的重构没有所需的两个插入槽和 $z$ 作用。

这条分解中 $\tau$ 依赖物理参数和选定的无穷远坐标。尚未建立它与普遍 Hochschild 迹、BV 积分之间的自然比较。反射正性本身也不足以推出一般相互作用理论的全部 Wightman 公理，还须验证欧氏协变、对称性、正则性以及相应重构定理的增长条件等。参见 [Kravchuk、Qiao 与 Rychkov，第 9 节](https://arxiv.org/pdf/2104.02090)。规范场和引力还须先识别物理上同调、张量或自旋反射及其配对，本文的标量假设没有解决这些问题。

---

[第 4 卷 · 反射正性怎样产生物理态](../proofs/04-positivity.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从点源的表示对象到满足场论公理的自由标量场](scalar-axioms.md)
