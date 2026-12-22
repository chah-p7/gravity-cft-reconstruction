# 万有迹与 BV 积分的分解

[返回目录](../README.md) · [带源的形式 BV 态](formal-bv-state.md) · [量子缝合与相对环迹](sewing-loop-trace.md)

假设还没有选定积分循环。我们能否先算出所有允许的积分共同满足的关系，再把选取真空留到最后？本文把这个问题分成两步。Ward 恒等式给出一个万有商。若还能把这个商识别成切口范畴的迹对象，才有了范畴意义的迹分解。

纯四次势给出一个可以算到底的例子。全部多项式插入只需要三个生成元。单个真空值只能确定其中一个方向。保留带源的向量值形式解，便能一次得到所有标量形式解。

## 1. 哪一种万有性？

取特征零域 $k$，令 $R=k[[\hbar]]$。固定量子 BV 上链复形 $(C,D)$，假设 $D^2=0$。记 $Z^0C=\ker D^0$。对任意 $R$-模 $V$，考虑满足线性 Ward 恒等式的取值

$$
\mathrm{Amp}_C(V)=
\{I:Z^0C\to V\ \text{为 }R\text{-线性映射},\ I(Da)=0\ (\forall a\in C^{-1})\}.
$$

**命题 1.** 该函子由 $U_C=H^0(C)$ 表示。万有振幅是商映射 $q:Z^0C\to U_C$。

$$
\mathrm{Hom}_R(U_C,V)\simeq\mathrm{Amp}_C(V),
\qquad \lambda\longmapsto\lambda q.
$$

证明只需令 $\lambda([f])=I(f)$。更换代表元造成的差属于 $DC^{-1}$，故取值良定义。满射 $q$ 保证唯一性，后复合给出对 $V$ 的自然性。若单位元闭，则真空类为 $q(1)$。选择 $\lambda$ 后，$Z_\lambda=\lambda q(1)$。只有在分母可逆时才取归一化比值。

这里表示的是线性解。反射正性、不交并乘法和缝合还会限制允许的 $\lambda$。若要保留链同伦，应研究导出映射空间。尤其 $D$ 可以是二阶算子，闭元的乘积甚至未必闭，故不能直接把 $U_C$ 当作插入代数。多点插入须由带源闭态或相容的局域运算给出。

## 2. 从万有商到万有迹还差什么？

普通结合代数 $A$ 的循环线性取值由 $HH_0(A)=A/[A,A]$ 表示。对小的线性 dg 范畴 $\mathcal C$，记 Hochschild 链为 $CH(\mathcal C)$。每个对象 $E$ 的闭零次端同态 $f$ 给出长度零链的类

$$
\operatorname{tr}_{\mathcal C}(f)=[f]\in HH_0(\mathcal C).
$$

长度一链的边界给出分次循环关系。取 $f=1_E$ 得到 Hochschild Chern 特征。范畴本身的恒等双模在 Morita 意义下的迹则是整个 $CH(\mathcal C)$。这三个层次分别是取值泛函、迹类和容纳迹类的复形。

若给定混合复形 $(CH,b,B)$，可进一步取

$$
CC^-(\mathcal C)=(CH(\mathcal C)[[u]],b+uB).
$$

一般的 Hochschild 类未必能提升到负循环类。若 $ba_0=0$，提升 $a_0+ua_1+\cdots$ 首先要求 $ba_1=-Ba_0$。这给出障碍 $[Ba_0]$。只知道 BV–Stokes 恒等式，无法推出任意插入都满足切口旋转的全部相容性。

### 一个检验比较映射的判据

设 $T$ 是候选迹模，已给出比较 $p:U_C\to T$。对每个 $V$ 有

$$
p^*:\mathrm{Hom}_R(T,V)\longrightarrow\mathrm{Amp}_C(V),
\qquad \lambda\longmapsto\lambda p q.
$$

**命题 2.** 每个 $V$ 上的每个线性 Ward 取值都经过 $p q$ 唯一分解，当且仅当 $p$ 是同构。若只要求存在分解，则等价于 $p$ 有左逆。

**证明。** 取 $V=U_C$ 和万有取值 $q$，得到 $r:T\to U_C$ 满足 $rp=1$。若分解唯一，$pr$ 与 $1_T$ 在 $pq$ 上取值相同，故 $pr=1_T$。反向由复合 $r$ 直接得到。证毕。

对复形有更精细的判据。给定 $\Phi:C\to T$ 和链级积分 $I:C\to V$，令 $K=\operatorname{cofib}(\Phi)$。导出 Hom 的正合列含有

$$
[T,V]\longrightarrow[C,V]\xrightarrow{\delta}[K[-1],V],
$$

方括号表示导出范畴中的态射。故 $I$ 同伦地经 $\Phi$ 分解当且仅当 $\delta I=0$。若存在，分解的同伦类在忘掉指定同伦后可能不唯一。保留指定同伦时，分解空间是 $\operatorname{Map}(T,V)\to\operatorname{Map}(C,V)$ 在 $I$ 上的同伦纤维。

这给出两个可分开验证的目标。证明一个积分的障碍消失，只处理这一个积分。对所有目标复形要求映射空间等价，则由 Yoneda 得到 $\Phi$ 本身是等价。用任意同构把泛函搬到另一个空间，也不能代替证明该同构与几何缝合相容。

## 3. 一个能识别迹复形的有限维模型

取光滑有限型仿射 $k$-概形 $M$，纯维数 $n$，选取无零点体积形式 $\mu$ 和正则函数 $S$，假设 $\operatorname{Crit}(S)\subset S^{-1}(0)$。采用指数 $e^{S/\hbar}$ 的符号。多向量场 $\mathrm{PV}^p$ 置于次数 $-p$，$p$-向量的体积收缩记为

$$
F_\mu(v_1\wedge\cdots\wedge v_p)
=\iota_{v_1}\cdots\iota_{v_p}\mu.
$$

取 $\Delta_\mu=F_\mu^{-1}dF_\mu$。把 $dS$ 依次移过收缩算子，利用 $dS\wedge\mu=0$，得到 $F_\mu\iota_{dS}=(dS\wedge)F_\mu$。因此将 $\Omega^j$ 放在次数 $j-n$ 后有链同构

$$
(\mathrm{PV}[[\hbar]],\iota_{dS}+\hbar\Delta_\mu)
\xrightarrow{F_\mu}
(\Omega^\bullet[[\hbar]],dS\wedge+\hbar d).
$$

右侧微分平方为零，因 $d^2=0$ 且 $d(dS)=0$。在允许指数与 $\hbar^{-1}$ 的环境里，它等于 $e^{-S/\hbar}\hbar d e^{S/\hbar}$。若积分循环 $\Gamma$ 的边界项消失，则

$$
\int_\Gamma e^{S/\hbar}(dS\wedge+\hbar d)\beta
=\hbar\int_\Gamma d(e^{S/\hbar}\beta)=0.
$$

前面的复形计算不需要选择 $\Gamma$。最后的积分另需解析条件或形式渐近解释。

**扭曲 HKR 比较。** 普通光滑交换代数的 HKR 模型把 $(b,B)$ 送到 $(0,d)$。加入势后，取 $\mathcal C_S=\mathrm{MF}_{\rm coh}(M,-S)$。[Efimov 定理 1.4](https://arxiv.org/abs/1212.2859) 给出混合复形的拟同构之字形，对应 $(b,B)$ 与 $(dS\wedge,d)$。先模 $u^r$，由有限过滤逐层比较，再取导出逆极限。于是二周期化后令 $u=\hbar$，有

$$
\bigoplus_{j\equiv0\pmod 2}H^j_{\rm BV}
\cong HC^-_{\bar n}(\mathcal C_S).
$$

这里 $\bar n$ 是 $n$ 的奇偶性。若其余偶次上同调全为零，左侧才只剩 $H^0_{\rm BV}$。真空类对应顶形式 $[\mu]$。这一步识别了容纳态的迹复形，尚未证明 $[\mu]$ 来自某个对象的恒等端同态。特别在奇维情形，普通偶次 Chern 特征与它的奇偶性就已不同。

## 4. 纯四次势的全部形式解

[带源的形式 BV 态第 4 节](formal-bv-state.md)以非退化高斯为基点，把四次项当作微扰。这里直接取退化势 $S=-x^4/4$。基点改变后，真空值不再决定全部插入。

取 $C^{-1}=k[x][[\hbar]]\xi$，$C^0=k[x][[\hbar]]$，$D(f\xi)=\hbar f'-x^3 f$。设 $e_i=[x^i]$。代入 $f=1,x,x^2,\ldots$ 得

$$
e_3=0,\qquad e_{a+3}=a\hbar e_{a-1}\quad(a\ge1).
$$

故 $e_4=\hbar e_0$，$e_5=2\hbar e_1$，$e_6=3\hbar e_2$，$e_8=5\hbar^2e_0$。这是线性关系，不能把 $e_3=0$ 直接乘以 $x$。

**命题 3.** $H^{-1}=0$ 且 $H^0=Re_0\oplus Re_1\oplus Re_2$。

**证明。** 模 $\hbar$ 时微分是乘以 $-x^3$，单射且余核基为 $1,x,x^2$。任取零次元，逐阶除以 $x^3$，减去对应的 $D$-边界，再处理高一阶余项。完备性保证过程收敛。若 $a+bx+cx^2=D(f\xi)$，模 $\hbar$ 得 $a,b,c,f$ 都被 $\hbar$ 整除。反复约去 $\hbar$，由分离性得四者全零。这也证明了单射性。证毕。

取无量纲形式源 $J$，即把源因子写成 $e^{Jx}$。定义

$$
\mathcal Z(J)=\sum_{a\ge0}e_a\frac{J^a}{a!}.
$$

对 $D(e^{Jx}\xi)$ 取类，得到

$$
(\partial_J^3-\hbar J)\mathcal Z=0,\qquad
(\mathcal Z,\mathcal Z',\mathcal Z'')(0)=(e_0,e_1,e_2).
$$

**推论。** 对任意 $R$-模 $V$ 有自然同构

$$
\mathrm{Hom}_R(H^0,V)\cong
\ker\big(\partial_J^3-\hbar J:V[[J]]\to V[[J]]\big).
$$

映射取 $\lambda\mapsto\lambda\mathcal Z$。逆映射把前三个初值依次指定给三个基向量。递推唯一决定其余系数。于是固定 $\lambda(e_0)=1$ 后仍有两个自由初值。即使再要求反射 $x\mapsto-x$ 不变，也只会强制 $\lambda(e_1)=0$。选定真实积分循环还能施加进一步条件。

更一般地，取 $S=-x^{m+1}/(m+1)$，$m\ge1$。同一除法证明给出秩 $m$ 的万有模和方程 $(\partial_J^m-\hbar J)\mathcal Z=0$。$m=1$ 恢复高斯的单一真空归一化，$m=3$ 给出上例。

## 5. 从模型走向引力，需要比较什么？

设 $B$ 是边界源叠。把一切都放到同一外源、同一反常线和同一剩余场约定下。记 $C_B$ 为推到 $B$ 上、尚未最终积分的量子 BV 复形，$T_B$ 为候选相对迹复形，$L_B$ 为边界态或取值复形。目标是独立构造

$$
C_B\xrightarrow{\Phi_B}T_B\xrightarrow{\lambda_B}L_B,
\qquad I_{\rm BV}\simeq\lambda_B\Phi_B.
$$

1. **先固定切口。** [缝合笔记](sewing-loop-trace.md)从两片缝合给出循环取值。切口范畴、整个填充的场叠和外源叠承担不同角色。[有限规范模型的反例](gravity-trace-tests.md)排除了普遍的无权填充环积分。
2. **再比较插入。** 从几何缝合独立得到 $\lambda_B$，验证它与 $\Phi_B$ 的复合在每个允许的插入上等于原积分。只验证单位元一般不够。第 4 节给出了具体差额。
3. **检查全局下降。** 对给定的 $\Phi_B$，在复形层的导出范畴里计算第 2 节的 $\delta I_{\rm BV}$。局部零同伦还要在交叠上相容。带反常时应保留取值线。
4. **检验重建。** 相同的 $HH_0(M_2(k))$ 和单位迹不能区分能谱 $(0,1)$ 与 $(0,2)$。保留热圆柱后，两者的迹分别为 $1+e^{-\beta}$ 和 $1+e^{-2\beta}$。[闭振幅重建](reconstruction.md)使用整族允许的闭图、正性与缝合。这与单个真空值信息不足相容。

**无限阶段的限制。** 对相容混合复形的过滤系统 $C_i$，令 $C=\operatorname{colim}_i C_i$。采用导出完备的负循环模型时，

$$
CC^-(C)\simeq
\mathbf R\lim_r\operatorname{colim}_i
(C_i[u]/u^r,b+uB).
$$

固定 $r$ 时只涉及有限直和。无界时不能据此交换两个极限，也不能由此得到定义在所有无限秩算子上的标量迹。若单边移位满足 $LR=1$、$RL=1-P_0$，则秩一投影 $P_0=[L,R]$ 在全端同态代数的 $HH_0$ 中为零。要保留它的通常迹，须指定有限秩理想或相应的相对理论。

**结论。** 线性 Ward 关系的万有对象可以先于标量积分构造。在上述有限维势函数模型中，扭曲 HKR 还把它放进循环同调。对于量子引力，构造与局部插入、基变换和缝合相容的 $\Phi_B$，以及证明这族数据足以重建理论，仍是两个独立问题。

## 文献

- [Gwilliam–Johnson-Freyd, How to derive Feynman diagrams for finite-dimensional integrals directly from the BV formalism](https://arxiv.org/abs/1202.1554)。有限维 BV 同调与微扰积分。
- [Efimov, Cyclic homology of categories of matrix factorizations](https://arxiv.org/abs/1212.2859)。第 1.4 定理比较混合复形。
- [Hoyois–Scherotzke–Sibilla, Higher traces, noncommutative motives, and the categorified Chern character](https://arxiv.org/abs/1511.03589)。范畴迹、圆作用与 Chern 特征。
- [Cattaneo–Mnev–Reshetikhin, Perturbative quantum gauge theories on manifolds with boundary](https://arxiv.org/abs/1507.01221)。边界态、残余场和 BV 推前。

---

[第 1 卷 · 局域操作怎样决定万有迹](../proofs/01-local.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[同伦缝合与万有迹](homotopy-sewing.md)
