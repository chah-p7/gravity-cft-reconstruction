# 四维平坦映射环的纯引力一圈相对行列式

[经典解与标记迹](Einstein_Mapping_Tori_zh.md) · [复算](check_einstein_one_loop.py)

前篇比较了相同局部几何在两种半转缝合下的有限角色。这里去掉探针，只比较 Einstein–Hilbert 作用量的高斯涨落。结果对任意正长宽比成立。计算范围是固定背景的一圈删零模模长，不含零模积分、等距群体积、共形方向的相位及高圈相互作用。

## 1　精确公式

令空间为单位周期三环面，时间坐标每次粘合增加一，取平坦度规 $L^2d\mathbf x^2+T^2dt^2$，$\rho=T/L>0$。取
$$
A_1=\operatorname{diag}(-1,-1,1),\qquad
A_2=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix},
\qquad (x,t)\sim(A_ix,t+1).
$$
令 $\Delta_{1,i},\Delta_{2,i}$ 分别为一形式与**全体**对称二张量上的正粗 Laplace 算子。比较
$$
Z'_i=\frac{\det'_\zeta\Delta_{1,i}}
{(\det'_\zeta\Delta_{2,i})^{1/2}} .
$$
撇表示去核，行列式用谱 zeta 正则化。结果为
$$
\boxed{\mathcal R(\rho)=\frac{Z'_1}{Z'_2}
=\prod_{n\ge1}\left(
\frac{\tanh(\sqrt2\,\pi\rho n)}{\tanh(\pi\rho n)}
\right)^2.}
$$
故对所有有限 $\rho>0$ 有 $1<\mathcal R(\rho)$。特别地，等边长时为 $1.00695437187673591445\ldots$。

## 2　为什么取这个行列式

令 $h$ 为度规变分，$h_{\rm tr}$ 为其迹，取 de Donder 函数 $F_\nu=\partial^\mu h_{\mu\nu}-\tfrac12\partial_\nu h_{\rm tr}$。代入 $\delta h_{\mu\nu}=\partial_\mu v_\nu+\partial_\nu v_\mu$ 得 $\delta F_\nu=\partial^2v_\nu$，故复鬼场给一个一形式行列式。平坦背景上，线性化 Einstein 张量为
$$
2G'_{\mu\nu}=\Delta(h_{\mu\nu}-\tfrac12g_{\mu\nu}h_{\rm tr})
+\partial_\mu F_\nu+\partial_\nu F_\mu-g_{\mu\nu}\partial^\alpha F_\alpha .
$$
与 $h$ 配对后，末三项分部积分给 $-2\|F\|^2$，由规范固定项抵消。四维迹反转在无迹块为 $+1$，在纯迹块为 $-1$。取 Hessian 的绝对值，实玻色变量给全对称张量行列式的负二分之一次幂。取相同的规范归一化。常数缩放对比值没有影响，因为两个相同类型算子具有相同热核局部系数和核维数，故 $\zeta(0)$ 相同。这里不声称规定了共形因子的物理积分轮廓。

## 3　缝合投影的计算

公共二重覆盖的时间周期为二。空间和时间动量分别为 $2\pi k/L,\pi l/T$，$k\in\mathbb Z^3,l\in\mathbb Z$。记 $B_i=\mathrm{diag}(A_i,1)$，覆盖变换 $\tau_i$ 的不变量投影为 $(1+\tau_i^*)/2$。热迹之差只保留插入 $\tau_i^*$ 的项，因为未插入部分的覆盖完全相同。空间动量轨道上只有 $A_i^Tk=k$ 才贡献迹，时间平移给 $(-1)^l$。

两个 $B_i$ 的谱均为 $1,1,-1,-1$，故向量特征标为零，对称二阶特征标为 $((\operatorname{tr}B_i)^2+\operatorname{tr}B_i^2)/2=2$。两个商上的一形式与对称二张量零模数均为 2 与 6，因此完整热迹相减和去核热迹相减一致。鬼场差为零。两个固定动量格依次为 $(0,0,n)$ 与 $(n,n,0)$，原始长度比为 $1:\sqrt2$。这就是实数上线性共轭仍可产生不同涨落的原因。

令 $u$ 为热时间，$a_n=2\pi n/L$，则对称张量热迹差为
$$
K(u)=2\sum_{n\ge1}\big(e^{-a_n^2u}-e^{-2a_n^2u}\big)
\sum_{l\in\mathbb Z}(-1)^l e^{-\pi^2l^2u/T^2}.
$$
其中 $n=0$ 的整列已相消。Poisson 求和把后一因子写成
$$
\frac T{\sqrt{\pi u}}\sum_{j\in\mathbb Z}
e^{-T^2(j+1/2)^2/u}.
$$
因此短时指数衰减，长时由原式也指数衰减。相对 Mellin 公式在零点求导给
$$
\log\mathcal R=\frac12\int_0^\infty K(u)\frac{du}{u}.
$$
这同时给出无需单独延拓两个发散积分的定义。Poisson 形式各项非负，可用 Tonelli。利用
$\int_0^\infty u^{-3/2}e^{-a^2u-b^2/u}du=\sqrt\pi e^{-2ab}/b$
（$a,b>0$），以 $r=|2j+1|$ 合并两项得
$$
\log\mathcal R=
4\sum_{n\ge1}\sum_{r\ge1,\ r\ {\rm odd}}
\frac{e^{-2\pi\rho nr}-e^{-2\pi\sqrt2\rho nr}}r .
$$
对奇数求和即得 §1。每项差为正，故这里的 $\mathcal R$ 大于一。

## 4　误差与反向检验

令 $q=e^{-2\pi\rho}$，截取前 $N$ 个空间动量的乘积为 $\mathcal R_N$。在双和中去掉负项，再对两个几何级数求和得
$$
0<\log\mathcal R-\log\mathcal R_N
\le\frac{4q^{N+1}}{(1-q)(1-q^2)} .
$$
等边长时截取八项的对数尾界小于 $1.11\times10^{-24}$。程序用十进制浮点核对乘积和先对空间动量求和后的奇绕数级数。尾界只控制截断，不控制浮点舍入。

此外每个因子随 $\rho$ 严格递减，因为 $x/\sinh x$ 在正半轴严格递减，而 $\partial_\rho\log\tanh(c\rho)=2c/\sinh(2c\rho)$。大长宽比时由级数趋一，小长宽比时每个固定平方因子趋二，对任意有限部分乘积取下界得整体发散。故该相对行列式在本背景族内唯一确定长宽比，但不能确定绝对尺度。
