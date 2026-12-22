# 二维四次标量场的 Ward 商与物理取值

[目录](../README.md) · [万有迹](universal-trace.md) · [Yang–Mills 配边](yang-mills-trace.md)

本篇证明一个有限区域、无限模态的唯一性命题。取真实参数 $\hbar=1$，独立构造解析模型，没有将任意形式幂级数在 $1$ 处求值。无限体积与谱性质另用构造性场论定理。

## 1. 输入与重整化

令 $K=-\Delta+m^2$，$m>0$，$C=K^{-1}$。取二维欧氏全空间上的中心高斯场 $\mu_0$，协方差为 $C$。在有限个独立标准高斯坐标 $Y_i$ 上，自由 Ward 关系 $[Y_i F]=[\partial_iF]$ 递归给出 Wick 配对，奇矩为零。由高斯矩的增长，归一化特征函数为 $\exp(-\|t\|^2/2)$。对涂抹场是 $\exp(-\langle f,Cf\rangle/2)$，它在 Schwartz 空间上连续正定，故有 Minlos 实现。

取有界矩形 $\Lambda$，$g\ge0$。设 $\phi_\epsilon$ 是非负紧支光滑近似恒等核平滑的场，$c_\epsilon=E_0\phi_\epsilon(x)^2$。定义

$$
V=\frac{g}{4!}\lim_{\epsilon\downarrow0}\int_\Lambda
(\phi_\epsilon^4-6c_\epsilon\phi_\epsilon^2+3c_\epsilon^2)\,d^2x.
$$

这是固定自由协方差的 Wick 处方。两个截断四次 Wick 幂的协方差为 $4!C_{\epsilon,\delta}(x,y)^4$。二维 Green 核在原点至多对数奇异，故在有界差集上属于 $L^4$。扩大差集后用近似恒等核的局部 $L^4$ 收敛，混合协方差的四次幂在 $L^1$ 收敛。因此上式在 $L^2$ 中 Cauchy。极限属于第四 Wiener 混沌，由超收缩属于所有有限 $L^p$。

**外部解析输入。** $W=e^{-V}$ 属于所有有限 $L^p(\mu_0)$，使用 Nelson 型估计，不能从 $V$ 的有限矩直接推出。有限区域的指数估计、矩形穷竭和弱耦合结论见 [Summers 第 3.1 节，式 (3.1) 附近](https://arxiv.org/abs/1203.3991)。

## 2. 明确代数定义域

选择 Cameron–Martin 空间的可数实正交归一基 $h_i$，可由紧支光滑函数正交化得到。$Y_i=\phi(Kh_i)$ 是生成高斯概率空间的独立标准坐标，$\partial_i$ 为沿 $h_i$ 的微分。取 $\mathcal P$ 为全部有限阶 Wiener 混沌的代数直和，每个固定混沌层允许其 $L^2$ 闭包。乘积公式保证乘法封闭，方向微分在每个有界阶子空间上连续到 $L^2$。特别地

$$
\partial_i V=\frac{g}{3!}\int_\Lambda h_i(x):\phi(x)^3:\,d^2x.
$$

取可数生成代数 Weyl 代数 $A$，$[p_i,Y_j]=\delta_{ij}$，同类生成元对易。右模 $N=A/\sum_i p_i A$。左模 $L=\mathcal P$ 上 $Y_i$ 作乘法，$p_i$ 作用为

$$
B_iF=\partial_i F-(Y_i+\partial_iV)F.
$$

混合导数对易，故 $[B_i,B_j]=0$。右模的 Koszul 解消用左乘 $p_i$，在有限指标上由 PBW 正规序得到正合性，再取过滤余极限。因外变量只有有限支撑，得到代数复形

$$
HH(A,L\otimes_\mathbb C N)\simeq N\otimes_A^{\mathbb L} L
\simeq(\mathcal P\otimes\Lambda(\xi_i),\sum_i B_i\partial_{\xi_i}).
$$

第一个等价直接重排双边 bar 的因子。这里 $|\xi_i|=-1$。记 $B=\sum_i B_i\mathcal P$ 为有限和。零次同调为 $\mathcal P/B$，接下来只对这一商取自由 $L^2$ 范数诱导的 Hausdorff 完备化。没有使用无限维完备 bar 解消。

## 3. 唯一性定理

**命题。** 在 $L^2(\mu_0)$ 中有 $B^\perp=\mathbb C W$。因此连续归一化取值唯一，且

$$
L^2(\mu_0)/\overline B\simeq\mathbb C,\qquad
[F]\longmapsto \frac{E_0(FW)}{E_0 W}.
$$

**证明。** 可先在实数上证明再复化。固定一个坐标 $y=Y_i$，记其余坐标为 $z$。按 $y$ 的 Hermite 基展开，有限混沌阶的函数几乎处处为 $y$ 的多项式，系数依赖 $z$。$V$ 的四次系数为 $g\int_\Lambda h_i^4/4!$。该数为正时 $e^{-y^2/2-V}$ 足以消去多项式的分部积分边界。为零时 $g=0$ 或 $h_i$ 在区域上消失，此时 $\partial_iV=0$。由条件分部积分和 Hölder 不等式，$E_0(WB_i F)=0$。

反过来取实 $\rho\in B^\perp$。先将测试从柱多项式扩到 $f(y)u(z)$，其中 $f$ 为光滑紧支函数，$u$ 为有界柱 Fourier 指数。具体地，任一有限维 Fourier 指数的 Taylor 多项式及一阶导数由常数倍 $e^{|t\cdot Y|}$ 控制，故在 $L^4$ 收敛。$Y_i+\partial_iV\in L^4$，所以相应 $B_i$ 像在 $L^2$ 收敛。再对 $y$ 用 Fourier 反演，导数只增添一次频率因子，积分由 Schwartz 衰减控制。

有限维 Fourier 变换的唯一性与柱 σ 代数的生成性说明，对几乎每个 $z$ 有

$$
\int \rho(y,z)\big(f'(y)-(y+\partial_y V)f(y)\big)e^{-y^2/2}\,dy=0.
$$

可先取可数稠密测试族，再由局部可积性得到同一个满测集上的全部测试。消去高斯因子后，分布方程为 $\partial_y\rho=-(\partial_yV)\rho$。局部乘光滑因子得到 $\partial_y(\rho e^V)=0$。对每个坐标如此操作，任意有限个坐标都可由 Fubini 逐个消去。对 $\rho e^V$ 先取有界单射如反正切，故不需要假设 $e^V$ 可积。独立高斯坐标的尾 σ 代数平凡，因而 $\rho e^V$ 几乎处处为常数。证毕。

此命题没有把 $H^0$ 当作代数。多点乘积在取商前形成。一维结论依赖自由 $L^2$ 连续性，不能推给未闭的代数商或所有高次同调。

## 4. 截断、反射和重建

令 $\mathcal F_n=\sigma(Y_1,\ldots,Y_n)$，$V_n=E_0(V\mid\mathcal F_n)$。条件期望等于将第四混沌核投影到前 $n$ 个模态，故给出有限模态 Wick 势。由鞅收敛及 Jensen 不等式

$$
E_0 e^{-pV_n}\le E_0 e^{-pV}
$$

对每个有限 $p\ge1$ 成立。用更高次估计得 $e^{-V_n}\to W$ 于所有有限 $L^p$。因此有限模态归一化取值在固定柱插入上收敛，在有限混沌插入上先作条件投影再由 Hölder 得相同结论。注意 $e^{-V_n}$ 一般不同于 $E_0(W\mid\mathcal F_n)$，不能由此断言截断模间存在严格的 RG 代数同构。

取时间反射对称矩形，$\Theta$ 为反射后复共轭。自由协方差对正时间测试 $f$ 的反射二次型为

$$
\int\frac{dp}{2\pi\,2\omega_p}
\left|\int_0^\infty e^{-t\omega_p}\widehat f(t,p)\,dt\right|^2,\qquad
\omega_p=\sqrt{p^2+m^2}.
$$

因此自由场反射正。具体地，对 Wick 指数的 Gram 核取上述正核的逐项指数，由 Schur 乘积定理为正，再用柱函数稠密性。$V=V_++\Theta V_+$，半区积分可从内部以光滑测试逼近，故属于对应半区 σ 代数。将 $F$ 换成 $F e^{-V_+}$ 应用自由正性，得到 $E_0[(\Theta F)FW]\ge0$。半区同样有指数估计。此处不假定任意有限模态截断保反射正性。

由第 3 节，得到的全部涂抹 Schwinger 函数逐区域等于标准构造性模型。对足够小的正 $g/m^2$，采用标准矩形穷竭并引用 [Glimm–Jaffe–Spencer](https://doi.org/10.2307/1970959) 与上述综述第 3.1 节的无限体积及聚类定理。极限满足 OS 重建所需条件，产生具有唯一真空和质量间隙的相对论场论。非平凡散射另见 [Eckmann–Epstein–Fröhlich](https://www.numdam.org/item/AIHPA_1976__25_1_1_0/)。这里没有声称无限体积密度在自由 $L^2$ 中收敛。

**范围。** 这是对固定 Wick 方案的解析零次迹商的检验。它没有构造全部相互作用的连续 Hochschild 链等价，也没有证明局域同伦推出自动选出这一方案或保证正性。

---

[第 2 卷 · 从主方程到取值障碍](../proofs/02-quantization.md) · [详证索引](README.md) · [总纲](../README.md)

下一卷　[BV 积分何时是相对迹](../proofs/03-relative-trace.md)
