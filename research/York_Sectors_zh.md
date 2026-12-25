# 引力的环路扇区分解与环面模型的全阶展开

[York 约化](York_Torus_zh.md) · [局部返回核](York_Echo_zh.md) · [相对万有迹](Infinity_zh.md) · [复算](check_york_sectors.py)

**问题与答案。** 不选任何瞬子，先把有标记切口自缝合，再问什么解析实现能给出非微扰项。第一步对满足下降的群胚核成立。第二步在三维真空环面宇宙的一个固定量子化中可严格完成。给出全部轨道、全部幂次系数、求和处方和两个指数尺度的提取极限。不能由裸 Einstein 作用量直接推出任意维度的这类公式。

## 1　几何分解定理

取切口边界场空间 $B$，开过程的带标记总空间 $E$ 有两端映射 $p_0,p_1:E\to B$。若几何自缝合确由完整领圈的同伦匹配给出，则
$$
C=E\times^h_{B\times B} B
\simeq\int_{e\in E}\operatorname{Map}_B(p_0 e,p_1 e).
$$
积分号表示空间依赖和。证明是逐 $e$ 取对角映射的同伦纤维。一般开过程得到带系数的闭合，只有恒等对应 $E=B$、两端均恒等时才直接得到自由环空间 $LB$。

**微分同胚的离散部分。** 设已先处理恒等分支，剩余离散群 $\Gamma=\pi_0\mathrm{Diff}^+(\Sigma)$ 作用于 $\widetilde B,\widetilde E$，端点等变，所用商为同伦商。令
$$
C_\gamma=\{(e,\lambda):e\in\widetilde E,\ 
\lambda:\widetilde p_0 e\simeq\gamma\widetilde p_1 e\}.
$$
则
$$
\boxed{C\simeq\coprod_{[\gamma]\in\operatorname{Conj}\Gamma}
  C_\gamma//Z_\Gamma(\gamma).}
$$
这里要求开过程与边界按同一个对角群取商。证明是先提升 $e$，商群胚中的匹配箭头随之写成群元和提升空间中的路径。改变提升 $h$ 使标签变成 $h\gamma h^{-1}$。取每条共轭轨道的一个代表，保留其自同构群即得。若有独立端点群、不能延拓到体内的边界变换或一般的高阶作用，首先使用上面的同伦拉回；不能未经证明就代入同一群的共轭类。更一般地，有闭合标签映射 $C\to L B\Gamma$ 时可按其分支拉回分解，纤维还可能为空。对稠密测试作此构造要保留下降，不能把逐点选代表当作全局标架。

令 $\mathcal L$ 为闭合系数，在可余完备目标中用依赖和定义 $\mathbb U$，得到
$$
\mathbb U(C;\mathcal L)\simeq
\coprod_{[\gamma]}(\operatorname{colim}_{C_\gamma}\mathcal L_\gamma)_{hZ_\Gamma(\gamma)} .
$$
这是余极限的 Fubini 公式，在线性目标中为直和。多切口对所有内部边同时匹配，改变每个顶点的标架同时作用于邻边，树边可在共同群模型中规范消去，余下标签取同时共轭。因而一般不能把每条环的独立共轭类相乘。相容性来自同一多重余端。此处不要求标量读出旋转不变。

**数值警告。** 映出直和给出一族泛函，未给出无限个数的总和。在解析模型中仍要验证积分、换序与必要的正则化。自由环的连通分支、有限群胚基数、核的算子迹是不同层次。以下独立用核的热迹实现这一比较。

## 2　固定引力模型与精确全扇区公式

沿用前篇的 $2+1$ 维 Lorentz 真空 Einstein 引力，$\Lambda=0$，空间 $T^2$，York 时间 $T>0$ 的非静态分支。约束约化后对数时间 $s=\log(T/T_0)$ 的经典生成元为 $y\sqrt{p_x^2+p_y^2}$。选标量排序 $H_k=\hbar\sqrt{\Delta_k}$，模空间为 $\Gamma\backslash\mathbb H$，有效群 $\Gamma=PSL_2(\mathbb Z)$。设 $S:z\mapsto-1/z$，$P:z\mapsto z+1$，$U=SP$。选 $\chi_k(P)=e^{2\pi ik/6}$、$\chi_k(S)=(-1)^k$，$1\le k\le5$。此时由前篇，谱离散且下列迹有限。设
$$
\Theta_k(t)=\operatorname{Tr}e^{-t\Delta_k},\quad
\Phi_k(t)=e^{t/4}\Theta_k(t),\quad t>0 .
$$
$t=\tau\hbar$ 时 $\Theta_k$ 是 $\operatorname{Tr}\exp(-\tau H_k^2/\hbar)$，不是 York 传播的闭合迹。移位 $e^{t/4}$ 只是化简公式。

记 $\mathcal B_\nu[f](t)=\Gamma(\nu)^{-1}\int_0^\infty e^{-v}v^{\nu-1} f(tv)\,dv$，定义
$$
A(x)=\frac{\sqrt x}{\sinh\sqrt x},\qquad
B_s(x)=\frac{s}{\sqrt x}\arctan\frac{\sinh\sqrt x}{s}.
$$
二者在零处取值一。对椭圆点取 $(m,E_m)=(2,S),(3,U)$，$s_j=\sin(\pi j/m)$。定义
$$
\begin{aligned}
I(t)&=\frac{1}{12t}\mathcal B_{1/2}[A](t),\\
E_k(t)&=\sum_{m=2,3}\sum_{j=1}^{m-1}
\frac{\chi_k(E_m^j)}{4m s_j^2}\,\mathcal B_{3/2}[B_{s_j}](t),\\
P_k(t)&=-\frac{\log(2|\sin(\pi k/6)|)}{\sqrt{4\pi t}}.
\end{aligned}
$$
对每个双曲共轭类令 $\ell_\gamma=2\operatorname{arcosh}(|\operatorname{tr}\gamma|/2)$，$\ell_{\gamma,0}$ 为其中心化子最短正平移长。按群共轭类计数，逆元素只有在不同类时才另计。

**定理一。** 精确恒等式为
$$
\boxed{\Phi_k(t)=I(t)+E_k(t)+P_k(t)+
\frac{1}{\sqrt{4\pi t}}
\sum_{[\gamma]\ {\rm hyp}}\chi_k(\gamma)
\frac{\ell_{\gamma,0}}{2\sinh(\ell_\gamma/2)}
e^{-\ell_\gamma^2/(4t)}.}
$$
这是一种带角色的 Selberg 热迹公式。没有指定任何鞍点、路径积分测度或候选瞬子。指数由缝合的双曲位移积分产生。

### 2.1　证明恒等与椭圆项

从前篇的镜像核逐项展开。移位后的双曲平面热核为
$$
h_t^*(r)=\frac{\sqrt2}{(4\pi t)^{3/2}}\int_r^\infty
\frac{u e^{-u^2/(4t)}}{\sqrt{\cosh u-\cosh r}}du.
$$
恒等项为 $\pi h_t^*(0)/3$，置 $x=u^2/4$ 即得 $I$。同一共轭类的各像将基本域展开到中心化子的基本域。椭圆元绕不动点旋转 $2\pi j/m$，中心化子阶 $m$。极坐标半径 $r$ 的位移 $d$ 满足 $\cosh d=1+2s_j^2\sinh^2 r$。在核中先积分 $2\pi\sinh r\,dr/m$，以 $v=\cosh r$ 换元，所得内积分为
$$
\frac{2\pi}{m\sqrt2\,s_j}\arctan\frac{\sinh(u/2)}{s_j}.
$$
再令 $x=u^2/4$ 即得 $E_k$。

### 2.2　证明抛物项与求和处方

非平凡抛物类以 $P^n$、$n\ne0$ 为代表，中心化子为平移群。展开后是整个宽一竖条。若 $f_t(v)=h_t^*(2\operatorname{arsinh}(v/2))$，每类的积分为
$$
\int_0^\infty f_t(|n|/y)\frac{dy}{y^2}=
\frac1{|n|}\int_0^\infty f_t(v)dv=
\frac1{4|n|\sqrt{\pi t}},
$$
最后一步见前篇 §4。这里不能绝对换序。先在基本域 $y\le Y$ 截断再展开。展开后的竖条去掉了 $y>Y$ 及其他尖端的像，后者均落在 $y<1/Y$ 内，因为非平移将高度 $>Y$ 的点送到高度 $<1/Y$。这些小高度缺口的绝对总误差至多
$2\sum_{n\ge1} n^{-1}\int_{nY}^\infty f_t(v)dv$，由热核的对数距离 Gaussian 界趋零。其余截断积分为 $|n|^{-1}\int_{|n|/Y}^\infty f_t(v)dv$，随 $|n|$ 递减且有一致 $O(1/|n|)$ 界。非平凡角色部分和有界，Dirichlet 判别允许取极限。合并正负项并使用余弦级数得 $P_k$。平凡角色的普通热迹发散。

这给出了一个直接反例，表明不能把所有非恒等环路都视作正作用量指数项。抛物平移没有内部定点，但在尖端的最小位移下确界为零。

### 2.3　证明双曲项

取轴向坐标 $a$ 及有符号法向距离 $r$。中心化子基本区为 $0\le a<\ell_{\gamma,0}$，面积元 $\cosh r\,da\,dr$。位移满足
$$
\cosh d=\cosh\ell_\gamma+2\sinh^2(\ell_\gamma/2)\sinh^2r.
$$
代入热核后先对 $v=\sinh r$ 积分，内积分为 $\pi/(\sqrt2\sinh(\ell_\gamma/2))$，余下
$\int_{\ell_\gamma}^\infty u e^{-u^2/(4t)}du=2t e^{-\ell_\gamma^2/(4t)}$。相乘给出定理的双曲项。所有闭测地线都经过某一固定紧核，因为完全位于尖端的环只能给出抛物元或恒等元。选穿过紧核提升的代表，固定基点的位移至多 $\ell_\gamma+C$，故长度至多 $R$ 的类数为 $O(e^R)$。这保证热核下的双曲项绝对收敛和逐类展开。

## 3　全阶与全指数层的含义

若 $f(x)=\sum f_jx^j$，则
$$
\mathcal B_\nu[f](t)\sim\sum_{j\ge0}(\nu)_j f_jt^j,\qquad
(\nu)_j=\Gamma(\nu+j)/\Gamma(\nu).
$$
这是正实轴上的 Borel–Leroy 求和。$A$ 在 $|x|<\pi^2$ 解析。$B_s$ 在 $|x|<(\arcsin s)^2$ 解析，因为最近的反正切分支点满足 $\sinh\sqrt x=\pm is$，且开方的符号相消。两者沿正轴解析且有界。逐项积分给全部阶系数，固定阶余项由在小区间用 Taylor 余项、其余区间用指数尾得到。定理一另给每个正作用量扇区的精确系数。未移位的 $\Theta_k$ 只需整体乘回收敛级数 $e^{-t/4}$。按长度截断至某一层时，若下一长度为 $L$，遗漏的双曲项为 $O(t^{-1/2}e^{-L^2/(4t)})$，由固定正时间的绝对收敛提出第一项可得。

注意，任意有限阶 Taylor 余项都大于足够小的指数项。下面证明可以不依赖精确积分扣除而从有限但随 $t$ 增加的级数提取首项。

**截断引理。** 若 $f$ 在半径 $R_*$ 内解析且在正轴有界，任取 $0<a<R_*$。记 $N=\lfloor a/t\rfloor$，保留 $0\le j<N$。对每个 $c<a$，余项为 $O(e^{-c/t})$。

**证明。** 取 $a<b<R<R_*$，以 $x=tv$ 写积分。$x\le b$ 时由 Cauchy 界余项至多 $C(x/R)^N$，积分至多 $C(\nu)_N(t/R)^N$。Stirling 公式给指数率 $a(1+\log(R/a))>a$。$x\ge b$ 时被减函数及截断多项式的绝对值之和至多 $C(1+N)(1+(x/R)^N)$。常数部分尾积分为多项式乘 $e^{-b/t}$，另项再用上述 Gamma 估计。多项式因子可吸收入任意略小的指数率。证毕。

## 4　两个由振幅提取的指数尺度

写 $L_j=2\operatorname{arcosh}(j/2)$，$a_j=L_j^2/4$。双曲共轭类中
$$
a_3=0.9262592823\ldots,\qquad a_4=1.7343781023\ldots .
$$
**最短类的计数。** 在自由积 $C_2*C_3$ 中，非扭元的循环约化词经循环移位是 $SU$ 和 $SU^{-1}$ 的正词。这两块即
$L=P=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ 和
$R=SP^{-1}S^{-1}=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$。
纯单字给抛物元。若两字各出现 $p,q>0$ 次，展开每个矩阵为单位加矩阵单位，所有贡献非负，选一对不同字的项各贡献迹一，故总迹至少 $2+pq$。因此迹三只有 $LR$ 一个循环类；迹四只有 $L^2R,LR^2$ 两个循环类，均为本原。前者角色为一，后两者角色互逆，和为 $2\cos(\pi k/3)$。

**提取一。** 令 $Q_{k,N}$ 为 $I+E_k$ 逐项截到 $j<N$ 再加完整 $P_k$，取 $N=\lfloor1/t\rfloor$。最小解析半径 $\pi^2/9>1>a_3$。截断引理与定理一给出
$$
\boxed{\lim_{t\downarrow0}\sqrt{4\pi t}\,e^{a_3/t}
 \big(\Phi_k(t)-Q_{k,N}(t)\big)=\frac{L_3}{\sqrt5}.}
$$
这项在五个允许角色中相同。它不来自预设的四维或三维时空瞬子。

**提取二。** 取 $\Phi_1-\Phi_2$。恒等项相消，三阶椭圆元的两角色实部相同，故其贡献也相消。二阶椭圆项之差是 $-\mathcal B_{3/2}[B_1]/4$，抛物项之差为 $\log(\sqrt3)/\sqrt{4\pi t}$。记
$$
Q_{12,N}(t)=\frac{\log\sqrt3}{\sqrt{4\pi t}}
-\frac14\sum_{j=0}^{N-1}(3/2)_j [x^j]B_1(x)t^j.
$$
由于 $\pi^2/4>2>a_4$，可以取 $N=\lfloor2/t\rfloor$。迹三类相消，迹四类的角色和之差为二，故
$$
\boxed{\lim_{t\downarrow0}\sqrt{4\pi t}\,e^{a_4/t}
\big(\Phi_1(t)-\Phi_2(t)-Q_{12,N}(t)\big)=
\frac{2L_4}{\sqrt{12}}.}
$$
因此选择不同的读出组合确实能够消去最低指数扇区，显露下一层。计算中没有预选经典轨道作为积分近似，而是从完整群求和反推出长度。

## 5　回到实际 York 生成元

取 $b>0$，$Z_k(b)=\operatorname{Tr}e^{-b\sqrt{\Delta_k}}$。精确关系为
$$
Z_k(b)=\frac b{2\sqrt\pi}\int_0^\infty
 t^{-3/2}e^{-b^2/(4t)-t/4}\Phi_k(t)\,dt .
$$
将定理一的 $I,E_k,P_k$ 分别代入此积分。每个双曲项中
$$
\frac{e^{-\ell^2/(4t)}}{\sqrt{4\pi t}}
\quad\longmapsto\quad
\frac{b}{2\pi\sqrt{b^2+\ell^2}}\,
K_1\!\left(\frac{\sqrt{b^2+\ell^2}}2\right),
$$
$K_1$ 为修正 Bessel 函数。这里使用的是**精确积分**，不能把小 $t$ 渐近级数延至无穷逐项积分。

**绝对收敛的补证。** 对双曲项取绝对权一。这里采用经典素测地线定理的上界，有限面积模曲面本原类数 $\#\{\ell_0\le R\}=O(e^R/R)$，正反方向约定只改变常数。重复幂次贡献至多 $O(R e^{R/2})$。由 $K_1(x)=O(e^{-x}/\sqrt x)$，每个已从属的项为 $O_b(e^{-\ell}/\sqrt\ell)$，分单位长度壳求和受 $\sum n^{-3/2}$ 控制。这给出 Fubini 所需绝对收敛。抛物项仍按 §2.2 的顺序求和。

这个变换表明正的长度层在 $b\downarrow0$ 的真实 York 闭合核中各为 $O(b)$，并不保留 $e^{-a/b}$ 的形式。实时间核由前篇的谱演算给出，不能把平方生成元的非微扰结论直接改称协变 Einstein 路径积分的瞬子展开。

## 6　为什么裸作用量不能确定全部系数

同一个局部 Einstein 约束、同一个曲面、同一标量微分表达式，在取值时允许给平坦线指定不同的模群角色。上述 $k=1,2$ 已给出不同的闭合迹。若要求普通不变标量，则只剩平凡角色，此时甚至没有有限的普通热迹。因而从这些局部输入无法同时推出唯一读出和有限性。还需明确规范群的整体作用、量子化排序、积分域及非紧端的迹处方。固定这些以后，这里在约化模型中确实完成了逐扇区求和。对任意离壳引力，几何分解本身不提供指数、涨落系数、积分周期或收敛性。

## 7　数值核对与参考

运行 `python -B research/check_york_sectors.py`（mpmath，80 位工作精度）。检查轴向积分、Bessel 变换，以及两类解析背景截断的绝对误差相对于相应首个指数项的比值。抛物项原样保留，第二列取 $k=1$，第三列取 $k=1$ 与 $k=2$ 的差。

| $t$ | 背景误差 / 迹三项 | 背景误差 / 迹四差项 |
|---:|---:|---:|
| 1/10 | 0.01675 | 0.0001923 |
| 1/20 | 0.002258 | $1.43\,10^{-7}$ |
| 1/40 | $5.78\,10^{-5}$ | $1.12\,10^{-13}$ |
| 1/60 | $1.71\,10^{-6}$ | $1.02\,10^{-19}$ |

这些是解析背景的积分与级数对照，没有独立求出模曲面的全部本征值，也没有把后续轨道算入误差表。

- [Carlip，环面 York 时间与算子排序](https://arxiv.org/abs/gr-qc/9209011)。
- [Le Masson，Selberg 迹公式讲义 §4.3](https://perso.u-cergy.fr/~elemasson/qchyp.pdf#page=32)。
- [Dunne，双曲热核的 Borel 求和](https://arxiv.org/abs/2109.03897)。
- [Soundararajan–Young，素测地线定理](https://arxiv.org/abs/1011.5486)。

本文是上述方法在指定约化引力模型内的应用，未主张 Selberg 公式或 Borel 结构的首创性。
