# 零场角流的两个端点与另一条普通桥

**研究推导，待复核。** 有限连通零场铁磁图，$N\ge3$，取一根可见实轴 $Z$，留 $X,Y$ 在其余 $N-1$ 维中。沿用[有场两标记](arms.md)的
$r_i=|Z_i|,\ t_i=1-r_i^2,\ C_{ij}, Z_1,Z_2$。现将到场的两腿改成到**指定不同点** $a,b$ 的两腿。方向差给出真实角流，按可见轴积分的整行式可以对第一枚标记的任意振幅成立。

## 方向

在给定 $t$ 后的隐藏零场模型内读
$$
 \begin{aligned}
   H_{ij}&=\langle X_iX_j\rangle_t,\qquad
                  W_{ij}=\langle X_i X_a Y_j Y_b\rangle_t ,\\
   U_{ij}&=W_{ij}+W_{ji},\qquad F_{ij}=W_{ij}-W_{ji},\qquad
                       d_{ij}=F_{ij}/U_{ij}.
 \end{aligned}
$$
$W_{ij}$ 用两种颜色强制指定连接，外腿均含实际半径。$U_{ij}>0$ 于开立方体。故 $d_{ij}$ 是给定两种可能配对的方向均值，$|d_{ij}|\le1,\ d_{ii}=0$。对定向边 $e=(i,j),e'=(a,b)$ 和 $j_{ij}=J_{ij}(X_iY_j-Y_iX_j)$，
$$
       \mathbb E[j_{ij}j_{ab}]=2J_{ij}J_{ab}\,\mathbb E F_{ij},
       \qquad
       |\mathbb E F_{ij}|^2\le
                  (\mathbb E U_{ij})\mathbb E(U_{ij}d_{ij}^2).
                                                                    \tag{1}
$$

## 方向的整行等式

置
$$
 \begin{aligned}
   P_{ij}&=\delta_{jb} H_{ia}+\delta_{ja} H_{ib},\\
   Q_{ij}&=\delta_{jb} H_{ia}(d_{ij}-1)^2+
            \delta_{ja} H_{ib}(d_{ij}+1)^2
               +\sum_k J_{jk}U_{ik}(d_{ij}-d_{ik})^2.
 \end{aligned}
$$
用 $\mathbb E_i$ 表给定 $r_i$ 的期望。对每个 $i,l$，有
$$
 \boxed{\qquad
      \mathbb E_i U_{il}d_{il}^2
                 +\sum_j\mathbb E_i C_{jl}Q_{ij}
            =\sum_j\mathbb E_i C_{jl}P_{ij}
     \qquad}                                                        \tag{2}
$$
放开 $r_i$ 后右边恰为 $\mathbb E U_{il}$。特别当 $i\notin\{a,b\}$，取 $l=i$ 后乘 $r_i^{-2}$ 再积分，得到
$$
  \boxed{\quad
     \sum_k J_{ik}\mathbb E U_{ik}d_{ik}^2
        +\sum_{j\ne i}\mathbb E\frac{C_{ij}}{r_i^2} Q_{ij}
            =\mathbb E\frac{C_{ib}H_{ia}+C_{ia}H_{ib}}{r_i^2}.
        \quad}                                                      \tag{3}
$$
右端与 $\mathbb E U_{ii}$ 在度数及边强有界时双向可比。下界来自 $r_i\le1$，上界按[第一枚标记的振幅](arms.md#固定第一枚标记的振幅)仅在点 $i$ 积分即可。$\mathbb E U_{ii}$ 又是两枚在 $i$ 的同号荷和 $a,b$ 处各一枚相反荷的四点，按单实腿为单位。

事实上用[径向传递](arms.md#径向传递)拿走 $j$ 腿，
$$
 \begin{aligned}
     2\partial_{t_j}(Z_1 U_{ij})
        &= Z_1\left[P_{ij}+\sum_k J_{jk}U_{ik}\right],\\
     2\partial_{t_j}(Z_1 F_{ij})
        &=Z_1\left[\delta_{jb}H_{ia}-\delta_{ja}H_{ib}
                                  +\sum_k J_{jk}F_{ik}\right] .
 \end{aligned}                                                       \tag{4}
$$
与场腿不同，直接碰到一个指定标签时只有同址接合。其它项不变，包括 $i,j$ 重合的情形。取平方比后用同一可见 $C_{jl}$ 分部，给出 (2)，因为 $Z_1 U_{ii}d_{ii}^2=0$。对第一行直接用可见 $C_{jl}$ 分部则给出无条件的末式。这一步要对 $t_i$ 一同积分。

## 在有号一行移动时的差

对任意确定实表 $f$，同样的分部保留 $j$ 的位置，给出
$$
 \begin{aligned}
   &f_l\mathbb E_i U_{il}d_{il}^2+\sum_j f_j\mathbb E_i C_{jl}Q_{ij}\\
       &\hspace{8mm}
        =\sum_j f_j\mathbb E_i C_{jl}P_{ij}
              +\sum_{j,k}J_{jk}(f_j-f_k)
                             \mathbb E_i C_{jl} U_{ik}d_{ik}^2 .
 \end{aligned}                                                       \tag{5}
$$
当 $f$ 在 $a,b$ 都为零时，右端只在跨越 $f$ 的边上收费。这里是**一次**差，不能直接按 $|f_j-f_k|^2$ 求和。即使 $J$ 对称，交换 $j,k$ 也同时交换 $C,U$ 的端点。

在三维[二荷频率上界](../nullcone/band.md)的模型中，若两边相距 $R$，则 $\mathbb E U_{ij}$ 由同号腿迁移至多为 $C b_R^2$，(3) 右端也有同阶上界。只有把初项从该右端进一步分出，才会在 (1) 中得到更强的角流界。
