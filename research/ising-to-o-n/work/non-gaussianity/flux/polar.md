# 一阶系统和条件横向试验的极化

**研究推导，待复核。** 取[一阶系统](radial.md)的有限图和记号，假设各点 $h_i>0$。下式不使用该解的任何二次矩上界。在同一份实表 $\lambda$ 上同时测试两种速度。一种逐点消去非局部项，另一种消去整体散度误差。极化后只有一条边上的差和**一枚**条件径向导数，沿用有号公式。

## 公式

令 $t_i=1-z_i^2$，$r_i=|z_i|$，取
$$
   C_{ij}=\mathbb E_r[z_i z_j],\qquad
   A_i(t)=\frac{\sum_j\langle Y_i Y_j\rangle_z h_j\lambda_j}{m_i(z)},
             \qquad
   B_{il}=J_{il}(\lambda_i-\lambda_l).
$$
$C$ 是给定所有可见振幅后的零场 Ising 二点，$A_i$ 只用互补半径下的有场 $N-1$ 分量图。$A_i$ 是各个 $\lambda_j$ 的凸组合，有光滑边界值，见[按条件横核选择速度](../../longitudinal-zero/vector-height.md#按条件横核选择速度)。则
$$
 \boxed{\quad
    \Gamma=\mathbb E\bigg[
      \sum_{i<j}B_{ij} M_{ij}(A_i-A_j)
       -2\sum_{i,j,l} B_{il} C_{jl} M_{ij}\partial_{t_j} A_i
                   \bigg].
     \quad}                                                         \tag{1}
$$
$M_{ij}$ 是给定 $z$ 后 $T_iT_j-Y_iY_j$ 的条件均值。它也仅依赖 $t$。

将 $\lambda$ 换成两份实表亦可。一阶系统用 $\lambda$，条件横核试验用 $\eta$，则左边的 $(\lambda_i-\lambda_j)^2$ 换成
$(\lambda_i-\lambda_j)(\eta_i-\eta_j)$，右边只在 $A$ 的定义中换用 $\eta$。

## 导数的单符号投影

$w$ 为[一阶系统的整函数解](radial.md#一个带边界值的一阶系统)。有
$$
       \boxed{\qquad
        \mathbb E_r[z_j\partial_i w_j]=\sum_l B_{il}C_{jl}.
          \qquad}                                                   \tag{2}
$$
确实，[端点传递](radial.md#在每份振幅上的传递)给
$\mathbb E_r[z_i z_j(w_j-\lambda_i)]=0$。先取 $r_i>0$，乘回固定半径后的符号配分，用 $r_i\partial_{r_i}=z_i\partial_i$ 逐项求导。落在显式 $z_i z_j$ 的项仍为零。其余两项约去 $r_i^2$ 得
$$
        \mathbb E_r[z_j\partial_i w_j]
              =\sum_l J_{il}\mathbb E_r[z_j z_l(\lambda_i-w_j)] .
$$
末式再用端点传递即为 (2)。导数光滑，允许 $r_i=0$，也允许 $i=j$。

## 两种误差相消

对任意光滑点表 $v$ 和确定实表 $\eta$ 置
$$
   R(\eta,v)=\sum_i h_i(\eta_i-v_i)z_i+m^{\mathsf T}g(v).
$$
将[实际端角 (2)](../../longitudinal-zero/variational.md#四个非负量)中旋度平方移项，所得恒等式的左边为 $\Gamma(\eta)+\mathbb E R(\eta,v)^2$，右边是[一阶代价 (4)](radial.md#试验的代价)的三项加 $\mathbb E g(v)^{\mathsf T}Dg(v)$。取 $(\lambda,w)$ 和 $(\eta,A)$ 极化。前者 $g(w)=0$，后者由[横核散度式 (4)](../../longitudinal-zero/vector-height.md#按条件横核选择速度)有 $R(\eta,A)=0$。故这两项都消失。

剩余三项均对 $r$ 作条件平均。$m_i,A_i$ 都只读振幅，且 $\mathbb E_r w_i=\lambda_i$，第一项为零，第二项只需把 $w$ 换成 $\lambda$。第三项为
$\mathbb E\sum_{ij} M_{ij}(\partial_i w_j)(\partial_j A_i)$。
用 $\partial_j A_i=-2z_j\partial_{t_j}A_i$ 和 (2)，得到 (1)。

特别是在两块正场间只取零一表时，$0\le A_i\le1$，边项可保留其局部差。第二项的 $C_{jl}$ 没有单独取绝对值，取绝对值会失去同一点 $i$ 处对 $l$ 的差分。该公式本身尚未控制此项的长程总量。
