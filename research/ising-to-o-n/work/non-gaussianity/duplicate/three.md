# 在同一枚真圈上保留两处可见腿和一处末表根

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。沿用[无根圈判据](root.md)的记号与极限次序，无须 W。本页把允许的初图算子损失提高到直径的固定正幂。在 $p<9/8$ 时，[初末混合迹](../returnpath/midpoint.md#结论)已给出足够的估计；这里给出越过这个数值所需的条件。

## 结论

写 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，$X_r$ 是 $G(0,\cdot)$ 在最大模盒 $Q_r$ 上的和。记
$$
 \begin{gathered}
    b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
    p=\limsup_r\log_r(r^3 b_r),\quad
    a_r=X_r/r^3,\quad \nu=\limsup_r(-\log_r a_r),\\
    B_r=\max_{s\le r}(s/r)^3 b_s,\qquad \theta_r=B_r/a_r .
 \end{gathered}
$$
设
$$
       \frac{42}{23}<\lambda\le\frac{15}8,\qquad
        p<3-\lambda,\qquad
        0\le\sigma<\frac{23\lambda-42}{12}.
$$
按[磁盒和的尺度](lower.md#不要求二荷纪录的尺度)取 $R\to\infty$ 使 $G(0,Re_1)\asymp a_R=R^{-\nu+o(1)}$。

在初始平面振幅 $q=|z|^2$ 上，取[无根角圈](../splice/loop.md#以接触列抹去两个根) $P$，至少一步，$V$ 为去重迹，$\mathcal D=1\vee\operatorname{diam}V$，$\mathcal A$ 为含半径的初始角二点 $G_q$ 在 $V$ 上的矩阵。积分包含 $q$ 及给定 $q$ 后的未归一无根圈，质量上界均指体积上极限。则以下条件不可能成立：

* 对任意固定 $\epsilon,M>0,L\ge1$，圈触及 $Q_{R/8}$ 且留在 $Q_{R^L}$ 时，除质量 $O(R^{-M})$ 外，
$$
                 \boxed{\qquad
                    \|\mathcal A\|_{\rm op}
                        \le R^\epsilon \mathcal D^\sigma .
                 \qquad}                                           \tag{1}
$$

特别在 $\lambda=15/8$ 时允许任意 $\sigma<3/32$。若对相邻真端的普通角桥有同样估计，任选圈的一步为根并删去，先提高 $M$，即可代入 (1)。下文反设 (1)。

## 末表根和二进距离档

记 $A=\sqrt{a_R}$，$d=(\lambda-\nu)_+$，取 $w$ 为 $Re_1/2+Q_{R/32}$ 上的均匀概率除以 $A$。$K_{ij}=\mathbb E[s_i^3s_j^3\mid q]$ 是可见核。扣完 $P$ 的真实余表为 $b=q-T(P)$，区别于带距离下标的 $b_r$。记
$$
    \mathcal B_k=w_k+\sum_{u\sim k}G_b(u,w),\qquad
    U(P)=\sum_{k\in V}\mathcal B_k^2,\qquad \rho(t)=1\wedge(t/R).
$$
$\int_D$ 限有触盒、留盒要求且 $D\le\mathcal D<2D$ 的圈，$D$ 取二进。允许乘任给的小幂 $R^\epsilon$，下记 $\lesssim_*$。由[同号末表根](../fock/root.md)及其所用的普通磁上界，
$$
 \begin{gathered}
           2\ge\nu>\mu=(25\lambda-30)/12,\qquad a_r\lesssim r^{-\mu},
                 \qquad B_r\lesssim r^{-\lambda},\quad \theta_r\lesssim_*r^{-d}.
 \end{gathered}
$$
若 $\nu\le3/2$，在[末表根 (1)](../fock/root.md#结论)中有 $\chi=(10\lambda-18)/3>2\sigma$。对 $N\ge4$，由[正交块界 (2)](orthogonal.md#迹上的平方和)及[允许迹上的损失](../fock/root.md#允许迹上的损失)已可推出矛盾，对 $N=3$ 见末节。因此在估算三处标记以前先取 $\nu>3/2$，特别 $0\le d<3/8$。

对这批参数有
$$
  U_D:=\rho(D)^2\int_D U
    \lesssim_*
    \begin{cases}
      R^{1-2\nu/3} D^{4-2\lambda-4d/3}, &D\le R,\\
      R^{1-\nu/3} D^{4-7\lambda/3-d}, &D\ge R .
    \end{cases}                                                      \tag{2}
$$
内档是[两枚真标记 (3)](root.md#直径在窗距以内)，$D\asymp R$ 用[大直径 (5)](root.md#直径不限根可以落在窗内)。外档稍作调整。在该页 (5) 第一行之前，若根离磁窗的中心距离 $l\ge 2R$，保留 $a_l^{4/3}\theta_l^{7/3}\lesssim_* l^{-4\lambda/3-d}$。确实该处在 (4) 只需要靠窗时才分出最近窗标签，远处全部去窗边可各付 $C a_l/A$。于是根档上界为
$$
          C_* R A^{2/3} D^{1-\lambda} l^{3-4\lambda/3-d},
$$
用了 $a_D\lesssim (R/D)a_R$。$l\asymp R$ 的近窗档也满足该式。具体地，$\nu\le\lambda$ 时原 (5) 在 $l=R$ 给同一幂；$\nu>\lambda$ 时给更小的上界。$l$ 的幂严格正，按二进合至 $C D$ 得 (2)。内外档两式在 $D=R$ 时可相差 $R^{(\nu-\lambda)_+/3}$，此时内档用原 (5) 即可。

## 与可见核的平方同取积分

下文先限 $N\ge4$。取 $r$ 为二进，记
$$
   T_r(P)=\sum_{\substack{i,j\in V,\ i\in Q_{R/8}\\
                     r\le |i-j|_\infty<2r}} K_{ij}^2,\quad
   J_D=\sum_{r\le 2D}
               \frac{\rho(r)^4}{\rho(D)^2}\int_D T_r U.
$$
将证
$$
 \boxed{\quad
    J_D\lesssim_* R^{1-2\nu/3}
          (D\wedge R)^{4-7\lambda/3+(4-2\lambda-8d/3)_+}.
           \quad}                                                   \tag{3}
$$

这里不单独控制 $\int_D U^2$，因两根均来自末表时，近距的两个根会强烈相关。$T_r U$ 中三点共用一枚真圈，两枚 $K$ 腿在另一平面读取，任意两个根靠近只会有规定的短边。以下用[逐边逐处 (1)–(2)](../returnpath/pair.md#结论)计算，特别
$$
                   (l/r)^3 a_l\le a_r\lesssim(l/r)a_l
                                  \quad(1\le l\le r).
$$

### 三点处的规定边

固定 $i,j,k$，$k$ 是 $U$ 的根。给出第二平面平方振幅 $q'=|s^3+\mathrm i s^4|^2$，按[正交块 (3)](orthogonal.md#分离位置)的同一 Jensen 和双角比较，
$$
       4 K_{ij}^2\le\mathbb E[G_{q'}(i,j)^2\mid q,P],\qquad
       G_{q'}(i,j)^2\le G_{q'}(i,j)^{2/3} H_{q'}(i,j)^{1/3},
$$
其中 $H$ 表平面二荷二点。对一根邻点 $u\sim k$ 有
$$
          G_b(u,w)^2\le G_b(u,w)^{2/3}
                          \big[H_b(u,w) G_q(w,w)\big]^{1/3}.
$$
如[两枚真标记](root.md#两枚真标记)，$G_q(w,w)$ 可按任给小幂计。固定留盒后，对含三处访问的圈有多项式总量上界，枚举 $k$ 的一个出步并删步即得，故取足够高矩允许先去掉任给负幂的例外。

将两式右侧的第一项同取，第二项也同取，积分用 Hölder。分别记 $m=1,2$，即两处可见端有 $m$ 条指定跨边，末表根有 $m$ 根去窗腿。每处圈标选择一枚出步，第一枚作根，删所选步并保留停留。两种次序都只给 $i,j,k$ 的三边形。邻点按[原搭档移回](../returnpath/offset.md#按指定配对移动一步)。两平面的桥与真圈接回一张物理表时得到以下指定配对：

* $i,j,k$ 两两间各一条真圈边。
* $i,j$ 间另有 $m$ 条边。
* $k$ 另有 $m$ 条边各接一枚磁窗标签。

这是因为第一平面先读真圈和给定余表上的窗腿，第二平面有独立方向，角图共同扣量卷积保留这两批的分色。放开步列限制后再移步，保留三个顶点上的指定配法。两标重合时只在该处删一步，费用式中相应的短边只计常数，重合两处按半径一计。以下取 $m=1,2$ 的 $2/3,1/3$ 次幂相乘，指数内 $m$ 的平均值为 $4/3$。

### 根碰到窗时

设 $s_v$ 是 $v=i,j,k$ 到其余两个标记的最近距离，下截一。暂不计 $w_k^2$ 项。若 $s_v<R/64$，而且磁窗在距 $v$ 至少 $s_v/16$ 处，三处中该处的多腿因子可取 $\theta_{s_v}^{1+m}$。若 $s_v\ge R/64$，只要求 $R^{-(1+m)d}$，并在 $v=k$ 且 $s_k\gg R$ 时保留全部 $\theta_{s_k}^{1+m}$。此时 $k$ 距窗至少 $c s_k$，因 $i\in Q_{R/8}$。每条去窗边对标签求和后付
$$
                         C_* A\min(1,R/s_k).
$$
近处按磁盒和，远处由 $a_{s_k}\lesssim(R/s_k)a_R$ 即得。

给出需要修正的近窗情形。对 $v=i,j,k$ 记 $t=s_v\wedge R$，若有标签在其 $t/32$ 近区，可把该处的多腿因子换为
$$
    \min\{t^{-(1+m)d},\, t^{-\lambda-md}/a_t\}                     \tag{4}
$$
而仍保留各去窗边的费用。特别当 $v=j$ 而 $k$ 远离所有其它点时，下面仍为该边保留额外的 $R/s_k$。

取最近一枚标签，到 $v$ 的距离下截一后为 $h$，窗总权至多 $C(h/R)^3/A$。若 $v=k$，对应边付 $a_h$。若 $v\ne k$，对应边至多付 $C a_t$，在 $s_k\gg R$ 时还可多付 $R/s_k$，因为这时可改用 $a_{s_k}\lesssim(R/s_k)a_R$。三座近区互离，按各自选中的标签分别求和。对 $a_h$ 和 $a_t$ 两种上界，均可用
$$
       a_h\theta_h^{1+m}\lesssim_*h^{-\lambda-md},\qquad
       a_t\lesssim a_h .
$$
因 $\lambda+md<3$，合计至多为 $C_*t^{3-\lambda-md}/(R^3 A)$，还可保留上述远距边的附加因子。用 $t^3a_t\le R^3 a_R$ 得 (4) 第二项。用 $\nu\le\lambda$ 时的 $\nu=\lambda-d$ 和 $t\le R$ 得第一项。$\nu>\lambda$ 时第一项只是一，直接用盒和即可。剩余标签去掉约束后各按原边求和。$t\asymp R$ 时只须第一项。若 $t\ll R$，且此处能与窗相碰，必有 $r\gtrsim R$，又至少两个标记互近，靠近者只能是 $j,k$。故这个小尺度只须在 $j,k$ 各用一次 $t^{-\lambda-md}/a_t$，无需在同一处用它的多次幂。

$w_k^2$ 项只出现在根靠窗、$s_k\lesssim R$ 的部分，直接放开去窗腿。此时仍能在 $k$ 取真圈的 $\theta_{s_k}$。因
$$
           w_k^2\lesssim R^{-6+\nu+o(1)}
                \lesssim_* A^{4/3} R^{-4d/3},
$$
可支付后文在 $k$ 所用的 $4/3$ 根去窗边和剩余的 $s_k^{-4d/3}$，近 $j$ 时仍可在 $k$ 用一次 $s_k^{-\lambda}/a_{s_k}$。其余标记离窗的距离限制可直接去掉。

### 把三个标记求和

令 $l$ 为 $s_k$ 的二进档。固定 $r,l$，总位置数至多 $C R^3 r^3 l^3$。记本档对 $\rho(r)^2\int_D T_r U$ 的贡献为 $Y_{r,l}$，并记 $\bar t=t\wedge R$。有
$$
  Y_{r,l}\lesssim_* R^{1-2\nu/3}
    \begin{cases}
       \bar r^{\,4-7\lambda/3}\,
                 \bar l^{\,4-2\lambda-8d/3}, & l\le r,\\
       \bar r^{\,5-7\lambda/3-7d/3}\,
                 \bar l^{\,3-2\lambda-d/3}, & l\ge r .
    \end{cases}                                                      \tag{5}
$$
距离档交界处允许固定倍率。两行在 $r=l$ 相同。

先看 $r,l\le R/64$。若 $l\le r$，真圈有两条长边和一条短边，加上可见跨边后，三处合计除去去窗边为
$$
       a_r^{2+m}a_l\theta_r^{1+m}\theta_l^{2+2m}
         \lesssim_* r^{-(1+m)\lambda}
                     (l/r)\, l^{-2\lambda-2md}.
$$
这里孤立点在 $i,j$ 中，单独有 $1+m$ 份 $\theta_r$。剩一条长边用 $a_r\lesssim(l/r)a_l$，两处近点各取一次 $a_l\theta_l=B_l$。若 $l\ge r$，两条长边长 $l$，近点是 $i,j$，有
$$
       a_r^{1+m}a_l^2\theta_r^{2+2m}\theta_l^{1+m}
          \lesssim_* r^{-(1+m)(\lambda+d)}
                     l^{-2\lambda-(m-1)d}.
$$
按上述权重平均 $m$，再乘位置数、$A^{4/3}$ 及角差因子 $(r/R)^2$，得 (5)。

说明如何截短较大距离。

* $r\gtrsim R,\ l<R/64$ 时，若 $l$ 与 $R$ 相差固定比例也可归入两档皆大的情形。否则孤立点只给 $R^{-(1+m)d}$，用 $a_r\lesssim (R/r)a_R$，其中一条长边再用 $a_R\lesssim(l/R)a_l$。近点各取 (4) 第二项或真 $\theta_l^{1+m}$，于是比第一行取 $r=R$ 至多多出 $(R/r)^{2+m}$，位置再乘 $(r/R)^3$。平均以后有 $2+4/3>3$。
* $l\gtrsim R,\ r<R/64$ 时，只有 $k$ 一点可以靠窗。用 $a_l\lesssim(R/l)a_R$，在 $k$ 用 $R^{-(1+m)d}$，费用至多为第二行取 $l=R$ 再乘 $(R/l)^{2+m}$，其中 $m$ 来自磁窗。位置乘 $(l/R)^3$ 仍够。
* $r,l\gtrsim R$ 时，在三点均先取 $R^{-(1+m)d}$，所有边先按 $r=l=R$ 计算。因 $a_R R^{-d}\lesssim_*R^{-\lambda}$，这些费用足够。若 $l\gg R$，单独用一条长 $l$ 的根边和 $k$ 处的一份 $\theta_l$ 得 $B_l\lesssim l^{-\lambda}$，相对于先付 $R^{-\lambda}$ 再多取 $(R/l)^\lambda$。其余长于 $R$ 的真圈或可见边各按实际边长 $h$ 再乘 $R/h$，去窗边各多付 $R/l$。计入位置，取两份指数平均，$l\le r$ 时的额外倍率至多为
  $$
            C (R/r)^{1/3}(R/l)^{\lambda+4/3-3}.
  $$
  $l\ge r$ 时至多为
  $$
            C (r/R)^{2/3}(R/l)^{\lambda+1+4/3-3}.
  $$
  因 $\lambda>5/3$ 两者均有界。

对 (5) 的 $l$ 求和，第二行中 $\bar l$ 的幂严格负，第一行保留零与该幂的较大者，得
$$
     \rho(r)^2\int_D T_r U
           \lesssim_* R^{1-2\nu/3}
                    \bar r^{\,4-7\lambda/3+(4-2\lambda-8d/3)_+}.
$$
还有 $\rho(r)^2/\rho(D)^2$。乘入后，未截短的 $r$ 的总幂严格正，故按二进 $r\le 2D$ 求和得 (3)。所有位置限于固定多项式，档数对数的损失吸收到星号中。

## 三处的合计

用[旋转流热项 (7) 与首次接触 (6)](root.md#从整圈的首次接触到旋转流)。有界距离的消去及远尾的截断由[允许迹上的损失](../fock/root.md#允许迹上的损失)给出，那里在这两步只需 $\nu+\lambda>3$ 及 $\lambda>9/5$。保留的部分在圈上的两枚时间各用一，按 $\psi$ 的支撑可将一端 $i$ 限于 $Q_{R/8}$，至多差因子二。对固定 $P$ 用每档 $K$ 的 Hilbert–Schmidt 范数及 (1)，首碰估计给出本直径档的热项至多
$$
 \begin{aligned}
       C_* D^{2\sigma}\sum_{r\le2D}
               \rho(r)^2\int_D \sqrt{T_r}\, U
                 &\lesssim_* D^{2\sigma}(U_D J_D)^{1/2}.            \tag{6}
 \end{aligned}
$$
末步对带 $U$ 的联合测度和有限档用 Cauchy。这里及后面的上界省略任给负幂的留盒算子例外。

只需检查 $D^{4\sigma} U_D J_D$ 有统一负幂。若 $D\ge R$，则
$$
            4\sigma < (23\lambda-42)/3
                           \le 7\lambda/3-4
$$
因 $\lambda\le15/8$。由 (2) 只须计 $D=R$。$D\le R$ 的各幂也只须看两端。$D=1$ 为 $2-4\nu/3<0$。在 $D=R$，两式可分别用
$$
      U_R\lesssim_* R^{5-(7\lambda+\nu)/3-d},
      \qquad
      J_R\lesssim_* R^{5-(7\lambda+2\nu)/3
                                +(4-2\lambda-8d/3)_+}.
$$
若正部为零，两项幂和至多 $10-17\lambda/3$，若为正，至多 $14-23\lambda/3$。均用了 $\nu+d\ge\lambda$。前一个数不大于后一个数，故再加 $4\sigma$ 仍为负。于是 (6) 对全部直径档的合计趋零，与流的固定正底矛盾。

## 三分量的确定性可见核

$N=3$ 时在读圈以前处理[热项 (7)](root.md#从整圈的首次接触到旋转流)。$\widehat{z_i^2\bar z_j^2}\,G_q(i,w)G_q(j,w)$ 逐点随 $q$ 递增，$K_{ij}$ 在可见 Ising 图上递减。由[两块振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，可在期望中以 $\mathbb E K_{ij}$ 替代 $K_{ij}$ 取得上界。在有限的距离截断内先取体积极限，其值至多为 $C a_r$。因此留盒以后可用确定核 $C a_r$。这里的单调性只在**没有路径限制**的完整角荷上使用。

在真圈联合质量中，除去任给负幂的例外，可在所有边长 $r$ 的子盒同时要求
$$
                |V\cap F|\lesssim_* r^{3-\lambda}.
$$
给出证明。对任意充分大的固定 $m$，在同一格胞内取 $m$ 个两两分离至少 $\alpha r$ 的访问点，$r$ 大于固定常数，$\alpha$ 是预定小常数。各选一枚出步并删去，第一枚作根，移邻腿以后在每点有两条真圈腿，按[逐处估计](../returnpath/pair.md#结论)有 $C_* r^{-m\lambda}$。按位置求和得 $C_* r^{m(3-\lambda)}$。在留盒内把点数除以边长的 $3-\lambda$ 次幂取极大，按其点集均匀独立抽 $m$ 枚。与[极大子胞抽样](orthogonal.md#从两侧格胞放回整迹)相同，可先取 $\alpha$ 足够小，使分离概率至少一半。有界边长不用估计。预取星号所允小幂后，取 $m$ 充分大支付全部格胞和例外要求，得到所述界。

因此在真迹上将确定核乘 $\rho(r)^2$，每档算子范数至多为
$$
       C_* \rho(r)^2 r^{-\delta},
          \qquad \delta=\lambda+\mu-3=(37\lambda-66)/12>0.
$$
由行和即得。对 $r\le2D$ 求和至多为 $C_*\rho(D)^2(D\wedge R)^{-\delta}$。若 $\nu\le3/2$，仅用有界性即可接入 (2) 以前所引的末表根上界。否则由首次接触和 (1)，直径档至多为
$$
                   C_* D^{2\sigma}(D\wedge R)^{-\delta} U_D.
$$
在 $D\ge R$ 时只需计 $D=R$，由 $2\sigma<7\lambda/3-4$。在 $D=1$ 用 $\nu>3/2$，在 $D=R$ 由 (2) 得总幂至多
$$
          2\sigma-\delta+5-8\lambda/3
                        =2\sigma-(23\lambda-42)/4<0 .
$$
这也与正底矛盾，完成判据。此处只用了 $N=3$ 的格条件，其余分量的三点方法没有这一输入。
