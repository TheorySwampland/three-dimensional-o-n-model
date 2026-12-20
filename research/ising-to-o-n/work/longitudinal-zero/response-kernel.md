# 把四点检验放回无插入的次数律

用[实轴角流](scalar-gram.md)的记号。$p$ 的无插入概率为
$$
         \pi(p)=a_p^2 B_p/\mathcal Z .
$$
本页把 (5) 的四种径向协方差换成 $\mu_p$ 的普通标量协方差，再把 $a_{p-e_k}a_{p-e_d}$ 的非对角权换成 $\pi$。最后只用无插入次数表和给定该表后的一张实标量图，不出现全纯导数、负次数或极点附近的倒数。

## 单点估计

设图的最大度和最大边强有固定界。外场只在 $\mathcal B$ 非负，允许任意大。令
$$
            L_{ij}(p)=\operatorname{Cov}_p(T_i,T_j)\ge0 .
$$
这是因为 $T$ 变量本身满足 FKG。下面的常数均与图、次数和场强无关。

设 $k\in\mathcal A$，$p_k\ge1$，$i\ne k$。则
$$
      m_i(p-e_k)\le C m_i(p),\qquad
      L_{ij}(p)\le C L_{ij}(p-e_k) \quad\text{对任意 }i,j .
                                                                    \tag{1}
$$
第一式在 $T_i$ 的非归一化期望中取绝对值变量 $|T_k|$，对符号用高温展开。因 $k$ 上无场，固定其它点绝对值后，与 $|T_k|$ 有关的因子双向可比于
$$
            (1-T_k^2)^{p_k}
                   \sum_{s=0}^{\deg k} c_s |T_k|^s,\qquad c_s\ge0 .
$$
具体如[强场的单步比较](checkerboard.md#强场的单步比较)，把 $\tanh$ 换成线性因子，$\cosh$ 的积有界。把 $p_k$ 换成 $p_k-1$ 后，每个单项的积分至多变成原来的 $1+(s+1)/(2p_k)$ 倍。分母只会增加，即得第一式。

第二式以 $\mu_{p-e_k}$ 为基准。乘上 $t_k=1-T_k^2$ 并归一，所得密度比至多为常数，因为 $k$ 的单点邻场有界且 $p_k-1\ge0$，故 $\langle t_k\rangle_{p-e_k}\ge c>0$。分解协方差为给定 $T_k$ 后的协方差的平均与两条件均值的协方差。前项的被积函数由 FKG 非负，且条件律在倾斜前后相同。后项将两个条件均值看成 $T_k$ 的函数，都是不减的，因为增大 $T_k$ 只给其它点增场。若有指标是 $k$，相应函数就是恒等函数。用两个独立 $T_k$ 的差乘积来写后项，被积函数亦非负，因此最多付两次密度比上界。

## 有界的局部替代

在 (5) 的两个星 $\{i,k\}$ 和 $\{j,d\}$ 中，假设 $\operatorname{dist}(i,j)>3$。令
$$
  u_+=t_i,\quad u_-=1/t_k,\qquad
  v_+=t_j,\quad v_-=1/t_d,\qquad p_k,p_d\ge1 .
$$
则
$$
       \frac{|\operatorname{Cov}_p(u_\sigma,v_\tau)|}
             {\langle u_\sigma v_\tau\rangle_p}
             \le C \sum_{x\in N_i,\,y\in N_j} L_{xy}(p),
 \qquad
     N_a=\{x:\operatorname{dist}(x,a)\le2\}.                                    \tag{2}
$$
这里允许 $h_i,h_j$ 任意大。

具体地，对单点 $a$，把 $g_a(T_a)=1-T_a^2$ 或 $(1-T_a^2)^{-1}$ 改成给定其它点后的均值 $F_a(H_a)$，其中
$H_a=h_a+\sum_{z\sim a}J_{az}T_z$。倒数只用于 $p_a\ge1$。对该邻场值，
$$
      |F_a'(H_a)|\le2 F_a(H_a).
$$
这是对有界自旋的指数倾斜求导。因 $H_a$ 的变化范围有固定长度，故 $F_a/\langle g_a\rangle_p$ 具有固定的正上下界和固定的 Lipschitz 常数。若选 $t_i$ 且 $h_i$ 有固定界，也可直接用它本身，其归一化后 Lipschitz 常数有界。对分开的两个点同时作单点替代时，两点给定其余变量后独立，保持乘积的均值。于是分母至少为两均值之积乘固定正常数。两个替代函数分别只读各自邻点，归一化后可用
$$
       |\operatorname{Cov}_p(F,G)|\le
           \sum_{x,y}\operatorname{Lip}_x(F)
                       \operatorname{Lip}_y(G)\,L_{xy}(p).
$$
确实各取 Lipschitz 常数加权的坐标线性和 $A,B$，则 $A\pm F,B\pm G$ 都递增，配对四个符号用 FKG 即得。这就证明了 (2)。

## 未插入的次数表

若 $J_{ij}=\lambda_i\lambda_j J^0_{ij}$，$0<\lambda_i\le1$，$J^0$ 和度均有固定界，则距大于三的 $i,j\in\mathcal B$ 满足
$$
   \boxed{\quad
       (-G_{ij})_+
           \le C\lambda_i\lambda_j\sum_p\pi(p)
                     m_i(p)m_j(p)\sum_{x\in N_i,y\in N_j} L_{xy}(p) .
        \quad}                                                       \tag{3}
$$
右侧 $\pi$ 正是本页开头的同一个概率。由[四项式 (5)](scalar-gram.md#两个不同点)去掉非负乘积，用 (1) 第一式、增加次数的单调性及 (2)，将 $-F_{ij;kd}(p)$ 上界为
$C m_i(p)m_j(p)\sum L_{xy}(p)$。用
$$
          2a_{p-e_k}a_{p-e_d}
                          \le a_{p-e_k}^2+a_{p-e_d}^2 .
$$
在第一项把 $p$ 改成 $p-e_k$，由 $B_p\le B_{p-e_k}$、磁化单调性及 (1) 第二式，所需全部因子至多付出常数。第二项同理。用度界及 $b_{ik}b_{jd}\le C\lambda_i\lambda_j$ 得到 (3)。

## 不用传播率的充分条件

用[棋盘端场](checkerboard.md#取样)的原柱样本和[条件三分量图](scalar-gram.md#只保留远处的负部)。取整数层号 $z_i$。令
$$
        d_{ij}=\big|[z_i]-[z_j]\big| ,
$$
其中方括号表示到中段内一条长度与 $n$ 同阶的较小闭区间的最近点。在该区间内作线性过渡，端点距中段外各至少两层。用横线表示对原柱条件环境的平均。若中心异常，沿选定样本必有
$$
 \boxed{\quad
      \overline{\sum_p \pi(p)
       \sum_{i,j\in\mathcal B} d_{ij}^2 \lambda_i\lambda_j
             m_i(p)m_j(p)\sum_{x\in N_i,y\in N_j} L_{xy}(p)}
                            \ge c n^2\Gamma .
         \quad}                                                      \tag{4}
$$
这是 (3) 及[远项必要条件 (7)](scalar-gram.md#只保留远处的负部)的直接推论，二分图同色点没有三步距离。另一方面，中段中
$$
         \overline{\sum_p\pi(p)
               \sum_{i\in B}\lambda_i m_i(p)}
                =\sum_{i\in B}\mathbb E T_i\le C n^2\Gamma/b_n ,
                       \qquad b_n\to\infty .
$$
故对 (4) 左侧若有按后一式左侧的固定倍数上界，已足以排除异常。

还可删去所有距离不大于 $R_n$ 的项，只需 $R_n^5=o(b_n)$，并使线性过渡带到中段外的距离至少 $R_n$。因为三维半径 $R_n$ 内的点数至多 $C R_n^3$，$d_{ij}\le R_n$，其余因子用 $m_j\le1$、$L_{xy}\le1$，且此时 $d_{ij}\ne0$ 的近点都在中段。故这些项之和为 $o(n^2\Gamma)$。以上没有控制剩下的标量协方差。
