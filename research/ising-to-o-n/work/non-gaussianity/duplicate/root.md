# 无根圈上从初始磁响应换到末表

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定整数 $N\ge4$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。采用[平面真迹上的正交块](orthogonal.md)，写
$$
 \begin{gathered}
   z=s^1+\mathrm i s^2,\quad X=s^3,\quad q=|z|^2,\quad
              K_{ij}=\mathbb E[X_i X_j\mid q],\\
   g_r=G(0,re_1),\quad X_r=\sum_{j\in Q_r} G(0,j),\quad
    G(i,j)=\langle z_i\bar z_j\rangle,\quad a_r=X_r/r^3,\\
   b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,\quad
   B_r=\max_{h\le r}(h/r)^3 b_h,\quad \theta_r=B_r/a_r,\quad
       p=\limsup_r \log_r(r^3 b_r).
 \end{gathered}
$$
距离取最大模。角图上的 $G_q,H_q$ 是含半径的一荷、二荷二点，$G_q(i,w)=\sum_j w_jG_q(i,j)$，$H_q(i,w)=\widehat{z_i^2\bar z_w^2}$ 含两枚独立窗标签，帽指给定 $q$ 的角图期望。以下带初始角图或末角图的式子都先在有限图计算，上界取体积上极限。

## 一个初图算子判据

反设 $p<9/8$，取
$$
   15/8<\lambda<\min(1.88,3-p),\qquad
          \nu=\limsup_r(-\log_r a_r),\qquad
                           d=(\lambda-\nu)_+.
$$
有 $3/2<\nu\le2$，能选 $R\to\infty$ 使
$$
     g_R\asymp a_R=R^{-\nu+o(1)},\qquad A=\sqrt{a_R}.
$$
确实[磁衰减幂下界及尺度 (2)–(3)](lower.md#磁衰减幂的下界)只需 $2\lambda-3/4>3$、$8\lambda/5>3$ 和 $21-8\lambda<6$，使用那里的内档外档求和时 $15/8<\lambda<1.88$ 也满足要求。由[逐边逐处 (1)–(2)](../returnpath/pair.md#结论)，
$$
            B_l\lesssim l^{-\lambda},\qquad
               \theta_l\lesssim_* l^{-d}.
$$
$\lesssim_*$ 允许任给的小幂 $R^\epsilon$，出现在估计里的各位置限于固定多项式范围。

以下条件会导出矛盾。

* 在初始平面表 $q$ 上读一条未归一普通角桥 $P$，限整桥及两个固定真端均在 $Q_{R^L}$，取迹 $V$ 为所有不同的访问点。任意固定 $L\ge1,M>0,\epsilon>0$，除联合质量 $O(R^{-M})$ 外，
$$
                   \|\mathcal A\|_{\rm op}\le R^\epsilon,
               \qquad \mathcal A=(G_q(i,j))_{i,j\in V}.            \tag{1}
$$
只需真端相邻的情形。假设 (1) 后，对正交块所需的相应条件已经由[另一平面的插值 (2)](orthogonal.md#迹上的平方和)保证。以下末表预算可独立使用。条件 (1) 已由[混合迹中的两份相同二荷表](../returnpath/midpoint.md#结论)在 $p<9/8$ 时得到。

## 末表平方和

给定 $q$，在[无根角圈](../splice/loop.md#以接触列抹去两个根)测度上读 $P$，限制为步数非零。仍写 $V$ 为不计重数的真迹。$b=q-T(P)$ 是扣除绝对时间后的第一平面平方振幅，区别于尺度下标的 $b_r$。取 $w$ 是以 $R e_1/2$ 为心、半径 $R/32$ 体盒的均匀概率除以 $A$，定义
$$
     \mathcal B_k=w_k+\sum_{u\sim k} G_b(u,w),\qquad
                   \mathcal D=1\vee\operatorname{diam}V.
$$
积分符号 $\int$ 包含初始 $q$ 和给定 $q$ 后的未归一无根圈。对任意固定 $L\ge1$，有某个 $c>0$ 使
$$
 \boxed{\qquad
   \int_{\{V\cap Q_{R/8}\ne\varnothing,\ V\subset Q_{R^L}\}}
        \min(1,\mathcal D/R)^2\sum_{k\in V}\mathcal B_k^2
                         \lesssim R^{-c}.
       \qquad}                                                      \tag{2}
$$
此式不需要 (1)。以下证明 (2)。

### 两枚真标记

取二进 $D\le\mathcal D<2D$。在给定 $k\in V$ 处选一枚出步作为根，枚举邻点并删步，保留全部停留。在距 $k$ 介于 $D/8,D/4$ 的壳上再选一枚出步，位置为 $y$，同样删步。若 $D$ 充分大，有至少 $cD$ 种选择，因为迹上有点距 $k$ 至少 $D/2$。对全部允许步求和除以此下界，额外位置费至多为 $C D^2$。若 $D\ge 64 R$，还可要求 $y$ 到整座磁窗的距离至少为 $cD$，只须在按半径选择时删去靠近窗中心半径的一小段。有界 $D$ 只须一次删步，相应估计的 $D$ 因子按常数计。所得两臂共表，均跨距 $\asymp D$，删步移至根的计数对每个周期步列仍消掉 $1/(\text{步数})$。

在这批圈上积分 $G_b(u,w)$ 和 $G_b(u,w)^4$，分别取 $m=1,2$。用[角图和差 (1)](../slow/angle.md#有限图)
$$
     G_b(u,w)^4\le H_b(u,w)G_b(w,w)
                     \le H_b(u,w)G_q(w,w).
$$
最后一项的 $G_q(w,w)$ 可按任给小幂计。事实上用条件 Jensen 及真实单窗 Lee–Yang 矩上界，它有一致的任意固定阶矩。异常项按 Markov 可至多任给负幂，因条件角桥的总质量至多一，窗总权及所有位置数均是固定多项式。

于是只需把两臂与余表的 $m$ 条 $u$ 至窗的桥接成[真实共同扣量](../traceaxis/color.md#一份公共的底层测度)。后者在 $m=2$ 时仍各从 $u$ 到一枚窗标签，不可能两根窗腿互配。删步后的邻点和 $u$ 按[原搭档移步](../returnpath/offset.md#按指定配对移动一步)移回，给出的实际配法为两条 $k$ 至 $y$ 的边及 $m$ 条 $k$ 至窗的边。这里用尽删步次序后才放开步列限制。以后对这些配法用逐边逐处估计。

### 直径在窗距以内

若 $D<R/64$，因 $V$ 触及 $Q_{R/8}$，$k,y$ 均与磁窗相隔 $\asymp R$。固定 $k$ 根，$k$ 有 $m+2$ 枚外腿，$y$ 有两枚，故
$$
      \int_{\{P\text{ 在本档},\, k\in V\}} G_b(u,w)^{m^2}
        \lesssim_* D^2 a_D^2 \theta_D^{2+m} A^m
                     \qquad(m=1,2).
$$
本档包括规定的触盒及留盒条件。有界 $D$ 时只留 $m$ 条真实去窗边计费。取上式的 $2/3,1/3$ 次幂相乘，有
$$
       \int_{\{P\text{ 在本档},\, k\in V\}} \mathcal B_k^2
          \lesssim_* D^2 B_D^2 \theta_D^{4/3} A^{4/3},
$$
因 $w_k=0$。乘角差平方并合计 $O(R^3)$ 个根后至多
$$
          C_* R^{1-2\nu/3}D^{\,4-2\lambda-4d/3}.                  \tag{3}
$$
在 $D=1$ 的幂严格负，在 $D=R$ 的幂至多为 $5-8\lambda/3<0$。这给出本区间的统一余量。

### 直径不限、根可以落在窗内

设 $D\ge R/64$，再把根 $k$ 依 $R\vee|k-Re_1/2|_\infty$ 取二进档 $l$，以 $R$ 为首档，故 $R\lesssim l\lesssim D$。每档至多有 $C l^3$ 个根。对固定根有
$$
 \int_{\{P\text{ 在本档},\, k\in V\}} G_b(u,w)^{m^2}
       \lesssim_* D^2 a_D D^{-\lambda}
              \,l^{-\lambda-md}\,a_l^{m-1} A^{-m}
                   \qquad(m=1,2).                                 \tag{4}
$$

先看 $l\ge2R$。此时根距磁窗可比 $l$，可给 $k$ 收 $\theta_l^{m+1}$，每条去窗边付 $C a_l/A$。若 $y$ 同所有窗标签相隔至少 $cD$，则其 $\theta_D$ 配一条 $a_D$ 至多为 $C D^{-\lambda}$，且
$$
                 a_l^m\theta_l^{m+1}
                        \lesssim_* a_l^{m-1}l^{-\lambda-md},
$$
给出 (4)。$l=R$ 且两处都与窗标签分离时也成立。

只需处理 $l\asymp R$ 时的靠近，给 $k$ 取 $cR$、给 $y$ 取 $cD$ 作分离半径上限，$c>0$ 固定充分小，两座近区不交。若 $D\gg R$，已按壳的选法避开 $y$ 的近处。对任一最近的窗标签，记到相应近点的距离为 $s$，下截一。落在距离档 $s$ 的窗总权至多 $C(s/R)^3/A$。

* 若靠近 $k$，合并最近标签的边和根的多腿权。有
  $$
                 a_s\theta_s^{m+1}\lesssim_* s^{-\lambda-md}.
  $$
  因 $\lambda+md<3$，按 $s$ 求和至多付 $C_* R^{-\lambda-md}/A$。其余每条去窗边在各自的位置求和后付 $C_*a_R/A$，直接用磁盒和即可。
* 若靠近 $y$，必有 $D\asymp R$。该标签的去窗边仍付 $C a_R$，只需合计 $y$ 的一份 $\theta_s\lesssim_*s^{-d}$。因 $d<3$，在窗权外至多付 $C_* R^{-d}$。这里 $a_D R^{-d}\lesssim_*D^{-\lambda}$，由 $\nu+d\ge\lambda$ 及固定倍率的盒和比较即得。

若两处同时要按近区求和，所选标签不同，这两项估计可相乘。具体地另一个去窗标签若在 $y$ 近区，只收其 $C a_R$ 及该近区估计。重合点已计在 $s=1$。这就证明 (4)。

对 (4) 仍取 $2/3,1/3$ 次幂相乘。$w_k$ 一项仅在 $l=R$ 出现，按两条根臂给 $D^2 a_D D^{-\lambda}$，乘 $w_k^2\le C R^{-6}/a_R$ 后也服从同一上界，因为 $\lambda+4d/3+4\nu/3<6$。合计本档根，得到
$$
 \begin{aligned}
     & C_* D^2 a_D D^{-\lambda}
                 l^{3-\lambda-4d/3} a_l^{1/3} A^{-4/3}\\
     &\hspace{1em}\le
        C_* R^{4/3} A^{4/3} D^{1-\lambda}
                                l^{8/3-\lambda-4d/3},
 \end{aligned}                                                       \tag{5}
$$
这里用 $a_D\lesssim (R/D)a_R$ 及 $a_l\lesssim (R/l)a_R$。$l$ 的幂为正，合并到 $D$ 以后，$D$ 的幂 $11/3-2\lambda-4d/3$ 为负。故求和后至多为 (3) 在 $D=R$ 的上界。证得 (2)。

## 从整圈的首次接触到旋转流

仍用 $w$，记 $L_i=G_q(i,w)$。固定 $q$ 及 $P$。对另一条 $w\to i$ 的初图角桥，$i\in V$，取其初次接触 $V$ 的点 $k$。若从 $k$ 起步，整个质量为 $w_kG_q(k,i)$。否则删进入 $k$ 的一步，依次放开后段，此段的角二点由单调性至多为 $G_q(k,i)$。前段停留支撑与 $P$ 互离，由[互离配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)可将前段质量上控到扣完 $P$ 的 $b$ 表，放开限制即有
$$
        L_i\le C\sum_{k\in V} \mathcal A_{ik}\,\mathcal B_k .
                                                                    \tag{6}
$$
这是固定真圈和实际停留的上界。只对一个可见块取条件均值的情形与 (6) 独立。

取[投影旋转流](../fock/current.md#有限图恒等式)和[热项比较](lower.md#升半径及固定距离)的 $v,\psi$，$\psi=1$ 于 $v$，支于 $Q_{R/8}$，逐格差 $O(1/R)$。$F_\psi$ 的方差有固定正底，而有界距离项至多 $C_*R(a_R B_R)^{1/3}=o(1)$。其余部分只需控制
$$
       \sum_{i\ne j}(\psi_i-\psi_j)^2
             \mathbb E[K_{ij}H_q(i,j)L_i L_j].                    \tag{7}
$$
这里在[热项的三荷 (4)](../fock/current.md#热项的一份三荷)升高两星半径前，把两个 $L$ 同升，降回中间区间时固定窗标签，合并计入有限星的重数估计。因而可保留两根腿的乘积，不必先换成两平方。先按[有限距离截断](../fock/current.md#只对有限距离使用热力学极限)取体积极限。对任意预定的有限距离上限，以下各估计一致成立。若需逐点绝对可和的上界，可用[外档 (2)](encounter.md#远距离档)，先将 $L_iL_j$ 上控为两平方之半和。

按 $H_q(i,j)=2\int T_i(P)T_j(P)\,d\mathcal L_q(P)$，(7) 只需计有非零步且触及 $Q_{R/8}$ 的圈。先取充分大的固定 $L$，仅需计留在 $Q_{R^L}$ 的圈。确实可先只处理 $|i-j|\le R^{10}$，其余用上述外档二进求和至多 $C_* R^3 B_R^{1/5} R^{10(3-3\lambda)}=o(1)$。若一端在 $Q_{R/8}$，据该端的 $T$ 定根，另一个 $T$ 与 $K$ 用一，$L_iL_j\lesssim R^2$。出盒的普通闭桥由[六面反射](../twoplane/cut.md#总代价)及红外给出 $O(R^{-L})$，足以支付多项式对数目。

在留盒圈上，(1) 也适用。任选一步为根删去，枚举盒内起终位置，只须预先增大 $M$。由 (1)、[正交块 (2)](orthogonal.md#迹上的平方和)及 (6)，除去任给负幂的质量，有
$$
 \begin{aligned}
   \sum_{i,j\in V}(\psi_i-\psi_j)^2 T_i T_j K_{ij} L_i L_j
      &\le C \min(1,\mathcal D/R)^2 \|K|_V\|_{\rm op}
                                           \sum_{i\in V}L_i^2\\
      &\le C R^{3\epsilon} \min(1,\mathcal D/R)^2
                                           \sum_{k\in V}\mathcal B_k^2 .
 \end{aligned}
$$
例外部分按留盒后的多项式界即可。取 $3\epsilon<c$，由 (2) 得 (7) 趋零，矛盾。以上只使用了给定初始振幅后未经归一的角桥和无根圈，不需要平面振幅 FKG。

因此在相应的初图算子假设下排除 $p<9/8$。对 $N=3,4$ 见[两圈平方和与可见流](../fock/border.md)。由[混合迹的应用](../returnpath/midpoint.md#二荷时间)已对全部固定有限 $N\ge3$ 得 $p\ge9/8$。放宽 (1) 的条件见[同圈三处标记](three.md#结论)。
