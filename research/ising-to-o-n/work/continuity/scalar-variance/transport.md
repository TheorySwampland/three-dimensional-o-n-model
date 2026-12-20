# 从 Ising 标记终点得到逐坐标有界的角度输运

在任意有限铁磁球面图上取 $N\ge2$，边权为 $\exp(J_{ij}s_i\cdot s_j)$，$J_{ij}=J_{ji}\ge0$，无自环。固定两个正交坐标，场在其上的分量分别为 $\ell_i,r_i\ge0$，其余分量的场任意。写
$$
 s_i=(a_i\sigma_i,b_i\tau_i,U_i),\quad
 a_i=\rho_i\cos t_i,\quad b_i=\rho_i\sin t_i,\quad
 \rho_i=\sqrt{1-|U_i|^2},\quad 0\le t_i\le\pi/2 .
$$
给定 $U$，原先验下各 $t_i$ 独立均匀，$\sigma_i,\tau_i$ 为独立公平号。给定 $U,t$，实际两份符号律是独立铁磁 Ising，参数如下文。记 $\mathbb E$ 为完整 Gibbs 期望，$\mathbb E_t$ 表示给定 $U$ 后在 $t$ 上取平均。对 $t$ 求导总保持 $U$ 不动。

## 结论

下文构造仅依赖 $t,U$ 的两个对称逐项非负矩阵 $K^1,K^2$。给定 $U,t$，记两套符号均值为 $M_i,N_i$，则有
$$
       (K^1\ell)_i=a_i M_i,\qquad
       (K^2r)_i=b_i N_i,\qquad
       \mathbb E K^1_{ij}=\mathbb E K^2_{ij}=K^\circ_{ij}.            \tag{1}
$$
$K^\circ$ 是原图的[标记开路核](../real-wick.md#被标记的一条路)，其它场不需要非负。特别地，如有一根垂直于全部场的空轴 $Y$，则 $K^\circ_{ij}=\mathbb E Y_iY_j$。

对任意实数阵列 $d,e$ 定义
$$
             M_i[d]=(K^1 d)_i/a_i,\qquad
             N_i[e]=(K^2 e)_i/b_i .
$$
端点用下文的连续版本。对任意有界测试 $F(U,t)$，只要求给定 $U$ 后关于 $t$ 为 $C^1$，有
$$
 \boxed{\quad
 \mathbb E_t\sum_i M_i[d]N_i[e]\,\partial_i F
          =\mathbb E_t F\,d^{\mathsf T}(K^2-K^1)e .
       \quad}                                                       \tag{2}
$$
只要相应量可积，也可再对 $U$ 平均。阵列 $d,e$ 允许只依赖 $U$。特别地，若 $0\le d\le\ell,\ 0\le e\le r$，则 $0\le M_i[d]N_i[e]\le M_iN_i\le1$。

若 $(\ell_i,r_i)=h_i(\cos\alpha,\sin\alpha)$，$h_i\ge0$、$0<\alpha<\pi/2$，写
$$
           Y_i=-\sin\alpha\,a_i\sigma_i+\cos\alpha\,b_i\tau_i .
$$
此轴垂直于所有场。任给 $0\le f_i\le1$，乘积 $\ell f$ 按点取值。则
$$
 \boxed{\quad
 \mathbb E F\sum_j h_j f_jY_j
      =\mathbb E\sum_i v_i(f)\partial_i F,\qquad
       v_i(f)=M_i[\ell f]N_i\in[0,M_iN_i].
       \quad}                                                       \tag{3}
$$
也可取 $v_i(f)=M_iN_i[r f]$。在第一种取法下，
$$
  \mathbb E[a_i M_i[\ell f]]
          =\cos\alpha\sum_j h_j f_j\,\mathbb E(Y_iY_j).
                                                                    \tag{4}
$$
(3) 在 $f=1$ 时是整体旋转，在 $f$ 不恒定时只改变选定的场，右边仍没有任何格点流项。

## 一、带终点标签的 Ising 符号

对给定 $0\le a_i\le1$，置
$$
 Z_1(a)=\mathbb E_0\exp\left(
        \sum_{i<j}J_{ij}a_i a_j\sigma_i\sigma_j+\sum_i\ell_i a_i\sigma_i
                           \right).
$$
$\mathbb E_0$ 是独立公平号先验。令 $a^{i,s}$ 只把第 $i$ 点改为 $s$。定义 $P_i^d$ 为下式的逐步展开，
$$
 P_i^d(a)=\int_0^{a_i}
       \left[d_i Z_1(a^{i,s})
           +\sum_j J_{ij}a_j P_j^d(a^{i,s})\right]\,ds .             \tag{5}
$$
在第一项停止，或在第二项沿一条边继续。长度 $n$ 的项由 $C\|d\|_\infty D^n$ 乘各路径的积分体积控制，其中取 $D$ 为最大加权度，并将沿路边权按长度求和。具体地，沿路径积分时 $\sum_i a_i$ 的累计下降量至多顶点数 $|V|$，故 $n+1$ 次积分的体积至多 $|V|^{n+1}/(n+1)!$。这给一致绝对收敛，也由同一迭代余项说明有界解唯一。由 (5) 得
$$
     \partial_{a_i}P_i^d=d_i Z_1+\sum_j J_{ij}a_j P_j^d,\qquad
                       P_i^d|_{a_i=0}=0.                            \tag{6}
$$
实际上 $P_i^d$ 解析，亦可从下文逐路径的幂级数得到。

当 $d=\ell$ 时，$Z_1 M_i$ 满足 (6)，因为微分后 $\sigma_i^2=1$，且 $a_i=0$ 时第 $i$ 个符号独立公平。因此 $P_i^\ell=Z_1 M_i$。按 (5) 的非负性，若 $0\le d\le\ell$ 则 $0\le P_i^d/Z_1\le M_i$。取
$$
         M_i[d]=P_i^d/Z_1,\qquad K^1_{ij}=a_i P_i^{\delta_j}/Z_1 .
$$

核的对称性可以在每条路径上验证。从 $i$ 到 $j$ 的一次完成展开，在每点 $x$ 有 $k_x$ 次访问（首尾都计）。写
$$
 a_x=s_{x,0}>s_{x,1}>\cdots>s_{x,k_x}>0 .
$$
每次到达 $x$ 时带入当时的振幅，第一次到达起点时缺少的 $a_i$ 恰由 $K^1$ 的分子补上。因此除以 $Z_1(a)$ 以前，这条路径的权为
$$
 \left(\prod_{\text{沿路边}}J_{uv}\right)
   \int Z_1\big((s_{x,k_x})_x\big)
       \prod_x\left[\prod_{j'=1}^{k_x}s_{x,j'-1}\,ds_{x,j'}\right].
                                                                    \tag{7}
$$
它只依赖访问次数及边的使用次数，反转路径不变。未访问点的振幅保持原值。第二套以 $b,r$ 代替 $a,\ell$，同样得到 $Z_2,Q_i^e,N_i[e],K^2$。

## 二、乘积的散度

固定 $U$，$t$ 的密度正比于 $Z_1(a) Z_2(b)$。将 (6) 用在两套符号上，得到
$$
 \begin{aligned}
 \partial_i(P_i^d Q_i^e)
    &=-b_i d_i Z_1 Q_i^e+a_i e_i P_i^d Z_2\\
    &\quad+\sum_j J_{ij}
                   (a_i b_j P_i^d Q_j^e-b_i a_j P_j^d Q_i^e).
 \end{aligned}
$$
对 $i$ 求和，第二行逐边抵消。又在 $t_i=0$ 或 $\pi/2$ 时乘积为零。乘 $F$ 分部积分，归一化后用 $K^1,K^2$ 的对称性即得 (2)。

取 $d=\ell f,e=r$。第一项为 $\sum_i \ell_i f_i b_iN_i$。第二项中 $r=\tan\alpha\,\ell$，所以
$$
       (\ell f)^{\mathsf T}K^1 r=\sum_i r_i f_i a_i M_i .
$$
二者之差恰是 $\sum h_i f_iY_i$ 给定 $t,U$ 的条件期望。改用 $d=\ell,e=r f$ 给另一种相同读法。这证明了 (3)，也说明同向条件只用在此处的第二个等式。

## 三、平均后的标记路

在 $\mathbb E K^1_{ij}$ 中，分母 $Z_1$ 由实际密度抵消。按 (7) 先固定一条路，将剩余配分中的边和场按各坐标的指数幂展开。某点 $x$ 的余项若在第一坐标上有 $2p$ 次，在其它坐标上合计 $2q$ 次，则 (7) 的该点积分给出
$$
     \int_{a=s_0>s_1>\cdots>s_k>0}
                   s_k^{2p}\prod_{l=1}^k s_{l-1}\,ds_l
      =\frac{a^{2p+2k}}{(2p+1)(2p+3)\cdots(2p+2k-1)} .
$$
有任一坐标奇次的项消失。按球面单点矩，第一坐标多出 $2k$ 次幂时，相对于原单项式的积分比为
$$
            \prod_{l=1}^k\frac{2p+2l-1}{N+2p+2q+2l-2}.
$$
两式合用只留下 $\prod_{l=1}^k(N+2p+2q+2l-2)^{-1}$。这正是[原图标记路](../real-wick.md#被标记的一条路)在该点占用 $k$ 对半边的因子，普通边权仍为 $J_{uv}$，余场和余边均完整保留。零长路同样成立。所有展开可先在实参数的紧集取绝对值，以有限维指数及 (5) 的单纯形界支配。故得 (1) 的最后一式及 (4)。

## 四、单点输运的平均速度

若 $\rho_i=1$，且图的加权度与场强有统一上界，则有常数 $C$，使得对 $0\le f\le1$，
$$
             0\le\mathbb E v_i(f)^2\le\mathbb E v_i(f)
                  \le C\cos\alpha\sum_j h_j f_j K^\circ_{ij}.        \tag{8}
$$
事实上 $M_i[\ell f]\ge0$ 且 $P_i^{\ell f}$ 在 $a_i$ 中递增，由 (6) 可见。给定其余角后，计算 $\mathbb E M_i[\ell f]$ 与 $\mathbb E[a_i M_i[\ell f]]$ 时，权中 $Z_1$ 消去，剩 $P_i^{\ell f} Z_2$。在整个角区间改变 $b_i$ 对 $Z_2$ 的影响只有一致常数倍。均匀角下两个递增函数 $a_i$ 与 $P_i^{\ell f}$ 正关联，故两均值之比一致有界。由 $v_i(f)\le M_i[\ell f]\le1$ 及 (4) 得 (8)。若 $\rho_i$ 可变，将 (8) 左侧各量分别乘入期望内的 $\rho_i$ 即可，因固定 $U$ 后 $\cos t_i$ 的均匀平均仍是 $2/\pi$。
