# 用有重数的格路消去角速度的末项

沿用[端角变分](../longitudinal-zero/variational.md)的有限图，$N\ge3$。$T$ 轴有任意非负场 $h_i$，$Y,Z$ 两轴无场，其余方向可有任意实场。写 $z_i=Z_i$，
$$
 K_{ij}=\mathbb E Z_i Z_j,\qquad
 m_i=\mathbb E[T_i\mid z],\qquad
 M_{ij}=\mathbb E[T_iT_j-Y_iY_j\mid z].
$$
后两者只读各点 $z$ 的绝对值，且 $0\le M_{ij}\le m_i m_j$，$0\le m_i\le1$。以下给出变分式的一族显式试验函数，消掉长程二次型。给定高度的绝对值时，它的常数与两符号系数均可精确求出。四阶以上的系数仍可能付出大的代价。

## 消项与逐次用边

取任意实数表 $f=(f_i)$。考虑在整个立方体 $[-1,1]^V$ 上的方程
$$
  g_i(w):=\partial_i w_i+\sum_j J_{ij}(w_i-w_j)z_j=0,\qquad
                      w_i\big|_{z_i=0}=f_i .                         \tag{1}
$$
设 $U(z)=\sum_{i<j}J_{ij}z_i z_j$。每条边取非负整数重数 $n_e$，置
$$
 d_i(n)=\sum_{j}n_{ij},\qquad
 a_n(z)=\prod_{e=ij}\frac{(J_{ij}z_i z_j)^{n_e}}{n_e!}.
$$
在这张多重图上从 $i$ 出发，每一步在当前点入射的全部尚未使用的边副本中均匀选取一个，穿过并删除该副本，无可用边即停。记终点为 $X$，$W_i(n)$ 为 $f_X$ 的期望。则 (1) 有唯一光滑解，
$$
             \boxed{\qquad
    w_i(z)=e^{-U(z)}\sum_n a_n(z) W_i(n) .
             \qquad}                                                  \tag{2}
$$
不要求 $z_i z_j$ 非负，故 (2) 并非总是凸组合。

事实上 $G_i=e^U w_i$ 满足 $\partial_iG_i=\sum_j J_{ij}z_j G_j$。因 $|W_i|\le\|f\|_\infty$，级数在复紧集绝对收敛。初值来自 $d_i=0$ 的那些项。两边乘 $z_i$ 后逐项验证，所需等式就是
$$
              d_i(n) W_i(n)=\sum_j n_{ij}W_j(n-e_{ij}).
$$
对于初值为零的解，逐次对当前坐标从零积分到旧值。每一步至多付一次最大耦合度的因子。同点共访问 $k_i$ 次时，积分变量的绝对值递减，体积至多 $1/k_i!$。长度 $l$ 时至少有一个 $k_i\ge l/|V|$，故余项趋零。这也给连续可微类中的唯一性。

## 条件符号上的系数

令 $r_i=|z_i|,\ \sigma_i=\operatorname{sgn}z_i$。给定 $r$ 后，符号律 $\pi_r$ 是边强 $J_{ij} r_i r_j$ 的零场 Ising。以下可取 $r_i>0$，因为零高度集合是零测集。写 $\partial n$ 为奇度点集，$\sigma_A=\prod_{j\in A}\sigma_j$。由 (2)，
$$
       \pi_r[w_i\sigma_A]
          =\frac{\sum_{\partial n=A} a_n(r) W_i(n)}
                 {\sum_{\partial n=\varnothing} a_n(r)} .            \tag{3}
$$
特别地有
$$
    \boxed{\qquad
       \pi_r w_i=f_i,\qquad
       \pi_r[w_i\sigma_i\sigma_j]=f_j\,\pi_r[\sigma_i\sigma_j] .
    \qquad}                                                          \tag{4}
$$
第一式用欧拉重图上的迹只能停在原点，第二式在奇度点恰为 $i,j$ 时只能停在 $j$。这里不用迹覆盖整个连通分量。确实若终点不同于起点，终点被用掉的入射副本数为奇数，且没有剩余边，所以它原先为奇度。若回到起点停下，起点原先为偶度。

一般地令 $A\ne\varnothing$，则 (3) 除以 $\pi_r\sigma_A>0$ 后是取自 $A\cup\{i\}$ 的 $f$ 值的凸组合；若 $i\in A$，可只取 $A\setminus\{i\}$。分母零时 (3) 本身为零。两符号投影也指出 (1) 中的消项不是免费的。记 $C_{jk}=\pi_r(\sigma_j\sigma_k)$，
$d_j=(f_j-f_i) C_{ij}$。在 $\pi_r$ 中把 $\sigma_i(w_i-f_i)$ 投影到单个符号的线性张成，由 (4) 得
$$
   \pi_r[(w_i-f_i)^2]\ge d^{\mathsf T} C^{-1} d .
                                                                         \tag{5}
$$
严格正的有限符号律保证 $C$ 可逆。对 $j\ne i$ 只用 $i,j$ 两个坐标，右边可换为 $(f_i-f_j)^2 C_{ij}^2/(1-C_{ij}^2)$。

## 代入变分式

设 $\lambda_i=f_i$ 于一切 $h_i>0$ 的点，置
$$
     \Gamma=\tfrac12\sum_{i,j} h_i h_j K_{ij}(f_i-f_j)^2,\qquad
     \xi_i=w_i-f_i .
$$
按[精确二次式 (2)](../longitudinal-zero/variational.md#四个非负量)，有
$$
 \begin{aligned}
 \Gamma\ \le\ &
    \sum_{i<j} J_{ij}\mathbb E M_{ij}(f_i-f_j)^2\\
  &+\mathbb E\left[
      \sum_i h_i m_i \xi_i^2
        +\sum_{i<j}J_{ij} M_{ij}(\xi_i-\xi_j)^2
        +\sum_{i,j} M_{ij}|\partial_i\xi_j|^2\right].
 \end{aligned}                                                        \tag{6}
$$
这里 $g(w)$ 逐点为零，且 $\mathbb E[M_{ij}(\xi_i-\xi_j)]=0$ 由 (4) 给出。若要等式，最后一项中的 $|\partial_i\xi_j|^2$ 改为 $\partial_i\xi_j\partial_j\xi_i$，再减去 $\mathbb E(\sum h_i\xi_i Z_i)^2$。

在[显著传输](../infrared/hodge.md#两个不同平面的整体旋转)的同向两端版本，$h=b(L+R)$，$f$ 只在中段 $B$ 变化，斜率 $O(1/n)$，在左右端分别为零和一。$\Gamma=b^2\gamma$，且 $\mathbb E m_i=b[K(L+R)]_i$。由同页容量估计，(6) 第一行是 $o(\gamma)$。若能将第二行控制在 $C n^{-2}\sum_{i\in B}\mathbb E m_i$ 内，便排除了该类样本。式 (5) 还保留了远处的全部条件符号二点，因而不能只用 (4) 的第一式把 $w_i$ 当作有界速度。以上未得这一上界。
