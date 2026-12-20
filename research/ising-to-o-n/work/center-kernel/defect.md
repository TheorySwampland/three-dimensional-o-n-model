# 带有更新误差的曲线和统一的二次型上界

[整带的曲线检验](length.md)要求每个时刻都服从内区 Gibbs 规格。把这一限制放宽为对数密度梯度的平方误差后，还能对所有路径用同一个测试，并可将误差写成时间平均律的量。此时允许测试读取负端至整条带的全部自旋。

## 一　统一测试

采用[原柱和延长柱](ramp.md#一主结论)的记号和异常假设。设
$$
 \begin{gathered}
    n=\lfloor L/4\rfloor,\quad h=n\log n,\quad w=\lceil 10\log(2L)\rceil,
       \quad\Lambda=[-L,L]^2,\\
   D=\Lambda\times[-L,2n+w],\qquad D^+=\Lambda\times[-L,2n+w+1].
 \end{gathered}
$$
把两份真实自由柱 $P,Q$ 限制到 $D^+$，$Q$ 的正端比 $P$ 多 $2n$ 层。$D^+$ 上任一光滑严格正密度的概率 $\nu$ 的误差定义为
$$
       \mathcal I(\nu)=\sum_{v\in D}
                  \nu\left(\left|\nabla_v\log\frac{d\nu}{dQ}\right|^2\right).
$$
所有导数都是球面切向导数，$\nabla_D$ 表示 $D$ 上的总梯度。若 $\nu$ 在 $D$ 上有同一 Gibbs 更新，则 $\mathcal I(\nu)=0$。固定最上面一层时的解释见第四节。

**定理。** 在每个充分大的 $L$ 上，存在一份只读 $D$ 的光滑整体 $O(N)$ 不变实函数 $F$，使得
$$
 \boxed{\begin{gathered}
           0\le F\le1,\qquad PF\ge c,\qquad QF\le 2e^{-h},\\
       \nu(|\nabla_D F|^2)\le
             \frac{C}{L^2h}+\frac{C}{h^2}\mathcal I(\nu)
                       \qquad\text{对所有上述 }\nu .
 \end{gathered}}                                                       \tag{1}
$$
常数与 $\nu,L$ 无关，第二行不要求 $\nu$ 的局部条件密度有一致的上下界。相对于[只改外界](length.md#三一份对所有外界成立的测试)的结论，(1) 放弃了带内支撑及逐点梯度上界。

## 二　读数增长中的两项误差

给定光滑正密度的 $\nu$，置 $M=(P+\nu)/2$。记 $U_v=\nabla_v\log(dM/dQ)$。由于 $P$ 服从原规格，按平方凸性
$$
          \sum_{v\in D} M|U_v|^2\le\tfrac12\mathcal I(\nu).
$$
对 $S\subset D$ 记 $r_S=dM_S/dQ_S,\ B_S=\log r_S$。对每个 $v\in S$，有
$$
 \nabla_v B_S
  =M(U_v\mid s_S)+\sum_{y\sim v,\ y\notin S}J_{vy}\Pi_v
                         [M(s_y\mid s_S)-Q(s_y\mid s_S)] .              \tag{2}
$$
这里 $y$ 在 $D^+$ 内，$\Pi_v$ 为切向投影。确实边缘对数密度的导数等于全图对数密度导数的条件均值；把 $M$ 的对数导数拆成 $U_v$ 和 $Q$ 的对数导数，已读邻点项消去。

仍取[对数区间的检验](ramp.md#二一个只数对数似然指定区间的散度) $F_S=g(B_S/h)$，其中 $g$ 在 $1$ 以下为零，$2$ 以上为一。用该文的凸函数 $\Phi_h$ 及散度 $D_h(S)=Q\Phi_h(r_S)$，将其中的常数 $C_0$ 取为 $1$。对任意 $r,z>0$，若 $h\le\log r\le2h$，则
$$
   \Phi_h(rz)-\Phi_h(r)-\Phi_h'(r)r(z-1)
               \ge \frac{c r}{h^2}\frac{(z-1)^2}{z+1}.                \tag{3}
$$
事实上对左侧除以 $r/h^2$，在 $[e^{-1},e]$ 上得到 $z\log z-z+1$，左、右两端外分别为切线或大于切线。故在小值端有固定正下界，在大值端至少线性增长。其余 $r$ 仍有非负性。

取 $z=r_{S\cup\{y\}}/r_S$。对 $Q$ 给定 $s_S$ 后，$z$ 的均值为一，两个条件均值之差的平方至多为
$$
   \big(Q(|z-1|\mid s_S)\big)^2
      \le 2Q\left(\left.\frac{(z-1)^2}{z+1}\right|s_S\right).
$$
结合 (3)，将 $\nabla F_S$ 按 (2) 拆成两份 $A_{v,S}$ 与 $B_{v,S}'$，两份都含因子 $g'(B_S/h)/h$，对 $v\notin S$ 两份置零。于是
$$
 \begin{aligned}
      \sum_v M|A_{v,S}|^2&\le C h^{-2}\mathcal I(\nu),\\
      \sum_v M|B_{v,S}'|^2&\le C\sum_{y\notin S}m_S(y)
                      [D_h(S\cup\{y\})-D_h(S)] .
 \end{aligned}                                                        \tag{4}
$$
$m_S(y)$ 为从 $S$ 到 $y$ 的边数。第二份仍只支在内边界。

从 $S_0=\Lambda\times[-L,n]$ 起，用[同一个生长过程](ramp.md#四选择截面)和停时 $\tau$，置
$$
                  F_\nu=\frac{\mathbb E_{\rm cut}
                         \int_0^\tau F_{S_t}\,dt}{\mathbb E_{\rm cut}\tau}.
$$
停时前新加入的点及其所需邻点皆在 $D^+$。按[曲线平均的证明](length.md#二曲线平均与证明)，初始时只用 $M\ge P/2$，即有 $PF_\nu\ge c_*>0,\ QF_\nu\le e^{-h}$，常数一致。对 (4) 第一份直接用时间平均的 Jensen；第二份逐点用时钟中内边界停留时间的期望至多六、$\mathbb E_{\rm cut}\tau\ge cL$，以及 $D_h$ 从零至多上升 $C/h$。如[整带平均](ramp.md#五整个带上的确定测试)，对第二份得到 $C/(L^2h)$。因 $\nu\le 2M$，
$$
          \nu|\nabla_D F_\nu|^2\le
                    C\left(\frac1{L^2h}+\frac{\mathcal I(\nu)}{h^2}\right).
                                                                         \tag{5}
$$

## 三　同时适用的选择

先固定 $L$，各点独立作支在恒等元极小邻域内的随机旋转，分布相对于转动群 Haar 测度光滑。以 $K$ 表示相应平均算子。对任意光滑正律 $\nu$，
$$
                \mathcal I(\nu K)\le
                       2\mathcal I(\nu)+h/L^2 .                         \tag{6}
$$
这里可把邻域取得充分小，只依赖 $L$ 和固定图。确实对确定的旋转表 $R$，旋转后密度的梯度是原梯度的等距推前。从中减去 $Q$ 的对数密度梯度时，额外误差为 $Q$ 自身对数密度梯度的推前与在像点的值之差。由光滑性可使这个误差的总模平方处处不超过 $h/(2L^2)$。再用 $\mathcal I$ 关于律的凸性即得 (6)，凸性也可由混合后的得分为各分量得分以后验作平均直接验证。

还要求 $PK,QK$ 距离 $P,Q$ 各自的总变差至多 $\min(c_*/2,e^{-h})$，这由密度连续可办到。用 (5) 于 $\nu K$，再取
$$
                         G_\nu=K F_{\nu K}.
$$
由于 $|\nabla_D(KF)|^2\le K|\nabla_D F|^2$，(5)、(6) 给
$$
     PG_\nu\ge c_*/2,\quad QG_\nu\le2e^{-h},\qquad
     \nu|\nabla_D G_\nu|^2\le C_*
                  \left(\frac1{L^2 h}+\frac{\mathcal I(\nu)}{h^2}\right).
                                                                         \tag{7}
$$
所有 $G_\nu$ 在每一阶导数下一致有界，常数可依赖于当前取定的平滑核。事实上在球面上求转动导数时，可把微分移到群上的密度，各点转动张成切空间。因此这些函数的凸包在 $C^1$ 下的闭包 $\mathcal T$ 是紧凸集，其中每个函数都光滑，由逐阶紧性和对角子列可见。前两项均值界和取值范围保持。

对每个 $\nu$，(7) 的梯度界在 $\mathcal T$ 中给出一个闭凸约束。任意有限个这样的约束可以同时满足。否则将
$$
   \left(\nu_j|\nabla_D F|^2
               -C_*\left(\frac1{L^2h}+\frac{\mathcal I(\nu_j)}{h^2}\right)
                                                \right)_{1\le j\le k}
                  \qquad(F\in\mathcal T)
$$
的取值集加上非负正交象限，得到与非正正交象限有正距离的闭凸集。凸性由平方凸性，正距离由原取值集紧性。严格分离后得到非负权 $\alpha_j$，和为一，使上列各坐标的加权平均对所有 $F\in\mathcal T$ 严格正。但对 $\nu=\sum_j\alpha_j\nu_j$ 用 (7)，由 $\mathcal I(\nu)\le\sum_j\alpha_j\mathcal I(\nu_j)$ 即矛盾。紧性给出满足全部约束的函数。最后对整体正交群平均，$\mathcal I$ 在该群下不变，故仍满足 (1)。

## 四　对所有上边界的二次型

固定 $D^+\setminus D$ 上任一构形 $\xi$，记 $\mu^\xi$ 为 $D$ 内对应的真实 Gibbs 律。对任一光滑实函数 $u$ 有
$$
 \boxed{\qquad
     h^2\,\mu^\xi(u^2|\nabla_D F|^2)
       \le C\left(\mu^\xi|\nabla_D u|^2+
                               \frac h{L^2}\mu^\xi u^2\right).
 \qquad}                                                               \tag{8}
$$
同一个 $F$ 对所有 $\xi,u$ 成立。事实上先取顶面任一平滑正密度分布，其下方条件律为 $\mu^\xi$，再把全律乘 $(u^2+\epsilon)$ 归一化。后者相对于 $Q$ 的对数密度在 $D$ 上的梯度就是 $\nabla_D\log(u^2+\epsilon)$，乘回权后模平方至多为 $4|\nabla_D u|^2$。由 (1) 先送 $\epsilon\downarrow0$，再使顶面分布趋于任意点质量，用 Gibbs 核的连续性即得。

例如设 $\mathcal L_\xi=\nabla_D^*\nabla_D$ 为这份概率上的非负球面扩散算子。若 $E_1\subset\{F\ge b\},\ E_0\subset\{F\le a\}$，$b>a$，则存在固定 $c_0,C_0>0$，对全部 $t\ge0$ 有
$$
 \left\|\mathbf1_{E_1}e^{-t\mathcal L_\xi}\mathbf1_{E_0}
                                     \right\|_{2\to2}
           \le \exp\left[-c_0(b-a)h+C_0 t h/L^2\right].                \tag{9}
$$
取 $v=e^{c_0 h F}e^{-t\mathcal L_\xi}f$，其中 $f$ 支在 $E_0$ 上，则
$$
       \tfrac12\partial_t\|v\|_2^2
          =-\mu^\xi|\nabla_D v|^2+
                        c_0^2 h^2\mu^\xi(|v|^2|\nabla_D F|^2)
          \le C_0 h L^{-2}\|v\|_2^2
$$
由分部积分和 (8)，取 $c_0$ 充分小即可。扩散在固定有限乘积球面上对正时间光滑，在零时强连续。积分后在两端取出指数乘子即得 (9)。

## 五　时间平均的误差

设 $\mu_t$ 是 $D^+$ 上的一条概率曲线，$0\le t\le1$，两端的 $D$ 边缘分别为 $P_D,Q_D$。假定对每个固定的光滑 $D$ 测试 $G$ 有绝对连续性及
$$
                \partial_t \mu_t G=\mu_t(v_t\cdot\nabla_D G)
$$
几乎处处成立。$v_t$ 只计 $D$ 内分量。设
$\bar\mu=\int_0^1\mu_t\,dt$ 有光滑正密度。由 (1) 和 Cauchy，
$$
 \boxed{\qquad
     \left(\int_0^1\mu_t|v_t|^2\,dt\right)
        \left(\frac1{L^2 h}+\frac{\mathcal I(\bar\mu)}{h^2}\right)
                     \ge c .
       \qquad}                                                         \tag{10}
$$
若把第一因子换成长度平方，可将时间平均改成按速率
$(\mu_t |v_t|^2)^{1/2}$ 加权的概率平均，要求此平均有光滑正密度。直接在路径积分中用该权重作 Cauchy 即得。特别地，若长度只有 $O(L^{3/2})$，则速率加权平均律的误差至少为 $c\log^2 L/L$。这里只用平均律的对数梯度，允许各时刻的误差相抵。当误差为零时，[整带结论](length.md)只需计算较小支撑上的速度。
