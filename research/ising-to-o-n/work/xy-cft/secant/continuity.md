# 角势在全部磁场聚点上连续

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[短弧管的直臂上盖 (1)](bow.md#结论)，其中物理薄带用[两次反向推进 (1)](../pairsector/boost.md#结论)。另用[有隙条件信息 (2)](../cofinal/conditional.md#有隙条件信息)、[实际运动表 (1)](../armmotion/end.md#运动表的全部输入)、[内在势 (1)、(2)](potential.md#结论)。不要求磁场伸缩不动。本页证明 $m$ 下半连续，因而对所有聚点都得到连续性。比较时的宽窗放在**过去**。较早窗口到当前的整段增量从下面读，不以大尺度邻近两场的积分可互换为前提。

## 短弧管首导的误差

记 $K$ 为方差单位磁聚点全体，$S_t$ 为伸缩再归一。取 $P\in K$，记
$$
 \begin{aligned}
       z_P(t)&=Z_{S_tP}(2),\\
       f_{P,v}(t)&=e_{S_tP}(v)/v-z_P(t),\\
       h_P(t)&=\lim_{v\downarrow0}f_{P,v}(t).
 \end{aligned}
$$
这里 $e$ 是物理单位半径的直臂极限，$Z$ 为条带率。按[整轨增量 (1)](flow.md#量和次序)，有 $0\le h_P$、$\int_{\mathbb R}h_P\le C$，均对全体 $P$ 成立。$f_{P,v}$ 对场与时间连续，随 $v\downarrow0$ 不减，且
$$
                  f_{P,v}(t)\ge-Cv^\gamma,\qquad
                           \gamma=\log_2(7/6) .
$$

用[回路的固定试验](potential.md#在回路中保留径向项)。令 $\kappa$ 按紧支于 $(1,2)$ 的一份固定有界概率密度取值。时间权 $\varphi\in C^1_c(\mathbb R)$ 非负，$\int\varphi=1$。记 $j(P;\varphi)$ 为回路的 $J$ 极限，$B_w(P;\varphi)$ 为[短管压强差 (9)](../selection/pressure.md#整个半圆读出的两端条件信息)，这里省去上标 $\mathrm{cap}$。$w\downarrow0$ 时该差不减，记极限为 $B_0(P;\varphi)$。对每个充分小的固定 $w>0$，有
$$
 \boxed{\begin{aligned}
      0\le B_0(P;\varphi)-B_w(P;\varphi)
       &\le C w^\epsilon+
             C\int\varphi(t)[h_P(t)-f_{P,2K_0w}(t)]\,dt\\
       &\le C w^\epsilon+C\|\varphi\|_\infty ,
             \qquad \epsilon=1/16 .
 \end{aligned}}                                                     \tag{1}
$$
$K_0$ 为[短弧直臂上盖](bow.md#结论)中的固定放大倍数。这里及下文，$C$ 不依赖时间窗长度、位置、密度或场律。

事实上，在每一格距和每一对半径上，记 $F(u)$ 为[弧管熵](loop.md#环的精确分割)。其小角段凹，因为在有正角宽的基管两端同时添加圆弧，混合差取反就是条件信息。对 $0<a$ 充分小，由凹性，
$$
 \begin{aligned}
  0&\le\frac2a\int_{a/2}^a[F'(u)-F'(2u)]\,du\\
   &\le\frac4a[F(a/2)-F(a/4)-F(9a/4)+F(2a)] .
 \end{aligned}                                                      \tag{2}
$$
上盖用 $[a/4,a/2]$ 的平均斜率减 $[2a,9a/4]$ 的平均斜率。按[压强差的定义](../selection/pressure.md#整个半圆读出的两端条件信息)，左侧乘 $16\ell=2\pi$ 再对标签平均、送格距，就是 $B_{a/2}-B_a$。

右侧方括号以角长 $a/4$ 的管为基管，在两侧分别延长 $a/4$ 和 $7a/4$。两处变化正离，按[两处正离变化 (2)](../cofinal/conditional.md#有隙条件信息)，极限恰是相应的物理 $\delta$。在基管中间取径向切口，新增两端距切口都有正余量。各拼合区域只有有限段圆弧及非退化角，固定 $a$ 后对紧标签有[回路的共同上盖](collar.md#同场端点)，可以先送格距。将基管中点的圆盘取作底片，基管超出该盘的左右两部分分别移到相应测试端。由条件信息链式公式，上界就变成在同一盘上两翼的条件信息。两翼的角长均小于 $2a$。这里不需要在原格上把正距的极限改成相切几何的极限。

用 (2) 及[两片小弓形 (1)](bow.md#结论)得
$$
      B_{a/2}-B_a
           \le C a^\epsilon+\frac C a
               \int\varphi(t)c_{S_tP}(K_0a,K_0a)\,dt .
$$
在 $a=2^{-j}w,\ j\ge0$ 上相加。由
$$
   \frac1a c_{S_tP}(K_0a,K_0a)
             =2K_0[f_{P,K_0a}(t)-f_{P,2K_0a}(t)]
$$
直接相消，得 (1) 首行。末行用直臂下界及全轴总增量。关键是每一步上盖中的两只直臂始终取同一个放大倍数。整个直臂项只付**一次**初斜率与有限割线之差。

## 从过去的连续下界回到当前

取 $\nu$ 为 $\log\kappa,\log(\kappa+2)$ 等权混合的概率，$d_0=\mathbb E(\kappa+1)$。固定 $l_1>\sup\operatorname{supp}\nu$。由[内在势的回路式 (2)](potential.md#在回路中保留径向项)，
$$
    \frac{j(P;\varphi)-B_0(P;\varphi)}2
      =\int\varphi(t)\left[
        \int m(S_{t+u}P)\,d\nu(u)-d_0\pi h_P(t)\right]dt .           \tag{3}
$$
取 $\varphi=\varphi_T$ 支撑在 $[-2T-l_1,-T-l_1]$，$\|\varphi_T\|_\infty\le C/T$，$T\ge1$。可由一枚光滑非负概率密度伸缩平移取得。定义
$$
 \begin{aligned}
   L_{T,w,v}(P)
     ={}&\frac{j(P;\varphi_T)-B_w(P;\varphi_T)}2\\
        &+\pi\int \varphi_T(t)
              \int\!\left(\int_{t+u}^{\,0} f_{P,v}(s)\,ds\right)d\nu(u)\,dt .
 \end{aligned}                                                      \tag{4}
$$
内层记号表示先从 $s=t+u$ 到零积分，再按 $d\nu(u)$ 取平均。每个 $L_{T,w,v}$ 连续，因为两项端点只读[固定正角的物理信息](potential.md#在回路中保留径向项)，而积分项使用一根固定臂。将 $f_{P,v}$ 换成 $h_P$ 时值只会上升，记为 $L_{T,w,0}$。由单调收敛，$v\downarrow0$ 时逐场趋于该值。由 $m(S_bP)-m(S_aP)=\pi\int_a^b h_P$ 及 (3)，有
$$
   L_{T,w,0}(P)-m(P)
       =\tfrac12[B_0(P;\varphi_T)-B_w(P;\varphi_T)]
                      -d_0\pi\int\varphi_T(t)h_P(t)\,dt .
$$
故按 (1) 对全体 $P$ 有
$$
         -C/T\le L_{T,w,0}(P)-m(P)\le C(1/T+w^\epsilon).
$$
于是
$$
    \boxed{\qquad
     m(P)=\sup_{T,w,v}
                  [L_{T,w,v}(P)-C(1/T+w^\epsilon)] .
          \qquad}                                                  \tag{5}
$$
右边先取固定足够大的 $C$。$T$ 可只取正整数，$v,w$ 各只取预定的一列充分小正数趋零。下界由先令 $v\downarrow0$，其后 $w\downarrow0,\ T\to\infty$ 取得。$t+u<0$ 使 (4) 的割线替换对所有场都有所需的方向。

因此 $m$ 下半连续。由[内在势的上半连续性](potential.md#上半连续)，得到
$$
                     \boxed{\qquad m\in C(K).\qquad}                \tag{6}
$$
例如，任一轨道的未来聚点和过去聚点都取得该端的极限势值，无需假设支撑或回归。

## 全体场的局部一致性

给定任一固定紧区间 $I=[a,b]$，有
$$
 \boxed{\quad
     \lim_{v\downarrow0}\sup_{P\in K}\int_I
                         [h_P(t)-f_{P,v}(t)]\,dt=0,\qquad
            P\longmapsto h_P|_I\text{ 在 }L^1(I)\text{ 中连续}.
       \quad}                                                       \tag{7}
$$
事实上 $\int_Ih_P=[m(S_bP)-m(S_aP)]/\pi$ 连续，固定臂长时 $\int_I f_{P,v}$ 连续。按紧性及单调性，两者差一致趋零。再由非负差，$f_{P,v}|_I$ 在 $L^1$ 中一致逼近 $h_P|_I$，即得第二项。这也说明没有时间原子的集中。对固定 $\varphi$，(1) 的首行给出 $B_w\to B_0$ 在整个 $K$ 上一致。

对任意固定的紧支时间试验及双标签，写 $\bar m(P)$ 为其作用于 $m(S_tP)$ 的两份均值。对[全体原格实现 (2)](../selection/critical.md#一张固定角表的全部实现)中的 $F_k$ 有
$$
                  \sup_{P\in K}|F_k(P)-\bar m(P)|\longrightarrow0 .  \tag{8}
$$
确实各 $F_k$ 为上半连续函数，递降到连续 $\bar m$，按紧性即可。相同论证适用于[角势 (1)](potential.md#结论)中的任一种固定对角读数。进一步，对任意相容的场律距离，在每个实时间 $s$ 取距 $Y_s$ 最近的 $Q_s\in K$，则
$$
              \lim_{k\to\infty}\limsup_{s\to\infty}
                     |M_k(s)-\bar m(Q_s)|=0 .                      \tag{9}
$$
对固定 $k$，取任意实现列并取场极限 $P$，$Q_s$ 同趋于 $P$。下界用[固定表的下盖 (2)](../selection/critical.md#一张固定角表的全部实现)，上界用 $F_k(P)$，再用 (8)。所以可预先提高每个门槛 $T_k$，使 $k\to\infty,\ s_k\ge T_k$ 时 $M_k(s_k)-\bar m(Q_{s_k})\to0$。没有估计所需门槛的增长率。

因而在[指数核卷积 (1)](rise.md#由一枚导数控制整轨)中采用这些新门槛，若 $t_k\ge T_k+3L_k,\ Y_{t_k}\to P$，则 $A_k(t_k)$ 趋于 $K_\alpha*\bar m(S_\cdot P)$ 在零时刻的值，且
$$
                     \lim_k [A_k'(t_k)+e_k]=d(P) .                  \tag{10}
$$
这是 (9) 对全部固定偏移及有界支配的结果，导数只须把时间核求导。对极限分部积分并用 $m'=\pi h_P$ 即得 (10)。特别在任意慢的单步增量趋零或导数趋零时，场极限在 $F$ 中，且势值自动趋于 $m(P)$。这里用[整轨取等 (1)](../pairsector/flat.md#结论)。由 (6) 及 (10) 并不能单独排除[同次访问的不同固定端点](crossing.md#三类实际访问)。
