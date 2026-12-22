# 万有迹的有限探针与手征重构

**导出完备化、连续对偶和有限真空矩阵元**  
研究稿 · 2026-12-22

## 摘要

给定一个量子场论，哪些有限数据足以恢复它的无穷维对象和局部运算？答案取决于探针放在映射的哪一端、保留哪些系数操作、采用哪种完备化。本文延续《万有迹的公理、切除与重构》的记号。凡称“恢复”，均明确说明所恢复的对象、态射和附加结构。

| 允许的数据 | 在什么条件下 | 能恢复什么 |
|---|---|---|
| 从完美对象映入 $W$ | 仿射，或由完美紧对象生成 | $W$ 及全部映射空间 |
| 从 $W$ 映向完美对象 | 同上 | 映射的比较目标为 $D^2W$，自反时全忠实 |
| 单个 Koszul 探针及其相干自作用 | 模理想的约化具有相应有限性 | 导出完备化 $\Lambda_I W$ 和相应的映射复形 |
| 原点探针加任意辅助复形 | 正则坐标原点，保留探针间所有导出态射 | 任意大小的对象的导出完备化 |
| 仿射上有限胞腔的对偶逆系统 | 保留整个 Pro 对象和基变换 | 任意导出叠上的准凝聚对象及已标记的运算 |
| 有限组有序真空矩阵元 | 正能量、有限强生成、简单手征代数 | 带生成元标记的顶点代数，包括全部正规项和零向量关系 |

全文的两个具体结论是定理 2 的映射复形公式和定理 4 的手征重构界。后一结论只使用有限个标量，前一结论的“单个探针”携带无限阶相容信息。基本工具包括丰富 Yoneda、Koszul 完备化与 Borcherds 恒等式。以下给出推导，不作首创性主张。

## 1　先判定信息丢在何处

取特征零域 $k$，用上链分次 $C[a]^i=C^{i+a}$。除专门注明外，$B$ 是交换 $k$ 代数，$\mathcal Q_B=\operatorname{Mod}_B$ 是模复形的稳定无穷范畴。张量积、Hom、自然变换和极限一律导出。$\operatorname{RNat}$ 指 $k$ 线性丰富的同伦相干自然变换复形。范畴较大时在更大的宇宙中计算。以下识别映射复形的等价也识别相应的映射空间。

例如，在仿射背景上可令 $W$ 是保留背景的联合插入对象，或者 $W=\int_M A$。原来推到点的万有迹余表示

$$
V\longmapsto \operatorname{RHom}_B(W,B\otimes_k V).
$$

下面先在背景内部改变测试对象。只给 $V$ 的自然性、给所有 $B$ 线性目标间的自然性、再保留局部插入运算，这三种数据的内容不同。

### 定理 1　完美目标的精确障碍

令 $D W=\underline{\operatorname{Hom}}_B(W,B)$，在 $\operatorname{Perf}(B)$ 上定义

$$
h_W(P)=\operatorname{RHom}_B(P,W),\qquad
t_W(P)=\operatorname{RHom}_B(W,P).
$$

第一个函子反变于 $P$，第二个函子协变于 $P$。则

$$
\begin{aligned}
\operatorname{RNat}(h_U,h_W)&\simeq\operatorname{RHom}_B(U,W),\\
\operatorname{RNat}(t_W,t_U)&\simeq\operatorname{RHom}_B(U,D^2W).
\end{aligned}
$$

在第二式中，真实态射与相容取值变换之间的比较，恰由 $\eta_W:W\to D^2W$ 诱导。故在包含 $B$ 的稳定满子范畴上，完美目标给出全忠实重构的充要条件是每个对象都导出自反。

**证明。** $B$ 紧生成 $\mathcal Q_B$，紧对象即完美对象 [1,2]。将 $U$ 写成完美对象 $U_i$ 的过滤余极限，便有 $h_U\simeq\operatorname{colim}_i h_{U_i}$。先用丰富 Yoneda，再取极限，得到第一式。由 $P$ 的对偶性

$$
t_W(P)\simeq\operatorname{RHom}_B(P^\vee,DW).
$$

故第二式左边等于 $\operatorname{RHom}_B(DW,DU)$，由张量与内 Hom 的伴随得到第二式右边。比较的公式由评价映射直接得到。必要性取 $U=B$ 并检验所有次数，充分性由公式立得。证毕。

于是比较的纤维为 $\operatorname{RHom}_B(U,\operatorname{fib}\eta_W)$。不能对任意 $W$ 把 $D^2$ 当成幂等完备化。对普通向量空间，有限维目标的余稠密单子给出双对偶，这与 Leinster 的定理 7.5 一致 [3]。

**三个检验。**

* 取 $B=k$，$W=\bigoplus_{j\ge1}k$，$U=k$。此时 $DW=k^{\mathbb N}$。在常用的选择公理下，选取一个线性泛函，令其在有限支撑序列上为零，在全一序列上为一。它给出相干变换 $t_W\to t_k$，却不来自任何 $k\to W$。这些探针可以判零，仍然不全。
* 取 $B=k[e]/(e^2)$，$W=B/(e)$。反复乘 $e$ 给出无限自由消解。对偶后只有零次的 $(e)$ 留下，且评价将 $1$ 送到把生成元映至 $e$ 的非零映射。故 $W\simeq D^2W$。但张量 $k$ 后每个消解次数都有同调，所以 $W$ 不完美。自反性弱于可对偶性。
* 取 $B=k[x_1,x_2,\ldots]$，$Z=B/(x_1,x_2,\ldots)$。对 $Z_n=B/(x_1,\ldots,x_n)$，有 $DZ_n\simeq Z_n[-n]$。忘到 $k$ 后相邻过渡映射因分次不同而零伦，所以 $DZ=\lim_n DZ_n=0$。同一证明逐层张量任意 $k$ 复形 $V$，仍有 $\operatorname{RHom}_B(Z,B\otimes_k V)=0$。这里先对每个完美 $Z_n$ 运用对偶，再取极限。因而即使保留旧目标上的全部同伦，也无法探测非零的 $Z$。

**关于任意导出叠。** 若 $\operatorname{QCoh}(X)=\operatorname{Ind}(\operatorname{Perf}(X))$ 且完美对象紧，证明逐字适用，必要性需对所有完美 $U$ 检验。一般导出叠在第 4 节作逐仿射处理。

## 2　单个局部探针究竟看到了多远

取有限生成理想 $I=(x_1,\ldots,x_d)$。记

$$
K_n=\bigotimes_{i=1}^d \operatorname{cofib}(B\xrightarrow{x_i^n}B),
\qquad K=K_1,\qquad
\Lambda_I W=\lim_n(W\otimes_B K_n).
$$

每个二项复形放在次数 $-1,0$，从 $n+1$ 到 $n$ 的过渡在这两个位置分别乘 $x_i$ 和乘 $1$。这是 Koszul 形式的导出完备化 [4]。对一般环不能直接以普通商替换 Koszul 复形。令 $\mathcal C=\operatorname{thick}_B(K)$ 为由 $K$ 经有限余极限、双向移位和取收缩生成的稳定幂等完备满子范畴。置

$$
F_W(P)=\operatorname{RHom}_B(W,P),\qquad P\in\mathcal C.
$$

### 定理 2　有限探针与导出完备化

若 $W\otimes_B K\in\mathcal C$，则对任意 $Y$ 有自然等价

$$
\boxed{\operatorname{RNat}(F_W,F_Y)
\simeq\operatorname{RHom}_B(Y,\Lambda_I W).}
$$

由真实态射 $Y\to W$ 产生的变换对应复合 $Y\to W\to\Lambda_I W$。在上述有限性条件下，取值对导出完备对象给出全忠实的反变函子。

**证明第一步，确定有限阶段。** 写 $W_n=W\otimes_BK_n$。单变量 $x^n=x\cdot x^{n-1}$ 的余纤维三角给出由 $K(x)$ 的有限扩张得到 $K(x^n)$ 的构造。多个变量逐一张量这些三角，故 $K_n\in\operatorname{thick}(K)$ 且 $W_n\in\operatorname{thick}(W\otimes_B K)\subseteq\mathcal C$。

**第二步，把相容取值写成可表函子的余极限。** 对 $P\in\mathcal C$，每个 $x_i$ 的作用同伦幂零。它在 $K$ 上由 Koszul 同伦杀掉，幂零性在收缩和三角中保持。具体地，一个三角的两端分别由 $x_i^a,x_i^b$ 杀掉，则中间项上的 $x_i^b$ 可经第一项分解，故 $x_i^{a+b}$ 为零。

单变量时有纤维序列

$$
\operatorname{RHom}_B(W\otimes_B K(x^n),P)
\longrightarrow \operatorname{RHom}_B(W,P)
\xrightarrow{x^n}\operatorname{RHom}_B(W,P).
$$

随 $n$ 递增，中项的箭头为恒等，末项乘 $x$。末项的过滤余极限为零。逐变量重复，利用对角 $\mathbb N\to\mathbb N^d$ 同尾，得到

$$
F_W\simeq\operatorname{colim}_n F_{W_n}.
$$

**第三步，计算变换。** 各 $W_n$ 都是测试范畴中的对象，由协变 Yoneda

$$
\operatorname{RNat}(F_W,F_Y)
\simeq\lim_n F_Y(W_n)
\simeq\operatorname{RHom}_B(Y,\lim_n W_n).
$$

跟踪 $W\to W_n$ 即得比较映射。证毕。

为什么称为“单个探针”？令 $E=\operatorname{RHom}_B(K,K)$，乘法为复合。$F_W(K)$ 是经后合成得到的左 $E$ 模。精确函子在 $\operatorname{thick}(K)$ 的值及变换由生成元及其全部自作用决定。具体地，$\operatorname{RHom}_B(K,-)$ 在 $K$ 上给出自由右 $E$ 模。由两变量有限三角和收缩，得到 $\mathcal C\simeq\operatorname{Perf}(E^{op})$，这里用左模记号。逆向重建 $F_W(P)$ 的公式为

$$
\operatorname{RHom}_B(K,P)\otimes_E F_W(K)
\xrightarrow{\ \sim\ }F_W(P).
$$

该映射来自复合，在 $K$ 上为等价，再作有限扩张即得。故定理的左边也可写成两个左 $E$ 模之间的导出 Hom。只记录 $\operatorname{Ext}$ 群的维数会丢掉这里的结构。

### 2.1 为什么只能看到完备化

令 $\Gamma_x=\operatorname{fib}(B\to B[1/x])$。由二项复形取对偶再取过滤余极限，

$$
\Gamma_x\simeq\operatorname{colim}_n K(x^n)^\vee,
\qquad
\Lambda_I W\simeq
\underline{\operatorname{Hom}}_B
\left(\bigotimes_i\Gamma_{x_i},W\right).
$$

局部化后 $\Gamma_x$ 消失，故 $\Gamma_x\otimes_B\Gamma_x\simeq\Gamma_x$。这证明 $\Lambda_I$ 幂等。单变量 $W\to\Lambda_{(x)}W$ 的纤维为 $\underline{\operatorname{Hom}}_B(B[1/x],W)$，其上 $x$ 可逆。该纤维映向任何 $x$ 同伦幂零的目标都为零，且张量 $K(x)$ 后消失。逐变量应用得到

$$
F_{\Lambda_I W}\simeq F_W,\qquad
K\otimes_B\Lambda_I W\simeq K\otimes_B W .
$$

这两个识别不需要 $W$ 的有限性。定理 2 需要有限性来证明反向的全忠实。若 $B=k[x_1,x_2,\ldots]$，取 $I=(x_1)$，第 1 节的 $Z$ 是导出 $I$ 完备的，但所有完美目标取值仍然为零。此时 $Z\otimes K\simeq Z\oplus Z[1]$，不属于 $\operatorname{thick}(K)$。可见只假设完备仍不够。

### 2.2 对原万有迹保留任意辅助系数

设 $B$ 在原点以一组有限正则序列定义出商 $K\simeq k$，例如多项式环或形式幂级数环在坐标原点。考虑由 $k\otimes_k V$ 经 $B\to k$ 看成 $B$ 模所组成的**满子范畴** $\mathcal J$，$V$ 取任意 $k$ 复形。须保留这些对象之间全部导出 $B$ 线性操作。

在 $\mathcal J$ 上定义 $F_W^{\rm aux}$，则对任意大小的 $W,Y$ 都有

$$
\boxed{\operatorname{RNat}(F_W^{\rm aux},F_Y^{\rm aux})
\simeq\operatorname{RHom}_B(Y,\Lambda_I W).}
$$

事实上，$W\otimes_B K$ 自身属于 $\mathcal J$，故每个 $W_n\in\operatorname{thick}(\mathcal J)$。定理 2 的第二步仍适用。第三步对 $\mathcal J$ 的对象用 Yoneda，随后在第一变量中利用比较两侧的正合性推广到 $\operatorname{thick}(\mathcal J)$。这给出所需等价。

它与原有 Pro 迹直接相接。令 $p:\operatorname{Spec}B\to *$。由于 $K$ 完美，

$$
\begin{aligned}
\operatorname{RHom}_B(W,K\otimes_k V)
&\simeq
\operatorname{RHom}_B(W\otimes_B K^\vee,B\otimes_k V)\\
&\simeq\operatorname{RHom}_k(W\otimes_B k,V).
\end{aligned}
$$

最后一式用 $K\simeq k$ 和扩张标量伴随。因而可沿用原有迹 $p_!^{\rm pro}(W\otimes_B K^\vee)$ 的取值，只需补入全部系数操作。若仅保留 $V$ 的 $k$ 线性自然性，所得对象只是 $W\otimes_B k$。这个大测试族允许无穷维辅助复形，不能把它计作有限个标量。

## 3　一个确实由高阶相容性补回的变量

取 $B=k[t]$ 或 $R=k[[t]]$，$K=k$。本节用 $B$ 同时指这两种基。用自由二项复形

$$
P=(Bv\xrightarrow{t}B\cdot1),\qquad |v|=-1
$$

表示 $k$。收缩 $\epsilon(v)=1,\epsilon(1)=0$ 定义准同构

$$
E=\Lambda_k(\epsilon)\longrightarrow
\operatorname{End}_B(P),\qquad |\epsilon|=1.
$$

将其再后合成 $P\to k$，得到到 $\operatorname{Hom}_B(P,k)$ 的底层复形同构，故原映射为准同构。这里 $F_B(K)$ 由左 $E$ 模 $P$ 表示，$k\to P$ 取常数是 $E$ 线性准同构。乘 $t$ 在底层 $k$ 复形的同调上显然为零。

取左 $E$ 模 $k$ 的半自由消解

$$
Q=\bigoplus_{j\ge0} E e_j,\qquad
|e_j|=0,\quad de_0=0,\quad de_j=\epsilon e_{j-1}\quad(j>0).
$$

高于零的各 $\epsilon e_j$ 都是边界，零次核由 $e_0$ 生成。因此

$$
\operatorname{RHom}_E(k,k)\simeq
\operatorname{Hom}_E(Q,k)=\prod_{j\ge0} k
$$

集中在零次。设 $S(e_0)=0$，$S(e_j)=e_{j-1}$。这是链映射，每个向量上足够高次的 $S$ 都为零。故每个级数 $\sum a_j S^j$ 都给出链映射，接增广后恰得到坐标 $(a_j)_j$。复合对应幂级数乘法。

**核对参数本身。** 令 $\alpha_i:Q\to P$ 把 $e_i$ 送到 $1$，其余送到零。令 $h$ 为次数 $-1$ 的分次 $E$ 线性映射，$h(e_0)=v$，其余为零。直接计算

$$
d_{\operatorname{Hom}}h=t\alpha_0-\alpha_1.
$$

其中负号来自 $h(\epsilon e_0)=-\epsilon v$。故乘 $t$ 恰好对应移位 $S$，从而

$$
\boxed{
\operatorname{REnd}_{E}(F_B(K))\simeq k[[t]],
\qquad [t]\longleftrightarrow S\ne0 .
}
$$

在形式幂级数基上，乘任意 $f(t)$ 对应 $f(S)$。可对每个 $n$ 先减去 $f$ 的前 $n$ 项，余项属于 $t^nB$，其像必在 $S^n k[[S]]$ 中，再用分离性。这里的环同构用到了单变量交换性。与导出双中心化的一般理论可对照 [5]。

于是 $k[t]\to k[[t]]$ 在这些探针上给出等价，尽管左边缺少无限幂级数。同伦相干性保留了形式参数，选定完备对象才允许把恢复结果等同于原对象。另一方面 $k((t))$ 在所有这些原点测试上都消失，因为 $t$ 在其上可逆。

**形式 BV 的含义。** 令 $t=\hbar$。若联合插入复形逐个 $\hbar$ 导出完备且模 $\hbar$ 后为完美 $k$ 复形，则模 $\hbar$ 的派生探针连同上述 $E$ 模结构，逐个恢复插入及其映射。取值函子的全忠实性传给任意固定指标形状的相干图。要比较多输入运算，应把源端的完成张量积也纳入图中，并标记它与各输入的识别。单个复形的恢复没有给出 BV 括号、主方程解或量子测度。若约化无限维，可用第 2.2 节的大测试族。

## 4　无需局部完备假设的另一条路线

在第 2 节中，选择原点限定了可见的几何区域。若要探测任意 $W$，可以改变所记录的有限数据。这里的“有限”指每个阶段是完美模，阶段数可以无限。完美 $B$ 模未必是有限维 $k$ 向量空间。

### 定理 3　逐仿射的连续对偶

对导出仿射 $U=\operatorname{Spec}B$，写 $W\simeq\operatorname{colim}_i P_i$ 为完美复形的过滤余极限。定义

$$
D_B^c W=\{P_i^\vee\}_{i^{op}}
\in\operatorname{Pro}(\operatorname{Perf}(B)).
$$

可规范地用所有 $P\to W$ 的完美对象切片作指标。这个构造给出反等价

$$
\boxed{\mathcal Q_B^{op}\simeq
\operatorname{Pro}(\operatorname{Perf}(B)).}
$$

**证明。** 完美模上的对偶是反等价。$\mathcal Q_B$ 是完美模的 Ind 完备化，取相反范畴即得结论 [1,2,6]。若 $U'=\operatorname{colim}_j Q_j$ 为另一个模，直接检验可见

$$
\operatorname{Map}_{\rm Pro}(D_B^c W,D_B^c U')
\simeq\lim_j\operatorname{colim}_i
\operatorname{Map}_B(Q_j,P_i)
\simeq\operatorname{Map}_B(U',W).
$$

第二步用 $Q_j$ 紧。此等价是把有限对偶延拓为将过滤余极限送到 Pro 极限的函子的唯一延拓，唯一性包含高阶同伦。证毕。

**不要提前取普通逆极限。** 实现这个 Pro 对象恰得 $\lim_i P_i^\vee=DW$。在第 1 节的无限变量例子中，

$$
D_B^c Z=\{Z_n[-n]\}_n,\qquad
\lim_n Z_n[-n]=0,\qquad
\operatorname{RHom}_{\rm Pro}(D_B^c Z,B)\simeq Z
$$

最后一式忘到 $k$ 复形理解。有限阶段之间的箭头在 $B$ 模中保留了非平凡的扩张信息。在每一层只看底层 $k$ 线性复形会丢失这种信息。这个修复要求保留有限阶段，无法从已消失的外部数值反演。

**更直接的检验。** 对 $k$ 上的可数直和，第 1 节的非几何泛函在 $\operatorname{Pro}(\operatorname{Perf}(k))$ 中不存在。从 $\{k^n\}_n$ 向 $k$ 的映射必须在某个有限阶段表示。因此它只用有限多个坐标。这里的“连续”是 Pro 映射给出的，未预设希尔伯特空间拓扑。

### 4.1 张量、基变换和缝合

令 $\widehat\otimes_B$ 为逐对指标计算的完成张量积。由于张量分别保余极限且完美模的对偶与张量相容，

$$
D_B^c(W\otimes_B U')\simeq D_B^c W\widehat\otimes_B D_B^c U'.
$$

任意导出基变换 $B\to B'$ 保完美模及其对偶，故有

$$
\operatorname{Pro}(B'\otimes_B-)\,D_B^c W
\simeq D_{B'}^c(B'\otimes_B W).
$$

对任意导出叠 $X$，取仿射探针并用拉回方向组织极限，得到

$$
\operatorname{QCoh}(X)^{op}
\simeq\lim_{U=\operatorname{Spec}B\to X}
\operatorname{Pro}(\operatorname{Perf}(B)).
$$

这里使用 $\operatorname{QCoh}$ 的逐仿射定义和取相反范畴保极限。右侧不能无条件换成 $\operatorname{Pro}(\operatorname{Perf}(X))$。

设联合插入给出的内部迹满足缝合 $W(M)\simeq |W_\bullet|$。则

$$
D_B^c W(M)\simeq
\operatorname{Tot}_{[q]\in\Delta}D_B^c W_q.
$$

例如 $W_q=E_-\otimes_B A^{\otimes_B q}\otimes_B E_+$ 时，右侧逐层为对应对偶的完成张量积，面与退化全部反向。反等价把所有余极限变成极限，故此处无需交换普通逆极限和几何实现。若所有联合盘系值都完美，且 $W(M)=\operatorname{colim}_{D\hookrightarrow M}A(D)$，就能直接在 Pro 范畴中取这些盘系对偶的极限，无须假设全局值完美。

这条路线适用于一般背景。以下转向一个更严格的问题，即仅给有限个标量，能否恢复整个无限维算符代数。

## 5　手征理论的有限重构界

本节取复数域上的普通玻色顶点算子代数 $V$，满足

* $V=\bigoplus_{n\ge0}V_n$，$V_0=\mathbb C\mathbf1$，$L_0$ 的本征值是所标权重。
* 已给有限个带标记的齐次强生成元 $S$，$1\le h_s=\operatorname{wt}(s)\le H$。强生成指下文的负模字张成 $V$。生成元可以有关系。
* 为了恢复带标记的共形结构，要求共形向量在 $S$ 中或已指定其负模字表达式。若只指定 $S$，结论为带权重分次的顶点代数同构。

全篇用 $Y(s,z)=\sum_{m\in\mathbb Z}s_{(m)}z^{-m-1}$，故一个模式改变的权重为 $\Delta(s,m)=h_s-m-1$。用 $\pi_0$ 表示向真空系数的投影，$\pi_0(\mathbf1)=1$。真空系数可以理解为带有指定径向顺序的形式相关函数的 Laurent 系数。本节只谈形式系数。

### 5.1 究竟测量哪些数

对每个 $n\ge0$ 建立两个有限的、事先知道的字集合。

* $R_n$ 由 $r=s^1_{(-a_1)}\cdots s^q_{(-a_q)}$ 组成，其中 $a_i\ge1$，$\sum_i(h_{s^i}+a_i-1)=n$。它们从真空逐步升至权重 $n$。
* $L_n^\downarrow$ 由 $\ell=s^1_{(h_{s^1}+d_1-1)}\cdots s^p_{(h_{s^p}+d_p-1)}$ 组成，其中 $d_i\ge1$，$\sum_i d_i=n$。它们从权重 $n$ 逐步降回真空。这里的 $L_n^\downarrow$ 是一个集合，与 Virasoro 模式 $L_n$ 分开记。

零权只取空字。字长均不超过 $n$。要求的数据为

$$
\begin{aligned}
M_n(\ell,r)&=\pi_0(\ell r\mathbf1),&
0\le n&\le N=2H-1,\\
b_{s,t,j}(\ell)&=\pi_0(\ell\,s_{(j)}t),&
n&=h_s+h_t-j-1\ge0,\quad j\ge0.
\end{aligned}
$$

这里 $s,t\in S$，第二式取 $\ell\in L_n^\downarrow$，$t=t_{(-1)}\mathbf1$。所有中间态的权重都在 $[0,N]$。每个标量至多需要 $\max(2N,N+2)$ 次生成场插入。这个上界没有作最优化。$M_n$ 一般是长方矩阵，无需给内积，也无需幺正性。$b$ 只是一列标量，未预先给出任何 OPE 向量的坐标。

### 定理 4　有限真空矩阵元决定简单手征代数

满足上述条件且简单的两个顶点算子代数，若生成元标记与权重一致，且 $M_n,b_{s,t,j}$ 全部相同，则有唯一保持标记的分次顶点代数同构。若共形向量也已标记，同构保持共形结构。一般情形中，这组数据唯一决定最大真分次理想的商。

本定理是对已存在理论的条件性重构。没有声称任意一表标量都满足顶点代数的 Jacobi 恒等式。

### 5.2 证明

**步骤一　两条恒等式与递归的终止。** 用 [7, 定理 2.6] 中的 Borcherds 恒等式

$$
[s_{(m)},t_{(p)}]=
\sum_{j\ge0}\binom mj(s_{(j)}t)_{(m+p-j)},
$$

$$
(a_{(r)}b)_{(q)}v=
\sum_{i\ge0}(-1)^i\binom ri
\left(a_{(r-i)}b_{(q+i)}v
-(-1)^r b_{(q+r-i)}a_{(i)}v\right).
$$

即使 $m,r<0$，在任一固定齐次输入上也为有限和。第一式中 $s_{(j)}t=0$ 当 $j>h_s+h_t-1$。第二式两项分别在 $i>\operatorname{wt}(b)+\operatorname{wt}(v)-q-1$ 及 $i>\operatorname{wt}(a)+\operatorname{wt}(v)-1$ 时消失。真空的模式只有 $\mathbf1_{(-1)}$ 非零。

赋予一个生成元模式字复杂度 $c=\sum h_s$，忽略模数。将 $s_{(j)}t$ 用强生成性写成齐次负模字的线性组合。每个字中生成元权重之和至多为 $h_s+h_t-j-1<h_s+h_t$。用第二式将复合态的一个模式展开为生成元模式字，不增加这个权重和，因为每次只把一个复合态拆开。于是每次相邻换序，交换子项都严格降低复杂度。未取交换子的换序项按目标顺序减少一次逆序。对任何一种按两类模式的排序，依次归纳复杂度和逆序数就会终止。

此时只用到这些表达式的存在，尚未假设已知它们的系数。

**步骤二　降权探针检测到了哪些态。** 定义

$$
J=\{v\in V\mid \pi_0(Qv)=0
\text{ for every generator mode word }Q\}.
$$

空字也允许。每个模式有确定权重差，故 $J$ 分次。它在所有生成元模式下稳定。由迭代公式和强生成性，$J$ 在每个态的全部模式下稳定，尤其在平移 $L_{-1}$ 下稳定。由斜对称性它是顶点代数理想。真空不在 $J$ 中。每个真分次理想的零权部分都为零，故都包含于 $J$。因此 $J$ 正是最大真分次理想。

给定 $v\in V_n$，对任意 $Q$ 把所有 $\Delta\ge0$ 的模式换到左边，所有 $\Delta<0$ 的模式换到右边。步骤一保证排序可行。只要排序后左端仍有一个非降权模式，其真空投影就为零。正增量无法落到零权。零增量只可能作用在真空上，且此时模数 $h_s-1\ge0$，会杀掉真空。剩余项全由严格降权模式构成，总降幅必须是 $n$。所以

$$
J\cap V_n=\bigcap_{\ell\in L_n^\downarrow}
\ker(\pi_0\ell|_{V_n}).
$$

令 $\mathbb C[R_n]$ 为这些形式负模字上的自由向量空间，由强生成性得到

$$
\boxed{\mathbb C[R_n]/\ker M_n\simeq(V/J)_n.}
$$

这个等式适用于每个 $n$，其中高权重的矩阵稍后递归计算。在简单情形，$J=0$。

**步骤三　用有限表求出生成元的奇异 OPE。** 先在简单情形工作。对每对 $s,t\in S$ 和 $j\ge0$，令 $n=h_s+h_t-j-1$。若 $n<0$ 则该乘积为零。否则解线性方程

$$
M_n x=b_{s,t,j}.
$$

强生成性保证有解，两个解的差恰好属于负模字的关系空间。故任取一解便有

$$
s_{(j)}t=\sum_{r\in R_n}x_r\,r\mathbf1 .
$$

两套理论可以选择完全相同的字表达式。所需权重至多为 $2H-1$，原因是奇异项至少降低一单位的生成元总权重。

**步骤四　计算全部高权重和正规项。** 对任意真空模式字，将模数 $m\ge0$ 的模式换到最右侧。换序项最终因真空公理消失，交换子项由步骤三给出的表达式和步骤一计算，复杂度严格下降。只剩负模时，非空负模字的权重严格为正，其真空系数为零。空字的值为一。这就确定了任意模式字的真空系数，因而确定全部 $M_n$。

用步骤二的商空间恢复每个权重。给定生成元模式 $s_{(m)}$ 和负模字 $r$，令 $n$ 为输出权重。对非负 $n$ 计算向量 $(\pi_0(\ell s_{(m)}r\mathbf1))_\ell$，再以 $M_n$ 解出模关系的坐标。由此恢复全部生成元模式。迭代公式随即恢复所有态的顶点算符，负模对应的正规项也包括在内。所有计算都发生在已存在的理论中，任意选择的解均代表同一态。保持标记的同构必须在所有负模字上与上述识别一致，故唯一。

一般情形中先除以 $J$。投影到真空的全部系数均不改变，生成元的像仍强生成。允许某个标签的像为零，并保留其原有形式权重。对商应用以上证明。证毕。

**与万有迹的关系。** 若插入图包含这些带顺序的模式组合，而且给定了归一化真空 Ward 取值，则上面的有限表可由这族取值读出。这里使用了有标记的插入和选定的真空投影。无插入的配分函数、无标记的同调对象，或每个权重的维数都没有直接提供这张表。定理 4 是普通顶点代数的标记同构结论，没有将其提升为任意导出手征代数的映射空间等价。

## 6　可以只使用内积吗

若有归一化非退化不变双线性型，且生成元是准初级态 $L_1s=0$，还可只给负模字之间的双线性型矩阵。以下用双线性型转置，不作复共轭。对 $h=h_s$，

$$
s_{(m)}^\dagger=(-1)^h s_{(2h-2-m)},\qquad
L_j^\dagger=L_{-j}
$$

由不变性得到 [8, 式 (78)–(80)]。$L_0$ 自转置保证不同权重正交。因此负模字 Gram 矩阵的根正是关系。

**推论　权重至多 $2H$ 的标记负模字 Gram 矩阵足够。** 取同权重的负模字态 $w$ 与 $s_{(j)}t$。当 $0\le j\le2h-2$ 时，

$$
(w,s_{(j)}t)=
\frac{(2h-2-j)!}{(2h-1)!}
(L_{-1}^{j+1}w,s_{(-1)}t).
$$

这是由 $[L_1,s_{(m)}]=(2h-2-m)s_{(m+1)}$ 和 $L_1t=0$ 反复应用得到的。平移在字上的作用由 $[L_{-1},a_{(-n)}]=n a_{(-n-1)}$ 给出。右侧的共同权重为 $h_s+h_t\le2H$。当 $j\ge2h-1$ 时，

$$
(w,s_{(j)}t)=(-1)^h(s_{(2h-2-j)}w,t),
$$

右边是负模字在权重 $h_t$ 的 Gram 项。于是可用 Gram 矩阵代替步骤三的线性方程来求奇异 OPE。非退化性和正能量保证简单性，也可由任意真分次理想均与全部负模字正交直接看出。后续沿用定理 4。

**为何不能一律把 Gram 截到 $2H-1$。** 考虑两套简单 Virasoro 张量积

$$
L(1,0)\otimes L(3,0),\qquad L(2,0)\otimes L(2,0).
$$

这些中心荷的简单真空理论存在 [8, §3.2、例 5.6]。记各自的两个应力张量为 $\omega_1,\omega_2$，取带标签的强生成元

$$
T=\omega_1+\omega_2,\qquad
s=\frac{c_2\omega_1-c_1\omega_2}{\sqrt{c_1c_2}}.
$$

两个理论都有 $H=2$，权重一为空，权重二的字 Gram 为 $2I_2$，权重三为 $8I_2$，真空范数为一。因为两个因子的应力张量相互无奇异 OPE，

$$
s_{(1)}s=2T+
\frac{2(c_2-c_1)}{\sqrt{c_1c_2}}s.
$$

故混合测量 $(s,s_{(1)}s)$ 分别为 $8/\sqrt3$ 和零。权重四的纯 Gram 项 $(L_{-1}^2s,s_{(-1)}s)$ 分别为 $16\sqrt3$ 和零。即使忘记生成元标签，权重二乘法 $a\circ b=\frac12 a_{(1)}b$ 的两个本原幂等元的范数平方多重集分别为 $\{1/2,3/2\}$ 和 $\{1,1\}$，由 $a_{(3)}a$ 的真空系数可读出，因此不同构。这个下界只针对纯 Gram 数据在 $H=2$ 的情况。

## 7　把有限手征数据和形式量子化接起来

### 定理 5　逐权重的形式重构

取 $R=\mathbb C[[\hbar]]$，令 $V$ 是 $R$ 上具有同一权重约定的顶点代数，各 $V_n$ 为有限自由 $R$ 模，$V_0=R\mathbf1$。要求标记生成元逐权重强生成，特殊纤维 $V/\hbar V$ 简单。使用逐权重 $\hbar$ 完备化。则下列任一组数据唯一确定带标记的分次形式理论。

1. 定理 4 中的有限组 $R$ 值标量 $M_n,b_{s,t,j}$。
2. 这些标量在所有 $R/(\hbar^r)$ 上的相容截断。
3. 把每个标量当成一个 $R\to R$ 的乘法映射，再给出它在特殊点探针 $F_R(k)$ 上诱导的导出 $E$ 线性自映射类。固定参数 $\hbar$、Koszul 探针和第 3 节的识别。

**证明。** 第 3 节说明第三种数据恰好恢复每个标量的整条幂级数。前两种数据等价由 $R$ 的完备分离性得到。现只需证明第一种数据决定理论。

在任意权重 $n$，设 $a=\operatorname{rank}_R V_n$。由定理 4，特殊纤维的 $M_n\bmod\hbar$ 秩为 $a$。故存在 $a$ 阶子式的行列式为单位。相应的 $a$ 个负模字在特殊纤维为基，提升后仍为 $V_n$ 的基。对应的 $a$ 个降权测试在这组基上构成可逆矩阵。零秩情形自动成立。这说明 $M_n$ 的核恰为 $R$ 上的真实关系，求解只需除以单位。

先在 $n\le2H-1$ 求出共同的生成元奇异 OPE，再用换序递推计算任意 $n$ 的全部矩阵。每步只用有限次代数运算。由上述子式论证逐权重恢复模及全部模式。复合和降模都与这些计算相容，标记唯一性消去基选择。证毕。

这里不要求源理论是某个给定拉氏量的量子化。若经典纤维有真理想，有限表可能只确定简单商，单位子式论证也可能失效。特别是在 $\hbar=0$ 时退化为有大量理想的交换顶点代数的模型，不能直接套用定理 5。

**实例　一个带标记的 Heisenberg 流。** 取 $[J_m,J_n]=m\kappa\,\delta_{m,-n}$，$\kappa\in 1+\hbar R$，以 $J$ 为权重一的标记强生成元。这里使用 $J_m=J_{(m)}$，共形结构可由 $\omega=(2\kappa)^{-1}J_{-1}^2\mathbf1$ 指定。真空表示为多项式空间 $R[y_1,y_2,\ldots]$，$J_{-m}$ 乘 $y_m$，$J_m=m\kappa\partial_{y_m}$，$m>0$，$J_0=0$。各权重有限自由，模 $\hbar$ 后反复求导即可从任意非零齐次多项式得到非零常数，故特殊纤维简单。

取 $H=1$，一个非平凡的矩阵元是 $\pi_0(J_1J_{-1}\mathbf1)=\kappa$，另有 $J_{(0)}J=0$。若 $\kappa=1$ 或 $1+\hbar$，仅取特殊纤维无法区分二者。第 3 节中的相干自映射分别为 $1$ 和 $1+S$，可以区分。这里必须固定流的归一化，否则重标度能消去这个差异。

## 8　截断之外的预测与核验

取 $T=\omega$ 为唯一强生成元，$T_{(m)}=L_{m-1}$，故 $H=2$。从权重至多三的表得到

$$
\pi_0(L_2L_{-2}\mathbf1)=c/2,\qquad
\pi_0(L_3L_{-3}\mathbf1)=2c .
$$

对 $c\ne0$，混合数据除以相应矩阵元给出 $T_{(1)}T=2T$、$T_{(0)}T=L_{-1}T$。此外 $T_{(2)}T=0$，$T_{(3)}T=(c/2)\mathbf1$。这与 [7, §3] 的 Virasoro OPE 相同。由此计算权重四，按 $L_{-4}\mathbf1,L_{-2}^2\mathbf1$ 排列，

$$
G_4=\begin{pmatrix}
5c&3c\\
3c&c(c+8)/2
\end{pmatrix},
\qquad
\det G_4=\frac{c^2}{2}(5c+22).
$$

例如右上角由 $[L_4,L_{-2}]=6L_2$ 得到，右下角用 $L_2L_{-2}^2\mathbf1=(c+8)L_{-2}\mathbf1$。在 $c=-22/5$ 时根为

$$
\boxed{\left(L_{-2}^2-\frac35 L_{-4}\right)\mathbf1.}
$$

这个向量在通用真空代数中由 PBW 非零，在简单商中为零。四级零向量与 [9, 式 (51)] 一致。两者从真空系数看无法区分，这说明简单性条件有实质内容。给定完整的 Virasoro 公理和应力张量标记，中心荷本身就够用，本例旨在核验递推和商的判据。

**有限矩阵检查。** 用交换关系在有理数上计算负模字 Gram。表中列出矩阵秩，最右列显示通用真空空间的维数作对照。

| 权重 | $c=2$ | $c=-22/5$ | $c=1/2$ | 通用维数 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 | 1 |
| 3 | 1 | 1 | 1 | 1 |
| 4 | 2 | 1 | 2 | 2 |
| 5 | 2 | 1 | 2 | 2 |
| 6 | 4 | 2 | 3 | 4 |
| 7 | 4 | 2 | 3 | 4 |
| 8 | 7 | 3 | 5 | 7 |
| 9 | 8 | 3 | 5 | 8 |
| 10 | 12 | 4 | 7 | 12 |
| 11 | 14 | 4 | 8 | 14 |
| 12 | 21 | 6 | 11 | 21 |
| 13 | 24 | 6 | 12 | 24 |
| 14 | 34 | 8 | 16 | 34 |

到权重十为止，还分别比较了允许 $L_1$ 的有序降权测试行与只使用共轭负模字的行，两种秩完全一致。附录给出可复现计算。它独立检查了分次、归一化和零向量，不能替代一般重构证明。

## 9　对引力与 CFT 比较的具体要求

1. **先指定谁是可观测量。** 若体侧给出带边界源的 BV 复形，应保留边界插入、融合和取真空的映射。仅有闭时空的一个标量时，无法抽取第 5 节的矩阵。
2. **明确比较的完备化。** 沿某个形式点的单探针只能比较形式邻域。需要全局背景时，改用带基变换的仿射局部 Pro 对偶，或给出足够覆盖的独立探针族。
3. **在手征侧选择有限可检验的数据。** 若已分别证明两侧产生满足定理 4 的简单手征代数，并指定同一组有限强生成元及共形向量，那么只要比较上述有限真空表，就能把同构推广到全部局域模式。若特殊纤维满足定理 5，形式参数可保留到所有阶。
4. **单独验证其余结构。** 上述识别仍未证明体侧存在符合假设的手征代数，也未处理一般导出手征代数的高阶乘法、模范畴、非真空扇区、左右配对、解析缝合、反射正性或体侧 BV 作用量的唯一性。

这给出一条可以被反例检验的比较路线。固定对偶双方的标签和真空后，只要有限表中有一项不符，就能否定该标记下的识别。全部通过的结论取决于已验证的公理范围。

## 参考文献与证明定位

1. [Stacks Project，Characterizing perfect complexes](https://stacks.math.columbia.edu/tag/07LQ)。普通环上紧对象和完美复形的识别。
2. D. Ben-Zvi、J. Francis、D. Nadler，[Integral Transforms and Drinfeld Centers in Derived Algebraic Geometry](https://arxiv.org/pdf/0805.0157)，§3.1，紧生成与完美叠。
3. T. Leinster，[Codensity and the ultrafilter monad](https://arxiv.org/pdf/1209.3606)，定理 7.5、7.8，普通向量空间上的双对偶与线性紧空间。
4. [Stacks Project，Lemma 15.93.18](https://stacks.math.columbia.edu/tag/0920)。有限生成理想的导出完备化与 Koszul 极限。
5. M. Porta、L. Shaul、A. Yekutieli，[Completion by Derived Double Centralizer](https://arxiv.org/pdf/1207.0612)，定理 0.2。在弱 proregular 假设下研究环的双中心化。本文第 2 节使用指定的 Koszul 极限并直接证明带模的变换公式。
6. B. Hennion，[Tate objects in stable (∞,1)-categories](https://www.imo.universite-paris-saclay.fr/~benjamin.hennion/pdf/tate.pdf)，导言与 §1，Ind 与 Pro 构造。
7. T. Arakawa、A. Moreau，[Arc spaces and vertex algebras](https://www.imo.universite-paris-saclay.fr/~anne.moreau/Arc_space-vertex_algebras-BOOK_version.pdf)，2024 年 10 月 25 日稿，§2.8 定理 2.6，式 (2.40)–(2.41)，第 3 章 Heisenberg 和 Virasoro 例子。
8. S. Carpi、Y. Kawahigashi、R. Longo、M. Weiner，[From Vertex Operator Algebras to Conformal Nets and Back](https://arxiv.org/pdf/1503.01260)，§3.2、§4 式 (78)–(80)、命题 4.6、例 5.6。文中使用未移位的括号模式记号。
9. F. Lesage、J. Rasmussen，[SLE-type growth processes and the Yang-Lee singularity](https://arxiv.org/pdf/math-ph/0307058)，§4，式 (51)。

## 附录　Virasoro 有理数检验

下列 Python 代码只依赖标准库。递归将真空湮灭模式换到右端，矩阵用有理数逐行消元。代码最后还将 $c=-22/5$ 的有限秩序列与形式乘积 $\prod_{m\ge1,\,m\bmod5\in\{2,3\}}(1-q^m)^{-1}$ 的相应项逐项比较。此处只断言所算范围内的一致性。

```python
from fractions import Fraction as Q
from functools import lru_cache

def parts(n, least=2, cap=None):
    if n == 0:
        yield ()
    else:
        for a in range(min(n, n if cap is None else cap), least-1, -1):
            for p in parts(n-a,least,a):
                yield (a,)+p

def rank(rows):
    piv = {}
    for row in rows:
        v=list(map(Q,row))
        for j,t in enumerate(v):
            if not t: continue
            if j in piv:
                v[:]=[a-t*b for a,b in zip(v,piv[j])]
            else:
                piv[j]=[a/t for a in v]
                break
    return len(piv)

def compute(c,top):
    @lru_cache(None)
    def vac(word):
        if not word: return Q(1)
        if sum(word) or word[0]<=1 or word[-1]>=-1:
            return Q(0)
        i=next(i for i in range(len(word)-1) if word[i]>=-1 and word[i+1]<-1)
        m,n=word[i:i+2]
        a,b=word[:i],word[i+2:]
        v=vac(a+(n,m)+b)+(m-n)*vac(a+(m+n,)+b)
        if m+n==0:
            v+=c*Q(m**3-m,12)*vac(a+b)
        return v

    def gram(n,minimum):
        return [[vac(l[::-1]+tuple(-t for t in r)) for r in parts(n)] for l in parts(n,minimum)]
    assert vac((2,-2))==c/2 and vac((3,-3))==2*c
    assert vac((2,0,-2))/vac((2,-2))==2
    assert vac((3,-1,-2))/vac((3,-3))==1
    m=gram(4,2)
    assert m==[[5*c,3*c],[3*c,c*(c+8)/2]]
    print("c",c,"matrix 4",[[str(y) for y in row] for row in m])
    if c==Q(-22,5):
        assert all(v==Q(3,5)*u for u,v in gram(4,1))
    ranks=[]
    for n in range(top+1):
        r=rank(gram(n,2))
        if n<=10: assert rank(gram(n,1))==r
        ranks.append(r)
    print("ranks",ranks)
    return ranks

N=14
base=[len(list(parts(n))) for n in range(N+1)]
print('universal',base)
assert compute(Q(2),N)==base
a=compute(Q(-22,5),N)
b=compute(Q(1,2),N)
assert a[4]==1 and b[6]==base[6]-1
def series(n,ns):
    f=[1]+[0]*n
    for m in ns:
        for i in range(m,n+1):
            f[i]+=f[i-m]
    return f

assert a==series(N,[m for m in range(1,N+1) if m%5 in (2,3)])
print("all checks passed")
```

---

[第 5 卷 · 振幅究竟能恢复什么](../proofs/05-reconstruction.md) · [详证索引](README.md) · [总纲](../README.md)

本卷下一篇　[从万有迹到场论的无穷范畴重构](infinity-framework.md)
