# 两组精确散度之差的二阶公式

沿用[次数速度与整体旋转](mixed-gram.md)的四维二分图，只在 $\mathcal B$ 上有 $y$ 轴场 $h=l+r$。以下给出两个误差 $U_f,V_f$ 的精确关系。它还能说明为什么它们对同一个无场平面子空间的投影相同。

## 无外场方向的两端游走

对任意两点 $i,j$，令 $\phi_i^{e_j}(\nu)$ 为[次数递推](fock.md#只读总次数的速度)取单点源 $e_j$ 的值，作对角算子，记
$$
            K^*_{ij}(\nu)=\phi_i^{e_j}(\nu),\qquad
            W_{ij}=K^*_{ij}(N)E .
$$
这里星号是名称的一部分，$N$ 表示各点总次数算子族。则 $W_{ij}=W_{ji}$。事实上 $\phi_i^{e_j}$ 对任意从 $i$ 到 $j$ 的游走求和，分子为边权 $b$ 的乘积，点 $s$ 共访问 $n_s$ 次的分母为 $(\nu_s+2)_{n_s}$，用上升阶乘且计两个端点。游走反向不改权。

对 $i\in\mathcal B$，
$$
 \boxed{\quad
   \sum_{j\in\mathcal B}D_{j,x}^*W_{ij}=x_iE,\qquad
   \sum_{j\in\mathcal B}D_{j,y}^*W_{ij}=y_i E-\tfrac12 V_i^h .
       \quad}                                                      \tag{1}
$$
其中 $V_i^h=\phi_i^h(N)E$。第一式可由[单色散度解](gram-current.md#单色端点)直接得到。给出两个坐标统一的验证。令 $a=x$ 或 $y$，$h^x=0,h^y=h$。由反向递推，
$$
 \sum_{j\in\mathcal B} M_{j,a}(N_j+2)K^*_{ij}(N)
    =M_{i,a}+\sum_{k\in\mathcal A,j\in\mathcal B}
                                  b_{jk}K^*_{ik}(N) M_{j,a}.
$$
这是将 $M_{j,a}$ 向右移，消去 $K^*_{ik}(N+e_j)$ 中的一次平移。另一方面，对 $k\in\mathcal A$，
$$
 \sum_{j\in\mathcal B} b_{jk} M_{k,a}^* K^*_{ij}(N)E
      =(N_k+2) K^*_{ik}(N) M_{k,a}^* E
      =\sum_{j\in\mathcal B} b_{jk} K^*_{ik}(N) M_{j,a}E .
$$
第一步在 $K^*_{ij}(N+e_k)$ 上按首步递推，$k\ne i$；第二步用了 $h_k^a=0$。两式相减后，$D^*$ 的场项恰给 $-\tfrac12\phi_i^{h^a}(N)E$，得 (1)。

## 截断差

$D_{i,x},D_{j,y}$ 彼此对易，伴随也对易。把 (1) 代入[混合交量](mixed-gram.md#只余混合误差)的两组散度，在第二项交换 $i,j$，得到
$$
       \boxed{\quad U_f-V_f=-2\sum_{i,j\in\mathcal B}
                      (f_i-f_j)D_{i,x}^*D_{j,y}^* W_{ij}.\quad}     \tag{2}
$$
因此差与每个被全部 $D_{j,y}$ 消去的测试正交。还可不经投影，直接代入有界次数的任意全纯多项式。这些游走核在固定图上逐次数有界，且指数级数有阶乘尾，故对它们作用任意固定阶的导数和伴随都合法。

取 $g$ 是另一份在两端取相同规定值的截断。则
$$
    [U_f-V_f,V_g]
       =-2\sum_{i,j\in\mathcal B}(f_i-f_j)
                           [W_{ij},D_{j,y}D_{i,x}V_g].                 \tag{3}
$$
由[旋转流 (2)](mixed-gram.md#两个散度)，$V_g$ 是
$$
            b_{sk}b_{kt}(g_s-g_t)(N_k+2)^{-1}
                        (x_s y_t-y_s x_t) E
$$
对 $s,t\in\mathcal B,\ k\in\mathcal A$ 的和。对这一项，$D_{i,x}$ 在 $i\not\sim k$ 时给零，因它和 $N_k$ 对易，且没有乘法坐标在 $i$。同理可把 $D_{j,y}$ 移到前面。因此 (3) 中只读**同一颗星上两点**的 $W_{ij}$。特别地如果每个 $k$ 都至少有一列 $f,g$ 在其 $\mathcal B$ 邻点上恒定，就有 $[U_f-V_f,V_g]=0$。

这里的局部性只对第二个向量取旋转流成立。若将它换为次数流，$(N_k+2)^{-1}$ 以外还出现整条游走的次数乘子，不能直接截掉远项。并且单个 $W_{ij}$ 的平均不带任何端场的因子，单用 (3) 的支撑还不能控制[显著样本上的负内积](mixed-gram.md#在实际柱上)。
