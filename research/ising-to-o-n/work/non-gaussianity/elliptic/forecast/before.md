# 在看到该点以前算出系数

**研究推导，待复核。** 用[三角方程](triangle.md)的有限图和读取树，假设度数与边强有统一上界。对每个位置 $i$，用 $\mathcal H_i$ 表刚选定该点、尚未读它的资料，$A_i$ 是当时已读点集。$\mathcal H_i$ 只给出这些点的真实 $Y$，不预先给出振幅。记
$$
        R_i=\mathbb E[r_i\mid\mathcal H_i],\qquad
        J_i=\mathbb E[I_i\mid\mathcal H_i],\qquad
       b_i=\frac{\mathbb E[(m_{A_i}-V_0)Y_i\mid\mathcal H_i]}{R_i}.
$$
这里 $m_{A_i}$ 见[单变量积分](triangle.md#确定次序)。任意更早的已读前缀 $A$，只要还未读 $i$，也可按同一公式计算 $b_i(A)$。

## 逐点比较

有
$$
 \boxed{\begin{aligned}
    R_i b_i&=\mathbb E[r_i c_i\mid\mathcal H_i],\\
    \mathbb E\left[\mathcal E(b)
              +\sum_i I_i\frac{(c_i-b_i)^2}{1-Y_i^2/2}\right]
                        &\le C\delta ,\\
    \sum_i\frac{
         (\mathbb E I_i/N+\mathbb E[r_i Y_i b_i])^2}
                          {\mathbb E[R_i^2/J_i]}
                        &\le C\delta .
 \end{aligned}}                                                     \tag{1}
$$
常数只依赖球面维数、度数和边强的上界。在按 $r_i/\mathbb E r_i$ 倾斜的整图上，$b_i(A)$ 是 $c_i$ 的条件均值，故沿尚未读 $i$ 的各次选择为鞅。这一解释适用于任何自适应次序。

确实在 (3) 的单变量积分中测试 $Y_i$ 本身，直接分部积分给首式。更早的前缀以后，所有未读位置 $j\ne i$ 的散度对 $Y_i$ 仍积分为零。对 $i$ 的散度则给 $-r_i c_i$。因此有相同的条件均值结论。固定其它读数时，读到 $j$ 以前的选择不依赖 $Y_j$，所以这里允许自适应改序。

## 单点权的两个幂次

令 $u=1-y^2/2,\ \nu=(N-1)/2$。给定 $\mathcal H_i$ 后以 $r_i$ 或 $I_i$ 加权的 $Y_i$ 未归一密度，分别与
$$
                     R_i u^\nu,\qquad J_i u^{\nu+1}
                                                                    \tag{2}
$$
双向可比。这里必须在读到该点以前才将常数取成 $R_i,J_i$。


证明时先固定除 $i$ 外所有点的横色和其余各实色的绝对值，保留各符号。关掉碰到 $i$ 的边，各实色符号是互相独立的零场 Ising，取各自期望为 $\mathbb E_0$。以 $X$ 色为例，在点 $i$ 的实际坐标取 $x$，写
$$
          H_X=\sum_j K_{ij} X_j,\qquad
           M_-=\sum_{j\ne i} f_j X_j .
$$
$H_X$ 绝对值有一致上界。因而
$$
   \mathbb E_0[x(f_i x+M_-)e^{xH_X}]
             \asymp x^2(f_i+\mathbb E_0[M_- H_X]).
$$
下界取常数项和一次项即可。上界在奇次项中用
$\mathbb E_0 M_- H_X^{2k+1}\le (2k+1)\mathbb E_0[M_-H_X]\,h_*^{2k}$，其中 $h_*=\sqrt2\sum_j K_{ij}$。用下段的一根外腿上界。最后对 $\sum_k |x|^{2k}h_*^{2k}/(2k)!$ 求和即可。

具体的符号证明用零场 FK 表。给定分量划分，符号矩是每个分量内标签数均偶的指示函数。因此有非零贡献时 $M_-$ 的标签所在分量还含至少一枚场标签。将连接概率求和，即得该上界，包括重复标签。没插磁腿的各色场配分都在固定常数之间。

对 $I_i$ 在 $X$ 和 $Z$ 两个独立符号图上同时使用这一步。给定 $Y_i=y$ 后，对点 $i$ 其它颜色的方向积分，$x^2$ 及 $x^2 z^2$ 的平均分别为常数乘 $u,u^2$。$y$ 与横向邻点的相互作用只多出一致有界的正密度比。将所有附加条件积回去，各自再按总质量归一，得 (2)。此证明对读前已给出任意其它点的横色同样适用，特别可以给定除本点外的完整横轴。

## 收回导数和空间能量

对固定历史将 $c_i$ 当成 $y$ 的函数。对任意光滑 $h$ 有
$$
       \int u^\nu(h-h(0))^2\,dy
                 \lesssim \int u^{\nu+1}|h'|^2\,dy .
$$
事实上从零到 $y$ 积分，用权 $u^{\nu+1}$ 作 Cauchy，另一因子 $\int_0^{|y|}(1-s^2/2)^{-\nu-1}ds\lesssim u^{-\nu}$。由 (2) 和 $b_i$ 的加权均值形式，$h(0)$ 可改成 $r_i$ 偏置均值。因此
$$
 \begin{aligned}
  \mathbb E[I_i(c_i-b_i)^2/u\mid\mathcal H_i]
      &\lesssim\mathbb E[I_i(\partial_i c_i)^2\mid\mathcal H_i],\\
  |\mathbb E[r_i(c_i-b_i)Y_i\mid\mathcal H_i]|^2
      &\lesssim (R_i^2/J_i)
                             \mathbb E[I_i(\partial_i c_i)^2\mid\mathcal H_i].
 \end{aligned}
$$
由[移动标签 (5)](../binary.md#只读一个线性位)，$L_{ii}\lesssim I_i/u$。从而 $\mathcal E(b)$ 至多为常数乘 $\mathcal E(c)+\sum_i I_i(c_i-b_i)^2/u_i$。用[三角平方和 (1)](triangle.md#结论)，及 (2) 的测试 $Y_i^2/2$，得所称 (1)。

## 提前一步停止

在[经过集合的表示 (3)](cut.md#每个经过集合只付一份剩余预测)中，$\tau$ 是第一次读到电网链经过点的步号。现在 $b_i$ 在读到 $i$ 之前已经确定，故可把 $\tau$ 改成 $\tau-1$。具体地，对 $w_i\ge0$，$u_i=w_i r_i a_i$，有
$$
 \begin{aligned}
      \frac{(\sum_i w_i\,\mathbb E I_i)^2}{N^2}
       \lesssim\delta\left[
           \sum_i w_i^2\mathbb E[R_i^2/J_i]
        +\mathbb E\sum_{i,l}u_i u_l G^\varnothing_{il}
           \mathbb E_{\nu_{il}}\mathbb E[
                     M_i(\tau-1)M_l(\tau-1)\mid a]\right].
 \end{aligned}                                                       \tag{3}
$$
这是把 (1) 末式和 $b$ 的空间能量代入所引文的鞅证明。给定电网链，是否在下一步读到链上的点由本步历史已知，故 $\tau-1$ 仍是停时。第一个代价只用各点**读取以前**的两项角读数，无须在该处读到极小的剩余半径。
