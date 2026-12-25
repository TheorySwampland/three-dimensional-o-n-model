# 有亏损时由两点差直接生成无穷路

**研究推导，待复核。** 在[任意外角的径向等式](../../../ising-to-o-n/work/lee/phase/exterior.md#同一条前缀的两种权)中用两点之差作一次换测度。所得路径不再有指定的有限终点。沿它到第 $n$ 步时，删弱配分比几乎必然超过 $n$ 的一个严格大于一的幂。甚至可在对数配分比中减去一个非负累积量，只有当沿途实际点积接近自由点积的负值时，这个累积量才小。这里同时控制大盒的退出和实际步数。

## 图和变化的半径

三维最近邻 XY，$0<\beta\le\beta_c$，自由态 $\pi$ 和任意 Gibbs 态 $\eta$。取[普通二点严格幂](../xy/endpoint.md)的 $1<p<3/2$。假设 $x\sim y$ 且
$$
          d=\pi(C_{xy})-\eta(C_{xy})>0,
                 \qquad C_{ij}=s_i\cdot s_j .
$$
若存在异态，可以找到这样的边，见[最近邻读数的恢复](../../../ising-to-o-n/work/continuity/state.md#平移不变-gibbs-态)。以下写 $J_{ij}=\tfrac\beta2\mathbf1_{i\sim j}$。

沿用[平方半径及配分](../radial/potential.md#结论)的 $t_i\in(0,1]$，只有有限多点的值不同于一。对两态用同一有限重加权，边强改为 $\beta\sqrt{t_i t_j}$。记重加权的归一因子为 $Z_\pi,Z_\eta$，相应的归一律为 $\pi_t,\eta_t$。写
$$
 \begin{aligned}
   G_i(t)&=\sqrt{t_i t_y}\,\pi_t(C_{iy}),\qquad
   g_i(t)=\sqrt{t_i t_y}\,\eta_t(C_{iy}),\qquad D_i=G_i-g_i,\\
   V(t)&=\log (Z_\eta(t)/Z_\pi(t)),\qquad
   a_i=\partial_{t_i}\log Z_\pi,\quad b_i=\partial_{t_i}\log Z_\eta,
                   \quad \ell_i=a_i-b_i .
 \end{aligned}
$$
逐荷比较及单点积分给 $|g_i|\le G_i$，$0\le b_i\le a_i\le9\beta^2$。于是 $\ell_i\ge0$。$G_i>0$ 由正边格路可知。对 $i\ne y$，圆盘分部积分给出
$$
      \partial_{t_i} D_i=\sum_j J_{ij}D_j-a_i D_i-\ell_i g_i .
                                                                    \tag{1}
$$
令 $w_i=g_i/G_i$，在 $D_i>0$ 时记 $r_i=(G_i+g_i)/D_i=(1+w_i)/(1-w_i)$。

## 两条路径

从 $x$ 开始，初始 $t\equiv1$。当前在 $i$ 时按单位速率消耗 $t_i$，可跳到格邻点。分别以
$$
              q^G_{ij}=J_{ij}G_j/G_i,\qquad
              q^D_{ij}=J_{ij}D_j/D_i
$$
为即时跳率，每次跳后带着全部已消耗的平方半径继续。第一条在到达 $y$ 时停止，是[自由闭迹的前缀](../radial/potential.md#一份普通链上累积的测试)的概率律 $P$。第二条记为 $Q$，从不会跳到 $D_j=0$ 的点，特别从不到 $y$。按步号构造，即使有无限多个格点也无须先证明一个给定总时间内的跳数有限。

解释第二条的核。在 $D_i$ 尚正时，下一跳的总率为
$$
     \sum_j q^D_{ij}=\partial_{t_i}\log D_i +a_i+\ell_i\frac{g_i}{D_i}
                    \ \ge\ \partial_{t_i}\log D_i .
$$
因为 $g_i/D_i\ge-1/2$。若减小 $t_i$ 时将首次遇到 $D_i=0$，则到该处前总率的积分为无穷。若始终为正，到 $t_i=0$ 也有 $D_i=0$ 的连续极限。因此按总率的负积分取指数作为存活概率，总能在这以前跳走。下一点的分配按各率的比例即可。每一步都用严格正半径。

对前 $n$ 步，用 $i_n,t^n$ 表示跳完时的位置与半径，定义
$$
       M_n=V(t^n)-\int_0^{s_n} r_{i(s)}(t(s))\,dV(t(s)),
$$
$s_n$ 为前 $n$ 步的总消耗，积分内 $dV=\ell_{i(s)}\,ds$。在未到 $y$ 且上述比值均定义的路径上，似然比恰为
$$
   \boxed{\qquad
       \frac{dQ_n}{dP_n}=
        \frac{1-w_{i_n}(t^n)}{1-w_x(\mathbf1)}
                       \exp(M_n/2).
       \qquad}                                                       \tag{2}
$$
若中途先遇零点，则 $Q$ 给这样的路径零质量。确实第一条路径的跳率和为 $\partial_{t_i}\log G_i+a_i$，将两套率的存活概率和下一跳的率相除。$D_i/G_i$ 的变化沿停留段及各跳相乘恰好望远镜消去，剩下的对数增量是 $-g_i\ell_i/D_i=(1-r_i)\ell_i/2$。这是逐步的证明，同样适用于任一有限停止步数的互不相交历史。

## 两种几乎必然的下界

以 $N$ 表示自由路到 $y$ 的步数。则
$$
                P(N>n)\le C_\beta n^{-p/(3-p)} .                   \tag{3}
$$
首先由[镜面触及 (3) 的证明](../radial/growth.md#由反射进一步提高指数)，从 $x$ 到 $y$ 的自由路在首次抵达前离开 $x+Q_R$ 的概率至多 $C_\beta R^{-p}$。其次，记 $G(u,v)=\pi(C_{uv})$。在首次抵达前，从 $i$ 跳到 $j$ 的次数均值至多
$$
                    G(x,i) J_{ij} G(j,y)/G(x,y).
$$
事实上标记任一次这样的跳跃。标记前包括在 $i$ 的该次停留，按[时间切开式 (5)](../radial/potential.md#一份普通链上累积的测试)至多给 $G(x,i)$。标记后按当时半径的首次抵达式或对角值，至多给 $G(j,y)$。配分比望远镜消去，再除以最初自由点积即可。于是盒内出发的期望步数至多 $C R^{3-2p}$，这里用 $p<3/2$。取 $R\asymp n^{1/(3-p)}$ 及 Markov 得 (3)。

记 $\sigma_R$ 为 $Q$ 路首次离开 $x+Q_R$ 的步数。则 $Q$ 几乎必然有
$$
 \boxed{\qquad
   \liminf_{R\to\infty}\frac{M_{\sigma_R}}{\log R}\ge2p,
       \qquad
   \liminf_{n\to\infty}\frac{M_n}{\log n}\ge\frac{2p}{3-p}>1 .
     \qquad}                                                       \tag{4}
$$
首先，若前 $n$ 步始终在给定有限集内，则 $V$ 有依赖该集的固定上界。由 (2)、$M_n\le V(t^n)$ 及 (3)，永不离开该集的 $Q$ 概率为零。故每个 $\sigma_R$ 有限。

对任一 $R$ 和任意 $u$，用 (2) 于 $\sigma_R$ 后首次有 $M_j\le u$ 的步号。该步存在的概率至多
$$
          C_{\beta,d} e^{u/2} R^{-p}.
$$
因为它对应的 $P$ 历史至少已离开该盒。可对步号逐一求和，不要求 $M_j$ 单调。类似地用 (2) 于第 $n$ 步起首次有 $M_j\le u$ 的步号，有
$$
                Q(\inf_{j\ge n}M_j<u)\le C_{\beta,d}
                                           e^{u/2} n^{-p/(3-p)} .
$$
取两列二进门槛，在所要的两个系数上分别减任意正数，用 Borel–Cantelli，再用相邻二进数的比有界即得 (4)。因此
$$
          \sum_{n\ge1}e^{-M_n}<\infty,\qquad
          \sum_{n\ge1} Z_\pi(t^n)/Z_\eta(t^n)<\infty
                        \qquad Q\text{ 几乎必然}.                  \tag{5}
$$
(4) 的下界只来自沿途 $g_i<0$ 时的贡献，因为 $M$ 的积分增量为 $-2g_i\ell_i/D_i$。

## 路径不能长期挤在少量点内

对 $Q$ 几乎每条路，前 $n$ 步的不同出发点数及总消耗 $s_n$ 在充分大 $n$ 时均至少 $c_\beta n$。事实上把 (2) 中的存活因子写开，$Q$ 的路径密度相对于每次停留时间的 Lebesgue 测度和步向的计数测度等于
$$
        \frac{D_{i_n}(t^n)}d\,
            Z_\pi(t^n) e^{M_n/2}\prod_{j=1}^n J_{i_{j-1}i_j}.
$$
因两份 $Z$ 在削弱后均至多一，$Z_\pi e^{M_n/2}\le\sqrt{Z_\pi Z_\eta}\le1$，$D_{i_n}\le2$。总消耗至多 $c n$ 的历史，其积分至多 $2(3\beta)^n(c n)^n/(d n!)$。固定充分小 $c>0$ 后可和。每点可消耗的总量又至多一，故也得不同点数的结论。

这把可能存在的异态化为一条在同一个实际删弱环境上延伸的无穷路。它没有证明 $Q$ 路在每个固定点只能访问有限次，也没有把 (5) 与仅在平移不变参考记录下的常返性相混。
