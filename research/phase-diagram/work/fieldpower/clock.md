# 被动次数逆向鞅的二阶时间式

研究推导，待复核。以下把[增大自环](precision.md)时一项平方的曲率写成条件普通半度数的方差。公式只需单点总次数，不读颜色。对不同点施加任意有符号实系数时仍保留二次型。

## 两个方向的速率

沿用[真实半径下的 Poisson 钟](radius.md)。记 $B_0(m)$ 为被动配分在单项式 $\prod_j b_j^{m_j}$ 上的系数，$m$ 只计普通边及场腿的半度数。令
$$
   B_t(n)=\sum_{m\le n} B_0(m)
                      \prod_j\frac{t^{n_j-m_j}}{(n_j-m_j)!},
 \qquad
   Z_t(n)=\int \prod_j b_j^{n_j+d/2-1} e^{-t\sum_j b_j}
                                                   \,d\pi(a) .
$$
$d\pi(a)$ 是活动圆周配分乘 $\prod_j da_j$ 再乘固定归一化常数，使 $p_t(n)=B_t(n)Z_t(n)$ 为概率。允许在活动配分上预加任意固定同号荷，然后调整总归一。取 $t\ge t_0>3\beta$。下标 $+i,-i$ 表次数升降一，$B_t$ 的负下标取零。省略时间，令
$$
  r_i=Z_{+i}/Z,\quad r_{ij}=Z_{+i+j}/Z,\qquad
  l_i=B_{-i}/B,\quad l_{ij}=B_{-i-j}/B .
$$
于是 $r_i=\mathbb E[b_i\mid n]$，$r_{ij}-r_i r_j=\operatorname{Cov}(b_i,b_j\mid n)$。$m$ 给定 $n$ 时按 $B_t(n)$ 的各被加数归一，记普通次数协方差阵为 $C^0(n,t)$。有
$$
      l_i=\frac{n_i-\mathbb E[m_i\mid n]}{t},
      \qquad l_i l_j-l_{ij}
               =\delta_{ij}\frac{l_i}{t}-\frac{C^0_{ij}}{t^2}.
                                                                    \tag{1}
$$
第一式选一次自环，第二式在同时选两次时须按下降阶乘计数。

取 $F=F(n,t)$ 为逆向鞅，即 $B_t F$ 和 $B_t$ 同样满足
$\partial_t B=\sum_i B_{-i}$。例如可以取[总表权](radius.md#固定半径的次数过程) $W_x$，也可在 $t_0$ 指定任意有界函数，再将 $B_{t_0}F$ 作与 $B_{t_0}$ 同样的独立卷积。记
$$
     D_i F=F_{+i}-F,\qquad d_i F=F-F_{-i},\qquad
     \mathcal L F=\sum_i(r_iD_i F-l_i d_i F) .
$$
在 $n_i=0$ 约定 $d_i F=0$。$\mathcal L$ 是固定时刻可逆的计数生成元，因 $p r_i=(p l_i)_{+i}$。

## 两个平方恒等式

记 $\mathbb E$ 为 $p_t$ 下的期望。置
$$
 \begin{aligned}
     V&=\mathbb E F^2,\qquad I=\mathbb E\sum_i r_i(D_i F)^2,\\
     S&=\mathbb E\sum_{ij}r_{ij}(D_iD_j F)^2,\\
     A&=\mathbb E\sum_{ij}(r_{ij}-r_i r_j)D_i F D_j F,\qquad
     B=\mathbb E\sum_{ij}(l_i l_j-l_{ij})d_i F d_j F,\\
     J&=\mathbb E\big[(dF)^\mathsf T C^0 dF\big].
 \end{aligned}
$$
单字母 $B$ 只在下列标量公式中表示二次型，系数仍写 $B_t(n)$。则
$$
   \boxed{\begin{aligned}
        -V'&=I,\qquad B=I/t-J/t^2,\\
        -I'&=S+2B,\\
        \mathbb E(\mathcal L F)^2&=S+B-A.
   \end{aligned}}                                                     \tag{2}
$$
特别有
$$
   \boxed{\qquad
      (t^2 I)'=2J-t^2 S,\qquad
      -I'=\mathbb E(\mathcal L F)^2 + A+I/t-J/t^2 .
         \qquad}                                                      \tag{3}
$$
$A,S,J$ 都非负。这里 $J$ 保留了普通次数的**条件**协方差，没有把它当成独立自环的对角方差。

为证第一式，对 $V$ 求导用
$$
             \partial_t F=-\sum_j l_j d_j F,\qquad
                  \partial_t Z_t=-\sum_j (Z_t)_{+j}
$$
再移位即可。(1) 和详细平衡给 $B$ 的表示。对 $I$ 中的 $p r_i=B_t (Z_t)_{+i}$ 求导给
$$
      \mathbb E\sum_{ij} r_{ij}
                   \big[(D_iF)_{+j}^2-(D_iF)^2\big].
$$
而 $D_i\partial_t F$ 中，对 $d_j F$ 用 $D_i$，保留 $l_j$ 不动，移位后给
$-2\mathbb E\sum_{ij} r_{ij}(D_i F)_{+j}D_iD_j F$。两项合并为 $-S$。其余项为
$$
          -2\mathbb E\sum_{ij} r_i D_i F
                         [(l_j)_{+i}-l_j]\,(d_j F)_{+i} .
$$
在 $i$ 处移位，利用 $l_i(l_j)_{-i}=l_{ij}$，即 $-2B$。当 $n_j=0$ 时相应 $l_j$ 为零，因此前述差分在负下标处的约定不影响计算。

展开 $\mathbb E(\mathcal L F)^2$。只含正向的项为
$\mathbb E\sum r_{ij}D_iF D_jF-A$。只含逆向的项为
$\mathbb E\sum r_{ij}(D_i F)_{+j}(D_j F)_{+i}+B$。混合项为
$-2\mathbb E\sum r_{ij}(D_i F)_{+j}D_j F$，对称化后便得到 (2)。固定图及时间紧区间时，$r_i\le1$，$l_i\le n_i/t$。所举的 $F$ 有界或按总次数至多多项式增长，由高斯单点估计和逆向鞅给出。全部次数有任意固定指数矩，故上述逐项微分、移位均合法。

## 条件于全部真实半径

若固定 $a$，上式中的 $Z_t$ 改为被积式乘与 $n,t$ 无关的归一化因子，则 $p_t=\mu_t^a$，且 $A=0$。仍取 $F=W_x$，记这次的 $I,J$ 为 $I_a,J_a$。给定任意 $T\ge t_0$，
$$
     \boxed{\quad
         \operatorname{Var}_{\mu_T^a} W_x
              \le \frac{t_0^2}{T} I_a(t_0)
                        +2\int_{t_0}^\infty \frac{J_a(t)}{\max(T,t)}\,dt .
              \quad}                                                 \tag{4}
$$
因固定真实半径后 $W_x$ 依平方均值趋于 $\bar W_x(a)$，见[逆向鞅的无穷时间端](radius.md#固定半径的次数过程)，这里可在原来的论证中用高于二次的初值矩。将 (3) 首式右边去掉末项，除以 $t^2$，在 $[T,\infty)$ 积分并交换顺序即得。

(3) 和 (4) 给出需要额外控制的一项。即使在 $t$ 很大时，每处普通次数的均值很小也不直接控制 $J$，因为差分向量和普通次数协方差阵都依赖当前总表。

## 固定方向的普通次数方差

不加活动预荷。仍记 $C^0=C^0(n,t)$。在给定 $a$ 时，以 $H^0(a)$ 表示只在被动角图上抽普通次数 $m$ 所得的协方差阵，$R_b=\operatorname{diag}(b_i)$。有
$$
   \boxed{\qquad
   \mu_t^a C^0\preceq
       H^0-H^0(H^0+t R_b)^{-1}H^0
                           \preceq H^0\,,\ t R_b .
          \qquad}                                                     \tag{5}
$$
确实给定 $a$ 后 $n=m+K$，$K$ 由各处独立的 $\operatorname{Poisson}(t b_i)$ 组成，和 $m$ 独立。再给定 $n$ 后，$m$ 的条件律不读 $a$，由各项的 $b^n$ 因子相同即得。用 $n$ 估计 $m$，条件期望在每一方向的均方误差不超过最佳仿射估计。后者的线性部分为 $H^0(H^0+tR_b)^{-1}$，得到 (5)。右侧两个上界也可分别取线性部分为零、为恒等。

在三维最近邻偶周期上，任取非空确定子集 $S_0$ 及支撑在其上的确定实向量 $v$。有
$$
   \boxed{\qquad
          \mathbb E[v^\mathsf T C^0 v]
             \le\mathbb E[v^\mathsf T H^0 v]
             \le C\log^4(2+|S_0|)\,|v|^2 .
               \qquad}                                               \tag{6}
$$
右端不读体积和 $t$。第一步用 (5)。以下证明第二步，并说明去掉本点小半径因子时的费用。

在真实半径律上用[对数比值的分部](fisher.md#一个有界的平均矩阵)，以 $z_i=\log(a_i/b_i)$ 记坐标。对任意有界 Lipschitz 单变量函数 $g$，设 $D_{ag}$ 为对角元 $a_i g(z_i)$ 的对角阵，则
$$
       \mathbb E[v^\mathsf T D_{ag} H^0 D_{ag} v]
               \le C(\|g\|_\infty^2+\|g'\|_\infty^2)|v|^2.
                                                                    \tag{7}
$$
事实上 $\nabla_z^2\log\rho\succeq D_a H^0 D_a-CI_{\rm mat}$，$\rho$ 为 $z$ 密度。用分量 $v_i g(z_i)$ 的向量场作平方分部，散度平方非负，梯度阵为对角，便得 (7)。可先对 $g$ 平滑并在尾部截断。此处不需要普通次数协方差逐项非负。

还须处理未带 $a_i$ 的方向。保留真实自旋本身，令 $s_i^\perp$ 为被动块向量，
$$
     L_i=\tfrac12\left(f Z_i+\sum_{j\sim i}J_{ij}
                             s_i^\perp\cdot s_j^\perp\right).
$$
被动角配分对 $\log b_i$ 求两次微分给
$$
          H^0=\operatorname{Cov}(L\mid a)+D(a),
$$
$D(a)$ 是被动作用二阶导数的条件平均，支撑在对角线和最近邻上，算子范数一致有界。

取 $n\ge1$，此处暂用 $n$ 表示单个整数。用在 $1$ 处为一的 Legendre 多项式 $P_n$，设
$$
        e_n(a)=\mathbf1_{\{a\le1/2\}}\,
            \frac{P_n(1-4a)+P_{n+1}(1-4a)}
                         {2(1-a)^{d/2-1}},\qquad
                g_n(z)=\frac{1-e_n(a)}a .
$$
$e_n(0)=1$，在 $1/2$ 处连续。由 $|P_n|\le1$ 于 $[-1,1]$ 和多项式 Markov 导数界，
$\|e_n\|_\infty\le C$，$\|e_n'\|_\infty\le C(n+1)^2$。因 $da/dz=ab$，$g_n$ 及其 $z$ 导数的上界都是 $C(n+1)^2$。所以 (7) 估计了带 $1-e_n(a_i)$ 的部分。

给定 $i$ 以外的所有真实自旋，考察 $\mathbb E[e_n(a_i)L_i\mid (s_j)_{j\ne i}]$ 的分子。在本点展开实际局部指数，乘 $L_i$ 后再在每一块作本点方向平均。指数中小于 $2n-1$ 次的项都只给 $a_i$ 上次数小于 $n$ 的多项式，因为两块只留偶次，$L_i$ 在本点是一次。$e_n(a_i)$ 关于球面分割先验与这些多项式正交。局部作用及 $L_i$ 一致有界，分母一致离零，故该条件期望的绝对值至多 $C\exp[-c n\log(n+1)]$。

偶周期最近邻图的每一奇偶类在给定另一类自旋后，各点相互独立。于是分别在两类上作条件二次矩估计得到
$$
        \mathbb E\left(\sum_i v_i e_n(a_i)L_i\right)^2
              \le C[1+|S_0|e^{-2c n\log(n+1)}]|v|^2 .
$$
取 $n=\lceil C_0\log(2+|S_0|)\rceil$，$C_0$ 足够大。由 $H^0=\operatorname{Cov}(L\mid a)+D(a)$，上述余项的带权二次型至多 $C|v|^2$。再合用 (7) 及半正定性即证 (6)。

(6) 只对确定向量或与次数及真实半径都独立的向量成立。(3) 的 $dF$ 依赖当前总表，不能据此直接把 $J$ 换成 $\log^4(2+V)$ 倍的无权平方和。
