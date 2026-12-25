# 有限盒里同一批稀疏键的响应必须出现大的负二阶项

研究推导，待复核。三维最近邻零场 XY。假设 $\beta_\chi<\beta_c$，以下固定开温带内几乎每个 $\beta$。用[普通二点严格幂](../xy/endpoint.md)在 $\beta_c$ 的 $1<p<3/2$。令
$$
  \sigma=\frac{3-2p}{p}<1,\qquad
  b(A)=\sup_{z\in\mathbb Z^3}\sum_{e\in A}\sum_{v\in e}(1+|v-z|)^{-2p}.
$$
这里 $A$ 是一组最近邻无向键，$|\cdot|$ 是最大范数。只改 $A$ 上一个共同的耦合强度，所有量都在同一个有限自由盒上求。与[单臂曲率](../erosion/ray.md)相比，不需要一荷极限、随机时间权或跨度不同的加权混合导数。

## 结论

存在 $\epsilon>0$，对每个充分大的二进 $R$ 可以选取有限自由立方盒、距离 $R$ 的两点 $x,y$、一组键 $A$，使
$$
 \begin{aligned}
  &A\subset E(x+Q_{C R}),\qquad |A|\le C R^{2-\epsilon},
               \qquad b(A)\le C(\log R)^\sigma,\\
  &F(s)=\langle\cos(\theta_x-\theta_y)\rangle_{J(s)},\qquad
        J_e(s)=\begin{cases}s&e\in A,\\ \beta&e\notin A,\end{cases}\\
  &F(\beta)\ge c_\beta R^{-3/2},\qquad
        F'(\beta)\le R^{-1-\epsilon}F(\beta),\qquad
        F(0)\le R^{-4}.
 \end{aligned}                                                       \tag{1}
$$
$E(B)$ 取两端都在 $B$ 的键。特别存在 $s\in(0,\beta)$，满足
$$
 \boxed{\qquad
       F(s)\ge \tfrac12 F(\beta),\qquad F'(s)>0,\qquad
               -F''(s)\ge c_\beta(\log R) F'(s).
       \qquad}                                                       \tag{2}
$$
可以同时要求 $F'(s)/F'(\beta)\ge R^{1/2}$。事实上 $F'(\beta)>0$，由删键损失和[温度导数乘配分平方的非负展开](../../../ising-to-o-n/work/infrared/sharpness/flow.md)即见。

在 (1) 的整段上记
$$
    B(A,s)=\sup_z\sum_{e\in A}\sum_{v\in e}
               \langle s_z\cdot s_v\rangle_{J(s)}^2 ,
$$
这里 $z$ 在有限盒内取，$s_z$ 指单位自旋。由 Ginibre 及严格幂，$B(A,s)\le C b(A)$。因此只要在上面的有限图族中证明
$$
               -F''(s)\le C_\beta(1+B(A,s)) F'(s)                   \tag{3}
$$
就足以排除开温带。可以在右侧再乘任意固定小于 $1-\sigma$ 的 $\log R$ 幂次。这里允许把 $B(A,s)$ 换成 $b(A)$。尚未证明 (3)。后续的[平行键判据](matching.md)允许底图全程有固定正下界，并使两组试验键的间距趋于无穷。

## 只用删除时的布局

先用[周期弱区的删点构造 (4)–(6)](../erosion/screen.md#同时照顾每个起点)，取 $0<\eta<p-1$，周期为 $l$，$h=\lceil l^\eta\rceil$。只用构造中的 $D_*$，不进行最后的加厚和恢复。具体地，对每个充分大的整数 $l$，所得 $l\mathbb Z^3$ 周期点集 $D_*$ 同时满足两条性质。

* 对任意中心、$1\le k\le l$，
  $$
       |D_*\cap(z+Q_k)|\le
            C\min\{k^3,k^2 h^{1-p}+k^{3-p}\log l\}.                \tag{4}
  $$
  对跨周期的方块只用常数个平移块。特别每格密度至多 $C l^{-1-\eta(p-1)}$。
* 令 $B=[-l,2l-1]^3$。对每个 $w\in[0,l-1]^3$，只在 $B$ 里删掉 $D_*$ 后，$w$ 至 $B$ 各面内边界的自由两点和至多 $6l^{-a_0}$，$a_0=(p-1-\eta)/2>0$。这里六面总和取上界，删点也可留作孤立点。该项在原构造用 $\beta_c$，故在 $\beta$ 也成立。所有平移格均有此结论。

取 $L$ 为只依赖于 $p,\beta_c,\eta$ 的充分大整数，令 $l=\lfloor R/(5L)\rfloor$。固定 $x=0,y=R e_1$，把 $D_*$ 整体平移一个周期格内任意位移，在 $Q_{2R}$ 内取所有与平移后点集接触的键，记作 $A$。在包含 $Q_{3R}$ 的任意自由盒内把 $A$ 上强度置零。从 $x$ 出发反复应用[首次越界不等式](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)，每次选当前起点对应的平移格及其 $B$。每次付出至多 $C l^{-a_0}$，新起点距旧起点至多 $4l$。前 $L$ 次所需的键全在 $Q_{2R}$，且终点仍在相应的 $B$ 外。取 $L a_0>4$，就有一致的 $F(0)\le R^{-4}$。

由 (4) 和有界度数得 $|A|\le CR^{2-\eta(p-1)}$。估算 $b(A)$ 时，半径大于 $l$ 的部分只需用这个总数。其余按二进半径 $k$ 分层。令 $k_0=(\log l)^{1/p}$，在 $k\le k_0$ 用体积界，其余用 (4) 的第二个上界，得到
$$
 b(A)\le C\left(1+k_0^{3-2p}
          +\sum_{k>k_0,\ k\text{ 二进}}
                 (k^{2-2p}h^{1-p}+k^{3-3p}\log l)\right)
       \le C'(1+(\log R)^\sigma).
$$
两个几何级数都用到了 $p>1$。

## 只在初始强度选位移

先在无限自由态读 $g(R)=G_\beta(y)$。用[逐对温度预算 (1)](../xy/direction.md#结论)得
$$
      \sum_{e\in E(Q_{2R})}
        \operatorname{Cov}_\beta(\cos(\theta_x-\theta_y),C_e)
                   \le C_\beta g(R)\log^C R ,
         \qquad C_e=\cos(\theta_i-\theta_j),\quad e=ij.
$$
令有限自由盒充分大，未改点积至少是 $g(R)/2$，同一有限和至多增至上述上界的两倍。用[温带内两点下界 (2)](../../../ising-to-o-n/work/infrared/inverse.md#结论)得到 (1) 的点积下界。现在从一个周期格均匀选位移。每条键被选入 $A$ 的概率至多 $C l^{-1-\eta(p-1)}$。所以 $F'(\beta)/F(\beta)$ 的平均至多 $C_\beta R^{-1-\eta(p-1)}\log^C R$。选不超过平均的位移，取 $\epsilon=\eta(p-1)/2$ 得到 (1)。没有要求某固定倍数的盒子也已给出温度预算。

## 从一阶到二阶

以 $t=\beta-s$ 为下降量。直至首次 $F(\beta-t)=F(\beta)/2$，令 $u(t)=F'(\beta-t)/F(\beta)$。其积分是 $1/2$，且 $u(0)\le R^{-1-\epsilon}$。故 $u$ 必达到 $1/(4\beta)$。取首次达到该值的时刻，再取此前最后一次达到 $R^{-1/2}$ 的时刻。在这两时刻之间对 $\log u$ 用中值定理，得到 (2) 及所给的一阶放大。这里 $u'(t)/u(t)=-F''(s)/F'(s)$，没有改用 $\log F$ 的二阶导数。
