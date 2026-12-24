# 两枚真实边的能量与局部振幅边缘的无损失估计

**研究推导，待复核。** 用[磁窗变差](variation.md)的有界度有限铁磁图，$N=3,4$，零场，非零耦合在正紧区间内，$0<q_i\le1$。采用[振幅边缘](marginal.md)的两个实块 $A,B$，维数 $N-2,2$，$r_i=a_i/q_i$，$z$ 是 $B$ 的复坐标，$K^q_{ik}=\langle z_i^2\bar z_k^2\rangle_q$。$Z(q)$ 是按各点概率方向测度的配分。

## 一对真实边

若 $ij,kl$ 是正边，则
$$
   \boxed{\qquad
       |\operatorname{Cov}_q(s_i\cdot s_j,s_k\cdot s_l)|
                            \le C\frac{K^q_{ik}}{q_i q_k}.
          \qquad}                                                  \tag{1}
$$
允许重合，任一边可任选一端作 $i,k$。特别对互异且不相邻的 $i,k$，
$$
   \boxed{\qquad
           |\partial_{q_i}\partial_{q_k}\log Z(q)|
                         \le C\frac{K^q_{ik}}{q_i^2 q_k^2}.
          \qquad}                                                  \tag{2}
$$
证明沿用[同轴与垂直轴两种符号](variation.md#径向导数)。用 $X,Y$ 表两正交实际分量乘 $\sqrt2$，则
$$
 \begin{aligned}
       A_0&=\operatorname{Cov}_q(X_i X_j,X_k X_l)\ge0,\\
       B_0&=\operatorname{Cov}_q(X_i X_j,Y_k Y_l)\le0,\\
       A_0-B_0
          &=\langle X_i X_k Y_j Y_l\rangle_q+
                               \langle X_i X_l Y_j Y_k\rangle_q .
 \end{aligned}
$$
末式由球面对称的配对展开。按[实标签移动](variation.md#径向导数)逐次把 $j$ 移到 $i$、$l$ 移到 $k$，两项均至多
$C\langle X_i Y_i X_k Y_k\rangle_q/(q_i q_k)=C K^q_{ik}/(2q_i q_k)$。而 (1) 左边是 $N|A_0+(N-1)B_0|/4$，故得到 (1)。径向微分给每条相接边附因子 $J_{ij}/(2q_i)$，两处没有共边，故 (2) 成立。没有对点积协方差本身定号。

在三维最近邻[偶周期端点](../../continuity/endpoint.md)，若时间上指数 $p<3/2$，则对每一枚固定边，它与所有格边的能量协方差绝对可和。确实 $K_{ik}\le b_{|i-k|_\infty}^2$，在二进壳上只需 $\sum_R R^3 b_R^2<\infty$。这里先取热力学极限，没有由此断言在变温时也有可和的上界。

## 一点径向改动对整份振幅边缘的作用

对 $i\notin S$，[振幅边缘 (1)](marginal.md#一点的径向导数) 可以取 $\epsilon=0$，即
$$
    \boxed{\qquad
        \|\partial_{q_i}\nu_S^q\|_{\rm TV}
                  \le C\sum_{y\in S}\frac{K^q_{iy}}{q_i^2 q_y}.
           \qquad}                                                 \tag{3}
$$
这一改进只用实际的两块角度能量。给定全体 $r$，记
$$
          T_i^C=\sum_{j\sim i}J_{ij}
                    \mathbb E[s_i^C\cdot s_j^C\mid r],
                       \qquad C=A,B .
$$
$T_i^A$ 递增，$T_i^B$ 递减。两块角度仍是无场 Ising 或 XY，每项用显式振幅的单调性及角度 Ginibre 或 Griffiths 即得。归一振幅律关于 $q_i$ 的对数导数是 $(T_i^A+T_i^B)/(2q_i)$ 减其均值。因 $i\notin S$，边缘的对数导数只是再给定 $r_S$ 的条件均值。

对任一递增函数 $F(r)$，沿[每次多知一个坐标](marginal.md#每次多知一个坐标)的次序，
$$
        \mathbb E|\mathbb E[F\mid r_S]-\mathbb E F|
                           \le C\sum_{y\in S}\operatorname{Cov}(F,r_y).
$$
确实下一坐标的条件均值仍递增，阈值两侧的平均坐标距离有统一正下界，因此条件独立两份之差的一次矩可由条件协方差上控。用此前资料的 FKG 再求和即得。

分别用于 $T_i^A,-T_i^B$。这里的协方差正好是各块相应分量与 $y$ 处各 $A$ 轴平方之间的协方差之和除以 $q_y$。每项的模都是上面 $k=l=y$ 时 $A_0$ 或 $-B_0$ 的固定倍数，二者都不超过 $A_0-B_0$。只需把 $j$ 移到 $i$，得到 $C K^q_{iy}/(q_i q_y)$。再除以 $2q_i$ 得 (3)。代入真实桥前缀时，[振幅边缘 (3)](marginal.md#实际桥前缀)中的 $\epsilon$ 仍可留给终点响应的 Hölder 估计。

## 两条真实轨迹的径向作用

给两条带实际时间的固定轨迹 $\alpha,\beta$，时长 $u,v$，位置 $I_t,J_s$。假设两条轨迹的全部格点距离至少二，且各自的总占时表 $T,U$ 均逐点小于初始平方半径一。用 $q(t,s)$ 表两条路分别读到 $t,s$ 后的余量。给 $\mathcal B(q)=Z(q)\prod_i q_i^{N/2-1}$，有
$$
   \left|\log\frac{\mathcal B(\mathbf1-T-U)\mathcal B(\mathbf1)}
                       {\mathcal B(\mathbf1-T)\mathcal B(\mathbf1-U)}
       \right|
      \le C\int_0^u\!\!\int_0^v
          \frac{K^{q(t,s)}_{I_t J_s}}
                    {q_{I_t}(t,s)^2 q_{J_s}(t,s)^2}\,ds\,dt .       \tag{4}
$$
径向幂在此比中全部消去。对 $\log Z(q(t,s))$ 在两个真实时间上作二次积分即可。左侧正是同图双桥和两条独立桥的未归一密度对数差的模。右侧仍在两条路都还没有读完的当前图上，不能在未比较的情况下替换成原始二荷。
