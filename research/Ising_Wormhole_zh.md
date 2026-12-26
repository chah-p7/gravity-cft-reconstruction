# 由体内微分同胚导出虫洞相对标记、缝合与扭曲求和障碍

[连续 Ising 晶体](Ising_Continuous_zh.md) · [有限相对迹](Ising_Trace_zh.md) · [精确检查](ising_wormhole.py)

研究定向、带领圈、边界有序的三维体。先取单个连通体的边界限制对应。全文不引入共同把手体射线或隐藏的填充随机变量。区分拓扑上的标记分类、有限 Ising RT 读出、欧氏负曲率 Einstein 经典权。它们有共同的协变律，但量子测度不同。

## 1　一般体的相对标记

对 $M$ 的各边界取模型曲面 $\Sigma_i$，记 $D=\mathrm{Diff}^+(M;\text{保持各端})$，$D_\partial=\prod_i\mathrm{Diff}^+(\Sigma_i)$，$K=\pi_0D_\partial$。从体内微分同胚群胚的限制映射
$$
BD\longrightarrow BD_\partial
$$
在固定边界的点处取同伦纤维，得到边界参数化空间模体内重参数化的同伦商。选参考参数化后可写成 $D_\partial//D$，$D$ 由限制从右作用，外部重标记从左作用。长正合列或直接取连通分支给出
$$
\pi_0\mathrm{hofib}(BD\to BD_\partial)=K/H_M,
\qquad H_M=\operatorname{im}(\pi_0D\to K).
$$
参考选择只改变这个齐性空间的基点。不能把同伦商直接等同于离散陪集，体内核与恒等分支仍留在纤维里。度规、鬼场、行列式线等还须在此基底上推前。

若固定各端未标记模参数，稳定子 $A_i$ 还从左作用，离散类型为 $(\prod_i A_i)\backslash K/H_M$，真正的群胚读出须保留稳定子。若允许交换端，还要再处理相应的置换。一般多边界体没有指定的共同曲面，故普遍答案是限制像的齐性空间。即使所有端同亏格，也不能直接令 $H_M$ 为对角。比如在三球挖去若干内部球所成的多端体上，所有球端的映射类都平凡。对有 $b\ge3$ 个闭边界的紧连通定向体，$H_2(M;\mathbb Q)$ 至少有 $b-1$ 维（由相对基本类的边界），因而各端不可能全以同伦等价嵌入。这阻止直接照搬下一节的圆柱证明。

## 2　圆柱型虫洞的相对映射类

取 $M=\Sigma_g\times[0,1]$，输入端反向后采用同一曲面约定。记 $\Gamma=\mathrm{Mod}^+(\Sigma_g)$，$g\ge1$。任意保持两个端分支的体自微分同胚 $f$，经投影的 $x\mapsto\operatorname{pr}_\Sigma f(x,s)$ 给出其两个端点限制之间的同伦。由曲面同伦与同痕定理，二者映射类相等。反之每个端点类都可取乘积延拓。因此
$$
H_M=\Delta\Gamma,\qquad
(\Gamma\times\Gamma)/\Delta\Gamma\simeq\Gamma,\quad
(a,b)\longmapsto \gamma=ba^{-1}.
$$
这正是 [Collier–Eberhardt–Zhang §3.1，式 (3.5)–(3.6)](https://arxiv.org/abs/2304.13650) 的虫洞模求和指标。这里从参数化群胚推导，未用把手体平均。

若边界参数化从实际边界指向模型，$\gamma$ 也由两个边界包含的同伦逆之复合给出，从输入流向输出。重标记 $(u,v)$ 及串接分别满足
$$
\gamma\mapsto v\gamma u^{-1},\qquad
(\gamma_2,\gamma_1)\mapsto\gamma_2\gamma_1.
$$
共同切口换标记 $h$ 时 $(\gamma_2 h^{-1})(h\gamma_1)=\gamma_2\gamma_1$。反向端的约定已包含在输入对偶中。自缝合后只剩共轭类，扇区仍带中心化子。

**高阶缝合的范围。** 在保留切口的场群胚中，几何匹配是两侧限制关于完整领圈的同伦纤维积。对一条链，任意括号化都计算同一图的极限，比较等价满足全部高阶相容性。若改用对数或普通形式提升，在同一测试对象及相容背景上取纤维，极限交换给出同一断言。对数值推前还需基变换、投影公式和可积性。有限 RT 实现由缝合公理保证；连续度规积分未由拓扑论证给出。若遗忘切口，须进一步商去移动切口的等价，不能把带切口群胚直接等同无切口群胚。

## 3　相对万有迹的有限精确读出

用 [Ising 共形块的连续实现](Ising_Continuous_zh.md) 的局部反常平凡化，令 $V$ 是酉手征块，$d=\dim V$。取加倍 RT 理论以消去射影乘子的歧义。映射圆柱的手征核由恒等领圈与换标记给出 $U_\gamma=\rho(\gamma)$，加倍核是
$$
\mathcal K_\gamma=U_\gamma\otimes\overline{U_\gamma}
\simeq\operatorname{Ad}_{U_\gamma}\quad\text{作用在 }\operatorname{End}V .
$$
故 $\mathcal K_{\gamma_2}\mathcal K_{\gamma_1}=\mathcal K_{\gamma_2\gamma_1}$ 严格成立。中间切口对一组正交基收缩插入的是恒等分解。对各端共形块列 $F(X),F(Y)$，令 $D_X=F(X)F(X)^\dagger$，则带相对标记的核读出为
$$
\boxed{W_\gamma(X,Y)=\operatorname{Tr}(D_Y\mathcal K_\gamma(D_X))
=|F(Y)^\dagger U_\gamma F(X)|^2.}
$$
这里的 $X,Y$ 为连续带标记的复结构，反常线平凡化相容，若改用别的框架须携带线因子。由酉性
$W_{v\gamma u^{-1}}(uX,vY)=W_\gamma(X,Y)$。这是一族协变分支，未断言每个固定分支独立不变。算子自缝合给 $\operatorname{Tr}_{\operatorname{End}V}\mathcal K_\gamma=|\operatorname{Tr} U_\gamma|^2$。串接的是核而非两个数值振幅直接相乘。

对有限像 $G=\bar\rho(\Gamma)$ 采用归一化计数，Schur 引理给出
$$
\frac1{|G|}\sum_{a\in G}\mathcal K_a(D)=\frac{\operatorname{Tr}D}{d}I,\qquad
\overline W(X,Y)=\frac{Z_1(X)Z_1(Y)}d,\quad Z_1(X)=\|F(X)\|^2 .
$$
归一化使这个平均为幂等圆柱。这个操作只在有限商中进行。对全体映射类的无限计数不能除以一个形式上的群阶。特别地，连通拓扑本身没有强制非因子化的无标记数值答案。

**环面检验。** 仅作为拓扑检验，$g=1$ 的块列为三条 Ising 角色，$T$ 为一次扭曲。略去共同相位，
$$
W_{T^n}(\tau,\sigma)=
\left|\overline{\chi_0(\sigma)}\chi_0(\tau)
+(-1)^n\overline{\chi_{1/2}(\sigma)}\chi_{1/2}(\tau)
+e^{\pi i n/8}\overline{\chi_{1/16}(\sigma)}\chi_{1/16}(\tau)\right|^2 .
$$
前篇共享填充的环面双副本振幅恰为 $(Z_1(\tau)Z_1(\sigma)+W_1(\tau,\sigma))/4$，其中 $1$ 表示恒等映射类。这是两种构造在环面上的代数关系；圆柱群胚本身没有规定这一线性组合的系数。环面双端圆柱不属于下节的准 Fuchsian 解。

## 4　连续 Einstein 壳上作用量与发散定理

现在 $g\ge2$，只取负曲率、无尖点、凸余紧准 Fuchsian 双端扇区。把第二端的取向反转包含在 $Y$ 的记号里。[Bers 同时一致化](https://arxiv.org/abs/2103.04499) 使固定相对标记的经典解为
$$
Q(X,\gamma^{-1}Y).
$$
令 $V_R$ 为曲率 $-1$、无穷远用双曲代表、Fuchsian 值取零的重整化体积。取 $\hbar=1$，用 $R=-6/\ell^2$ 代入
$-(16\pi G_N)^{-1}\int(R+2/\ell^2)\,dV$，恢复长度单位后，体积项系数为 $\ell/(4\pi G_N)$。加 Gibbons–Hawking 项及局域反项，取与该体积匹配的有限部分（[壳上作用量约定，附录 A](https://doi.org/10.1007/JHEP03%282024%29066)）。在固定双曲边界代表下略去共同归一化，得到树级权
$$
A_\gamma(X,Y)=\exp[-\kappa V_R(X,\gamma^{-1}Y)],\quad
\kappa=\ell/(4\pi G_N)>0 .
$$
下面证明适用于任何正 $\kappa$ 和任何与相对标记无关的有限边界项。共同重标记不改变体积，故该族也满足第 3 节的协变律。Bers 定理是带标记壳上解的分类，不等于把两块完整准 Fuchsian 度规沿无穷远边界直接粘成另一壳上解。

**定理。** 对每个有限商 $\pi:\Gamma\to G$ 的每条非空纤维以及任意 $X,Y$，有
$$
\boxed{\sum_{\pi(\gamma)=a} A_\gamma(X,Y)=+\infty .}
$$
更精确地，此纤维含一族秩 $3g-3$ 的多扭曲平移，所有项有共同正下界。

**证明。** 取裤分解 $\alpha_1,\ldots,\alpha_s$，$s=3g-3$，曲线互不相交且互不同痕。其 Dehn 扭曲生成自由阿贝尔群（在适配的 Fenchel–Nielsen 坐标上独立平移各扭转坐标）。取 $p$ 为有限像阶的公倍数，$T(n)=\prod T_{\alpha_j}^{pn_j}$。固定提升 $\gamma_0$，则 $\gamma(n)=\gamma_0 T(n)$ 互异且全落入同一纤维。

在 Weil–Petersson 完备化中，将所有 $\alpha_j$ 捏成节点所得的点 $P$ 被这些扭曲固定，且到内部各点距离有限，见 [Wolpert 的增广 Teichmüller 空间论述](https://arxiv.org/abs/math/0701556)。因此
$$
d_{\rm WP}(X,T(n)^{-1}\gamma_0^{-1}Y)
\le d_{\rm WP}(X,P)+d_{\rm WP}(P,\gamma_0^{-1}Y)=R_0 .
$$
[Schlenker 定理 1.2](https://arxiv.org/abs/1109.6663) 给出
$V_R(X,Y')\le 3\sqrt{\pi(g-1)}\,d_{\rm WP}(X,Y')$。
所以在 $\|n\|_\infty\le L$ 的盒中，和至少为
$$
(2L+1)^{3g-3}\exp[-3\kappa\sqrt{\pi(g-1)}R_0].
$$
证毕。固定边界模参数的自同构群有限，改作左右有限稳定子的双陪集计数或加入其有限自同构权，只改变有界重数，不会消除此发散。

**推论。** 若把任何非零非负有限商函数 $w(\pi\gamma)$ 作为乘子，和仍发散。尤其当两个边界块均非零时，有限平均正，故 $w=W_\gamma$ 至少在一个纤维为正。此处乘法只是检验一种候选测度，不是由 Einstein 积分导出的处方。同理，若某一量子修正因子为 $D_\gamma$，绝对收敛必要条件是沿每条以上平移族有 $\sum_n |D_{\gamma(n)}|<\infty$。这个论证不排除真正的行列式衰减、振荡积分、改变求和处方或其他量子效应。

## 5　连续谱的可检验条件

若某个连续量子化在多扭曲子群上的加倍读出呈现为
$|\langle v,U_1^{n_1}\cdots U_s^{n_s}u\rangle|^2$，其中选定的是互换的酉提升，则可给出这一子和的精确解。以归一 Haar 测度 $d\theta$ 记联合谱测度的矩阵元为 $\mu_{v,u}$，由谱定理和 Fourier–Plancherel，
$$
\sum_{n\in\mathbb Z^s}|\langle v,U^n u\rangle|^2
=\begin{cases}
\int_{\mathbb T^s}|f|^2\,d\theta,& \mu_{v,u}=f\,d\theta,\ f\in L^2,\\
+\infty,&\text{否则}.
\end{cases}
$$
逆向由平方可和系数构造 $L^2$ 函数，再以三角多项式稠密性识别原测度。作为对照，Ising 的有限维谱是原子谱，只要矩阵元测度非零就不能按全格点无权求和。这个判据只解决指定阿贝尔子群，不能推出整个映射类群和收敛；也没有预设连续 Einstein 引力存在所需酉表示。

**复算。** 在同目录运行 `python ising_wormhole.py`。程序从环面自旋基的 $S,T$ 生成 384 元射影像，核对换标记和串接恒等式及全部 81 个平均核系数。程序还验证 $T$ 的阶恰为 16，并由同一生成元的各次幂计算周期平均。以上连续体积估计依赖正文引用的几何定理。本文未核定结果的优先权。
