# 两个真实自由柱的等权混合需要超过面积阶的平面 Poincaré 常数

在[生长截面](../continuity/growing-cut.md)的梯度分配中，可以只追踪对数似然的一段。对很长的端部位移，[同臂能量落差](ray.md)使这一段的高度可以取为 $L\log L$ 阶。由此得到两个**真实零场自由柱**的必要条件。以下集合的选取不读样本。

## 一　主结论

取三维最近邻单位球面铁磁，固定整数 $N\ge2$、$\beta>0$，假设 $m_*=0$。设沿一列普通自由立方体原点固定的局部极限不同于唯一平移不变 Gibbs 态。用 $\Lambda=[-L,L]^2$，$n=\lfloor L/4\rfloor$，比较
$$
     P:\ \Lambda\times[-L,L],\qquad
     Q:\ \Lambda\times[-L,L+2n],\qquad
     \lambda=(P+Q)/2 ,
$$
两律只在共同顶点上读取。可将延长方向预先选成任一有向坐标轴，以下将它记成正向。

**定理。** 在每个充分大的 $L$ 上有整数 $n\le a\le 2n$、确定的格点集 $\Gamma$ 以及光滑的整体 $O(N)$ 不变实测试 $F$，只读 $\Gamma$ 上的自旋，使得
$$
 \boxed{\begin{gathered}
    \Gamma\subset\Lambda\times[a,a+w],\qquad
       w=\lceil 10\log(2L)\rceil,\qquad |\Gamma|\le C L^2,\\
     0\le F\le1,\qquad P(F=1)\ge c,\qquad
                            Q(F>0)\le e^{-c L\log L},\\
     \lambda\!\left(\sum_{x\in\Gamma}|\nabla_x F|^2\right)
                       \le \frac{C}{L^2\log L}.
 \end{gathered}}                                                     \tag{1}
$$
$\Gamma$ 为一个下方区域在柱内的内边界，可以同时满足
$$
    |\Gamma\cap(x+[-r,r]^3)|\le C(r^2+\log^4(2L))
                     \quad(x\in\Gamma,\ 1\le r\le4L),\qquad
    \max_{x\in\Gamma}\sum_{y\in\Gamma}(1+|x-y|)^{-1}\le C L .
                                                                    \tag{2}
$$
特别有
$$
        \operatorname{Var}_\lambda F\ge c',
        \qquad
        \sum_{x\in\Gamma}\lambda(|\nabla_x F|)
                    \le C/\sqrt{\log L}\longrightarrow0.
$$
第一式是两份均值之差与混合方差的比较，第二式用 Cauchy。因此只要对上述两根柱的等权混合，在这类截面上有 $o(L^2\log L)$ 的 Poincaré 常数，便可排除固定中心异常。甚至只需对取值在 $[0,1]$ 的整体不变测试作比较。这里的概率不是任选其中一根柱的单独概率。

## 二　一个只数对数似然指定区间的散度

设 $S$ 为已读的点集，$r_S=dP_S/dQ_S$，$B_S=\log r_S$。两份律在下文涉及的内区逐点有同一 Gibbs 更新。对可加入的边界外邻 $y$，记
$$
          z_y=r_{S\cup\{y\}}/r_S
               =\frac{dP(ds_y\mid s_S)}{dQ(ds_y\mid s_S)} .
$$
因图度及边强有界，$|\log z_y|\le C_0$。事实上单点给定全外部后相对于球面先验有一致正上下界，只给部分自旋后仍然如此。

取固定的光滑函数 $g$，在 $(-\infty,1]$ 为零，在 $[2,\infty)$ 为一，在其间递增且导数有界。对 $h\ge1$ 置
$$
 \begin{aligned}
    F_S&=g(B_S/h),\\
    \Phi_h(r)&=\frac1{h^2}\int_0^r
       \frac{r-t}{t}\mathbf1_{\{h-C_0\le\log t\le 2h+C_0\}}\,dt,\qquad
    D_h(S)=Q[\Phi_h(r_S)] .
 \end{aligned}
$$
$\Phi_h$ 凸且 $0\le\Phi_h(r)\le (h+2C_0)r/h^2$，故 $D_h$ 随 $S$ 不减，始终介于 $0,C/h$ 之间。将 $y$ 加入，在 $h\le B_S\le 2h$ 上有
$$
  \Phi_h(r_S z_y)-\Phi_h(r_S)-\Phi_h'(r_S)r_S(z_y-1)
        =\frac{r_S}{h^2}(z_y\log z_y-z_y+1)
        \ge \frac{c r_S}{h^2}(z_y-1)^2 .
$$
在其余样本上左边仍非负。取条件期望消去一阶项，得到
$$
 D_h(S\cup\{y\})-D_h(S)
    \ge \frac{c}{h^2}
        P\!\left[\mathbf1_{\{h\le B_S\le2h\}}\,
                            Q((z_y-1)^2\mid s_S)\right].             \tag{3}
$$

由[截面梯度公式 (1)](../continuity/growing-cut.md#逐条边的估计)，在 $v\in S$ 上
$$
   \nabla_v B_S=\sum_{y\sim v,\ y\notin S} J_{vy}\Pi_v
                 \big(P(s_y\mid s_S)-Q(s_y\mid s_S)\big).
$$
$\Pi_v$ 是向切空间的投影，括号中为两个条件均值之差，模平方至多为 $Q((z_y-1)^2\mid s_S)$。用度数上界和 (3)，有
$$
 \boxed{\quad
  P\left(\sum_{v\in S}|\nabla_v F_S|^2\right)
       \le C\sum_{y\notin S} m_S(y)
                        [D_h(S\cup\{y\})-D_h(S)] ,
 \quad}                                                              \tag{4}
$$
$m_S(y)$ 数从 $S$ 到 $y$ 的边。把左侧的 $P$ 换成 $Q$，右侧还可乘 $e^{-h}$，因为梯度只在 $B_S\ge h$ 时可能非零。下方整段包含在 $S$ 中且 $S$ 不碰原柱上端时，两份 Gibbs 更新在所计全部点上都相同；似然比只读内边界。这也可直接将 $S$ 外部积分掉看出。

## 三　进入对数区间以上的概率

取 $S_0=\{z\le n\}$，另记 $D_0=\{z\le0\}$，两个集合都限在共同柱内。按[正臂端面似然](gap.md#一由条件核的相对熵比较输运)的记号，$k=2n$，则
$$
 B_{S_0}=2n v_n(X_n)+\log(Z_{2L+2n}/Z_{2L}),\qquad
 B_{D_0}=2n w_{2n}(X_0)+\log(Z_{2L+2n}/Z_{2L}).
$$
其中 $w_k=k^{-1}\log(\psi/d_k)$。由[同侧落差 (1)](ray.md#一结论)及立方对称，在任一预先指定方向，均有一组 $P$ 概率下极限为正的样本使
$$
               v_n(X_n)-v_0(X_0)\ge(2-o(1))\log n .
$$
由[共同中心上界](flux.md#二一个共同的中心上界)，$w_{2n}(X_0)\le v_0(X_0)+B$，$P(B>t)\le C e^{-t/2}$。故在同一批样本上删去一份 $o(1)$ 概率后，
$$
                    B_{S_0}-B_{D_0}\ge(4-o(1))n\log n .
$$
又 $P(e^{-B_{D_0}})=1$，所以可同样要求 $B_{D_0}\ge-\log L$。对任何固定的 $S\supseteq S_0$，有 $P(e^{B_{S_0}-B_S}\mid s_{S_0})=1$，于是 $B_S\ge B_{S_0}-\log L$ 除去概率至多 $L^{-1}$ 的例外。取 $h=n\log n$，即有
$$
              P(F_S=1)\ge c,\qquad Q(F_S>0)\le e^{-h}.
                                                                    \tag{5}
$$
常数统一于选取的确定性 $S$。只须控制该集合自身的例外，不需同时控制所有可能的集合。

## 四　选择截面

从 $S_0$ 开始按[生长截面 (3)、(7)](../continuity/growing-cut.md#同心壳与格林核)的方式，每条出边以速率一触发加入外点。在 $0\le t\le n/600$ 强制加入高度不超过 $a(t)=n+\lfloor 600t\rfloor$ 的整段，首次超出高度 $a(t)+w$ 时停止，停时记为 $\tau$，未提前停止时令 $\tau=n/600$。记 $S_t$ 为已加入区域。式 (4) 右侧正比于 $D_h$ 在自发跳跃部分的生成元，强制加入只会使 $D_h$ 增加。因此
$$
  \mathbb E_{\rm cut}\int_0^\tau
       P\left(\sum_{v\in S_t}|\nabla_v F_{S_t}|^2\right)dt\le C/h .
$$
取 $w$ 如 (1)，在任一确定时刻满足 (2) 且此前没有提前停止的概率至少为一半。这里将[同心壳证明](../continuity/growing-cut.md#同心壳与格林核)的半径换为竖直高度：超过强制高度的点可反追到一条长 $d$ 的有序触发路，在长为 $d/600$ 的时间窗内该路成功的概率至多 $(e/600)^d$。从全柱出发求和，长至少 $w$ 的路出现概率为 $o(1)$。较短路的上界指标只用终点半径 $w$ 邻域内的时钟，期望随超出高度指数衰减。每个半径 $r$ 盒与每张固定高度平面的交至多有 $C r^2$ 个点，按模 $2w+2$ 分色后同色独立，指数矩估计和求并同该文，得 (2) 第一式；按二进距离求和得第二式。柱的水平外边界没有通向图外的边，故也没有应计入的下部侧壁。

在这些时刻和样本上取平均，可选择一个确定的 $a=a(t),S=S_t$ 使梯度期望至多为 $C/(hn)$。取 $\Gamma$ 为 $S$ 的内边界，$F=F_S$，再用 (4) 对 $Q$ 的界和 (5) 即证 (1)。

## 五　整个带上的确定测试

同一假设下，还有光滑的整体不变确定测试 $F_*$，只读 $\mathcal B=\Lambda\times[n,2n+w]$，满足
$$
 \boxed{\begin{gathered}
      0\le F_*\le1,\qquad P(F_*\ge 3/4)\ge c,\qquad
                         Q F_*\le e^{-cL\log L},\\
      \sup_{x\in\mathcal B}\|\nabla_x F_*\|_\infty
                   \le C/(L^2\log L),\qquad
      \sum_{x\in\mathcal B}\lambda(|\nabla_x F_*|^2)
                   \le C/(L^3\log L),\\
      \sum_{x\in\mathcal B}\lambda(|\nabla_x F_*|)
                   \le C/\sqrt{\log L}.
 \end{gathered}}                                                     \tag{6}
$$
对每点速率一的单点热浴，甚至只在带上计算条件方差，也有
$$
     \boxed{\quad
       \sum_{x\in\mathcal B}
         \lambda\!\left[\operatorname{Var}_\lambda
                    (F_*\mid s_{\mathcal B\setminus\{x\}})\right]
             \le C/(L^3\log L),\qquad \operatorname{Var}_\lambda F_*\ge c' .
     \quad}                                                         \tag{7}
$$
因此若排除这样的慢模即可排除固定中心异常。

取上一节的时钟，$M=\mathbb E_{\rm cut}\tau\ge c n$。按[删点法中的时间平均](../continuity/erosion.md#记录判别)在此处取
$$
           F_*=\frac1M\mathbb E_{\rm cut}\int_0^\tau F_{S_t}\,dt .
$$
这是有限多个光滑函数的确定凸组合。在第三节的同一批样本上有 $B_{S_0}\ge3h$，且对每个预先给定的 $S\supseteq S_0$，
$$
        P\big(\{B_{S_0}\ge3h\}\cap\{F_S<1\}\big)\le e^{-h}.
$$
积分后，由 $P[\mathbf1_{\{B_{S_0}\ge3h\}}(1-F_*)]\le e^{-h}$ 和 (5) 得 (6) 第一行。

每点 $x$ 在内边界的总停留时间的期望至多为六。事实上，从 $x$ 被加入起，每个仍未读入的邻点至迟在相应有向出边的下一次触发时加入，所需时间的条件均值至多为一。可用这些时间之和控制在内边界的停留时间。强制加入及提前停止只会进一步缩短。由 (4) 之前的梯度公式，$\|\nabla_x F_S\|_\infty\le C/h$，在内边界外为零。这给出 (6) 第一个梯度上界。对时钟和时间用 Cauchy，
$$
     M^2 \lambda(|\nabla_x F_*|^2)
       \le 6\,\mathbb E_{\rm cut}\int_0^\tau
                                   \lambda(|\nabla_x F_{S_t}|^2)\,dt .
$$
右侧对 $x$ 求和至多为 $C/h$，这给出其余两式。方差下界由第一行。最后，只给定带内其它点时，单点条件密度相对球面先验有固定正上下界，对 $\lambda$ 亦然。单点球面 Poincaré 不等式因而有统一常数，得到 (7)。改用整个共同区域的热浴只减少左侧。

## 六　反向删除的版本

若只要热浴结论，直接用[逐点删除](../continuity/erosion.md)也能保留 $h^{-1}$，并且不需要球面微分。以下只用局部有限能量下的 $|\log z_y|\le C_0$、同一内区条件核及 $P(B_{S_0}\ge 3h)\ge c$。比较 (3) 时，将 $\Phi_h$ 中对数区间改成 $[h-2C_0,2h+2C_0]$。对任意 $y\in S$ 有
$$
        \lambda[(F_S-F_{S\setminus\{y\}})^2]
             \le C[D_h(S)-D_h(S\setminus\{y\})].                   \tag{8}
$$
确实若差非零，则 $B_{S\setminus\{y\}}$ 属于 $[h-C_0,2h+C_0]$，加入 $y$ 时整个变化区间都在新取的对数范围内，且
$|F_S-F_{S\setminus\{y\}}|\le C h^{-1}|z_y-1|$，$z_y$ 在这里是从 $S\setminus\{y\}$ 出发的单点似然。对 $P$ 条件平均时比对 $Q$ 平均至多多一个 $e^{C_0}$；在限制的区间中，已读记录的 $Q$ 律又至多是 $P$ 律的 $e^{-h+C_0}$ 倍。于是 (3) 同样给出 (8)。

从高度 $2n$ 以下整段开始，每个内边界点以速率一删去，首次删到高度 $\le n+1$ 的点或达到时间 $n/100$ 时停止。按[有序路计数](../continuity/erosion.md#记录判别)其停时均值至少为 $c n$。整个过程只删去上方的点，停止前若从边界再删去任一点，新内边界仍在 $[n,2n]$ 内。给定带上其它点时的条件方差可用 (8) 的左侧控制。对每点，成为内边界后到删去的停留时间均值至多一，故用同一时间平均和 Cauchy，热浴能量至多为
$$
          \frac{C}{n^2}\,D_h(\{z\le2n\})\le C/(n^2 h).
$$
此处的 $D_h$ 下降量由删除过程的生成元求和得到。判别概率与第五节相同。因而这一路径不要求状态空间有梯度，只须在相应规格中另证进入对数区间以上的概率下界。

## 七　任意耦合的位移

取第一节确定的单张截面 $\Gamma$ 和第五节的整带 $\mathcal B$。对两份实际自旋 $s\sim P,\ s'\sim Q$ 的任意耦合，在同一份概率至少 $c$ 的事件上有
$$
 \boxed{\begin{aligned}
   \sum_{x\in\mathcal B}|s_x-s'_x|&\ge c L^2\log L,&
   \sum_{x\in\mathcal B}|s_x-s'_x|^2&\ge c L\log^2 L,\\
   \sum_{x\in\Gamma}|s_x-s'_x|&\ge c L\log L,&
   \sum_{x\in\Gamma}|s_x-s'_x|^2&\ge c\log^2 L .
 \end{aligned}}                                                      \tag{9}
$$
各点取环境欧氏模长。特别地在相应整个记录的环境欧氏距离下，
$$
       W_2^2(P_{\mathcal B},Q_{\mathcal B})\ge c L\log^2 L,\qquad
       W_2^2(P_\Gamma,Q_\Gamma)\ge c\log^2 L .
$$

事实上 $P(B_{S_0}\ge3h)\ge c$，在此事件上 $F=1,\ F_*\ge 3/4$ 除去 $P$ 概率 $O(e^{-h})$ 的例外；在 $Q$ 下则有 $F=0,\ F_*\le1/4$ 除去 $O(e^{-h})$ 概率。因此任意耦合上两项测试都相差至少 $1/2$ 的概率有正下界。球面测地距离至多为弦长的 $\pi/2$ 倍。沿各点最短弧逐点改变，$F$ 的变化至多是截面弦长总和乘 $C/h$，$F_*$ 的变化至多是整带弦长总和乘 $C/(Lh)$，由 (4) 之前的逐点梯度界及 (6) 得出。再用 $|\mathcal B|\le C L^3,\ |\Gamma|\le C L^2$ 及 Cauchy 即得 (9)。只比较指定边缘的耦合可补入其余自旋而保持原来的代价。

这里 $Q$ 是把原柱的一端**延长 $2n$ 层**，$2n$ 与 $L$ 同阶，比较的记录在共同坐标上读取。(9) 也可以对任意预选的完整平面 $\Lambda\times\{a\}$，$n\le a<L$，直接用 $S=\{z\le a\}$ 的测试得到第二行；此时不要求该平面同时满足 (1) 的平均梯度界。以上没有给出[原柱的一格移动](exchange.md#三平均值保留完整的配平差)的同阶下界，整带时也没有将单层的最小代价和当成整带代价的上界。

若只比较这个整带的平方距离，还有更强的[相邻两层合读下界 (6)](offset.md#三多个位移的结果)。令该文的 $i=n,\ k=2n$，读取 $n$ 至 $2n$ 内的连续层，得到 $W_2^2(P_{\mathcal B},Q_{\mathcal B})\ge cL^2\log L$，且与本节相同的正概率样本可保留到这个量级。它使用相邻两层的组合记录，(9) 第二行则能单独取任一指定的完整平面。
