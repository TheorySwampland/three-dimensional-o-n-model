# 在两次标记的近端保留最高层，定量排除一段上增长指数

**研究推导，待复核。** 在[负响应的两个矩](thin.md)基础上，把 $N=3,4$ 的上增长指数下界改进到
$$
    \boxed{\quad x=\limsup_{R\to\infty}
       \frac{\log X_R}{\log R}>1+\frac1{225}.\quad}                \tag{1}
$$
不假设四点 Wick。本页的改动有两处。首达下界对留出的那段路用四阶矩。两桥上界先把候选终点求和，按两处标记的距离计一次占时，再把合成路的最高层条件放进负响应的半阶矩里。以下没有得到下增长指数的相同结论。

## 假设和桥的质量

三维零场最近邻铁磁单位球面，取[偶周期磁化率阈值和极限态](../README.md#阈值态与单位)，不作自发磁化起点假设。记 $z=s^1+\mathrm i s^2$，$G(i,j)=\nu(z_i\bar z_j)$，$K_m(i,j)=\nu(z_i^m\bar z_j^m)$，$X_R=\sum_{|i|\le R}G(0,i)$，$a_R^2=X_R/R^3$，距离用最大模。反设 $x\le1+1/225$。下文取
$$
 \varepsilon=1/225,\qquad \lambda=2-\varepsilon,\qquad
 \tau=31/200.
$$
用 $\lesssim_*$ 允许乘 $C_\zeta R^\zeta$，其中 $\zeta>0$ 任意。由轴比较及盒均值，
$$
      R^3a_R^2\lesssim_* R^{1+\varepsilon},\qquad
      G(i,j)\lesssim_* (1+|i-j|)^{-\lambda}
$$
在固定倍数盒内成立。为了避免吸收任意小幂时的记号，在以下证明各处也可先将 $\varepsilon$ 取为略大于 $1/225$ 的常数。最终所需的数值不等式全是严格的，且连续，故对这样的 $\varepsilon$ 仍成立。下文用这后一约定，此时以上两个上界均可去掉星号。

取[无穷多次的二荷宽纪录](../crossing/README.md#全程积分给出的四阶下界)及[留盒正底所用两窗](../excursion.md#原图桥直到最后一步才碰到终点面)。在 $\pm R e_1$ 的两个小邻域取非负起终窗 $w,f$，各为均匀概率窗除以 $a_R$，起窗在负侧。$G(w,i),G(i,f)\lesssim a_R$ 于任意固定倍数盒内，$G(w,w),G(w,f)\lesssim1$。[普通桥](../../traceaxis/active.md#普通链的绝对时间) $\mu_{wf}$ 整路留在 $Q_{C_1R}$ 内的质量有正下界，$C_1$ 是充分大固定常数。各 $R$ 先在充分大的偶周期图上论证，所有上、下界分别取热力学的上、下极限，无需对桥取无限体积极限。

目标点集为 $\mathcal D_R=Q_{C_1 R}\cap\{|y_1|\le R/4\}$。记 $b_y$ 为 $\mu_{wy}$ 中整路留盒且末步才首次到达高度 $y_1$ 的质量，目标量为 $S_R=\sum_{y\in\mathcal D_R} b_y^2$。以下将得到
$$
 R^{1-\left(\frac53+\frac{8+4\varepsilon}{3\tau}\right)\varepsilon}
       \lesssim S_R
       \lesssim_* R^{9/10+3\varepsilon}.                       \tag{2}
$$
在 $\varepsilon=1/225$ 时左幂大于 $0.915$，右幂小于 $0.914$，故矛盾。

## 留出一段路后的四阶矩

按[两条外段](../crossing/thin.md#在两条外段之间留一段路)，沿整条留盒的 $\mu_{wf}$ 路，在首次到达目标高度 $h$ 的入步后、尚未在落点 $y$ 停留时截出前段 $P$。再在第一次达到 $|v-y|=m$ 的入步 $u\to v$ 后截出后段 $Q$，包含 $v$ 的停留。$m$ 为 $o(R)$ 且至少为四。设 $T,U$ 为两外段占时，$q=1-T-U$，$H(q)=Z(q)\prod_i q_i^{N/2-1}$ 为方向配分乘径向幂，记
$$
 L_m=\log\frac{H(q)H(1)}{H(1-T)H(1-U)} .
$$
按所引文 (3) 及[游程分档 (4)](../excursion.md#对高度求和)，在 $\mu_{wf}$ 留盒质量下对 $h$ 求和除以 $R$，$L_m>1$ 的质量至多
$$
 C R^\varepsilon
 \sum_{D\ge m/4}\sum_{L\le D}
      \min\{D L^{3-11\lambda/5},\ L^{3-\lambda}D^{3-2\lambda}\}
       \lesssim R^\varepsilon m^{-\tau}.
$$
两处都是二进和。当 $D<32L$ 时原式只有第一界，但该界至多是第二界的常数倍。按 $L=D^\theta$ 分开，
$\theta=(2\lambda-2)/(6\lambda/5)$，得 $(11\lambda/5-3)\theta-1>\tau$。取
$m=\lceil C_2 R^{\varepsilon/\tau}\rceil$，$C_2$ 充分大，故 $L_m\le1$ 的质量对高度求和后至少 $cR$。

记 $\nu_y$ 为截至 $y$ 的留盒首达前段的裸测度，$B=\sum_y\int d\nu_y$。对 $y,u,v$ 求和，设
$$
 d\Omega=e^{L_m}\mathbf1_{\{L_m\le1,\ q>0\}}\,d\nu_y(P)\,d\mu_{vf}(Q)
$$
含上述位置求和，要求 $u\sim v$ 且 $|u-y|=m-1$、$|v-y|=m$，不可用表处整个密度取零。由实际时间密度，先读这两段，再放开中间从 $y$ 到 $u$ 的路，另计一步 $u\to v$ 的常数因子，有
$$
  R\lesssim\int G_q(y,u)\,d\Omega,\qquad
                \int d\Omega\lesssim m^2a_R B.                    \tag{3}
$$
各 $G_q$ 及 $K_{k,q}$ 都带余表的实际半径。我们还用
$$
 \int G_q(y,u)^4\,d\Omega
       \le\int K_{2,q}(y,u)\,d\Omega
       \lesssim R^3 a_R^2 m^{2-2\lambda}.                         \tag{4}
$$
第一步为[双角估计 (5)](../../stair/outer.md#不截中段的一个额外因子)，因为 $q_yq_u\le1$。第二步保留 $e^{L_m}$ 作为同表密度，去掉 $L_m\le1$。删去 $P$ 最后一步 $y'\to y$，$y'=y-e_1$，得到含末停留的完整外臂 $w\to y'$，只多一个常数步权。$y$ 未读停留，所以余表不变。对每组三点，去掉首达和留盒条件，按[两外臂接额外标签的证明](../excursion.md#在保留下来的中段删掉一步)，给第一臂两根实腿 $X_w X_{y'}$，$X=\sqrt2\,s^3$，第二臂配 $z_v\bar z_f$，在余表插 $z_u^2\bar z_y^2$。放开配对后由两块反序和逐次抽对，上界为
$$
 C\langle X_wX_{y'}z_v z_u^2\bar z_f\bar z_y^2\rangle
    \lesssim G(w,y')\, a_R m^{-2\lambda}.
$$
确实分出实腿后，两个 $y$ 负腿都必须配给 $u,v$ 中的正腿，$f$ 窗也只能配给它们。数 $O(R^3m^2)$ 组三点，得 (4)。

对 (3) 用 Hölder 及 (4)，
$$
 R\lesssim (m^2a_R B)^{3/4}
                  (R^3 a_R^2m^{2-2\lambda})^{1/4},\qquad
 B\gtrsim R^{1/3}a_R^{-5/3}m^{-(8-2\lambda)/3}.
$$
在 $y$ 只加一段长在 $[1/4,1/2]$ 的停留有固定正代价，故 $\sum_y b_y\gtrsim B$。Cauchy 给 $S_R\gtrsim B^2/R^3$，即 (2) 的下界。

## 两条路在首次公共点以前

按[首次公共点处的拼合](../further/separation.md#在首次公共点前收取密度差)取两份独立的留盒末步首达桥，终点同为 $y$，再求和 $y$。在两条步列中令首次公共点 $k$ 是下标和最小的重合点，平局按固定顺序决定。两条路在到 $k$ 之前的前缀顶点集不交，均未曾访问 $k$。在这两条前缀上各读到一枚时间标记 $t,s$，位置为 $i,j$，已读占时分别为 $T,U$。令
$$
 p=1-T,\quad p'=1-U,\quad q=1-T-U,\quad r=q_i q_j=p_i p'_j,
 \qquad V=(-\partial_i\partial_j\log H(q))_+.
$$
记 $B(t,s)$ 是在其左下矩形内按当时的表积分 $V$，$B_*$ 为两段直到入 $k$ 未停留时的整矩形积分。若 $B_*>1$，按 $t+s$ 从小往大收至质量一，故只在 $B(t,s)\le1$ 积 $V$ 就至少为一。若 $B_*\le1$，两条到 $k$ 的前段由独立密度改用同表密度至多花 $e$，因为后者与前者之比为
$$
      H(q)H(1)/(H(p)H(p'))\ge e^{-B_*}.
$$

先记下 $\mu_{ww}$ 在固定倍数盒内的两个统一占时界。任取 $\zeta>0$，除任意负幂质量外，
$$
 \max_h T(\{x:x_1=h\})\le R^{\varepsilon+\zeta},
 \qquad \max_i T(Q_\ell(i))\lesssim R^\zeta\ell^{1+\varepsilon}
       \quad(1\le\ell\lesssim R).
                                                                    \tag{5}
$$
集合均交固定倍数盒。确实[任意奇数高矩 (4)](../next/arrival.md#一用大阶时间标记控制依首达点选出的盒)取 $\gamma=1+\varepsilon$，得边长 $\ell$ 的格胞占时 $n$ 次矩上界 $C_n a_R^2\ell^{3+(n-1)(1+\varepsilon)}$。对单层方片按[最高层估计](../further/separation.md#近端拼合及最高层的费用)将分格改为二维，得 $C_n a_R^2\ell^{2+(n-1)\varepsilon}$。这里相距至少 $\ell/H$ 的 $n$ 枚标记付 $C_{n,H} a_R^2\ell^{2n-(n-1)\lambda}$，集中在某个子片上的递推系数为 $C_n H^{-(n-1)\varepsilon}$，故可固定 $H$ 吸收。对固定倍数盒内所有层及二进格胞并界，取充分大奇数 $n$ 即得 (5)。例外上的时间乘积用盒体积的固定幂控制。

对 $B_*\le1$，取 $K=R^{1/5}$。若 $|k-y|\ge K$，一访上界 $C G(w,k)G(k,y)$ 按两桥独立使用，再求和 $y,k$，得
$$
 C R^3 a_R^2 K^{3-2\lambda}.
$$
若 $|k-y|<K$，后段各付至多一，前段换同表。在 $k$ 插一段长在 $[1/4,1/2]$ 的停留并反向接第二段，得到一条留盒 $\mu_{ww}$ 桥及一枚停留标记。代价有固定下界，且可恢复两段。标记在最高层以下 $K$ 层以内，每枚至多对应 $C K^3$ 个 $y$。由 (5) 该项 $\lesssim_* K^4R^\varepsilon$。两项都低于 (2) 的右幂。

## 先求和终点，再保留最高层

余下估计 $B_*>1$ 的贡献。按 $1+|i-y|,1+|j-y|,|i-j|$ 分二进档 $d,D,\ell$，交换两路使 $d\le D$。取 $E=E(i,j)$ 为满足前两个距离档的所有 $y\in\mathcal D_R$。记 $\mathcal E$ 为在固定倍数盒内对 $\ell\le|i-j|<2\ell$ 的 $i,j$ 求和后，按独立普通桥 $\mu_{wi}\otimes\mu_{wj}$ 积分，均含末停留，暂不加限制。定义
$$
 M=\sum_{z\in E} c_i(z)c_j(z),\qquad
 c_i(z)=G_p(i,z)/p_i,\qquad c_j(z)=G_{p'}(j,z)/p'_j.
$$
定义 $W=rV$，但只保留下列条件，条件外置零。

* 两前缀留盒、顶点集不交，且 $B(t,s)\le1$。
* 存在 $y\in E$ 使两前缀的最高层都不超过 $y_1$。

在实际两处时间标记各切一次，放开后段限制，前段含各自的末停留。按[时间切口](../../traceaxis/active.md#普通链的绝对时间)，积分 $V$ 后两后段的费用合起来为 $V\sum_{z\in E}G_p(i,z)G_{p'}(j,z)=WM$ 在保留处的值。因此每档要求的是 $\mathcal E(WM)$ 的上界。

先列出未使用最高层的四个估计。设 $A=R^{1+\varepsilon}$，则
$$
 \begin{aligned}
 \mathcal E W&\lesssim A \ell^{3-2\lambda},&
 \mathcal E W^{5/2}&\lesssim A\ell^{3-3\lambda},\\
 \mathcal E M&\lesssim A\ell^3 d^{3-\lambda}D^{-\lambda}
                         \le A\ell^3 D^{-1+2\varepsilon},&
 \mathcal E M^4&\lesssim A\ell^3 d^{12-4\lambda}D^{-2\lambda}
                         \le A\ell^3 D^{6\varepsilon}.
 \end{aligned}                                                       \tag{6}
$$
第一行按[负响应的两种矩](thin.md#负响应的两种矩)，用 $W\lesssim K_{2,q}/r$ 和 $W^{5/2}\lesssim K_{3,q}/r^{3/2}$，换同表只付 $e$。用[外段 (4)](../../stair/outer.md#不截中段的一个额外因子)和 $K_m\lesssim_m G^m$，每对分别至多 $C a_R^2\ell^{-2\lambda}$ 和 $C a_R^2\ell^{-3\lambda}$。对 $O(R^3\ell^3)$ 对求和即可。

第二行只用独立律。固定一对，记 $\mathsf E_i$ 为 $\mu_{wi}/a_R$ 积分，另一侧同理。用[单桥 (3)](../beyond/thin.md#单桥上的两个矩)，一次矩立即给出。四次矩先给定第一段，条件于它有
$$
 \mathsf E_j M^4\lesssim D^{-2\lambda} A_i^2 B_i,\qquad
 A_i=\sum_{z\in E} c_i(z),\qquad
 B_i=\sum_{z,z'\in E} c_i(z)c_i(z')G(z,z').
$$
对 $1+|z-z'|$ 在 $u$ 档的点对，用 $O((d/u)^3)$ 个边长 $O(u)$ 的盒覆盖。每个盒内 $c_i$ 在 $E$ 上之和的四次矩由单桥 (3) 至多 $C u^{12-\lambda}d^{-2\lambda}$。故 Cauchy 给
$$
 \mathsf E_i(A_i^2 B_i)
 \lesssim \sum_{u\lesssim d}(d/u)^3 u^{-\lambda}
          (u^{12-\lambda}d^{12-\lambda}d^{-4\lambda})^{1/2}
 \lesssim d^{12-4\lambda}
$$
因为二进和中 $u$ 的幂 $3-3\lambda/2>0$。这证完 (6)。

若 $\ell\le R^{3/10}, D\le R^{3/5}$，还可用
$$
             \mathcal E W^{1/2}\lesssim_* R^{3/5+\varepsilon}
                                      \ell^{1+\varepsilon}.
                                                                    \tag{7}
$$
由抽对 $W^{1/2}\lesssim G_q(i,j)/\sqrt r$。换同表以后，把 $G_q(i,j)$ 插在两段之间，反向接第二段，得到 $\mu_{ww}$ 上两枚有序时间标记。此处 $y$ 已经在 $M$ 里求和，串接时只用一个存在条件，不再数 $y$。

取 $P_0=16R^{3/5}$。中段若留在 $Q_{P_0}(i)$，由于两外段的最高层至多为 $i_1+2d$，首枚标记在整路最高层下 $O(P_0)$ 层以内，第二枚在首枚的 $2\ell$ 盒内。全路留在固定倍数盒。在标记积分中，余下的逆幂是两因子之积，分别是首枚处的 $(1-T_i)^{-1/2}$ 和末枚处反向读的 $(1-U_j)^{-1/2}$。这是前缀不交的用处。先写成此积，再去掉不交限制。整路给定，每点总占时为 $t_i$，顺读或逆读，带权积分都为
$$
                 \int_0^{t_i}\frac{du}{\sqrt{1-u}}
                     =2(1-\sqrt{1-t_i})\le 2t_i .
$$
去掉两标记的次序，故对每个位置对只多常数。由 (5) 这项 $\lesssim_* P_0 R^\varepsilon\ell^{1+\varepsilon}$。

若中段出盒，它至少有 $cP_0$ 步由离 $i$ 距离在 $[P_0/4,P_0/2]$ 内的点出发。按[中段删步](../further/separation.md#近端拼合及最高层的费用)，指定其中一步 $h\to h'$ 删掉，将 $i,j$ 的腿全配正号，两外窗及两壳点配负号。此时尚有逆半次幂。用[删步后对时间单纯形的估计](../excursion.md#在保留下来的中段删掉一步)，在完整配对下 $q_i$ 包含空槽及中段在 $i$ 至少一次接合，故 $q_i^{-1/2}$ 的条件矩至多为常数乘总重数加一，$j$ 同理，两个时间表独立。按同处的放大两星方法吸收总重数，放开配对后抽对，再把二点比较回原图。由此含逆幂的费用仍至多
$$
 C a_R^2 P_0^{-2\lambda},
$$
因为两窗及两壳点均只能配给 $i,j$，对应的无权标签是 $z_i^2 z_j^2\bar z_w^2\bar z_h\bar z_{h'}$。数壳边及位置对，再除以 $cP_0$，得
$C R^{1+\varepsilon}\ell^3P_0^{2-2\lambda}\lesssim R^{-1/5+11\varepsilon/5}\ell^3$。这也满足 (7)，因为 $\ell\le R^{3/10}$。

## 三种尺度

逐档用 Hölder。

* $\ell\ge R^{3/10}$ 时，代入 (6)，得
  $$
    \mathcal E(WM)\le (\mathcal EW)^{7/12}
       (\mathcal EW^{5/2})^{1/6}(\mathcal EM^4)^{1/4}
     \lesssim R^{1+5\varepsilon/2}\ell^{3-5\lambda/3}
       \le R^{9/10+3\varepsilon}.
  $$
* $\ell\le R^{3/10},D\le R^{3/5}$ 时，用 (7) 和 (6)，得
  $$
   \begin{aligned}
    \mathcal E(WM)
      &\le(\mathcal EW^{1/2})^{7/16}
             (\mathcal EW^{5/2})^{5/16}(\mathcal EM^4)^{1/4}\\
      &\lesssim_* R^{33/40+5\varepsilon/2}
                    \ell^{1/4+11\varepsilon/8}
             \le R^{9/10+233\varepsilon/80}.
   \end{aligned}
  $$
* $\ell\le R^{3/10},D\ge R^{3/5}$ 时，换用
  $$
   \begin{aligned}
    \mathcal E(WM)
     &\le(\mathcal EW^{5/2})^{2/5}
             (\mathcal EM^4)^{2/15}(\mathcal EM)^{7/15}\\
     &\lesssim R^{1+\varepsilon}\ell^{3-6\lambda/5}
            D^{-7/15+26\varepsilon/15}
         \le R^{9/10+12\varepsilon/5}.
   \end{aligned}
  $$

三项均满足 (2) 的右幂。所有分档只损失对数，证毕。
