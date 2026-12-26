# 稀有首段在两种标记测度之间的双向传递

**条件推导，待复核。** 在[两场端的标记换端](relay.md)中保留有号差，得到下述双向结论。它可用于任意首段事件，包括看过两条首段的每一步和绝对时间以后才确定的观测。与[只换一枚普通端](../../../ising-to-o-n/work/xy-cft/pressure/replace.md)及[两侧首达的另一证明](../../../ising-to-o-n/work/xy-cft/amplitude/return.md)相比，本页着眼于**反向传递**以及在同一张图上需要保留什么参考测度。正向的两侧首达已有后者的直接证明；[两种实路一起换端](stamp.md)给另一条推导。

## 两个硬端

三维临界自由 XY 的[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。取以下任一图。

* [无限平行硬端](../../../ising-to-o-n/work/xy-cft/pressure/plate.md)，内层沿时间轴为 $[-N,N]$，标记点 $x$ 为中面上一枚确定格点，$W$ 为中面实际磁化。
* [标准有限柱](criterion.md#中面真实横向簇的柱曲率判据)，内层为 $[-N,N]\times[-4N,4N]^2$，$x$ 在中面中央半径 $N$ 的方块中。取 $W=W_{\lfloor N/8\rfloor}$。用[内区公式](relay.md#按同一首段测度读三个问题)时将盒中心移至 $x$ 即可。

$h$ 为两端合并的场。记 $g_j=a_j^2$ 为撤场全格复二点轴值，$b_j^2$ 为真二荷二点轴值，取 $s\le N/1000$ 使得 $W\asymp a_s$，$W\le\epsilon_0 a_s$。取 $\Theta=W/a_N$，由[正边界下界](../../../ising-to-o-n/work/xy-cft/amplitude/natural.md#齐次场和正边界)有 $\Theta\gtrsim1$。平板中可先缩小自然尺度固定倍数。取 $a$ 在同一中面，到 $x$ 的距离 $D$ 是 $s$ 的小固定比例。$l\ll D$。每个读数均用[两根活动腿的记号](relay.md#按同一首段测度读三个问题)，前缀只读至半径 $l$ 的首次到达，不读出口当次停留。对 $0\le F\le1$ 的任意对称测试，取
$$
           H(F)=M(F)/b_s,\qquad A(F)=A_a(F)/(W b_s).
$$
两个有限测度质量一致有上界。$H$ 用全部两场端，$A$ 中一条必接到指定普通点。仍用同一图中的真实直配 $V_{ab}(F)$，对每个 $r\in[Cl,cD]$ 在同一面取距 $x$ 为 $r$ 的一枚普通点 $b$，记
$$
                B_r(F)=V_{ab}(F)/(g_D b_r).
$$
也是有界测度，由逐路撤场再对**去掉测试**的整份零场三点用 Ginibre 和[一近一远](../../../ising-to-o-n/work/large-charge/onefar.md#结论)。以下常数依赖预选的半径比例，不随 $N,l,r$ 改变。

## 只在余图手动加入一个软端

对每一份留下的振幅 $p$，有
$$
                        m_h^p(b)\ge c a_N .                         \tag{1}
$$
平板时取一枚在右硬端以外、边长为 $N/10$ 的体窗，离 $x$ 的距离在 $2N$ 至 $3N$ 之间。赋均匀概率 $f$，场为 $f/a_N$。可在有此前缀削弱的全格真空上先加该场，再把两张端面全锁到同一方向。最后一步单调增加磁化，钉定后外部试场对内部不再有影响。加入软场的分母由普通 Wick 有界，分子一次项至少 $c a_N$，因为从 $b$ 至试窗的撤场二点至少 $c g_N$。这又由[任意端距的小盒命中](../../../ising-to-o-n/work/xy-cft/pressure/touch.md#任意端距比的小盒命中幂次与中间标记下尾)得到，原全格中访问前缀盒的代价至多 $C g_N(l/r)^\gamma$。

对标准有限柱，先沿时间延长到 $[-4N,4N]$，侧壁仍自由。在同一横向位置、时间约 $2N$ 处取边长 $\epsilon N$ 的体窗。只须给延长柱上、局部削弱后的 $G_0^p(b,f)\gtrsim g_N$。取小固定 $\lambda>0$，由中面向该窗沿时间方向以步距 $\lambda N$ 排一列中心。在每个中心处放一座边长 $\epsilon N$ 的立方体，$\epsilon\ll\lambda$，首座距中面 $\lambda N$，末座取作该体窗。相邻两座之间及 $b$ 到首座的撤场二点均至少 $c g_{\lfloor\lambda N\rfloor}$。确实从全格相应位置删去达到延长柱外的路径至多损失 $C g_N$，按六面[混合触面界](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)即可。再删去碰到前缀盒的路径，只损失
$C g_{\lfloor\lambda N\rfloor}(l/\min(r,\lambda N))^\gamma$。选小 $\lambda$ 及 $l/r$ 即足够，其余步列在削弱后不减。

每座小盒的撤场二点满足[经由一枚体窗的乘积下界](../../../ising-to-o-n/work/xy-cft/arm/relay.md#两枚任意外腿)的方差条件，因为距删边区域至少为 $c\lambda N$，留在附近的普通路给出逐点误差至多 $C g_{\lfloor c\lambda N\rfloor}$，相对边长 $\epsilon N$ 的单位可以任意小。以各盒自己的裁剪均匀窗为中继，逐次应用所引乘积下界，通过每座只损固定因子。盒数只依赖 $\lambda$，也可在最后一步直接取各点而后平均，故得 $G_0^p(b,f)\gtrsim g_N$。随后同平板的软场及全锁比较即得 (1)。整个证明均只改动给定前缀之后的余图，没有对比前缀本身在两张有不同硬边界的图上的密度。

## 一个权重仍然留在前缀上

取 $0<\alpha<D_2-2\Delta$，$\zeta>\Delta$，$\delta=r/D$。定义
$$
     \widehat A_r(F)=
          \frac{\int F m_h^p(b)L_a^p(i+j)\,d\nu_h}{g_D b_s},
     \qquad
     \widehat H_r(F)=
          \frac{2\int F C_h^p(i+j) K_h^p(a,b)\,d\nu_h}{g_D b_s}.
$$
这里 $i,j$ 是两枚活动点。由 (1)、$m_h^p(b)\le W$ 及[换端所用两点](relay.md#比较的尺度)，
$$
       c H(F)\le\widehat H_r(F)\le C H(F),\qquad
       c\Theta^{-1} A(F)\le\widehat A_r(F)\le C A(F).
$$
有
$$
 \boxed{\quad
    |\widehat A_r(F)-\widehat H_r(F)|
     \le C\left[\delta^\alpha+
          \sqrt{\delta^\alpha H(F)}+\delta^{-\zeta}\sqrt{B_r(F)}\right].
 \quad}                                                             \tag{2}
$$
确实在[有号换端 (1)](relay.md#只付一条或两条真实直连)中先把 $C(P)G(a,b)$ 的积分保留为 $C g_D b_s H(F)$。由该文 (3) 及 $D\asymp s$，净二荷项 $Q$ 至多 $C g_D b_s d_D/d_r$。与 $V_{ab}$ 相乘开根后，相关比值恰为
$$
                 \left(\frac{d_D b_r}{d_r b_D}\right)^{1/2}
                            =(g_r/g_D)^{1/2}\lesssim\delta^{-\zeta}.
$$
按正规变化及相对荷比的幂降即得 (2)。不宜把 $\widehat A_r$ 中的磁化先行替为未削弱磁化。

## 一份参考测度及任意筛选

固定充分大的整数 $j_0$，取 $r_j=\lfloor 2^{-j}D\rfloor$，$j_0\le j\le j_*$，以 $r_j\ge C l$ 截断，令
$$
       B(F)=\sum_{j=j_0}^{j_*} 2^{-j} B_{r_j}(F),\qquad
                        \lambda_*=\frac{\alpha}{2\alpha+2\zeta+1}.
$$
每个 $j$ 的普通端按半径预先选定。由 (2)，对全部测试同时成立
$$
 \boxed{\begin{aligned}
 H(F)&\le C\left[A(F)+(l/D)^\alpha+B(F)^{\lambda_*}\right],\\
 \Theta^{-1} A(F)&\le C\left[H(F)+(l/D)^\alpha+B(F)^{\lambda_*}\right].
 \end{aligned}}                                                     \tag{3}
$$
确实 $B_{r_j}(F)\le2^j B(F)$。将 $\sqrt{\delta^\alpha H(F)}$ 按需吸收到 $H(F)$，再取 $\delta$ 可比于 $(l/D)+B(F)^{1/(2\alpha+2\zeta+1)}$ 即可，若超过允许的上限则用总量。$l/D$ 有固定下界或半径太小时同样直接成立。

特别地，若 $l/D\to0$，测试 $F_N$ 对上述普通两端参考有 $B(F_N)\to0$，则 $A(F_N)\to0$ 蕴含 $H(F_N)\to0$。若另有一臂上界 $W\lesssim a_N$，两种消失等价。对一个指定的母步序列，只要求在这些半径上有此一臂界；没有对所有外部条件分布作绝对连续的主张。对平板而言，不预设一臂时由[同半径磁化界](same.md#中面的一臂单位)可在第二式用 $(1+T_N)^\theta$ 支付 $\Theta$，$T_N$ 指标准柱。有限柱可用对应较小半径的 $T$。式 (3) 比较的是时间标记下的稀有事件，不能直接去掉标记。
