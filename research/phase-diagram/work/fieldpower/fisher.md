# 条件圆周的能量矩阵和双角协方差

研究推导，待复核。任意有限简单铁磁图，度和键强有界，$N\ge3$。场 $hX$，$0<h\le1$。令 $a_i=X_i^2+Y_i^2$ 是第一块圆周的平方半径，$b_i=1-a_i$ 是正交补的平方半径；本页原场只在第一块。用
$$
                  t_i=\log(a_i/b_i)
$$
作坐标，将 $a$ 的边缘分布在这些坐标中记作 $\lambda$。以下 $\partial_i$ 都是对 $t_i$ 微分。给定 $a$，单位角记为 $\omega_i$。令
$$
  X_i^\circ=\langle\omega_i\rangle_a,\quad
  Q_i=\langle\omega_i^2\rangle_a,\quad
  C^\pm_{ij}=
     \begin{cases}
       \langle\omega_i\omega_j\rangle_a & (+),\\
       \langle\omega_i\bar\omega_j\rangle_a & (-),
     \end{cases}\qquad
  R_i=(X_i^\circ)^2,\qquad A_{ij}=C^+_{ij} C^-_{ij}-R_i R_j .
$$
实际每点磁化还要乘回半径。以下 $\mathbb E$ 表示积分 $\lambda$。

## 一个有界的平均矩阵

在第一块的配分 $Z_1(a)$ 中按普通边及场腿的指数展开，以 $n_i$ 为各点的半度数，场腿也计入。角积分后各项非负，半度数为整数，给出归一概率。定义
$$
                      H_{ij}=b_i b_j\operatorname{Cov}_a(n_i,n_j).
$$
则 $H$ 逐项非负，且有实对称矩阵比较
$$
                 \boxed{\qquad 0\preceq\mathbb E H\preceq C I .\qquad}       \tag{1}
$$
特别在齐次偶周期图，$\sum_j\mathbb E H_{ij}\le C$。异点时
$H_{ij}=a_i b_i a_j b_j\partial_{a_i}\partial_{a_j}\log Z_1$，所以这是有场下条件角能量协方差的整行控制。第一块取任意非负有界场表，或者第二块也有同向有界场时，(1) 仍成立。

确实，记 $\lambda$ 在 $t$ 坐标下的密度为 $\rho$。按球面投影，
$$
           \rho\ \propto\ Z_1(a) Z_2(b)
                               \prod_i a_i b_i^{(N-2)/2}.
$$
两块的配分在各自的平方半径上都是非负幂级数。记第二块半度数为 $n_i'$。因 $\partial_i\log a_i=b_i,\ \partial_i\log b_i=-a_i$，
$$
   \nabla^2\log\rho
      =H+\big(a_i a_j\operatorname{Cov}_b(n_i',n_j')\big)_{ij}
             -\operatorname{diag}\!\left(
                 a_i b_i(N/2+\mathbb E_a n_i+\mathbb E_b n_i')\right)
      \succeq H-CI .                                                 \tag{2}
$$
每点半度数的前两阶矩有统一上界，把该点邻边和场放大一倍只改变有界作用即可。第二块只用协方差矩阵半正定，不需要各项非负。第一块的异点混合偏导非负由 Ginibre，故得 $H_{ij}\ge0$。在 (2) 中积分并用
$\mathbb E\nabla^2\log\rho=-\mathbb E[(\nabla\log\rho)(\nabla\log\rho)^\mathsf T]$
即得 (1)。固定有限图中密度有指数尾，各阶所需积分可先截断再取极限。

## 角响应的矩阵比较

记 $J_{ij}^{R}=\partial_j R_i$，则逐张表有
$$
             \boxed{\qquad
            \begin{pmatrix} A & J^{R}\\ (J^{R})^\mathsf T & 2H\end{pmatrix}
                    \succeq0 .
                      \qquad}                                       \tag{3}
$$
特别 $A_{ii}=Q_i-(X_i^\circ)^4$。用的是普通边**及**鬼点边的总次数，包含角真空中的闭圈。

按[双角 Gram](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，取两份独立圆周，角写成 $\alpha+\delta,\alpha-\delta$，把两份指数之和逐边展开。在含鬼点的总重数表 $m$ 下，记
$$
  B_m(k)=\int e^{\mathrm i k\cdot\alpha}
             \prod_e(\cos\nabla_e\alpha)^{m_e}\,d\alpha,\qquad
  T_i(m)=B_m(2e_i)/B_m(0).
$$
权以 $B_m(0)^2$ 乘各项展开系数为准。分母为零的表可忽略。只要 $m$ 的各点度数均偶，按每个欧拉回路定向便给 $B_m(0)>0$；有奇度时加偶荷也仍为零。各单层角积分实且非负。分别插入 $e^{2\mathrm i\alpha_i}$ 和 $e^{2\mathrm i\alpha_i+2\mathrm i\delta_j}$，对角积分直接换回两份原角，有
$$
           \mathbb E_m T_i=R_i,\qquad
           \mathbb E_m T_iT_j=C^+_{ij}C^-_{ij}.
$$
写 $d_j(m)$ 为该表在 $j$ 处半度数。$m$ 的分布与两个独立单份配分展开的次数相加相同，因为配分平方逐参数的系数相同。因此 $b_j d_j$ 的协方差矩阵为 $2H$。$T_i(m)$ 不含任何半径，故真实测试的导数
$\partial_j R_i=\operatorname{Cov}_m(T_i,b_j d_j)$。这就证明 (3)。

## 散度中可扣除的部分

取光滑有界实函数 $\phi_i$，令 $v_i=\phi_i(R_i)$、$q_i=\phi_i'(R_i)$。在 $[0,1]$ 上各函数及一阶导数有界即可。置
$D_v=-\rho^{-1}\sum_i\partial_i(\rho v_i)$。则
$$
 \boxed{\quad
    \mathbb E D_v^2\le C\sum_i\mathbb E v_i^2+
               \sum_{ij}\mathbb E H_{ij}
                            \big[2q_i q_j A_{ij}-v_i v_j\big] .
       \quad}                                                       \tag{4}
$$
这里和式中期望作用于包括方括号的整个乘积。确实，按[实散度的二次型](../resample/divergence.md#实散度的二次型)两次分部，
$$
          \mathbb E D_v^2=
             \mathbb E\left[\operatorname{Tr}((\nabla v)^2)
                              -v^\mathsf T(\nabla^2\log\rho)v\right].
$$
取 (3) 的一对中心随机列为 $(P,L)$，把第一列逐项乘 $q_i$，另取独立副本 $(P',L')$。则
$$
    \operatorname{Tr}((\nabla v)^2)
        =\mathbb E_m[(P\cdot L')(P'\cdot L)]
        \le\mathbb E_m(P\cdot L')^2
        =2\sum_{ij}q_i q_j A_{ij}H_{ij}.
$$
与 (2) 合并即得 (4)。

例如 $\phi_i(R)=R^\lambda$，$\lambda>0$ 时，可以直接在严格正的内点计算，或先给 $R$ 加正数。固定有限图中 $R_i$ 与 $a_i$ 的比有正的上下界，其余半径导数按配分级数处理，故在 $t$ 坐标的分部可传极限。对一个点对，若
$$
   \frac{C^+_{ij} C^-_{ij}}{R_i R_j}\le 1+\frac1{2\lambda^2},
$$
它在 (4) 的方括号就不为正。由 (3) 的对角比较，只需两端都有
$Q_i/(X_i^\circ)^4\le1+1/(2\lambda^2)$。目前缺少的是在大比值处将 $H_{ij}$ 的平均行和与这一删项同时使用。
