# 真首达高度的局部占时与密度代价

**研究推导，待复核。** 在[中段游程](../excursion.md)的两外段读法上，保留跨首达的两枚时间标记。对每个游程尺度和两标记间距，分别估计首达点周围和第一枚标记周围的占时。这里允许走出很远再回来的路。第一节的局部时间估计适用于任意固定有限整数 $N\ge3$。第二节的密度比较限于 $N=3,4$。两节均不要求四点 Wick 反设 W。

## 设置和结论

沿用[阈值和态](../README.md#阈值态与单位)及[中段游程](../excursion.md#设置和结论)的记号。具体取三维零场最近邻铁磁单位球面，以偶周期磁化率端点 $\beta_*$ 的周期极限态取
$$
 G(i,j)=\langle z_i\bar z_j\rangle,\quad z=s^1+\mathrm i s^2,\quad
 g_l=G(0,l e_1),\quad X_R=\sum_{Q_R}G(0,j),\quad
 a_R^2=X_R/R^3,\quad A_R=1+X_R/R .
$$
$Q_R$ 是最大模盒，距离以下也用最大模。令 $x=\limsup_R\log_R X_R\in[1,2]$。按轴点与盒和比较，任意 $\gamma>x$ 有 $g_l\lesssim_\gamma l^{\gamma-3}$。在充分大偶周期图从非负窗 $w$ 到 $f$ 读[普通桥](../../traceaxis/active.md#普通链的绝对时间) $\mu$，各窗支在 $Q_{C_0 R}$ 且逐点至多 $C_0 R^{-3}/a_R$。记 $\mathcal C$ 为全程不出 $Q_{C_1 R}$，$C_1>C_0$ 固定。所有路径估计取固定 $R$ 后的热力学上极限。

对每个在起窗严格上方的整数高度 $h$，读到首次达到该层的入步 $u_h$，未扣落点 $Y_h$ 的停留。未到达的量皆记零。写
$$
    \mathcal E(F)=R^{-1}\sum_h\int_{\mathcal C} F_h\,d\mu .
$$
只需 $|h|\le C_1 R$，$\mathcal E(1)\lesssim1$。$t<s$ 是实际时间，$I_t$ 表位置，
$d(t,s)=\max_{t\le v\le s}|I_v-I_t|$。对二进尺度 $1\le L\le D\lesssim R$，用 $\Omega_h(L,D)$ 表
$$
    t<u_h<s,\quad L\le|I_t-I_s|<2L,\qquad D\le d(t,s)<2D.
$$
记 $B_{L,D}=\mathcal E(\iint_{\Omega_h(L,D)}dt\,ds)$。

* 任意固定有限整数 $N\ge3$，对每个 $\epsilon>0$，
  $$
         \boxed{\quad B_{L,D}\lesssim_\epsilon
                    A_R^\epsilon D^{x+\epsilon} L^{x+\epsilon} .\quad} \tag{1}
  $$
  允许把高度和缩到任一部分，还允许对每条路径只保留部分标记。这是按 $A_R$ 的小幂付费，即使局部尺度为对数阶，也不必先付 $R^\epsilon$。
* $N=3,4$，假设 $x=1$。令 $P,Q$ 为切口 $u_h$ 左右的真实路径，$T^P,T^Q$ 是占时表，$p=1-T^P$。设
  $$
       L_h=\log\frac{d\mu^p_{Y_h f}}{d\mu_{Y_h f}}(Q)
  $$
  为[实际对数密度](../excursion.md#设置和结论)，两测度均未按质量归一。则对每个 $\epsilon>0$，
  $$
        \boxed{\quad \mathcal E((L_h)_+)
                    \lesssim_\epsilon A_R^{3/4+\epsilon} .\quad}       \tag{2}
  $$
  这将 $x=1$ 分支上此前的 $30/31$ 降到任意大于 $3/4$ 的指数。特别地，只要沿所用半径 $A_R=O((\log R)^\lambda)$，$\lambda<4/3$，则对任意 $\delta>0$，
  $$
     \mathcal E\!\left(
       \mathbf1_{\{u_h<\infty,\ G_p(Y_h,f)>R^\delta G(Y_h,f)\}}
                   \right)=o(1).                                     \tag{3}
  $$

## 一、用大阶时间标记控制依首达点选出的盒

以下令 $1<\gamma<3$，只需 $g_l\lesssim l^{\gamma-3}$。把空间分成边长 $l$ 的不交格胞 $J$，$T_J$ 为整路在其中的实际时间。对一切固定奇数 $m\ge3$，边长 $1\le l\lesssim R$ 的二进格胞有
$$
    \int T_J^m\,d\mu
        \lesssim_m a_R^2\,l^{3+(m-1)\gamma}                         \tag{4}
$$
于所需固定倍数的 $R$ 盒。下文常数可依赖 $\gamma$。

先看 $m$ 个互异位置 $i_1,\ldots,i_m$，两两距离至少 $d\ge1$。在桥上对 $m$ 枚时间标记的次序求和。按[时间切口](../../tensor/cut.md#原格点恒等式)，一项为取定次序的 $m+1$ 条同表普通桥。依次给各段两个端腿相反的平面荷，两段共有的标记处两腿同号。$m$ 为奇数，首尾两窗的腿同为正。放开配对，用[多标签交换 (4)](../../../large-charge/labelexchange.md#多标签交换)与真空逐对抽取。$w,f$ 都只能接到某枚标记，各付 $C a_R$，因为
$$
       G(w,i),G(i,f)\lesssim a_R\qquad(i\in Q_{CR}).
$$
其余 $m-1$ 对均为异点，各付 $C d^{\gamma-3}$。得
$$
      \int\prod_{b=1}^m T_{i_b}\,d\mu
                   \lesssim_m a_R^2 d^{(\gamma-3)(m-1)}.             \tag{5}
$$
标记可与真实端点重合，端窗间距也无要求。只取一次标记即得
$\int T_i\,d\mu\lesssim a_R^2$，所以 $T_i\le1$ 给出 (4) 的格点起步。

按[局部占时分格](../entropy.md#在小盒里停留的步数)，取充分大的固定二进数 $H$，$l\ge H$ 时令 $d=l/H$。按每点占时权在 $J$ 内独立抽 $m$ 枚。若分离达 $d$ 的概率至少 $1/2$，则 $T_J^m$ 至多为分离项总和的两倍，(5) 贡献至多 $C_{m,H}a_R^2 l^{3+(m-1)\gamma}$。否则由逐对并集界，某个 $d$ 级子胞的时间至少为 $c_m T_J$。故余项可用 $C_m\sum_{J'\subset J}T_{J'}^m$ 上控，和取 $H^3$ 个子胞。相对于 (4) 右边，递推系数为 $C_m H^{-(m-1)\gamma}$，选 $H$ 使之小于 $1/2$。$l<H$ 用单点和幂均值给出起步，得 (4)。

令
$$
      M_h(l,D)=
       \max\{T_J:J\text{ 的边长为 }l,\ J\cap Q_{8D}(Y_h)\ne\varnothing\},
            \qquad 1\le l\le D .
$$
给定一条路径及一个 $J$，要使其进入此最大值，$h$ 必在 $J$ 的高度范围上下 $8D$ 内，故至多有 $C D$ 个可用高度。这一步只使用 $Y_h$ 的第一坐标，没有选择位置后的独立性假设。用 $\max T_J^m\le\sum T_J^m$，(4) 给出
$$
  \mathcal E(M_h(l,D)^m)
       \lesssim_m \frac{D}{R}(R/l)^3 a_R^2 l^{3+(m-1)\gamma}
       \lesssim_m A_R D\,l^{(m-1)\gamma}.                            \tag{6}
$$
由于 $|I_t-Y_h|\le 2D$，第一枚标记的可用时间至多 $C M_h(D,D)$。给定 $t$，第二枚在 $I_t$ 的 $2L$ 邻域，可用时间至多 $C M_h(L,D)$。故 Hölder 给出
$$
     B_{L,D}\lesssim_m (A_R D)^{2/m}
                                  (DL)^{(1-1/m)\gamma}.              \tag{7}
$$
选 $\gamma$ 略大于 $x$，再取 $m$ 充分大即得 (1)。

在 $x=1$ 时，(6) 还直接给出整路在首达点半径 $D$ 内的占时均值至多
$C_\epsilon A_R^\epsilon D^{1+\epsilon}$，允许首达后任意多次离开再回来。这个上界本身没有给出近场占时下界。

## 二、与两外段的三荷估计合用

以下 $N=3,4$，$x=1$。写 $q(t,s)=1-T_{[0,t]}-T_{[s,\tau]}$，$\tau$ 是整路寿命。用
$$
    D_q(i,j)=\frac{\langle z_i^2\bar z_j^2\rangle_q}{q_i^2q_j^2}
                       \quad(i\ne j),\qquad
    F_{L,D}=\mathcal E\left(\iint_{\Omega_h(L,D)}
                        D_{q(t,s)}(I_t,I_s)\,dt\,ds\right).
$$
由[两外段密度公式 (1)](../../stair/outer.md#先扣两外段)，同点混合项非正，故
$\mathcal E((L_h)_+)\le C\sum_{L,D} F_{L,D}$。

对每对固定位置 $i,j$，先读 $w\to i$ 和 $f\to j$ 两条外段，记未归一同表测度为 $\Pi_{ij}$。给定外段，在余图 $q$ 上计算使 $\Omega_h(L,D)$ 及整路留盒成立的中段质量 $R_{q,h}$。这里限制可依赖已给的两段，且 $0\le R_{q,h}\le G_q(i,j)$。若非零，必有
$$
                   i_1<h\le i_1+2D.
$$
因此 $B_{L,D}$ 和 $F_{L,D}$ 可分别写成对此批 $i,j,h$ 的
$\int R_{q,h}\,d\Pi_{ij}$ 和 $\int R_{q,h}D_q(i,j)\,d\Pi_{ij}$ 求和并除以 $R$。不需要把 $R_{q,h}$ 以外的分母换成未改图的半径。

设 $K_3(i,j)=\langle z_i^3\bar z_j^3\rangle$。记 $r=q_iq_j$、$k=\langle z_i^2\bar z_j^2\rangle_q$。用[两外段的 (4)–(6)](../../stair/outer.md#不截中段的一个额外因子)，
$$
 \int R_{q,h}D_q(i,j)^2\,d\Pi_{ij}
       \le\int\frac{\langle z_i^3\bar z_j^3\rangle_q}{r^3}\,d\Pi_{ij}
       \lesssim G(w,i)G(j,f)K_3(i,j).
$$
首项只用 $G_q(i,j) k^2\le r\langle z_i^3\bar z_j^3\rangle_q$。第二项已可放开中段限制。按 $O(R^3 L^3 D)$ 个位置及高度三元组求和，$K_3(i,j)\lesssim G(i,j)^3$ 由与真空抽对即得。对整个积分用 Cauchy，
$$
  F_{L,D}\lesssim
       \sqrt{B_{L,D}\,A_R D L^3 g_L^3}.
$$
结合 (1)，对任意充分小的 $\eta>0$ 都有
$$
       F_{L,D}\lesssim_\eta A_R^{1/2+\eta}\frac{D}{L}D^\eta .        \tag{8}
$$
这里可先取 (1) 的误差指数及 $g_l\lesssim l^{-2+\eta'}$ 中的 $\eta'$ 充分小于 $\eta$，最后用 $L\le D$。

若 $D\ge32L$，再用[中段远游后删步 (4)](../excursion.md#对高度求和)的第二个上界，
$$
          F_{L,D}\lesssim_\eta A_R\frac{L}{D} D^\eta .
$$
取这条与 (8) 的几何平均。当 $D<32L$ 时直接用 (8)。两种情形均得
$$
          F_{L,D}\lesssim_\eta A_R^{3/4+\eta}D^\eta .                \tag{9}
$$

为把对数也记到 $A_R$ 上，取 $T=\max(1,A_R^3)$。对 $D>T$ 的全部项用[大游程尾界 (2)](../excursion.md#设置和结论)，其前提 $g_l\lesssim l^{-2+1/50}$ 由 $x=1$ 保证，代价至多 $C A_R T^{-1/10}\le C A_R^{7/10}$。对 $D\le T$ 用 (9)，总计至多
$C_\eta A_R^{3/4+4\eta}(1+\log A_R)^2$。先选 $4\eta<\epsilon$ 再吸收对数即得 (2)。不能直接对 (9) 求到 $R$，那会重新带入 $R^\eta$。

证明 (3) 时，先在左边再限 $L_h\le(\delta/2)\log R$。固定一份满足上冲条件的前缀，该部分的后段总质量至多为
$$
      R^{\delta/2}G(Y_h,f)\le R^{-\delta/2}G_p(Y_h,f).
$$
因此对这项可放开留盒限制，用 $O(R)$ 个高度和 $G(w,f)\lesssim1$。另一项由 (2) 至多
$C_{\epsilon,\delta} A_R^{3/4+\epsilon}/\log R$，取 $\epsilon$ 使 $\lambda(3/4+\epsilon)<1$ 即得结论。此证明也允许只取一张固定中面，以沿第一坐标平移两窗并用同一扩大窗控制路径积分即可。具体在 (2) 中，$L_h$ 的路径表达与两窗无关；对每份从初始中面平移 $O(R)$ 后的路径，统一扩大留盒及两窗，再将这些高度平均。可假设起窗离该面有正比例距离，只取这距离一半以内的平移，保证扩大后起窗仍严格在所用全部高度之下。最后在原窗上重新使用上冲的分解，得到固定中面的 (3)。

## 只在末步碰到面

在[原图末步首达 (7)](../excursion.md#原图桥直到最后一步才碰到终点面)所取的宽纪录、两窗、大盒和高度范围内，记 $E_y$ 为从 $w$ 到 $y$ 的原图桥直到末步才首次达到高度 $y_1$，$\mathcal D_R=Q_{C_1R}\cap\{|y_1|\le R/4\}$。若 $x=1$，对每个 $\epsilon>0$ 有
$$
    \boxed{\quad
      \frac{\sum_{y\in\mathcal D_R}\mu_{wy}(E_y)}
           {\sum_{y\in\mathcal D_R}G(w,y)}
       \ \ge\ \frac{c}{A_R}\exp(-C_\epsilon A_R^{3/4+\epsilon}) .
    \quad}                                                           \tag{10}
$$
分子可只用未出盒的路径。确实高度与路径的联合平均质量有正底。按该文的末步拼接，在每份首达前缀后接零步停留，质量有常数下界。原图中从落点到 $f$ 的质量至多 $C a_R$，故分子至少为
$c R a_R^{-1}\mathcal E(\exp(-L_h))$，这里仅取所述高度范围并计到达部分。用 Jensen 和 (2)，再用分母至多 $C R^3a_R$ 得 (10)。

因此，若能在这些尺度上独立给出 (10) 左端的某个固定负幂上界，将强制 $A_R\gtrsim_\eta(\log R)^{4/3-\eta}$，对任意 $\eta>0$ 成立。本文没有这个负幂上界。(3) 也没有控制近场概率窗与远窗的**相对**响应到与[定标时钟](../first.md#结论)相同的精度，故不能据此排除 W。
