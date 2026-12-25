# 不经过 BV 微分的四维 Einstein 缝合计算

[前篇](Einstein_Crystal_zh.md) · [几何相对迹](Quantum_Crystal_Geometric_Trace_zh.md) · [精确复算](check_einstein_mapping_tori.py)

取闭定向欧氏四维时空，$\Lambda=0$，只用 Einstein–Hilbert 作用量。固定三环面切口，允许任意 $A\in SL(3,\mathbb Z)$ 将两端粘成
$$
M_A=(T^3\times\mathbb R)/((x,t)\sim(Ax,t+1)).
$$
本文计算三个不同对象。第一是全部经典驻点的几何群胚，第二是带格标架的解叠的拓扑上同调，第三是对切口作有限系数探测的扭曲迹。第三项的标记不参与作用量。没有把其中任何一个当成重整化量子引力配分函数。

## 1　哪些缝合允许 Einstein 驻点

**定理。** $M_A$ 存在欧氏真空 Einstein 度规当且仅当 $A$ 有限阶。存在时所有解均平坦，不假定度规齐次或保持纤维化。

**证明。** 变分再取迹给 $\operatorname{Ric}=0$。投影到时间圈给非零一阶上同调类。取调和代表 $\alpha$，闭流形上的 Bochner 公式给
$$
0=\|\nabla\alpha\|^2+\int\operatorname{Ric}(\alpha^\sharp,\alpha^\sharp).
$$
所以 $\alpha$ 非零平行。沿其对偶场及正交分布局部作等距直积分解，三维因子亦 Ricci 平坦。三维曲率由 Ricci 张量决定，故全空间平坦。

紧平坦流形的基本群由 Bieberbach 第一定理知虚阿贝尔。这里 $\pi_1=\mathbb Z^3\rtimes_A\mathbb Z$。任一有限指数阿贝尔子群与 $\mathbb Z^3$ 交于满秩子格，且包含时间投影为某个 $r>0$ 的元素。共轭作用给 $A^r$ 在满秩子格上恒等，故 $A^r=1$。反向对有限循环群平均任意空间内积，再与 $dt^2$ 作直积，即得下降的平坦度规。

例：非平凡整剪切 $A=I+E_{12}$ 的幂为 $I+rE_{12}$，所以即使所有局部切片可取平坦度规，该粘法也没有闭欧氏真空解。此结论不排除离壳量子贡献。

## 2　用切口输运直接求解叠

设 $A$ 阶为 $r$，$B=\operatorname{diag}(A,1)$，$\Gamma_A$ 为由三维整数平移与 $(x,t)\mapsto(Ax,t+1)$ 生成的仿射群。设
$$
\mathcal P_B=\{G=G^T>0:B^TGB=G\}.
$$
这是非空凸锥。完整的度规解群胚在等距同构下由 $\mathcal P_B$ 及仿射正规化子 $N_{\rm Aff}(\Gamma_A)/\Gamma_A$ 的作用给出（定向版本取保向子群）。理由是每个紧平坦结构的展开映射把万有覆盖等距识别为欧氏空间，Bieberbach 第二定理把同构的结晶群仿射共轭回固定 $\Gamma_A$。两常度规之间的等距同构提升为仿射映射，恰落在正规化子中。若 $A$ 是非平凡半转，$B$ 的正负本征空间各二维，故 $\mathcal P_B\simeq\mathrm{Sym}^+_2\times\mathrm{Sym}^+_2$，维数六。

**保留切口标架。** 为直接读出离散对称，固定 $r$ 重平坦环面覆盖 $\widetilde M=\mathbb R^4/(\mathbb Z^3\oplus r\mathbb Z)$ 的一阶整数同调标架，并把对称箭头取为覆盖上与指定 deck 变换交换、在标架上为恒等的等距映射。这里记录提升本身。两常度规间的这类箭头线性部分必为恒等，故只有平移。若从任意带此拓扑标架的解开始，在覆盖上取标定周期的平行调和一形式积分作仿射坐标。在同调上已固定的 deck 作用在这些坐标中为 $B$ 加常平移。坐标变换诱导同调恒等，可将其提升写为 $x\mapsto x+f(x)$，$f$ 周期。将 deck 等变方程对原环面 Haar 测度平均，常平移与标准平移之差为 $(1-B)\bar f$（模格），故重选原点可恢复标准 deck 作用。

于是该带标架群胚为
$$
[\mathcal P_B/C_A],\qquad
C_A=\ker(A-I:T^3\to T^3)\times(\mathbb R/r\mathbb Z).
$$
平移在锥上作用平凡。采用拓扑群的同伦商，由锥可缩得其同伦型为 $BC_A$。这里的答案保留覆盖标架，不能替代未标架正规化子的商。

## 3　相同局部模型，不同整体上同调

比较
$$
A_1=\operatorname{diag}(-1,-1,1),\qquad
A_2=\begin{pmatrix}0&1&0\\1&0&0\\0&0&-1\end{pmatrix}.
$$
两者在实数上正交共轭。两种单位平坦背景的所有局部几何相同。把前篇经典 BV 函数计算拉到二重环面覆盖，场取 deck 不变部分。非零 Fourier 模的线性收缩可对 deck 群平均，零模为不变常张量，完整向量场仍在其上消失。故前篇逐阶证明给两者相同的形式函数模型，常度规六维、常鬼场二维及相应反场。这里比较的是忘掉大变换与整数标架后的形式模型，不声称两个整体场论等价。

然而 $A_i-I$ 的 Smith 因子分别为 $(2,2,0)$ 与 $(1,2,0)$。因此
$$
C_{A_1}\simeq T^2\times(\mathbb Z/2)^2,\qquad
C_{A_2}\simeq T^2\times\mathbb Z/2.
$$
标架解叠的整个模二上同调环为
$$
H^*(BC_{A_i};\mathbb F_2)=
\mathbb F_2[u_1,u_2,v_1,\ldots,v_{s_i}],\quad
|u_j|=2,\quad |v_j|=1,\quad (s_1,s_2)=(2,1).
$$
证明是 Smith 分解后用 $BS^1=\mathbb CP^\infty$ 与 $B(\mathbb Z/2)=\mathbb RP^\infty$ 及 Künneth 公式。模二系数用于探测离散结构。换成特征零的普通上同调后，这些有限群因子不再贡献正次类。

## 4　无须选覆盖标架也能检测差异

对切口放置平坦有限角色标记 $X_n=H^1(T^3;\mathbb Z/n)$，其自由向量空间上的输运是 $A^T$ 的置换（逆向约定给逆置换）。直接做带标记的自缝合，求相等标签的和，得到
$$
Z_n(A)=\operatorname{Tr}(\mathbb C[X_n]\xrightarrow{A^*}\mathbb C[X_n])
=\#\ker(A^T-I\bmod n)
=\prod_{j=1}^3\gcd(n,d_j),
$$
其中 $d_j$ 是 $A-I$ 的 Smith 因子，$\gcd(n,0)=n$。这是有限标签的普通迹，只依赖粘合的共轭类。若改用平坦 $\mathbb Z/n$ 丛的群胚基数也得到同一值：闭流形上有 $n Z_n(A)$ 个同构类，每个对象的自同构群阶数是 $n$。

特别地，$Z_2(A_1)=8$，$Z_2(A_2)=4$。直接从时空的基本群阿贝尔化也有
$$
H_1(M_{A_1};\mathbb Z)=\mathbb Z^2\oplus(\mathbb Z/2)^2,\qquad
H_1(M_{A_2};\mathbb Z)=\mathbb Z^2\oplus\mathbb Z/2 .
$$
所以这个差异与坐标标架无关。对任意素数 $p$，$\log_p Z_{p^k}-\log_p Z_{p^{k-1}}$ 等于可被 $p^k$ 整除的 Smith 因子个数（含零）。所有有限标记的迹因而恢复整个 Smith 数据，无须观测度规微扰。它们一般不恢复 $A$ 的完整整数共轭类。

**复算。** 在仓库根目录运行 `python -B research/check_einstein_mapping_tori.py`。程序检查两个实不变空间和 Smith 形，并直接枚举 $n=2,\dots,10$ 的固定角色。

**定位。** 几何输入是 Bochner 公式、Bieberbach 定理与已知的平坦度规模空间描述，参见 [Bettiol–Derdzinski–Piccione](https://arxiv.org/abs/1705.08431)。这里用它们比较两种量子晶体读出。这个例子超出了固定背景的无穷小 BV 函数复形，保留整体场叠和离散对称的 BV 理论同样可以记录这些数据。
