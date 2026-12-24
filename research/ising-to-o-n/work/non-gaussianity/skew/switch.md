# 一条角电荷路上的逐步位移与真实二荷

**研究推导，待复核。** 用[角配分的正 Fourier 系数](../arrival/fourier.md#有限图的系数)，取固定有限 $N\ge3$，有限零场铁磁单位球面图，角平面外的真实坐标为 $y$，$r_i=(1-|y_i|^2)^{1/2}$，$z_i=r_i w_i$，$w_i=e^{\mathrm i\theta_i}$。本页没有增边，先只用零枚公共磁端和每条边双向平分的选择。写
$$
 \begin{aligned}
   C_n(y)&=[w^n]\exp\!\left(\sum_{x,j}\tfrac14 J_{xj}r_xr_j w_x w_j^{-1}\right),\\
   d\nu(y)&=\exp\!\left(\sum_{x<j}J_{xj}y_x\cdot y_j\right)d\lambda(y),
               \qquad Z=\int\sum_n C_n(y)^2\,d\nu(y).
 \end{aligned}
$$
$d\lambda$ 是球面先验在 $y$ 上的边缘积。$n$ 是总和为零的整数表，$e_i$ 在位置 $i$ 为一。约定 $C_n$ 含不可能的指标时为零。对任意两点取正测度
$$
        d\pi_{ij}(n,y)=Z^{-1}r_i r_j C_n C_{n+e_i-e_j}\,d\nu(y).
$$
其总量是 $\langle\bar z_i z_j\rangle$。

## 前缀位移

在 $\pi_{ij}$ 的一个扩充上有一条有限步路 $x_0=i,\dots,x_L=j$。定义 $n_t=n+e_i-e_{x_t}$，$0\le t\le L$，故每一步都是电荷表上的最近邻位移，最终到 $n+e_i-e_j$。给每次访问一个正权 $c_t$，对任意非负测试 $H(k,l,y)$ 有
$$
 \boxed{\quad
     \int\sum_{t=0}^{L} c_t H(x_t,n_t,y)\,d\pi_{ij}
        =\frac1{2Z}\int\sum_{k,l}
            r_i r_j r_k^2 C_l C_{l+2e_k-e_i-e_j} H(k,l,y)\,d\nu .
         \quad}                                                     \tag{1}
$$
特别 $i,j,k$ 可以重合。只看 $k$ 时，第 $k$ 点得到的质量是 $\langle z_i z_j\bar z_k^2\rangle/2$，等于[普通桥一访](../traceaxis/active.md#一访的矩阵)。本页的 $c_t$ 给出这一阶矩，未声称逐次停留时间的联合律也一样。

展开 $C_n C_{n+e_i-e_j}$。第二份记蓝，第一份记红，蓝边取原方向，红边反向。合并后的有向边表满足出度减入度为 $e_i-e_j$。具体地，可在无向边 $ab$ 取 $D$ 个有编号位置，每一位置选择实际方向及颜色，共四种。系数为 $(J_{ab}r_ar_b/4)^D/D!$。这样在重排边和翻转方向时，不需再跟踪同向边的阶乘。

在 $i$ 放一个编号来源，在 $j$ 放一个编号终点。对每个顶点 $k$，将入边及本点来源与出边及本点终点均匀配成双射，记两边共同大小为 $d_k$。从 $i$ 来源出发至 $j$ 终点的路即为所需路，可重复过点。取 $c_t=r_{x_t}^2/(d_{x_t}+1)$。

标记一次在 $k$ 的访问，反转从 $i$ 至该访问的前缀，同时逐边交换红蓝。前缀的每一步 $a\to b$ 都给红色的**原**指数增加 $e_a-e_b$，不论原为红或蓝，故变换后红表为 $l=n_t$。现在从 $k$ 放两枚有编号来源，第一枚沿反转前缀走到 $i$，第二枚沿余路走到 $j$。保留其余配对，两处终点依旧按 $i,j$ 各自编号。这个变换双射到指定上述接法的表，空前缀和空余路也一样。配对数仅在 $k$ 从 $d_k!$ 变成 $(d_k+1)!$，再乘新增的半径 $r_k^2$，正好补入 $c_t$。两枚来源同处，交换其编号不改变 $l$ 和权，故去掉接法限制只须乘 $1/2$。蓝红两表之差现在为 $2e_k-e_i-e_j$，得到 (1)。

## 逆权的费用

设度数及边强有统一上界。对任意固定 $0\le p<2$ 和非负点权 $v$ 有
$$
           \int\sum_{t=0}^L v_{x_t} c_t^{-p}\,d\pi_{ij}
             \lesssim_p
           \int\sum_{t=0}^L v_{x_t} c_t\,d\pi_{ij}.                  \tag{2}
$$
常数可依赖图的上述界及 $N$。按刚才的双射，只须在标记后的第 $k$ 点控制 $(d'_k/r_k^2)^{1+p}$，$d'_k=d_k+1\ge2$。这个读数与来源编号无关。

先固定全部有向边、点 $k$ 的横向单位方向及别处全部横向坐标。点 $k$ 的 $s=r_k^2$ 在标记后的密度正比于
$$
           s^{d'_k}(1-s)^{(N-2)/2-1}\exp\{\ell\sqrt{1-s}\}, \qquad
                    |\ell|\le \sum_j J_{kj}.
$$
所以 $s^{-(1+p)}$ 的条件均值一致有界，只须用 $d'_k=2$ 的 Beta 积分。再看 $d'_k$。固定半径与角频率副本以后，横向边指数可以继续按实轴计数展开。给定所有绝对值后，横向符号积掉只留各轴偶度，均是非负项。故所有颜色在 $k$ 相邻边上合计的副本数上控 $d'_k-2$。

全部颜色合计数的分布也可以改用四根实标签 $s_i^1 s_j^2 s_k^1 s_k^2$ 算。事实上将任意各边强度乘记号后，
$$
                 \langle z_i z_j \bar z_k^2\rangle
                      = 8\langle s_i^1 s_j^2 s_k^1 s_k^2\rangle .
$$
由实色配对，两种同号自接的颜色因子为零，两种跨接等重。上式乘共同配分后仍成立，故给出每份无向边总次数的比较。实标签版本下，给定各轴绝对值和各边各轴副本数的奇偶，副本数独立，均为有界参数的 Poisson 律限制到给定奇偶。于是所需次数有一致高矩，得到 (2)。

## 一步差的上界

令 $F_i\ge0$，$d\pi_0=Z^{-1} C_n^2 d\nu$，并写
$$
       W_k(n,y)=\frac{r_k^2}{C_n}
                  \sum_{i,j} F_i F_j r_i r_j C_{n+2e_k-e_i-e_j}
\qquad(C_n>0).
$$
给定 $y$，在 $C_n=0$ 时值任取为零。对任意实函数 $h(n,y)$ 记
$$
       \Gamma_k(h)=\max_{a\sim k}|h(n+e_k-e_a,y)-h(n,y)|^2 ,
$$
空集最大值置零。则
$$
 \boxed{\quad
  \begin{aligned}
     &\left(\sum_{i,j}F_i F_j
               \int |h(n+e_i-e_j,y)-h(n,y)|\,d\pi_{ij}\right)^2\\
     &\hspace{10mm}\lesssim
         \Big(\mathbb E_{\pi_0}\sum_k W_k\Big)
         \Big(\mathbb E_{\pi_0}\sum_k W_k\Gamma_k(h)\Big).
  \end{aligned}
       \quad}                                                        \tag{3}
$$
对全体 $n$ 定义 $h$，图连通时几乎处处全部零和 $n$ 可达。沿 $n_t$ 把差拆开，在路径和访问的联合测度上用 $c_t^{-1},c_t\Gamma_{x_t}(h)$ 作 Cauchy，再用 (2) 的 $p=1$ 及 (1) 即得。若在实际路径上只累加 $x_t$ 位于某一给定点集的格步差，则右边两处也只须在该点集上求和。

对任意实点权 $v$，Parseval 另给
$$
 \begin{aligned}
      \mathbb E_{\pi_0}\sum_k v_k W_k
          &=\left\langle z_F^2\sum_k v_k\bar z_k^2\right\rangle,\\
      \mathbb E_{\pi_0}\left(\sum_k v_k W_k\right)^2
          &\le\left\langle |z_F|^4
                             \left|\sum_k v_k\bar z_k^2\right|^2\right\rangle .
 \end{aligned}                                                       \tag{4}
$$
因为乘回 $C_n$ 后，$W_k$ 正是 $z_F^2\bar z_k^2$ 乘半幅角指数的第 $n$ 个系数。若图连通且 $r_i>0$，每个零和表均可达，第二式亦为等式。

作为尺度核对，若在三维 W 和[可积二荷牛顿纪录](../plateau/selector.md)上用磁单位非负光滑窗 $F$，在固定倍数 $R$ 盒内取 $0\le v\le1$，则 (4) 给
$$
                 \left\|\sum_k v_k W_k\right\|_2
                                     \lesssim R^3 b_R .
$$
这里先取热力学上极限，右侧用磁窗八阶矩与[真实张量四阶矩](../../large-charge/tensorhardy.md#结论)。故若格步平方差满足逐样本上界 $\Gamma_k(h)\le L^2 R^{-4}$，$L$ 的四阶范数有界，则 (3) 的局部格步差总量至多 $C R b_R$。这是一个**条件**，目前没有把 $W_k$ 下的一步能量控制在此量级。尤其 (4) 对确定权的二阶界不能直接用于依赖 $n$ 的任意随机权。
