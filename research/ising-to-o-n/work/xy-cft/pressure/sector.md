# 非对齐端角下任意背景荷比的扇形与格点移腿

**研究推导，待复核。** 有限铁磁 XY 图，任意多个外场标签。先证明两份带荷磁矩之间的扇形比较。再将[带任意其它荷的单腿移动](spectator.md)从对齐端角推广到一段固定弧中的真实外角，包含各阶有号角导数。弧长阈值和 Hölder 指数均不依赖荷表长度，常数允许随长度变化。

## 复偏移

令 $Z(P;z)$ 为插入整数荷表 $P$ 的未归一配分，场边净流有因子 $\exp(z_j I_j)$，约定在 $z=\mathrm i\phi$ 时是外场取角 $\phi_j$ 的真实配分或磁矩，正荷所接的场端给 $e^{\mathrm i\phi_j}$。令
$$
           C_z(P)= Z(P;z)/Z(0;z).
$$
可在普通边另设固定实流偏移，两方向取互逆正权。无下标 $C$ 表 $z=0$ 时的磁矩。设 $z=t+\mathrm i a$，$t,a$ 实，且 $\operatorname{osc}a<\pi/2$。对 $Z(P;0)>0$ 有 $Z(P;z)\ne0$。若 $e_i$ 为任意一枚普通正荷，分子分母在零点均正，则
$$
 \boxed{\quad
       \arg\frac{Z(P+e_i;t+\mathrm i a)}{Z(P;t+\mathrm i a)}
                \in[\min a,\max a]\pmod{2\pi}.
 \quad}                                                            \tag{1}
$$
换为负荷时将区间取反。对多一枚偶极的比值，相应区间可取 $[-\operatorname{osc}a,\operatorname{osc}a]$。若无场边且总荷为零，所有读数不依赖外端，略去空表约定。

用[共轭双流](../charge/acute.md#共轭双流)。在 $Z(P;z)\overline{Z(Q;z)}$ 里，给定有编号的无向总重数，和方向有散度 $P+Q$，只带实偏移，非负。差方向有散度 $P-Q$，只带端角。若 $P=Q$，差方向在每个内点均匀配对入出，场端开放。场到场段各给非负的 $\cos(a_j-a_k)$，闭段给一。故 $\left|Z(P;z)\right|^2$ 的各项非负，至少一项严格正，因在去掉所有偏移时有正项而每个余弦严格正。

比值的论证将第一份荷换为 $P+e_i$，第二份取 $P$。差方向只留一枚普通正腿，必联到一枚场端，给 $e^{\mathrm i a_j}$，其余仍是正余弦。故乘积属于 (1) 的扇形，除以 $|Z(P;z)|^2$ 即得。对偶极，或两腿直接互配给一，或分别连到外端给 $e^{\mathrm i(a_j-a_k)}$。上面的比较不要求整数荷背景逐点同号。

无普通边偏移时，另有 $C_{\mathrm i a}(P)$ 对任意实端角的模上界 $C(P)$，见[任意物理外角](../amplitude/table.md#对真实外部读数的后果)。本文用 (1) 还要控制**复**偏移，因而限制弧长。

## 实偏移的逐单位开段

对总计 $m$ 枚显式普通腿的荷表 $P$，以 $p$ 逐枚表示带符号的一腿。则在任意实 $t$，
$$
\begin{aligned}
 \sum_j |\partial_{t_j} C_t(P)|
   &\le \min\left\{m C_t(P),
                      \sum_{p\in P}C_t(P-p)C_t(p)\right\},\\
 e^{-m\|t\|_\infty}C(P)
   &\le C_t(P)\le e^{m\|t\|_\infty}C(P).
\end{aligned}                                                       \tag{2}
$$
在 $Z(P;t) Z(0;t)$ 的差方向求导就给归一导数乘 $Z(0;t)^2$。差方向无偏移，配对后场到场段正反相消，剩下至多 $m$ 枚场端。对每一枚接到场端的腿 $p$，反向它到场的整段，变成物理荷 $P-p,p$，和方向实权不变。去掉输出的配对要求得第二种上界。对第一种沿线段积分即得第二行，零磁矩时定向支撑为空，结论亦成立。特别对一枚异号二点 $G_t(v,w)=C_t(v-w)$，
$$
       \sum_j|\partial_{t_j}G_t(v,w)|
                    \le 2C_t(v) C_t(-w).
$$

若每个连通分支均有场端，则对任意 $0<d_0<\pi/2$，
$$
  \boxed{\quad
       |C_{t+\mathrm i a}(P)|
       \le B(d_0)^m e^{m\|t\|_\infty} C(P),
                 \qquad \operatorname{osc}a\le d_0 .
   \quad}                                                          \tag{3}
$$
确实按任意次序逐枚添加普通腿，各中间磁矩在零偏移处均正。先从 $a$ 中删去常数使区间关于零对称，只影响整体相位。每个比值在一元条带 $t+w a$、$|\Im w|<\pi/(2d_0)$ 内实部为正，且 $w=0$ 为正数。用条带的 Schwarz 引理，将 $w=\mathrm i$ 处的模用 $w=0$ 处的值乘 $B(d_0)$ 控制，再乘回所有比值，应用 (2) 即得。无场端的连通分支上若总荷非零，原读数恒零，否则该分支只给与 $z$ 无关的因子。故 (3) 总成立。

## 带其它磁腿的移动

取[同一内盒与标度](spectator.md#结论)，不再有普通边偏移。即三维最近邻自由 XY 的 $\beta_\chi$，非零全格距磁场极限，$Q_N$ 内完整，外部可削弱，场在盒外。$\mathcal W(P;*)$ 按该文用 $W=W_{\lfloor N/8\rfloor}$ 和自由复二点 $g$ 的部分匹配和计算。$P$ 的 $n$ 枚腿中只要求负腿离移动点至少 $s/10$。置
$$
 \eta_0=\frac{2\Delta(D_2-2\Delta)}{D_2},\qquad
      0\le d<\pi/2,\qquad 0<\eta< (1-2d/\pi)\eta_0 .
$$
则有 $B<\infty$，仅依赖 $d,\eta$ 和上述标度比较常数，使
$$
\begin{split}
  &\left|
    \partial_{p_1}\cdots\partial_{p_k}
     \left[C_{\mathrm i a}(P+x)-C_{\mathrm i a}(P+v)\right]\right|
   \le k!B^{n+1+k}(r/s)^\eta\,\mathcal W(P;*),\\
  &\hspace{16mm}
        \operatorname{osc}a\le d,\qquad \|p_j\|_\infty\le1,\qquad k\ge0 .
\end{split}                                                        \tag{4}
$$
这里 $\partial_p$ 表示对真实场角 $a$ 在速度 $p$ 上求导。速度可任取有号表。$k=1$ 时有号上确界也给逐端绝对和上界，只损绝对常数。$k\ge2$ 时 (4) 是多重线性检验，没有改成张量逐项绝对和。

先取任一 $0<\eta'<\eta_0$。令 $F(z)=C_z(P+x)-C_z(P+v)$，$m=n+1$。对实 $t$ 有
$$
             |F(t)|\le B_1^m e^{C m\|t\|_\infty}
                                (r/s)^{\eta'}\mathcal W(P;*).        \tag{5}
$$
为此在[换位行列式 (2)](spectator.md#有限图的行列式)中用相同实偏移 $t$。差方向仍无偏移，和方向只多了正权。因此该式的零阶部分仍成立，每项换成相应 $C_t$ 即可。由 (2)，右边至多增加 $e^{(m+2)\|t\|_\infty}$ 的因子。所以[辅助腿的平均估计](spectator.md#近处的两枚同号腿)仍成立，只多相同的因子。去掉辅助腿时，$G_t(v,w)\gtrsim e^{-2\|t\|_\infty}g_l$。又由 (2) 的二点情形，
$$
        |G_t(v,w)-G_0(v,w)|\le (e^{2\|t\|_\infty}-1)W^2,
$$
$x$ 的式子也一样。故[去掉辅助腿](spectator.md#去掉辅助腿)的括号仍适用，余下的常数为至多 $C(1+n)^4 e^{C m\|t\|_\infty}$。这证明 (5)。

取 $d<d_1<d_0<\pi/2$ 及 $\eta'$ 使 $\eta< (1-d_1/d_0)\eta'$。对 $\operatorname{osc}a'\le d_1$，先扣掉角表的常数，故可设 $\|a'\|_\infty\le d_1/2$。在
$0\le \Im w\le d_0/d_1$ 内对
$$
                e^{-m w^2} F(t+w a')
$$
用三线定理。下沿按 (5)，上沿用 (3) 和零偏移的普通匹配和上界。条带内的有界性也由 (3) 给出，指数中的负二次项吸收 $e^{C m |\Re w|}$，总常数至多 $B_2^m e^{C m\|t\|_\infty}$。从 $w=\mathrm i$ 得
$$
      |F(t+\mathrm i a')|\le B_3^m e^{C m\|t\|_\infty}
                                (r/s)^\eta\mathcal W(P;*).
$$
最后在 $z=\mathrm i a+\mathrm i\sum_{j=1}^k w_j p_j$ 上取 $|w_j|\le (d_1-d)/(4k)$，多变量 Cauchy 给出 (4)。端角共同平移对两项只添同一个单位相位，不影响中间的模估计。

特别是 $n=0$ 时，全部在这段弧内任意分布的外角给出同一个盒内磁化连续性上界 $C W(r/s)^\eta$。此法没有比较覆盖整圈的任意真实外角。
