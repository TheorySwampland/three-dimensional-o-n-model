# 端角变分中逐点消去非局部项

**研究推导，待复核。** 用[单个可见坐标的端角变分](../../longitudinal-zero/variational.md#四个非负量)。有限铁磁图，固定有限 $N\ge3$，外场 $h_i T_i$ 非负，至少一点严格正。可见单轴 $z_i=Z_i\in[-1,1]$，$\lambda_i$ 为确定实表，$H(z)=\sum_{i<j}J_{ij}z_i z_j$。给定 $z$ 后记
$$
      m_i=\langle T_i\rangle_z,\quad
      M_{ij}=\langle T_iT_j-Y_iY_j\rangle_z,\quad
      D=mm^{\mathsf T}-M .
$$
$Y$ 是另一根无场轴。对任意光滑点表 $w_i(z)$ 令
$$
       g_i(w)=\partial_i w_i+
                         \sum_j J_{ij} z_j(w_i-w_j).
$$
变分中唯一按两端**实空间远距**直接收费的项为 $g(w)^{\mathsf T}D g(w)$。下面给出精确取消它的一族试验。其余项中 $w_i$ 及其导数的平方费用尚需估计。

## 一个带边界值的一阶系统

以下问题有唯一的整函数解
$$
   \boxed{\qquad
         g_i(w)=0,\qquad w_i\big|_{z_i=0}=\lambda_i\qquad(\text{每个 }i).
         \qquad}                                                    \tag{1}
$$
令 $U_i=e^H w_i$，则
$$
        \partial_i U_i=\sum_j J_{ij} z_j U_j .
$$
对非负整数表 $n$，设 $c_i(n)=[z^n]U_i$，$c(n)=[z^n]e^H$。于是
$$
 \begin{aligned}
   c_i(n)&=\lambda_i c(n) &&(n_i=0),\\
    n_i c_i(n)&=\sum_j J_{ij}c_j(n-\delta_i-\delta_j)
                                  &&(n_i>0).
 \end{aligned}                                                       \tag{2}
$$
负数处系数取零。$c$ 本身满足第二行的无标号式，故 $|c_i(n)|\le\|\lambda\|_\infty c(n)$，这也证明了收敛和唯一性。

若 $c(n)>0$，按 $\prod_e J_e^{m_e}/m_e!$ 在所有度数为 $n$ 的边副本表上取样。从 $i$ 出发，每到一处，在剩余关联副本中均匀选取一枚，删除它并走到另一端，没有副本则停，记终点为 $L$。有
$$
                         c_i(n)/c(n)=\mathbb E_n\lambda_L .
$$
确实首步经 $ij$ 时，副本选择数抵消对应阶乘，剩余副本正按降低两点度数后的条件律分布，得到 (2)。若初始各度均偶，终点只能是 $i$。若只有 $i,j$ 两点度数为奇，终点只能是 $j$。

## 在每份振幅上的传递

令 $r_i=|z_i|$。给定 $r$ 后，可见轴符号按零场 Ising 权 $e^H$ 分布。这份期望记为 $\mathbb E_r$。由上节末两种奇偶，得到
$$
      \boxed{\quad
        \mathbb E_r w_i=\lambda_i,\qquad
        \mathbb E_r z_i z_j w_i
                     =\lambda_j\mathbb E_r z_i z_j .
                      \quad}                                         \tag{3}
$$
第二式也允许 $i=j$。若对任一 $i$ 取其余坐标的奇集 $A$，则 $i$ 处再乘 $z_i$ 的相应式按总奇偶集 $A\triangle\{i\}$ 取系数，终点必在 $A$ 中。$i\in A$ 且 $i$ 度数为零时也如此。因此还有
$$
   \left|\mathbb E_r\left[w_i z_i\prod_{j\in A}z_j\right]\right|
          \le\max_{j\in A}|\lambda_j|\;
                           \mathbb E_r\left[z_i\prod_{j\in A}z_j\right]
$$
对任意奇数基数的点集 $A$ 成立。此处没有除任何可能为零的符号矩。

## 试验的代价

写 $K_{ij}=\mathbb E z_i z_j$，$\Gamma=\tfrac12\sum_{ij}h_i h_j K_{ij}(\lambda_i-\lambda_j)^2$。代入[实际端角 (2)](../../longitudinal-zero/variational.md#四个非负量)，将旋度的平方移回左边并展开，得
$$
 \boxed{\begin{aligned}
   \Gamma+\mathbb E\left|\sum_i h_i z_i(w_i-\lambda_i)\right|^2
       =\mathbb E\bigg[
          &\sum_i h_i m_i(w_i-\lambda_i)^2
            +\sum_{i<j}J_{ij}M_{ij}(w_i-w_j)^2\\
          &+\sum_{ij}M_{ij}(\partial_i w_j)(\partial_j w_i)\bigg].
 \end{aligned}}                                                      \tag{4}
$$
末项可保留符号。若只要上界，也可用 $\sum M_{ij}|\partial_iw_j|^2$。$\mathbb E M_{ij}\le\mathbb E m_i$，但 $w_i$ 的条件二次矩不能直接由 (3) 得到一致界。只有两点和一条正边时，若 $b=J_{12}z_1 z_2$，则
$$
      w_1=\tfrac12(\lambda_1+\lambda_2)
                       +\tfrac12(\lambda_1-\lambda_2)e^{-2b}.
$$
即使 $\lambda$ 只取零和一，$z$ 有异号时 $w$ 仍能越过这个区间。
