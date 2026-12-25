# 实际删圈链上的逐终点时刻与较早核

**有限图推导，待复核。** 零场铁磁 XY，任意确定平方半径。沿实际删圈链使用[双副本定向](../slow/domination.md#异图不等式)。通过保留已删整圈和部分未删边的方向，可以让每个整数电荷的剩余定向数平方对同一个正核守恒。不同终点各自选择停时后，可在同一 Hilbert 空间读出所有弱响应。二阶项使用两个停时中**较早**的磁核。不能一般替换成[较晚的核](leaf.md)。

## 比较式

有限图边强 $J_e\ge0$，$q_0=a$，$q_i$ 表所在点的平方半径。零半径初始点可删去。沿[普通删圈](../traceaxis/active.md#时间衰减)作有限次更新 $q_0,\ldots,q_m$。每一步额外施加非负势 $v$，允许 $v$ 由旧的平方半径历史决定。令 $G_t$ 是 $q_t$ 图的磁二点，自旋及全部标签都带实际半径。给非负窗 $w,F$，令
$$
  P_i=G_0(i,F),\qquad W=G_0(w,F),\qquad
     H_0(i,j)=\langle z_i z_j\bar z_w\bar z_F\rangle_{q_0}.
$$
每个 $i$ 可以在平方半径的共同滤过上取一个停时 $\tau_i\le m$，也可取不同的确定时刻。对任意 $h_i\ge0$ 有
$$
   \boxed{\begin{aligned}
     \left(\sum_i h_i P_i\,\mathbb E G_{\tau_i}(w,i)\right)^2
       &\le W\sum_{ij}h_i h_j H_0(i,j)\,
                         \mathbb E G_{\tau_i\wedge\tau_j}(i,j) \\
       &\le 2W\sum_{ij} h_i h_j G_0(w,i)P_j\,
                         \mathbb E G_{\tau_i\wedge\tau_j}(i,j).
   \end{aligned}}                                                    \tag{1}
$$
第二行直接将 $H_0$ 分成两种配对，用读完第一条桥后第二条桥的质量不超过初图质量。以下证明第一行。

## 一次删圈按定向流的系数展开

写 $c_e(q)=\sqrt{q_iq_j}$ 于 $e=\{i,j\}$。每个边的两个方向暂各给一个独立形式变量 $\lambda_{ij},\lambda_{ji}$，最后均取 $J_e/2$。记 $Y(q;\lambda)$ 为
$$
    \sum_{\operatorname{div}\mathbf n=0}
          \prod_{(i,j)}
                  \frac{[\lambda_{ij} c_{\{i,j\}}(q)]^{n_{ij}}}{n_{ij}!}.
$$
在最后的对称取值即角配分 $Z(q)$。称 $\mathbf n$ 平衡若其散度为零，散度取流出减流入。用 $R_{xx}^\lambda(dL)$ 表裸根闭迹的总时间表测度，每个定向步乘 $\lambda_{ij}$，每次停留取正实 Lebesgue 积分，允许零步。以卷积指数定义
$$
      \Phi_v^\lambda
       =\exp_*\left(\int_0^1\sum_x v_x e^{-r v\cdot L}
                                     R_{xx}^\lambda(dL)\,dr\right).
$$
则有逐系数恒等式
$$
     Y(q;\lambda)=\int_{L<q}
       e^{-v\cdot(q-L)}Y(q-L;\lambda)\,\Phi_v^\lambda(dL) .          \tag{2}
$$
在对称取值除以 $Z(q)$ 即实际删圈的转移核。

确实取充分大的正对角 Laplace 参数 $S$，令 $\Lambda=(\lambda_{ij})$ 对角为零，无边处为零。$\widehat Y(S)=1/\det(S-\Lambda)$，可由复高斯积分展开。具体在每个复变量上取 $d^2z/\pi$ 再作径向积分，角度令散度平衡。高斯行列式先对附近的 Hermitian $\Lambda$ 使用，再按实部与虚部变量分别解析延拓即可。根闭迹的变换为 $(S-\Lambda)^{-1}_{xx}$，据行列式对数导数，$\widehat\Phi_v^\lambda(S)=\det(S+v-\Lambda)/\det(S-\Lambda)$，其中 $v$ 也表示对角阵。故 (2) 成立。逐系数可先在大 $S$ 下使用绝对收敛，或取形式展开。每项在 $q>0$ 连续，卷积的零步部分在每点给出原点原子加连续密度，可由级数在有界时间区上直接验证。

在对称值，(2) 的核即[同时给两轴加势](../twoplane/tilt.md)取整个 XY 平面。也可直接验证，核沿 $rv$ 组合时根闭迹积分区间首尾相接，未跳部分给 $e^{-v\cdot q}$，一阶新增闭迹速率为 $\sum_x v_x d\mu^q_{xx}$，正是普通删圈。有限图跳率有界，所以得到同一过程。

给一份带编号的有向边表 $s$，总重数为 $\mathbf n(s)$，写
$$
       \phi_{s,v}(dL)=
         \left(\prod_{ij} n_{ij}(s)!\right)
                        [\lambda^{\mathbf n(s)}]\Phi_v^\lambda(dL).
$$
不平衡时它恒零。若 $n$ 是一份已编号的平衡定向边表，提取 (2) 相应系数并乘回方向阶乘得
$$
 \prod_{\ell\in n}c_\ell(q)
       =\sum_{E\subset n}\int_{L<q}
             e^{-v\cdot(q-L)}\phi_{n|_E,v}(dL)
                             \prod_{\ell\in n\setminus E}c_\ell(q-L).
                                                                     \tag{3}
$$
$\ell$ 表一个编号边，$c_\ell$ 取其所在边的值。这里的子集计数已包含从流中选出要删的副本的组合系数。

## 同时适用于所有电荷的报告

给一份带编号的无向边表 $M$，记 $N_P(M)$ 为定向后散度为 $P$ 的方法数。不可行时取零。初始报告给出整个 $M$，每条原边有 $m_e$ 个副本，使用基准权
$$
       \frac{1}{Z(a)^2}\prod_e
                        \frac{[(J_e/2)c_e(a)]^{m_e}}{m_e!}.
$$
此后 $M$ 总指尚未处理的副本。保留已揭示方向的散度和 $d$，初始为零。定义
$$
                         n_P=N_{P-d}(M).
$$
给定报告前缀，当前半径为 $q$，新增势为 $v$。以如下正核扩充报告。

* 在 $M$ 中选出 $E$ 和其平衡定向 $s$。读删量 $L<q$，令 $q'=q-L$。
* 在 $M\setminus E$ 中另选 $D$ 和任一定向 $\eta$。更新 $d'=d+\operatorname{div}\eta$，$M'=M\setminus(E\cup D)$。
* 这些离散选择取计数测度，连同 $L$ 的总权是
$$
       \frac{e^{-v\cdot q'}\phi_{s,v}(dL)}{\prod_{\ell\in E} c_\ell(q)}
          \prod_{\ell\in D}(1-b_\ell)
          \prod_{\ell\in M'} b_\ell,
               \qquad b_\ell=c_\ell(q')/c_\ell(q) .               \tag{4}
$$
这不是概率核。用 $\int_{\rm step}$ 表示按 (4) 一次积分，则对每个整数电荷 $P$ 都有
$$
                    \int_{\rm step} (n_P')^2=n_P^2 .              \tag{5}
$$

为证，展开左端的两份定向。把 $D$ 补成两份共同的 $\eta$，在 $E$ 分别补上 $s,-s$。得到原边表上两份定向 $\sigma,\tau$，散度都为 $P-d$。反过来，给定这两份定向，$E$ 只能从它们相反的边里选，$D$ 只能从同向的边里选，定向已被决定。每条同向边可以进入 $D$ 或留在 $M'$，两份权 $(1-b_\ell)+b_\ell=1$。相反的边取 $\sigma$ 方向给出一份平衡定向表，因为它的散度是两份散度之差的一半。对它用 (3) 并除以初始 $c_\ell(q)$ 的乘积，全部 $E,L$ 的权和恰为一。故得 (5)。

可以把各层的总基准测度记为 $d\omega_t$，积分从初始边重和 (4) 逐层得到。对任一 $P$，$n_P(t)^2d\omega_t$ 给出前缀相容的有限正测度。特别对更晚的层数 $u$，在一个给定的 $t$ 前缀下用 $\int_{t\to u}$ 表按 (4) 接着积分，则
$$
          \int_{t\to u} n_P(u)^2=n_P(t)^2,\qquad
          \int_{t\to u} n_P(u)n_Q(u)\le n_P(t)n_Q(t).
$$
后一式是 Cauchy。两式也可将 $u$ 换成任何不早于 $t$ 的有界停时，有限步从后往前即得。

## 两种电荷的混合积分

用 $C_q(P)$ 表平方半径 $q$ 时的角度电荷矩，**不含**标签半径，边的角耦合为 $J_e c_e(q)$。令 $P,Q$ 满足 $(P\pm Q)/2$ 是整数电荷。对任一非负的半径历史测试 $\Psi$，
$$
       \int\Psi\,n_P(t)n_Q(t)\,d\omega_t
           =C_a((P+Q)/2)\,
                    \mathbb E\big[\Psi\,C_{q_t}((P-Q)/2)\big].     \tag{6}
$$
右边是原本实际删圈的期望。$\Psi$ 可以使用各步的 $q$，不使用揭示的方向。这里也可取以半径历史为滤过的有界停时，在每个确定层上加停时取该值的指标再求和。

核对 (6)。把 $n_P(t)n_Q(t)$ 的两份定向补全，此次散度分别为 $P,Q$。初始同向边组成散度 $(P+Q)/2$ 的第一流，在第 $r$ 步揭示方向的边须在前面各步一直保留。因此该边所带的 $c$ 系数是
$$
          c_\ell(q_{r-1})-c_\ell(q_r).
$$
一直未揭示的同向边系数则是 $c_\ell(q_t)$。对揭示时刻或未揭示求和给 $c_\ell(a)$。这些选择不再影响其它边，因为最后两份电荷的约束已经写在补全的定向表上，所有势也只由半径历史决定。

初始相反的边分为各次删去的平衡定向边和终层未删的部分。第 $r$ 步删去的副本先带 $c_\ell(q_{r-1})$，恰好与 (4) 的分母消去。终层未删的相反边组成散度 $(P-Q)/2$ 的第二流，边系数 $c_\ell(q_t)$。将初始每组编号分配给第一流、第二流和各步删出的定向边，再按各自方向分配，初始逐边阶乘正好化成各份逐方向阶乘。于是初始两份配分之外的分子为
$$
  Z(a) C_a((P+Q)/2)\, Z(q_t) C_{q_t}((P-Q)/2)
     \prod_{r=1}^t e^{-v_r\cdot q_r}\Phi_{v_r}^{J/2}(dL_r).
$$
将 $Z(q_t)/Z(a)$ 写成各步配分比的乘积，根据 (2) 正是 (6)。各次求和和换序都对非负项进行。

## 不同时刻放在同一个空间

先固定两个真点 $x,y$。取
$$
                A=x-y,\qquad B_i=2i-x-y ,
$$
把顶点也记作相应单位电荷。令 $r_t(i)=\sqrt{q_t(i)}$。对任意一对真点，零初始半径的情形直接取零。用 (6)，
$$
 \begin{aligned}
    \int n_A(m)^2d\omega_m &= C_a(x-y),\\
    \int r_{\tau_i}(x)r_{\tau_i}(i)\,
              n_A(\tau_i)n_{B_i}(\tau_i)d\omega_{\tau_i}
          &= C_a(i-y)\,\mathbb E G_{\tau_i}(x,i).
 \end{aligned}                                                       \tag{7}
$$
重合的点也适用，因而当 $B_i=A$ 时，两枚实际半径仍按该时刻相乘。

在 $L^2(d\omega_m)$ 中置
$$
     U=n_A(m),\qquad
     V_i=r_{\tau_i}(x)r_{\tau_i}(i)
            \frac{n_{B_i}(\tau_i)}{n_A(\tau_i)}\,n_A(m) .
$$
零分母处取零。由 (5) 的停止形式，$\langle U,V_i\rangle$ 恰是 (7) 次式，且 $V_i$ 平方可积。考察事件 $\tau_i\le\tau_j$，先按 (5) 从 $m$ 积回 $\tau_j$。在 $n_A(\tau_i)>0$ 上，所得被积量为
$$
    r_{\tau_i}(x)r_{\tau_i}(i)\,r_{\tau_j}(x)r_{\tau_j}(j)
       \frac{n_{B_i}(\tau_i)}{n_A(\tau_i)}\,n_A(\tau_j)n_{B_j}(\tau_j).
$$
用 $r_{\tau_j}(x)r_{\tau_j}(j)\le r_{\tau_i}(x)r_{\tau_i}(j)$，再用 (5) 后的 Cauchy 从 $\tau_j$ 积回 $\tau_i$，最后两项的乘积可上控为 $n_A(\tau_i)n_{B_j}(\tau_i)$。该事件在较早的时刻已知。另一个次序相同，零分母部分补上非负量，令 $\tau=\tau_i\wedge\tau_j$，得到
$$
 \begin{aligned}
    \langle V_i,V_j\rangle
     &\le\int r_\tau(x)^2r_\tau(i)r_\tau(j)
                        n_{B_i}(\tau)n_{B_j}(\tau)d\omega_\tau\\
     &\le r_0(x)^2\, C_a(i+j-x-y)\,\mathbb E G_\tau(i,j).
 \end{aligned}                                                       \tag{8}
$$
第二行用 (6)。这里较早时刻来自两种电荷在之后报告上的亲和度只能下降。

恢复真点半径时，取
$$
      U^{xy}=\sqrt{r_0(x)r_0(y)}\,U,\qquad
      V_i^{xy}=\frac{r_0(i)r_0(y)}{\sqrt{r_0(x)r_0(y)}}V_i .
$$
由 (7)、(8)
$$
 \begin{aligned}
    \|U^{xy}\|^2&=G_0(x,y),\\
    \langle U^{xy},V_i^{xy}\rangle
           &=G_0(i,y)\,\mathbb E G_{\tau_i}(x,i),\\
    \langle V_i^{xy},V_j^{xy}\rangle
           &\le\langle z_i z_j\bar z_x\bar z_y\rangle_a\,
                          \mathbb E G_{\tau_i\wedge\tau_j}(i,j).
 \end{aligned}
$$
现在对真点对 $(x,y)$ 用正交直和，各分量的 $U^{xy}$ 和 $V_i^{xy}$ 都乘 $\sqrt{w_x F_y}$。所得向量 $\mathcal U,\mathcal V_i$ 满足
$$
     \|\mathcal U\|^2=W,\qquad
     \langle\mathcal U,\mathcal V_i\rangle=P_i\,\mathbb E G_{\tau_i}(w,i),
        \qquad
     \langle\mathcal V_i,\mathcal V_j\rangle
                \le H_0(i,j)\,\mathbb E G_{\tau_i\wedge\tau_j}(i,j).
$$
因此在同一空间中对 $\mathcal U$ 及 $\sum h_i\mathcal V_i$ 作 Cauchy 即证 (1)。这里要求所有点对共用相同的势、停时规则，规则可读取整份已有的半径历史。

## 按弱端与普通端的比值分组

设 $W>0$。只取 $F_iG_0(w,i)>0$ 的点，置
$$
    R_i=G_0(w,i)/P_i,\quad \nu_i=F_i G_0(w,i)/W,\quad
     \rho_i=G_{\tau_i}(i,F)/P_i .
$$
把这些点按 $R_i\in[2^j,2^{j+1})$ 分组，记非空组数为 $l$。对任一组 $D$，在 (1) 取 $h_i=\mathbf1_D(i) F_i/P_i$。第一行及第二行给
$$
   \left(\sum_{i\in D} F_i\,\mathbb E G_{\tau_i}(w,i)\right)^2
        \le 2W\sum_{i,j\in D} F_i F_j R_i
                             \mathbb E G_{\tau_i\wedge\tau_j}(i,j)
        \le 6W^2\sum_{i\in D}\nu_i\,\mathbb E\rho_i .
$$
最后一项按先后次序拆开，$j$ 较早时用 $R_i\le2R_j$，随后合并。再对各组作 Cauchy，得到
$$
  \boxed{\qquad
    \left(\frac1W\sum_i F_i\,\mathbb E G_{\tau_i}(w,i)\right)^2
                \le 6l \sum_i\nu_i\,\mathbb E\rho_i .
    \qquad}                                                        \tag{9}
$$
这里的 $l$ 是比值的非空档数，无须等于不同删圈时刻数。可任取一部分组先用 (9)，余下组的未平方质量直接以初始弱端概率上控。即使 (9) 只用一个比值档，也不能一般将右边换成[较晚核及 $\rho_i$ 的二阶矩](leaf.md#所检验的形式)。
