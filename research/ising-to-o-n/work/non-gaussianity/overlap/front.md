# 慢增长时真首越的后段响应不放大任何固定正幂

**研究推导，待复核。** 在[远行折返 (5)](return.md#慢增长下只剩小距离)的慢增长设定下，把剩下的两点距离和高度差同时小的部分整段留在一条未估计的短端之内。这里的短只指两个端点位置，允许该段本身任意往返。用的是实际球面桥及其完整余表，可以用真格面，也允许非平面前沿。不用 W。

## 假设和结论

取三维零场最近邻单位球面、$N=3,4$、[偶周期磁化率端点](../../continuity/endpoint.md)及该温度的偶周期热力学极限。假设
$$
             x=\limsup_R\log_R X_R=1 .
$$
沿[宽二荷纪录](../twoplane/regular.md#结论)取 $R$。$w,f$ 为两枚非负光滑紧支体窗，以 $R^{-3}/\sqrt{g_R}$ 为格点单位，$G(w,f)\gtrsim1$，$\mathbb P$ 为 $w\to f$ 普通桥概率。定标固定大盒记为 $Q=Q_{CR}$。$\mathcal C$ 是整路留在 $Q$ 的事件。先固定 $R$ 取足够大偶周期体积，以下上界均可先取热力学上极限。

设实高度 $H$ 在固定倍数大盒内有统一 Lipschitz 常数且 $|H|\lesssim R$。长度 $\asymp R$ 的高度区间 $J$ 有
$$
           H(\operatorname{supp}w)<\inf J,\qquad
             H(\operatorname{supp}f)\ge\sup J+cR
$$
表示对各自支撑的每点都成立。以下须使离 $Q$ 及两窗足够近的 $O(R)$ 范围都有此高度的 Lipschitz 控制。可按任意预定方式延拓到大周期盒，仅在留盒路径上读取结果。对每个 $b\in J$，从 $w$ 读至首次踏入 $\{H\ge b\}$ 的入步，$y$ 为首越点，$\alpha$ 为前缀，$p=\mathbf1-T^\alpha$，未读 $y$ 处的停留。写 $G_p(y,f)$ 为后段总质量，含实际半径，未要求后段留盒。

对任意固定 $\epsilon>0$，存在 $c_\epsilon>0$ 使
$$
 \boxed{\qquad
     \frac1R\int_J \mathbb P\{\mathcal C,\
                   G_p(y,f)>R^\epsilon\sqrt{g_R}\}\,db
                           \lesssim_\epsilon R^{-c_\epsilon}.
       \qquad}                                                      \tag{1}
$$
若选 $H(i)=i_1$，连续高度积分就是对实际格面的求和，至多差两个端层。结论也可对独立高度随机化取平均。原图在所用固定倍盒中 $G(y,f)\asymp\sqrt{g_R}$，故 (1) 给的是相对上界。

## 只围住前缀的近高点

固定 $0<\delta<\min(\epsilon/12,1/10)$，$r=\lceil R^\delta\rceil$。记 $S_b$ 为首越以前已经访问且在 $Q$ 内满足 $0<b-H(i)\le r$ 的格点，还将 $y$ 本身放入。令 $U_b$ 为这些点的半径 $2r$ 盒之并。两集合均在首越时可知。除去平均概率 $O_\delta(R^{-\delta})$ 的留盒路与高度对，有
$$
                  |S_b|\le R^{3\delta},\qquad
                  |U_b|\le C R^{6\delta}.                          \tag{2}
$$
确实每个访问点至多计长度 $r$ 的高度。按[单点命中时间](../traceaxis/slope.md#同一点的时间分布)及[一访盒和 (2)](../twoplane/average.md#远端在壳上平均)，全路在 $Q$ 内访问的点数期望至多 $C R^3 b_R\lesssim_\delta R^{1+\delta}$。也可用[格盒时间和步数](../replica/recordtime.md#任意一层的局部时间)付任意小正幂。对高度积分后除以 $R$ 再用 Markov 即得。这里没有要求先前所有近高点靠近 $y$。

在留盒路上，$U_b$ 与 $\operatorname{supp}f$ 分离。确实 $y$ 最多越过一步的高度，盒半径为 $o(R)$，其余中心均在首越高度以下。设后段为 $\beta$，在**末次**从 $U_b$ 步出时切开，删去该步。记保留步前停留的段为 $\beta_i$，从外邻点起、含外邻点首次停留的末段为 $\beta_o$。$\beta_o$ 完全不碰 $U_b$。给定 $\alpha$ 后这是后段上的唯一分解，不把末次离开当作停时。

## 只比较外侧段

用[两外段的积分式 (1)](../stair/outer.md#先扣两外段)，写 $\mathcal B(a)=Z(a)\prod_i a_i^{N/2-1}$，有
$$
  L_o=\log\frac{\mathcal B(\mathbf1-T^\alpha-T^{\beta_o})\mathcal B(\mathbf1)}
                  {\mathcal B(\mathbf1-T^\alpha)\mathcal B(\mathbf1-T^{\beta_o})}
      \le C\int_{t\in\alpha,\ s\in\beta_o}D(t,s)\,dt\,ds .
$$
这里积分从 $\alpha$ 的原起端和 $\beta_o$ 的**最终端**分别向内，表正是只扣 $[0,t]$ 与 $[s,\zeta]$ 的 $q(t,s)$，没有扣 $\beta_i$。同点项的正部为零。异点若 $b-H(I_t)<R^\delta$，则 $I_t\in S_b$，于是 $|I_s-I_t|\ge r$。因此[远行折返 (5)](return.md#慢增长下只剩小距离)给出
$$
        R^{-1}\int_J \mathbb P(\mathcal C,\ L_o>1)\,db
                  \lesssim R^{-c_\delta}.                          \tag{3}
$$
这一步控制的是 $\alpha,\beta_o$ 两段之间的相互作用，不对 $\alpha,\beta_i$ 之间的对数密度作上界。

固定满足 (2) 的留盒前缀 $\alpha$。在此表的后段测度 $\mu^p_{y f}$ 上要求留盒及 $L_o\le1$。对末次步出的有向边 $j\to k$ 求和。先读 $\beta_o:k\to f$，再读 $\beta_i:y\to j$，二者共同扣量。按[实际时间密度](../traceaxis/active.md#普通链的绝对时间)，$\beta_o$ 单独的质量元正是初图的 $d\mu_{kf}$ 乘 $e^{L_o}$，在所留事件上至多 $e\,d\mu_{kf}$。该比在固定 $\alpha,\beta_o$ 后已知，故可放开 $\beta_i$ 的限制。它在当前余图的总质量至多 $2/N$，步权至多固定常数。即使两段在其它位置反复相遇，先读 $\beta_o$ 时仍只用同一个密度比。这样得到
$$
    \mu^p_{y f}\{\mathcal C,\ L_o\le1\}
          \le C\sum_{j\in U_b,\ k\sim j,\ k\notin U_b}G(k,f)
          \le C R^{6\delta}\sqrt{g_R} .                             \tag{4}
$$
只需用[宽纪录的磁核行和](../twoplane/regular.md#结论)及固定倍盒比较。

当 $G_p(y,f)>R^\epsilon\sqrt{g_R}$ 时，(4) 至多为 $C R^{6\delta-\epsilon}$ 倍当前完整后段质量。此判别在入步已知，对裸前缀测度积分后，分母正好由实际桥质量支付。再加 (2)、(3) 的例外，证明 (1)。

## 末步首越的总质量

设 $\mathbb P(\mathcal C)$ 有正下界。这可对两枚分居两侧的体窗取足够大的固定 $C$，见[跨盒的六面界](../twoplane/cut.md#跨盒桥)。记 $B_y$ 为从 $w$ 到真点 $y$，留盒且最后一步到达的高度严格大于之前全部高度的普通桥质量。对每个 $\epsilon>0$ 有
$$
   \boxed{\qquad
     \sum_{y\in Q} B_y\gtrsim_\epsilon R^{1-\epsilon}/\sqrt{g_R}
                        \ge c_\epsilon R^{2-2\epsilon}.
          \qquad}                                                   \tag{5}
$$
确实在 (1) 之外的留盒事件上，按 $db$ 积分后的质量至少 $cR$。前缀后续至多用 $R^\epsilon\sqrt{g_R}$，将其改成在 $y$ 的一次零步终止。$p_y=1$，这一次停留的总质量有固定正底，可在 $[1/4,1/2]$ 上用有界星作用直接下估。所得路径被 $B_y$ 计入，且只能来自最后一步，允许的高度长度至多为步长的 Lipschitz 上界。即得首式，次式用 $g_R\le C_\epsilon R^{-2+2\epsilon}$。

在真平面高度下，记 $\mathcal D_h=Q\cap\{y_1=h\}$。同一推导对每个保留正质量的单层也成立。因此对除 $O(R^{1-c_\epsilon})$ 个以外的层，
$$
            \sum_{y\in\mathcal D_h} B_y^2
                       \gtrsim_\epsilon R^{-4\epsilon}.
$$
这是**物理桥的平方**，只用 Cauchy 及单层面积。若按[共同振幅的条件角图](../continuation/predict/growth.md#结论)再分解，Jensen 给同样的角桥平方和期望下界。尚未由此得到与 $x=1$ 的矛盾。
