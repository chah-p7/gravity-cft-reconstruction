# 可复现检验

[总纲](../README.md) · [证明集](../proofs/README.md) · [专题原稿](../notes/README.md)

在仓库根目录运行。下列 unittest 测试只依赖 Python 3 标准库。

[量子晶体统一主稿](../QUANTUM_THEORY_zh.md) 的[尺度与 BV 测试](test_crystal_rg.py)和[几何测试](test_quantum_crystal.py)可单独运行。前者使用有理数核对高斯流、Wick 反项和 BV 收缩，枚举双侧矩检验共享边界，并数值检查 Wilson 矩不等式。

~~~sh
python -B -m unittest discover -s tests -p "test_*crystal*.py" -v
~~~

```sh
python -B -m unittest discover -s tests -v
```

单独复查[相对迹定理](../proofs/03-relative-trace.md)中的有限算例可运行 `python -B tests/test_relative_bv_trace.py`。它检查各阶反场的收缩符号、非交换群的单纯面、自由商与积分、非中心权重的失败、整数平移的有限支撑模拟和截断的挠元。程序不验证层论伴随、无限维分析或一般量子引力。

| 主线 | 文件 | 项数 | 检查内容 |
|---|---|---:|---|
| Einstein 尺度 | [test_einstein_scale.py](test_einstein_scale.py) | 5 | 移位、局部与过渡带同伦、错误对照、相对类 |
| Einstein 上同调 | [test_einstein_koszul.py](test_einstein_koszul.py) | 2 | 有限方向反交换子、顶次例外与混合项下降 |
| 统一主稿 | [test_crystal_rg.py](test_crystal_rg.py) | 8 | 高斯流、Wick 反项、共享边界与 Wilson 矩 |
| 几何篇 | [test_quantum_crystal.py](test_quantum_crystal.py) | 5 | 量子晶体的几何与缝合算例 |
| 3B | [test_relative_ward.py](test_relative_ward.py) | 4 | 相对散度、相反权重、固定点与恰当修正 |
| 1A、3C | [test_experimental_action.py](test_experimental_action.py) | 4 | 高斯分部积分与收缩、三站点条件缝合、稳定子角色 |
| 1、3 | [test_intrinsic_sewing.py](test_intrinsic_sewing.py) | 3 | Čech 收缩、绕数与扭转闭合 |
| 1、2 | [test_stack_bv.py](test_stack_bv.py) | 6 | Pro 截断、Gaussian 收缩与交叉积 |
| 2 | [test_formal_bv_state.py](test_formal_bv_state.py) | 4 | 形式源、平坦联络、主方程 |
| 2、3 | [test_trace_models.py](test_trace_models.py) | 3 | 四次势矩与有限群的把手权重 |
| 3 | [test_relative_bv_trace.py](test_relative_bv_trace.py) | 6 | 半密度符号、群链面、商积分、非中心权重、周期化与形式挠元 |
| 3 | [test_sewing_loop.py](test_sewing_loop.py) | 9 | BFV 缝合、形式幂等与有限规范场 |
| 3、6 | [test_loop_bv.py](test_loop_bv.py) | 8 | 等变环迹、Fock 收缩、Einstein 线性复形 |
| 4 | [test_point_sources.py](test_point_sources.py) | 7 | 点源、接触项、反射型及高阶反例 |
| 4A | [test_derived_gns.py](test_derived_gns.py) | 4 | 鬼场配对、根商反例、平衡张量与高阶 Tor |
| 5 | [test_bv_reconstruction.py](test_bv_reconstruction.py) | 4 | 临界环、二重交换子与 Wick 矩 |
| 5、6 | [test_descent.py](test_descent.py) | 6 | 亏格、Euler 因子与谱投影 |
| 5、6 | [test_ads.py](test_ads.py) | 5 | Gram 矩阵、AdS 与 Ising 条件 |
| 6 | [test_cartan.py](test_cartan.py) | 4 | Cartan 形式、曲率及提升 |
| 6 | [test_examples.py](test_examples.py) | 4 | 格点、模配对与反对称化 |
| 6 | [test_filling_trace.py](test_filling_trace.py) | 6 | 有限商、填充归一化及真空支撑 |
| 6 | [test_q_gravity.py](test_q_gravity.py) | 4 | Q 流形、有限主方程与 Massey 积 |

自动发现共 22 个测试文件、111 项检验。`tests/` 另有 5 个独立脚本，不计入此数。[早期基线记录](../RESULTS_zh.md#复算与证据范围)保留新增测试前的统计。

## Einstein 尺度消元

```sh
python -B -m unittest discover -s tests -p 'test_einstein_*.py' -v
python -B research/check_einstein_scale.py
```

第一条只用标准库。过渡带测试用局部 Laurent 多项式，驻点平台另测；不能把过渡带的截断函数喷射送去做驻点投影。有限方向测试包含 31,744 个基输入以及其中 24 个顶次常数例外。第二条需 SymPy，另检验带符号坐标、Jacobian、共享尺度和共形 Hessian。两种检查都不替代[无穷维证明](../research/Einstein_Scale_Cohomology_zh.md)。

## 猜想 A 的独立算例

另有两个使用 SymPy 的脚本，不计入上面的 unittest 项数。请在已安装 SymPy 的 Python 3 环境中运行。

```sh
python -B tests/verify_observable_obstruction.py
python -B tests/verify_relative_trace.py
```

- [球面障碍](verify_observable_obstruction.py)核对八面体的赤道绕数、球面陈数、相对连接类及 Mayer–Vietoris 正合性。
- [相对万有迹](verify_relative_trace.py)核对环上关系的两次取锥、扇区探针和二值相位分离。有限算例不检验一般物理完备化。

## 第二层实验商

运行 [verify_A_infty_II_quotient.py](verify_A_infty_II_quotient.py) 可独立复核[续篇](../research/A_infty_II_Observable_Quotient_zh.md)的四项有限计算。仅使用 Python 3 标准库，不计入上面的自动发现统计。

```sh
python -B tests/verify_A_infty_II_quotient.py
```
