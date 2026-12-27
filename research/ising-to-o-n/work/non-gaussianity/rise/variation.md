# 不同两腿的磁核沿真实桥的总变差

**研究推导，待复核。** 取有限零场铁磁球面图 $N=3,4$，初始平方半径 $0<q_i\le1$，$\max_i\sum_j J_{ij}\le L$。允许删去初始零点。各腿含实际半径，$z=s^1+\mathrm i s^2$，$G=V_q$ 为 $\langle z_x\bar z_y\rangle_q$。非负窗 $a,f$ 用作普通桥两端，$G(f,f)\le1$。要随桥读取的核 $V_{q_t}(x,y)$ 有另外两根任意非负磁腿，允许真点，不要求 $x,y$ 的方差有上界。$q_t$ 按桥 $\mu^q_{a,f}$ 的原始时间扣量，仍用未归一测度，$I_t$ 为活动点。

这里把[同窗方差变差](../continuation/energy/window.md#有限图结论)的两根探针分开，也把所走桥的起端单列。若把真点放大以后同终窗混合，方差代价会很高。下面只付它们各自到当前点、终窗的响应。

## 结论

设 $p_i=G(i,f),\ p_x=G(x,f),\ p_y=G(y,f)$。置
$$
   U_i(x,y)=\tfrac12\langle z_i^2\bar z_x\bar z_y\rangle_q,\qquad
          M_i(x)=G(i,x)+p_i p_x .
$$
对任意点集 $D$，
$$
 \boxed{\begin{aligned}
   &\int d\mu^q_{a,f}\int\mathbf1_D(I_t)
                 \left|\frac{d}{dt}V_{q_t}(x,y)\right|dt\\
   &\quad\lesssim_L
      \sum_{i\in D}\frac{G(a,i)}{q_i^2}
          U_i(x,y)^{4/5}\,
          [p_i M_i(x)M_i(y)]^{1/6}\,[p_i^3 p_x p_y]^{1/30}\\
   &\quad\lesssim_L
      \sum_{i\in D}\frac{G(a,i)}{q_i^2}
          [M_i(x)M_i(y)]^{29/30}\,p_i^{4/15}(p_xp_y)^{1/30}.
 \end{aligned}}                                                     \tag{1}
$$
起端 $a$ 可以任意弱。第二步用 $U_i(x,y)\le G(i,x)G(i,y)$，由[同负窗的比较](../traceaxis/exchange.md#全部负腿取真实终点窗)取负窗为 $\delta_i$ 并共轭。两行都适用于把 $D$ 内真实径向导数的逐项上界 $B_i^{q_t}(x,y)/q_t(i)^2$ 代入左侧，$B_i^Q(x,y)$ 是在 $Q$ 读的 $U_i$。

## 在终点窗添一枚公共角

固定当前表 $Q$ 和点 $i$，写 $B=B_i^Q(x,y),\ h=V_Q(i,f)$。考虑两个未归一的带场读数，零场均值仍归一，
$$
  P_+(Q)=\langle z_i^3\bar z_x\bar z_y e^{6(z_f+\bar z_f)}\rangle_Q ,
  \qquad
  P_-(Q)=\langle\bar z_i^3\bar z_x\bar z_y e^{6(z_f+\bar z_f)}\rangle_Q .
$$
有逐表不等式
$$
                 B h^5\le \tfrac12 P_+(Q)^{5/6} P_-(Q)^{1/6}.
                                                                    \tag{2}
$$
给出平面平方振幅，帽表示条件圆周均值。$\widehat B,\widehat h$ 都随平面平方振幅递增，故由[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)和 Jensen，
$B h^5\le\mathbb E[\widehat B\widehat h^5]$。

在条件圆周上加一点 $o$，给 $j$ 至 $o$ 的键强 $2 f_j r_j$，其中 $r_j$ 是当前平面长度。把 $o$ 角固定为零相当于乘 $e^{z_f+\bar z_f}$ 后归一化，配分比记作 $Z(1)$。先把 $x,y$ 固定成格点，在加点图以 $C$ 表单位角荷矩。令 $E=i-o,\ A=2i-x-y$，这里点名表示整数标签。取 $B'=B=E$ 于[五次合并 (2)](../splice/five.md#两荷与一荷的合并)，得
$$
   C(A) C(E)^5
      \le C(A+E)^{5/6} C(A-5E)^{1/6}.
$$
在左边第一份乘 $r_i^2 r_x r_y Z(1)$，其余五份各乘 $r_i Z(1)$。分别取场展开的零阶和一阶，乘积至少为 $2\widehat B\widehat h^5$。右边的 $r_i^7$ 可放大到 $r_i^3$。两项都可把 $Z(1)^6$ 放大到 $Z(6)$，并把加点图的角矩由一倍场放大到六倍场，分别用 Hölder 和圆周 Ginibre。
故所得上界恰为 $\widehat P_+^{5/6}\widehat P_-^{1/6}$。对 $x,y$ 的窗和与条件振幅平均依次用 Hölder 即得 (2)。两根探针始终各出现一次。

## 接回前臂

按[真实停留切口](../traceaxis/active.md#普通链的绝对时间)，在 $i$ 处取一刀，前臂测度为 $\mu^q_{a,i}$，条件续路的质量就是 $h$。用[两点的双向导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)及 (2)，只须估计
$$
   \int \frac{B h}{Q_i^2}\,d\mu^q_{a,i}
     \lesssim
      \left(\int\frac B{Q_i^2}\,d\mu^q_{a,i}\right)^{4/5}
      \left(\int\frac{P_+(Q)}{Q_i^2}\,d\mu^q_{a,i}\right)^{1/6}
      \left(\int\frac{P_-(Q)}{Q_i^2}\,d\mu^q_{a,i}\right)^{1/30}.
$$
每个括号有同一比较。对 $F=B,P_+,P_-$ 分别有
$$
        \int \frac{F(Q)}{Q_i^2}\,d\mu^q_{a,i}
                     \lesssim_L q_i^{-2}G(a,i) F(q).                \tag{3}
$$
去掉逆幂时，前臂染到补块，$F$ 是逐项非负且角均值递增的平面荷表之和。按[两块比较](../saturation/weak/passive.md#一份正实部不等式)立得。

说明即使场阶数不先截断，逆幂也只需固定倍。把 $F$ 逐项展开为同表指定桥，先在不含逆幂的共表上工作。固定所有步列及 $i$ 外全部时间，前臂在 $i$ 的访问数记为 $n$，其余所指定桥在 $i$ 的合计访问数记为 $k$。因 $F$ 在 $i$ 至少有一枚显式标签，$k\ge1$，同点配成零步桥也算一次。按[真实余量的单纯形](../slow/variation.md#逆余量)，$Q_i/q_i$ 的条件律与 $\mathrm{Beta}(N/2+k,n)$ 在固定倍内等价。比较因子仅来自触及 $i$ 的键，故二次逆矩至多 $C_L(1+n)^2$。现在对不含逆幂的共表先读完 $F$ 的全部指定桥，前臂最后读。在任意剩余表上 $n$ 的条件二阶矩一致有界，由[删去首末之间返回段](../axispair/mutual.md#不许增加公共点的删段)即得。该证明的每个返回段对末次停留加 $e^{-\lambda t}$ 以后只需 $N/2\ge1/2$，故同样适用三四分量。如此每一项的常数都不随 $k$ 变，求和给 (3)。

## 初图只留到一枚窗的响应

用分量为三、四时的平面高斯上界。对平衡的平面词，给定从第一枚正腿出发的配对桥，其余平面矩在末图读取。用 (3) 所用的不带逆幂的两块比较，即得按负伙伴求和的递推上界，逐次展开为 $G$ 的全部异号配对。这个递推不生额外的次数常数。
因此
$$
   P_+(q)\lesssim p_i M_i(x)M_i(y),\qquad
   P_-(q)\lesssim p_i^3 p_x p_y .
$$
确实磁场指数自配只给 $\exp(36G(f,f))\le e^{36}$。正三荷图上的 $x,y$ 各自可以接 $i$ 或场，余下至少一根 $i$ 腿必须接场。负三荷图上全部五根指定腿都接场。代回得 (1)。
