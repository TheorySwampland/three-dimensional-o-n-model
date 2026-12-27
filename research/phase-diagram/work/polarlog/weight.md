# 撤场时保留条件行和的对数坐标方差

研究推导，待复核。取[对数坐标](axis.md)的有限图，保留正交于最后一轴 $T$ 的任意实场。先在 $T$ 上取非负场 $h_i$。用该文 (2) 中删去一个点的
$$
                b_i=h_i+\sum_j J_{ij}\langle T_j\rangle_{-i}.
$$
这里是**给定可见表**后删除符号点 $i$ 的均值。对只用 $h_i>0$ 位置的记录 $Y_{ib}=\log|s_i^b|$ 有
$$
        \boxed{\quad
          \operatorname{Var}_\mu F(Y)
             \le C\sum_i\mu\left[\frac{b_i}{h_i}
                                         |\nabla_{Y_i}F|^2\right].
            \quad}                                                   \tag{1}
$$
确实[对一个坐标配对](axis.md#对一个坐标配对)时 $b_i$ 在整颗星的中心不变，可把 (4) 左边多除以 $b_i$。该处平方分子中的 $m_i^2\lesssim t_i^4 b_i^2$，右侧仅需 $t_i^4 b_i$。隐轴项同样用 $m_i\le C b_i t_i^2$ 后调用单点 Hardy。将这个因子移入第二个 Cauchy 因子即得 (1)。

## 零场的极限

现在 $T$ 轴无场。给定其它坐标，写 $K_{jk}=\langle T_j T_k\rangle$ 为条件符号核。任取确定正表 $u$，则
$$
 \boxed{\quad
    \operatorname{Var}_\mu F(Y)
       \le C\sum_i\mu\left[|\nabla_{Y_i}F|^2
              \left(1+\sum_{j,k}J_{ij}K_{jk} u_k/u_i\right)\right].
       \quad}                                                        \tag{2}
$$
在 (1) 取 $h_i=\epsilon u_i$ 后送到零，删点二点不超过原条件二点，由 Griffiths 即得。可将测试支撑外的 $u_k$ 再送零。若 $|\nabla_{Y_i}F|\le d_i$ 为确定上界，取 $u=d$ 的正逼近，则
$$
               \operatorname{Var}_\mu F
                   \le C\left(\sum_i d_i^2+
                        \sum_{i,j,k} d_i d_k J_{ij}\mu(T_jT_k)\right).
                                                                      \tag{3}
$$
因此在三维零场平移不变态 $m_*=0$ 上，对边长 $R$ 的立方盒中任意一套绝对值对数的平均，方差至多 $C X_{2R+2}/R^3$，$X$ 是原磁化率的盒和。对有限支撑测试可先在周期上取支撑外 $u=0$ 的极限，再送周期趋于无穷。近坐标零点的对数矩由局部条件密度统一控制。整个证明没有用多分量的径向格条件。

## 留一张圆周表

若测试只读含 $T$ 的一张坐标平面长度 $r_i$ 的对数，则 (2) 中 $|\nabla_{Y_i}F|^2$ 可换成 $|\partial_{\log r_i}F|^2$，因为 $\sum_{b\in P}(|s_i^b|^2/r_i^2)^2\le1$。在两轴都无场的情况下，按条件期望还可将 $K_{jk}$ 换成
$$
                   \tfrac12 r_j r_k G^r(j,k).
$$
这里 $G^r$ 就是固定长度后的普通圆周点积。对 $j=k$ 同样成立。若普通图为零磁化周期极限且无其它场，用[条件角高矩](../anisotropy/clock.md#结论)即有对任意二的幂 $l>1$，
$$
 \operatorname{Var}_\pi F
     \le C_l\sum_{i,k}d_i d_k(1+|i-k|_\infty)^{-1/l},
 \qquad d_i=\|\partial_{\log r_i}F\|_{2l^2/(l^2-1)}.
$$
这是对 (2) 逐项用 Hölder，再选 $u=d$。传极限时可直接用周期角高矩，不必交换条件核与全格极限。
