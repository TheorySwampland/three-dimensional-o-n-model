# 给出贴邻外角以后，单枚消矩预测的三次展开

**条件原格定理，研究推导待复核。** 采用[消矩读数](highpass.md)的三维最近邻 $\beta_\chi$ 全格零场自由 XY、H。无须磁场全格距假设。取小的最高精度 $\lambda>0$，各个 $0\le t\le\lambda$ 读出同一有限表
$$
                     Y_j=\sqrt t\,U_j+N_j ,
$$
$N$ 为独立标准高斯。以一枚根 $i$ 为中心，取[前三阶系数](array.md)的盒 $Q$，记全部真外角为 $W$，$D$ 为所用支撑可能碰到 $Q$ 的索引表。$W$ 可以包含距报告支撑一格处的真角。记
$$
       C_{ij}=E[U_i U_j],\qquad
       K_{i,jkh}=\kappa(U_i,U_j,U_k,U_h).
$$
这些系数用**无条件全格律**计算，取其在 $D$ 上的子表，矩阵乘法也先在 $D$ 内做。$H_3(y)$ 是标准高斯的三阶 Hermite 张量。

## 结论

有固定 $0<b<1$、$\epsilon>0$ 及足够大的消矩阶 $J_0$。令
$$
      l=\lambda^{-b},\qquad
      H_i(t,y)=\sqrt t\,(Cy)_i+
          t^{3/2}\left(\frac{\langle K_i,H_3(y)\rangle}{6}
                            -(C^2 y)_i\right).
$$
对任意固定 $J\ge J_0$，$Q$ 取半边长在 $[ls,2ls]$ 的上文盒。则有
$$
   \boxed{\quad
      \|E[U_i\mid Y_D,W]-H_i(t,Y_D)\|_2
                                \le C\lambda^{3/2+\epsilon} .
                    \quad}                                         \tag{1}
$$
同一展开适用于给出全部 $Y$ 及任意 $W$ 的函数后的预测，因为其余信号只用 $W$，私有噪声互相独立，且右侧多项式只用 $Y_D$。估计在**真实报告律**下成立。

取[两种预测单位](highpass.md#两种单端估计)中的 $\gamma>1/2$。可选参数为
$$
       \frac1{2\gamma}<b<1,\qquad
       8\epsilon<\min\{2b\gamma-1,\ b\gamma-1/2,\
                          b(2\gamma-1)/2,\ (1-b)/4\}.
$$
固定很小的 $0<\xi<\epsilon/4$，在[前三阶系数 (1)、(2)](array.md#结论)中先取 $K\ge4$ 使 $K(1-b)/4>3$、$A b>3$，再取 $J\ge J_0$。仅在恢复误差中要求正幂，不追求最优 $\epsilon$。

## 先用高斯参考

采用[贴邻外角密度](pocket.md)的 $p_t,n_{i,t},t_*$，本节范数在 $P\otimes\gamma_D$ 中计算。置 $\sigma=(1-b)/4$，则 $(t/t_*)^{1/2}\le C\lambda^\sigma$。在任意预先给定的高固定阶 $p$ 下有
$$
       \|p_t-1\|_p\le C_p\lambda^\sigma,\qquad
                  \sup_j\|n_{j,t}\|_p\le C_p .                     \tag{2}
$$
对 $Y_D$ 的坐标记 $a_j^*=y_j-\partial_{y_j}$，这是 Gaussian Hermite 多项式的创生算子。考察
$$
                       n_{i,t}-\sqrt t\sum_{j\in D} C_{ij}a_j^*p_t .
$$
它在第 $k$ 阶的 Hermite 系数张量为
$$
              \frac{t^{k/2}}{k!}\big(E[H_{i,P}\mid W]\big)_{P\in D^k}
$$
其中 $H_{i,P}$ 为[根与其余位置的积减一次配对](array.md#结论)，与本页多项式 $H_i(t,y)$ 的记号分开。此式直接由 $\rho_t$ 的生成函数和创生一次添加一枚标签，或分部积分得到。

第 $K$ 阶以上的尾的二阶范数至多 $C\lambda^{K\sigma}$。确实 $n_{i,t}$ 用[降精度](pocket.md#降低精度)，$p_t$ 的第 $k$ 阶受 $\sum_j C_{ij}a_j^*$ 作用时至多放大 $\sqrt{k+1}\,\|C_{i,\cdot}\|_2$，行范数一致有界。与几何尾合用即得。零阶至三阶中先在第三阶扣去确定均值 $t^{3/2}\langle K_i,H_3(y)\rangle/6$。由上述系数界及 Hermite 等距，剩余的费用逐阶至多
$$
             C\left(l^{-A}+\sqrt\lambda\,l^{-2\gamma+\xi}
             +\lambda\,l^{-\gamma+\xi}
             +\lambda^{3/2}l^{-(2\gamma-1)/2+\xi}\right).
$$
其余固定 $4\le k\le K$ 至多 $C_k\lambda^{k/2}l^{(k-3)/2+\xi}$。所有这些量均为 $O(\lambda^{3/2+2\epsilon})$。于是
$$
        n_{i,t}=\sqrt t(C y)_i p_t-t\sum_j C_{ij}n_{j,t}
                    +\frac{t^{3/2}}6\langle K_i,H_3(y)\rangle
                    +O_{L^2}(\lambda^{3/2+2\epsilon}) ,             \tag{3}
$$
其中使用了 $\partial_j p_t=\sqrt t\,n_{j,t}$。

## 消掉邻点的分子

若 $j$ 距根不超过 $l/4$ 个表单位，则
$$
                   n_{j,t}=\sqrt t(Cy)_j+
                                O_{L^2}(\lambda^{1/2+2\epsilon}) .
$$
确实，同一盒中该根也离边界有固定比例余量。零阶、一阶用[前三阶系数 (1)](array.md#结论)，第 $2\le k\le K$ 阶用该文 (2)，上界 $C_k\lambda^{k/2}l^{(k-1)/2+\xi}$，其余仍用几何尾。离根更远的 $j$ 在 (3) 中的总和可用 (2) 和 $C_{ij}$ 的高次衰减任意压低到所需幂，这一步只须把预定 $J_0$ 取大。

所以 (3) 中 $-t\sum C_{ij} n_{j,t}$ 可换成 $-t^{3/2}(C^2y)_i$。由[前三阶系数 (1)](array.md#结论)，$\|K_i\|_{\rm HS}\le C l^\xi$，故第三阶 Hermite 项在高斯四阶范数下至多 $C l^\xi$。$(C^2y)_i$ 的四阶范数也有一致上界。由 (2) 及 $\sigma-b\xi>2\epsilon$，给这两项补上一份 $p_t$ 的代价至多 $C\lambda^{3/2+2\epsilon}$。于是
$$
                \|n_{i,t}-H_i(t,\cdot)\,p_t\|_2
                                   \le C\lambda^{3/2+2\epsilon}.    \tag{4}
$$

## 真实分母

在 $p_t\ge1/2$ 上，真实报告及 $W$ 下的误差平方积分至多 (4) 平方的两倍。在 $p_t<1/2$ 上，(2) 给出的真实概率至多 $C_p\lambda^{p\sigma}$，可预先取 $p$ 使 $p\sigma>10$。真实律下 $n_{i,t}/p_t$ 的四阶范数由单根矩及条件 Jensen 有界。$H_i(t,Y_D)$ 的真实四阶范数也有界，由固定阶高斯多项式的八阶矩、上述系数界和 $p_t$ 的二阶界即可。故坏部分用 Cauchy 足够。得到 (1)。
