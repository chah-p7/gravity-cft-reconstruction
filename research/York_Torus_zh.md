# 三维环面引力的约化量子解与大微分同胚角色

[前篇的四维一圈计算](Einstein_One_Loop_zh.md) · [复算](check_york_torus.py)

三维真空 Einstein 引力在常平均曲率切片上有可量子化的整体自由度。这里固定一个已知的约化，求任意传播时间的精确核、闭合迹及可辨认的扭曲数据。无需作一圈展开。所解的是选定的约化量子理论，未证明所有度规的协变路径积分与此相等。

## 1　从引力到一个确定的谱问题

取 Lorentz 符号，$\Lambda=0$，空间拓扑 $T^2$，选 York 时间 $T>0$ 的非静态分支。用 [Carlip 式 (1.1)](https://arxiv.org/abs/gr-qc/9209011) 的正则归一化。环面共形模 $z=x+iy$ 属于上半平面，经典约化相空间由 $(x,y,p_x,p_y)$ 描述，Hamiltonian 是
$$
H_T=T^{-1}y\sqrt{p_x^2+p_y^2}.
$$
这里的约化使用 Einstein 约束。平坦参考环面上横向无迹动量为常系数，标度方程是 $\bar\Delta\lambda-a e^{2\lambda}+b e^{-2\lambda}=0$，$a,b>0$。最大与最小点分别给 $e^{4\lambda_{\max}}\le b/a$ 和 $e^{4\lambda_{\min}}\ge b/a$，故尺度唯一且空间常值。代回得到上述面积 Hamiltonian。未包含 $T=0$ 的静态分支。

取 $\hbar=1$，$s=\log(T/T_0)$。选择标量 Laplace–Beltrami 排序，不加常数，量子生成元为
$$
H_\chi=\sqrt{\Delta_\chi},\qquad
\Delta_\chi=-y^2(\partial_x^2+\partial_y^2).
$$
有效映射类群 $\Gamma=PSL_2(\mathbb Z)$。在 $f(\gamma z)=\chi(\gamma)f(z)$、$d\mu=dx\,dy/y^2$ 的空间上用正二次型 Friedrichs 实现，椭圆点按轨形光滑性处理。$\Gamma=\langle S,U\mid S^2=U^3=1\rangle$，其中 $S:z\mapsto-1/z$，$P:z\mapsto z+1$，$U=SP$。故酉一维角色恰有六个，记
$$
\chi_k(P)=e^{2\pi i k/6},\quad
\chi_k(S)=(-1)^k,\quad k=0,\ldots,5 .
$$
这些是可选择的平坦线系数。若物理公理强制波函数为普通不变标量，就只保留 $k=0$。未从 Einstein 作用量推出非平凡角色必然存在于物理谱中。

## 2　严格的传播核与切口缝合

实时间传播是 $U_k(T_2,T_1)=e^{-i\log(T_2/T_1)H_k}$。对数时间的正 Euclidean 长度记 $\beta$，不将其自动解释为局域观察者的逆温度。取标准基本域 $F=\{|x|\le1/2,\ |z|\ge1\}$。双曲平面上距离为 $r$ 时的热核是
$$
h_t(r)=\frac{\sqrt2 e^{-t/4}}{(4\pi t)^{3/2}}
\int_r^\infty \frac{u e^{-u^2/(4t)}}{\sqrt{\cosh u-\cosh r}}du .
$$
定义
$$
K_k(t;z,w)=\sum_{\gamma\in\Gamma}\chi_k(\gamma) h_t(d(z,\gamma w)),
$$
$$
\boxed{P_k(\beta;z,w)=\frac{\beta}{2\sqrt\pi}\int_0^\infty
t^{-3/2}e^{-\beta^2/(4t)}K_k(t;z,w)\,dt .}
$$
第一式按整体缝合标记分支，求和前保留群元。对每个固定正 $t$，轨道点指数增长被距离平方的 Gaussian 衰减压过，紧集上可展开基本域，得到扭曲热半群。实时间取 $\beta\to0^++i\log(T_2/T_1)$ 的谱演算强极限。后一积分首先按正实 $\beta$ 使用，不能直接把纯虚数代入。

第二式来自标量恒等式 $e^{-\beta\sqrt\lambda}=\frac{\beta}{2\sqrt\pi}\int_0^\infty t^{-3/2}e^{-\beta^2/(4t)-t\lambda}dt$。因此对全部正长度，
$$
\int_F P_k(\beta;z,u)P_k(\eta;u,w)d\mu(u)
=P_k(\beta+\eta;z,w).
$$
这是任意多切口相对复合。取对角积分得到闭合迹的条件由下一节决定。

## 3　相位改变谱型，并给出显式下界

记 $\delta_k=\operatorname{dist}(k/6,\mathbb Z)$。

**定理一。** 若 $k\ne0$，$H_k$ 有紧预解且
$$
H_k\ge 2\pi\delta_k\sqrt{3/8}.
$$
下界指谱底，与第一激发能和基态的能量差不同。若 $k=0$，常数给出零本征值，$\Delta_0$ 的本质谱为 $[1/4,\infty)$，普通闭合热迹发散。

**证明。** 尖端 $y>Y\ge1$ 有准周期 Fourier 展开，水平频率为 $2\pi(n+k/6)$。故
$$
\int_{y>Y}|f|^2d\mu
\le(2\pi\delta_k Y)^{-2}\int_{y>Y}|\partial_x f|^2 dx\,dy .
$$
这使能量有界集的尾一致小。在截断基本域用 Rellich 紧性即得紧预解。

为得到全局下界，设 $a=\sqrt3/2$，把 $F$ 放入宽一、高度 $y\ge a$ 的竖条 $B$。该条映入商的重数几乎处处至多二。对 $z\in F$，像点高度条件为 $|cz+d|^2\le y/a$，固定互素底行 $(c,d)$ 模整体符号后至多有一个平移代表。必有 $c^2\le1/(ay)\le4/3$。$c=0$ 只有原点代表，$c=1$ 时 $(x+d)^2\le y/a-y^2\le1/4$，几乎处处至多一个整数 $d$。于是
$$
(2\pi\delta_k)^2 a^2\|f\|_F^2
\le\int_B|\partial_x f|^2dx\,dy
\le2\langle f,\Delta_k f\rangle_F.
$$
这里中间用宽一竖条上的 Fourier 不等式，最后用二维 Dirichlet 能量在共形变换下不变。开平方即证。

平凡角色在尖端多出零频。写 $r=\log y$，将零频函数写为 $e^{r/2}u(r)$，即酉化为标准半直线上的 $-u''+u/4$。非零频多出 $(2\pi n)^2 e^{2r}$ 势垒，联合紧性由上面的尾估计给出。截断接缝作 Dirichlet 与 Neumann 夹逼排除 $1/4$ 以下本质谱，沿无穷远平移的截断平面波给每个 $\lambda\ge1/4$ 的 Weyl 序列。故 $e^{-\beta H_0}$ 不紧，不能取普通算子迹。传播核本身仍存在。

## 4　闭合迹与角色反演

**定理二。** $k\ne0$ 时每个 $\beta>0$ 都有有限迹 $Z_k(\beta)=\operatorname{Tr}e^{-\beta H_k}$。记 $c_k=2|\sin(\pi k/6)|$，则
$$
\boxed{Z_k(\beta)=\frac1{6\beta^2}-\frac{\log c_k}{\pi\beta}+O(1)
\quad(\beta\downarrow0).}
$$
所以一个扭曲扇区的精确闭合迹决定该角色到复共轭。共轭扇区由函数复共轭反酉等价，不能靠无插入热迹再细分。

**证明第一步，热迹的抛物项。** 将对角积分分成恒等、平移 $P^n$（$n\ne0$）及其他群元。恒等贡献为 $\operatorname{area}(F)h_t(0)=1/(12t)+O(1)$，用 $\operatorname{area}(F)=\pi/3$。在 $y\ge1$，平移距离为 $2\operatorname{arsinh}(|n|/(2y))$。令
$$
f_t(v)=h_t(2\operatorname{arsinh}(v/2)),\qquad
C_t=\int_0^\infty f_t(v)\,dv=\frac{e^{-t/4}}{4\sqrt{\pi t}} .
$$
最后一个等式将 §2 的积分换序，内部积分为
$\int_0^{\sqrt{2(\cosh u-1)}}(\cosh u-1-v^2/2)^{-1/2}dv=\pi/\sqrt2$。

先截断 $1\le y\le Y$，每个正 $n$ 的积分为 $n^{-1}\int_{n/Y}^{n}f_t(v)dv$。当 $Y\to\infty$，不能直接按绝对值交换求和。将它分解为
$$
\frac1n\int_{n/Y}^\infty f_t(v)dv-\frac1n\int_n^\infty f_t(v)dv.
$$
两项各随 $n$ 单调趋零且至多 $C_t/n$。非平凡角色的部分和有界，Dirichlet 判别给一致尾界，故可以去截断。第二项的和在小 $t$ 时指数小，因为从距离 $2\operatorname{arsinh}(1/2)>0$ 起算。正负 $n$ 合并后第一项为
$$
2C_t\sum_{n\ge1}\frac{\cos(2\pi nk/6)}n
=-\frac{e^{-t/4}}{\sqrt{4\pi t}}\log c_k .
$$

**第二步，其余项与收敛。** 热核公式中用 $\cosh u-\cosh r\ge(u^2-r^2)/2$ 得 $h_t(r)\le C t^{-1}e^{-r^2/(4t)}$。在 $F$ 的紧截断上，只有有限个群元能有位移小于一，非恒等且有不动点者是椭圆旋转，位移在不动点附近与半径可比，二维积分为 $O(1)$。其余按距离分壳，紧集上半径 $R$ 内至多 $C e^R$ 项，由轨道的局部有限性及双曲球面积界得出。紧截断上的非零平移也指数小。

对 $y\ge2$ 的非平移，像点高度至多 $1/y$，所以位移至少 $2\log y$。该处同一轨道任意两点的距离至少 $c/y$，这是因为平移的最小非零位移为 $2\operatorname{arsinh}(1/(2y))$，非平移更远。用不交小球估计得半径 $R$ 内至多 $C y^2 e^R$ 项。提取 $e^{-(2\log y)^2/(8t)}$ 后用余下的 Gaussian 求和再积 $dy/y^2$，对每个固定 $t$ 有限，小 $t$ 指数小。

由此截断对角积分有有限极限。热核对角为半时间核的平方积分，故该极限正是 Hilbert–Schmidt 范数平方，证明热半群迹类，且
$$
\Theta_k(t)=\operatorname{Tr}e^{-t\Delta_k}
=\frac1{12t}-\frac{\log c_k}{\sqrt{4\pi t}}+O(1).
$$
大时间由定理一的下界与 $\Theta_k(1)<\infty$ 控制。

**第三步，回到 York 生成元。** 正谱求和与 §2 从属积分由 Tonelli 交换，得到精确闭合公式
$$
Z_k(\beta)=\frac{\beta}{2\sqrt\pi}
\int_0^\infty t^{-3/2}e^{-\beta^2/(4t)}
\left[\lim_{Y\to\infty}\int_{F\cap\{y\le Y\}} K_k(t;z,z)\,d\mu(z)\right]dt .
$$
依次对 $t^{-1}$ 和 $t^{-1/2}$ 应用该积分，得到 $2/\beta^2$ 和 $2/(\sqrt\pi\beta)$。余项在整条正轴有界，从属权质量为一，故仍为 $O(1)$。这也说明无需逐个求出未知的 Maass 本征值。将平移主项里的 $e^{-t/4}$ 保留时，它的从属积分精确为 $-(\log c_k)K_1(\beta/2)/(2\pi)$，此处 $K_1$ 是修正 Bessel 函数。

## 5　从振幅读出大微分同胚

由
$$
c_k=\exp\left[-\pi\lim_{\beta\downarrow0}
\beta\left(Z_k(\beta)-\frac1{6\beta^2}\right)\right]
$$
得到下表。下界使用对数 York 时间，$\hbar=1$。

| 角色 $k$ | $c_k$ | $H_k$ 谱底下界 | $Z_k$ 的 $\beta^{-1}$ 系数 |
|---|---:|---:|---:|
| 0 | 0 | 0，有常数态 | 普通迹发散 |
| 1、5 | 1 | $\pi/\sqrt{24}$ | 0 |
| 2、4 | $\sqrt3$ | $2\pi/\sqrt{24}$ | $-\log 3/(2\pi)$ |
| 3 | 2 | $3\pi/\sqrt{24}$ | $-\log 2/\pi$ |

这里最直接的机制是环面退化通道中的零 Fourier 模。大微分同胚相位把水平频率从整数平移到 $n+k/6$，于是向尖端逃逸需要付出随 $y^2$ 增长的平方能量。局部微分表达式完全相同，量子谱型却发生改变。量子晶体在此保留 $\gamma$ 所标记的不同缝合路径，每个角色给出一个取值。若一开始就先对全部路径无权求和，其他角色对应的传播核会丢失。

## 6　验证及适用范围

运行 `python research/check_york_torus.py`，需要 SciPy。四组检查覆盖双曲热核积分、角色 Fourier 和、Bessel 从属公式和截断尖端换元。没有将这些局部检验当成对全谱的数值对角化。

有限维的是经典约化相空间，量子 Hilbert 空间仍为无限维。精确性是所选 Hamiltonian 的任意时间演化和热迹公式。没有把大微分同胚角色当成理论必然给出的额外物质，也没有从无穷维 Einstein 度规的积分测度证明该排序唯一。若改变排序、允许非零模权、改变空间拓扑或求和不同填充，须重做比较。

### 文献与定位

- [Carlip, The Modular Group, Operator Ordering, and Time in (2+1)-Dimensional Gravity](https://arxiv.org/abs/gr-qc/9209011) 给出环面约化及排序依赖。
- [Carlip, A Phase Space Path Integral for (2+1)-Dimensional Gravity](https://arxiv.org/abs/gr-qc/9504033) 讨论 York 切片的相空间路径积分和约化量子化的关系。
- [Matschull, On the relation between 2+1 Einstein gravity and Chern Simons theory](https://arxiv.org/abs/gr-qc/9903040) 给出全局规范等价类方面的限制。
- [双曲空间热核公式](https://arxiv.org/abs/hep-th/0607126) 与 [模曲面谱论讲义](https://www.math.uni-bonn.de/people/assing/lectures/trace_formula.pdf) 提供解析背景。

这里的热迹推导属于 Selberg 迹公式的几何方法。没有声称模曲面谱论或抛物项是新结果。
