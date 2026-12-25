# 从半通量的一张热迹恢复全部通量响应

[∞ 范畴统一稿](Infinity_zh.md) · [平坦线与扭曲](Derived_BV_Diagonal_zh.md) · [NumPy 复算](check_marked_flux.py)

**问题。** 在圆周上做一次固定通量的实验，允许改变温度，却不能改变势。能否从无标记读数预测其他通量下带半圈平移标记的读数？下面给出一个可解的逆问题。它使用量子晶体的开放切口、绕数标记和扭曲取值，同时利用一维二阶 Schrödinger 方程特有的谱刚性。

## 1　结论与假设

圆周长度 $2\pi$，取 $\hbar^2/(2I)=1$。令 $V$ 为任意实光滑势，$V(x+\pi)=V(x)$。在周期函数上设
$$
H_\theta=(-i\partial_x+\theta/(2\pi))^2+V(x),
\quad Rf(x)=f(x+\pi),\qquad
Z_j(\beta,\theta)=\operatorname{Tr}(R^j e^{-\beta H_\theta}),\ j=0,1 .
$$
$\theta$ 是通量角，$\beta>0$。保持这个周期标架时 $R^2=1$。绕通量圈一周，两扇区交换，故 $Z_1$ 反周期，$Z_0$ 周期。

**定理。** 给定精确函数 $\beta\mapsto Z_0(\beta,\pi)$，就能唯一确定所有实 $\theta$ 的两扇区谱、$Z_0,Z_1$，以及按 §2 约定的全部绕数热迹系数。无需知道 $V$。半通量的每个能级严格二重简并，$Z_1(\beta,\pi)=0$。记基态能量为 $E_{\rm gs}$，有严格尖点
$$
E_{\rm gs}(\pi+\delta)=E_* -v|\delta|+O(\delta^2),\qquad v>0 .
$$
同一个 $v$ 决定标记读出的低温过渡
$$
\lim_{\beta\to\infty}
\frac{Z_1(\beta,\pi+s/\beta)}{Z_0(\beta,\pi+s/\beta)}
=-\tanh(vs).
$$
这里输入为全温度函数，包含绝对能量归一化。结论不包括势函数本身、任意局域插入或由有噪有限温度样本稳定求逆。

## 2　保留切口与绕数

把圆切开，在覆盖空间 $\mathbb R$ 取无通量热核 $K_\beta(x,y)$。对 $j=0,1$ 记
$$
A_{j,n}(\beta)=\int_0^{2\pi} K_\beta(x+j\pi,x+2\pi n)\,dx .
$$
它们分别是普通缝合和先平移半圈再缝合的分支。开放核的合成对公共端点积分。把实轴分成基本域后，中间升起点的整数平移逐项相加，因而整绕数的合成是卷积。两次半圈另产生一个整绕数。热核受自由热核乘 $e^{\beta\|V\|_\infty}$ 控制，故固定正时间下求和与积分可交换。保留整数标签直到闭合，最后用平坦角色取值，得到
$$
Z_j(\beta,\theta)=\sum_{n\in\mathbb Z}e^{i(n-j/2)\theta}A_{j,n}(\beta).
$$
证明是将周期波函数乘 $e^{i\theta x/(2\pi)}$ 改为准周期函数，按覆盖平移展开热核，再把输出端平移标记换回周期标架。对称性与半圈平移给 $A_{1,n}=A_{1,1-n}$，在 $\theta=\pi$ 逐对抵消。全部通量函数由 Fourier 反演给出 $A_{j,n}$，先乘 $e^{ij\theta/2}$ 即为周期函数。

到这里尚未使用任何谱逆定理。若只知道一张任意的绕数表在 $\pi$ 的取值，当然无法反演它。接下来的额外信息来自切开后传递方程的阶数。

## 3　半圈传递矩阵

令 $M(E)$ 为 $-u''+Vu=Eu$ 从 $0$ 到 $\pi$ 的 Cauchy 数据传递矩阵，$D(E)=\operatorname{tr}M(E)$。Wronskian 守恒给 $\det M=1$，重选切口只作共轭。周期标架中的 $R$ 本征值 $\sigma=\pm1$ 在准周期标架中给半圈乘子 $\rho=\sigma e^{i\theta/2}$。因此
$$
D(E)=2\sigma\cos(\theta/2).
$$
每个实根的扇区重数为 $\dim\ker(M(E)-\rho)$。当 $\rho\ne\pm1$ 两个乘子不同，重数为一。半通量时两个扇区恰是同一方程 $D(E)=0$，所以总重数恰好为二。

**零点简单。** 对任一零点，取 $\rho=i$ 的解 $u$。这个准周期边值问题自伴，故零点均实。由于两乘子不同，局部可以解析地取 $\rho(E)=e^{iq(E)}$ 和非零初值。将方程对 $E$ 求导，积分 Wronskian 恒等式并代入两端边值，得
$$
\int_0^\pi |u|^2 dx=2 q'(E)\,\operatorname{Im}(\bar u(0)u'(0)).
$$
右侧的流不为零，否则 $u,\bar u$ 线性相关，与乘子不同矛盾。因此 $D'=-2\sin(q)q'\ne0$。同一论证适用于所有非实单位乘子。实乘子 $\rho=\pm1$ 时若 $M=\rho I$，对行列式求导得 $D'=0$。反之若只有一维本征空间，取实解 $u$ 及初始 Wronskian 为一的补解，在此基中 $M$ 为对角元 $\rho$、右上角 $b\ne0$ 的三角矩阵。固定初值求导，积分给 $M'_{21}=-\rho\int_0^\pi u^2 dx$。由 $\det M=1$ 得 $D'=\rho bM'_{21}\ne0$。故只凭 $D,D'$ 即可判定所有端点重数。

## 4　从一张热迹重建判别式

把 $D$ 的零点递增列为 $\lambda_0,\lambda_1,\ldots$，则
$$
Z_0(\beta,\pi)=2\sum_{n\ge0}e^{-\beta\lambda_n}.
$$
依次对剩余热迹取 $-\lim_{\beta\to\infty}\beta^{-1}\log$，再减去对应双重项，唯一取回所有 $\lambda_n$。自由模型的零点为 $\mu_n=(n+1/2)^2$。对半圈乘子 $i$ 的问题用极小极大原理得 $|\lambda_n-\mu_n|\le B=\|V\|_\infty$。

**重构公式。**
$$
\boxed{D(E)=2\cos(\pi\sqrt E)\prod_{n=0}^{\infty}
\frac{\lambda_n-E}{\mu_n-E}.}
$$
所有表观极点按消去后的解析延拓取值。证明如下。用初值 $(1,0),(0,1)$，令 $k^2=E$，各解满足
$$
u(x)=u_{\rm free}(x)+\int_0^x\frac{\sin k(x-t)}{k}V(t)u(t)\,dt .
$$
迭代给整性。对 $|k|\ge1$ 提出 $e^{|\operatorname{Im}k|x}$ 后用 Gronwall，第一解和第二解分别为 $O(1),O(1/|k|)$ 乘该指数，微分第二解的积分式便得
$D(E)=2\cos(\pi k)+O(e^{\pi|\operatorname{Im}k|}/|k|)$。故整函数阶至多 $1/2$。由 Hadamard 分解，分别对 $D$ 和自由判别式在低于两谱的共同基点展开，二者之比等于上式乘积乘一个常数。乘积因极小极大界在避开极点的紧集正规收敛。取 $E=-r^2\to-\infty$，乘积对数为 $O(B\sum_n(\mu_n+r^2)^{-1})=O(B/r)$，而两个判别式的比也趋于一。常数遂为一。结合 §3 和 Fourier 反演即证重构。

**有限谱尾界。** 取 $E_*=\lambda_0$，用前 $N$ 对零点截断乘积得到 $D_N$。当 $\mu_N-E_*\ge2B$ 且 $\mu_N>E_*$ 时，
$$
\left|\log\frac{|D'(E_*)|}{|D_N'(E_*)|}\right|
\le 2B\sum_{n\ge N}(\mu_n-E_*)^{-1}.
$$
因为导数在该简单零点只差尾乘积，用 $|\log(1+x)|\le2|x|$ 即得。此界假定前 $N$ 个真能级精确已知，不能解释成有限温度数据的误差界。

## 5　物理预测与破缺实验

由于 $D$ 在远负能量处为正，首零点简单，故 $D'(E_*)<0$。令 $v=-1/D'(E_*)$。由隐函数定理，两支最低能量为
$$
E_\sigma(\pi+\delta)=E_*+\sigma v\delta+O(\delta^2).
$$
取较小者得严格尖点。若以 $-\partial_\theta E_{\rm gs}$ 定义无量纲持续电流，则左右极限分别为 $-v,+v$。由于其余谱有正间隙且极小极大界给一致可求和的高温固定时刻控制，令 $\delta=s/\beta$ 后，两支热权共同提出 $e^{-\beta E_*}$，余下分别趋于 $e^{-vs},e^{vs}$。其差除以和给出定理的双曲正切，收敛在有界 $s$ 上一致。

再加入实势 $\varepsilon W$，$W(x+\pi)=-W(x)$。令 $\psi_\pm$ 为半通量两扇区归一基态，$m=\langle\psi_-,W\psi_+\rangle$。两条最低能级间隙满足
$$
\Delta E=2\sqrt{v^2\delta^2+|m|^2\varepsilon^2}
+O((|\delta|+|\varepsilon|)^2).
$$
确实，孤立双重谱投影可由包围 $E_*$ 的预解式围道积分解析延拓，在其像上将投影后的原基正交归一。矩阵一阶项只需在原基压缩扰动，因为零阶为标量。通量导数保扇区，有对角元 $\pm v$。$W$ 交换扇区，只有非对角元。二阶余项由解析性控制，矩阵本征值的算子范数扰动界给出公式。只有 $m\ne0$ 才保证一阶开隙。这个插入依赖波函数，超出了 §4 的无标记重构结论。

## 6　非自由模型的两路复算

取 $V=3\cos(2x)+0.8\sin(4x)$，$W=\sin x$。运行安装 NumPy 的 Python 环境中的以下命令。

~~~sh
python -B research/check_marked_flux.py
~~~

程序保留 $-N\le n<N$ 的 Fourier 模，故半通量下 $n\mapsto-1-n$ 不越界。$N=32$ 时直接压缩通量导数得到
$E_*=-0.869986728055$，$v=0.049600501169$，$|m|=0.866588957449$。只把同一截断的半通量能级交给 §4 的乘积，得到

| 采用的双重能级数 | 由零点重建的斜率 |
|---:|---:|
| 4 | 0.0499084840 |
| 8 | 0.0496392551 |
| 12 | 0.0496120083 |
| 16 | 0.0496053597 |
| 20 | 0.0496029897 |

两种方法分别用本征向量和仅用本征值，复用了同一个 Fourier 离散化。六项检验另覆盖自由极限、标记抵消、尖点、低温过渡和破缺开隙。数值只作一致性检查。

## 7　来源与范围

- [Kikuchi–Tanizaki, Global inconsistency, ’t Hooft anomaly, and level crossing in quantum mechanics](https://arxiv.org/abs/1708.01962) 讨论拓扑角和能级交叉。
- [Hill’s spectral curves and the invariant measure of the periodic KdV equation](https://www.research.lancs.ac.uk/portal/services/downloadRegister/111132199/Hillconcentrationrevised.pdf) 提供 Hill 判别式和谱理论背景。

本文结合经典 Floquet 理论与带标记切口计算，不主张谱论公式的首创性。量子晶体在这里组织覆盖空间上的开放核、标记缝合与角色取值。具体热核由所选 Hamiltonian 提供，逆问题的刚性依赖一维二阶方程。未证明一般量子晶体只需一个闭振幅就能重构。
