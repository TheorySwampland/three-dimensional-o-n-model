# 方差改变以后的真实路径与旧点的格距

**研究推导，待复核。** 在[稀疏点集](avoid.md#应用于上冲与回落)的三维最近邻零场单位球面，固定有限 $N\ge3$，周期磁化率端点的偶周期热力学极限、W 以及 $3/2<\rho<2$ 的宽二荷纪录下，真桥从 $w$ 到 $f$。仍先热力学后格距。以下点距用原格的最大坐标距离，时间也用原格单位。记
$$
    x=\limsup_R\log_R X_R,\qquad
    X_R=\sum_{j\in Q_R}\langle z_0\bar z_j\rangle,\qquad
    p=\limsup_R\log_R(R^3 b_R),\qquad 1<p\le x\le2 ,
$$
$z=s^1+\mathrm i s^2$。给未预读终端的停时 $\sigma$，只计尚未读完，$y$ 可由此时资料任意选择，不必就是活动点。定义
$$
       \tau=\inf\{u\ge\sigma:\ |P_u-P_\sigma|\ge\eta\},\qquad
       P_t=V_{q_t}(f,f),
$$
$\eta>0$ 固定。未达到或停法失败就取无穷。以 $I_t$ 为真实格点，$\zeta$ 为寿命。

## 结论

对 $0<\kappa<1/59$ 有
$$
   \boxed{\qquad
      \Pr\{\exists t\in[\tau,\zeta):\
                    |I_t-y|_\infty\le R^\kappa\}
                          \longrightarrow0 .
       \qquad}                                                     \tag{1}
$$
特别对于 $y=I_\sigma$，若同窗方差改变了固定量，接下来整路都以趋一概率避开所选点周围这座增长的格盒。没有要求方差始终留在改变后的一侧，也不控制选中点到轨迹的定标正距离。

一般可将 $1/59$ 换成
$$
    \sup_{n\ge2}
          \frac{(3-p)(n+1)/2-3}{(1+x)(n^2-1)/2-1},
                                                                    \tag{2}
$$
其中 $n$ 为整数。下面保留[高荷时间的实际尺度量](duration.md#结论)，也允许只在所选子列上估计它。

## 改变后的入步

先用[任意终窗](target.md#结论)的有限图记号，另假定每点入边强度和一致有界。从选中时刻的当前图 $q$ 与活动点 $i$ 开始，$h=V_q(i,f)$，$V_q(f,f)\le K$。任一集合 $B$ 写
$$
   d_B=\sqrt{V_q(B,B)},\qquad
   L_B=1+\log\left(1+\frac{V_q(i,B)}{h d_B}\right).
$$
这里两点函数中的 $B$ 用格点指示，不含磁单位。记 $e$ 为一次真实入步，$I_e$ 为其位置，$c_e=V_{q_e}(I_e,f)/q_e(I_e)$ 在入步时计算，尚未扣本次停留。在 $\tau$ 严格以后的入步有
$$
 \boxed{\begin{aligned}
      \mathbb E_{if}^q\sum_{e>\tau,\ I_e\in B}\frac1{c_e}
                                &\lesssim_{K,\eta} d_B\sqrt{L_B},\\
      \Pr_{if}^q\{\tau<\zeta,\ I_{\zeta-}\in B\}
                       &\lesssim_{K,\eta}\|f\|_\infty d_B\sqrt{L_B}.
 \end{aligned}}                                                      \tag{3}
$$
第二式直接按终窗换权到 $B$，再用[终窗界 (1)](target.md#结论)。第一式的每个入步，给定裸前缀时 $1/c_e$ 抵消真实的未读质量以后只剩 $q_e(I_e)$。改在该次停留直接终止，按终窗 $B$ 计，这个质量至少为 $C^{-1}q_e(I_e)$。确实在[绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)中只积分当次剩余预算的前一半，方向配分的损失有常数界。由于要求 $\tau$ 严格早于该入步，在这份直接终止的路上改变方差的事件仍然发生过。不同入步计为最后一次入步的路互斥，不付访问数。再用同一个终窗界即得。

## 允许按真前缀选盒

取 $D=\lceil R^\kappa\rceil$，$B$ 为 $y$ 周围半径 $2D$ 的格盒。可限制真桥在 $Q_{C R}$ 内，再放大 $C$，由[六个面](../onset/landing.md#临界应用)即可。故若 $y$ 在更大的固定倍数盒外，可先将它换成盒内一点，以所研究事件的上界为目的。

有以下两个确定性上界，除去趋零概率的例外，对定标大盒中的任意 $y$ 及任意上述停时同时成立，
$$
            d_B\lesssim \sqrt{D^3 X_{4D}\log R},
        \qquad
               V_q(i,B)/h\le R^{10}.                               \tag{4}
$$
第一式为易用任意时刻的版本。对每个预定格盒将 $u=\mathbf1_B$ 按原图能量规范，取 $F=f+u$。$V_0(F,F)$ 有固定上下界，$V_0$ 是单位半径初图。用 $w\to F$ 覆盖原桥，代价为常数，因为 $V_0(w,F)$ 有界，$V_0(w,f)$ 有正底。按[终窗自身的全程指数尾 (5)](target.md#极弱端下的指数尾)，
$$
          \Pr_{w,f}\{\sup_t V_{q_t}(u,u)>l\}\lesssim e^{-c l}.
$$
这里左侧由 $V_{q_t}(F,F)$ 上控，全程无须 $u\le f$。恢复 $u$ 的单位，利用原盒的二点质量至多 $C D^3 X_{4D}$，再对 $O_C(R^3)$ 个中心求并。第二式可直接把 $B$ 放大至覆盖全部候选盒的一座 $Q_{C'R}$，在比值初次过高时按同一裸前缀测度换终点。放大盒终窗的未归一质量至多 $C_{C'}R^3$，由原图 Cauchy 即可。两式都可先在充分大偶周期图上应用。由于 $d\sqrt{1+\log(1+a/d)}$ 对 $d>0$ 递增，在 (4) 上
$$
               d_B\sqrt{L_B}\lesssim \sqrt{D^3 X_{4D}}\,\log R ,
                                                                    \tag{5}
$$
即使个别盒的实际剩余能量极小。

## 处在盒内的步数

记 $n\ge2$ 固定，$r=n^2-1$，$E_n=R^3\sqrt{g_R}(b_R/\sqrt{g_R})^n$。在固定倍数的定标大盒上，按[入步估计 (5)](duration.md#连停留内部也计入)，
$$
                         \sum_e c_e^r=O_{\Pr}(E_n).
$$
由 (3)–(5)，先在 $\sigma$ 限制当时已知的 $P_\sigma\le K$ 及两个良好上界，再放开 $K$，故
$$
      \sum_{e>\tau,\ I_e\in B}\frac1{c_e}
                     = O_{\Pr}\!\left(\sqrt{D^3 X_{4D}}\,\log R\right).
$$
若 $M_B$ 为其中的入步数，Hölder 给
$$
      M_B^{r+1}
           =O_{\Pr}\!\left(E_n(\sqrt{D^3 X_{4D}}\,\log R)^r\right).
$$
所以在
$$
    E_n(\sqrt{D^3 X_{4D}}\,\log R)^r=o(D^{r+1}),\qquad
          \|f\|_\infty\sqrt{D^3 X_{4D}}\,\log R=o(1)                 \tag{6}
$$
时，(1) 成立。确实第二项和 (3) 排除改变以后终止在 $B$ 的部分。只要从半径 $D$ 以内走出 $B$，按最近邻总须在 $\tau$ 严格以后至少有 $D$ 次以 $B$ 为落点的入步，第一项亦排除了这一部分。

最后由 $b_R\lesssim g_R$，有 $E_n\lesssim R^3 b_R^{(n+1)/2}$，$X_{4D}\le D^{x+o(1)}$。代入 (6) 第一项即得 (2) 的严格范围，取 $n=10,\ x=p=2$ 给 $1/59$。第二项只须用 $\|f\|_\infty\lesssim R^{-3/2}$ 和 (2) 不超过 $1/7$，前者由宽纪录下 $R^3g_R\gtrsim1$，后者用 $x,p\ge1$再比较整数 $n$ 即可。这个距离仍只是格点幂次，不给可见跳跃本身的消失。
