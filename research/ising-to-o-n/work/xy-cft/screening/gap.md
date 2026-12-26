# 末端正试验在原格留下的严格差额

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。本页把[同向脉冲的拼接](repeat.md)转成原格上一整段半径和任意短臂的严格差额，再给出沿每一份极限场的伸缩轨道的总量上盖。采用[场律的有界偏移](../fixed/past.md#整段取等与纯不动场)的 $Y_t,\mathcal P,S_s$。不预设 W，不假定各磁聚点的初斜率有限，也不需要运动臂的物理量随磁聚点连续。

## 直臂、条带和运动表

取[有限臂极限 (7)](../selection/contact.md#同一磁聚点的有限臂)、[真条带极限 (5)](../comparison/tilted.md#条带率由磁聚点决定)及[双标签读数](../selection/transport.md#读数)，记
$$
 \begin{aligned}
  q_v(P)&=e_P(v)/v,&
       \alpha(P)&=\sup_{v>0}q_v(P),&
       z(P)&=Z_P(2),\\
  F_v(t)&=E_{e^t}(e^t v)/v,&
       X(t)&=e^t i(2e^t),&
       \Delta(P)&=\alpha(P)-z(P).
 \end{aligned}
$$
其中 $v>0$ 是相对臂长。$Y_{t_j}\to P,\ t_j\to\infty$ 时，紧 $s$ 区间上有
$$
     F_v(t_j+s)\to q_v(S_sP),\qquad X(t_j+s)\to z(S_sP)               \tag{1}
$$
一致，前者还对任一正紧臂长区间一致。确实任取 $s_j\to s$ 都可将 $t_j+s_j$ 用作新的格距列，再用两项同列极限。固定 $v$ 时 $q_v,z$ 在 $\mathcal P$ 上连续，条带的连续性也可从每份实现列中取足够晚的一项合并得到。$q_v,F_v$ 随 $v$ 缩小不减。

以下用[短词递推所需的运动表](../selection/pulse.md#所需的运动表)。逐项的来源如下。

* 在同列的[实际运动臂 (4)、(7)、(8)](../armmotion/tube.md#条件信息及原格直臂)上用[有限性及总费用](../armmotion/finite.md#先补水平再换两侧)，得非负拼接差、续臂单调性及直臂比较，$C(X)=C(Y)=C(D)=0$。
* [单侧费用 (1)、(2)](rail.md#剖面和结论)和[有帽交叉增量 (2)](../armmotion/balance.md#四个端点)给任意有序退让的费用，宽度函数可用统一常数。相对平直表的有号量为 $I$，在 $D^m$ 上为零。[同列平带下界 (1)](strip.md#同一列的率)给该表所需的负项。
* 对 $J=C-I$，[同一标架的中间段](../pulserow/segment.md)和[两种放置的比较](../pulserow/matched.md)给出[等末端段的局部性 (3)](../pulserow/replace.md#同步替换)，其中包括[两类替换](../fixed/pulse.md#两种替换)。因此可在每份聚点的同一物理网上用全表。各参数处的表不要求由磁场唯一确定。

记 $\gamma=\log_2(7/6)$。由[幂次递推 (7)](../selection/pulse.md#幂次下界和全时间窗)，共同常数下
$$
    q_v(P)-z(P)\ge-C v^\gamma\quad (0<v\le1).
                                                                    \tag{2}
$$
大于递推门槛的部分只用 $z\le C$。特别 $\Delta\ge0$，且为下半连续函数。下面确定何时需要其严格正性。

## 同一份网的末端试验

给任意固定物理半径 $R>0$，置 $P_R=S_{\log R}P$。单位物理时长计的初斜率及条带率为 $\alpha(P_R)/R,z(P_R)/R$。固定 $0<\epsilon\le1/8$，用[脉冲参数](../armmotion/period.md#条件及结论) $\tau=\epsilon/4,\ \eta=\epsilon/(2-\epsilon)$，故平均速度为 $\pm(1-\epsilon)/R$。对 $u,v>0$，令 $d^\epsilon_\pm(u,v)$ 为[运动臂 (7)](../armmotion/tube.md#条件信息及原格直臂)中，左右分别以时长 $u,v$、同号匀速
$$
           b(s)=\pm(1-\epsilon)s/R,\qquad c(s)=s b(s)
$$
所得的条件信息。左侧照该处的逆向读法。写 $D^\epsilon=d^\epsilon_++d^\epsilon_-$，两种纯脉冲在物理单位下的费用率记 $s_X,s_Y$。则
$$
 \boxed{\begin{aligned}
   \sup_{u,v>0}\frac{R\,D^\epsilon(u,v)}{2\min(u,v)}
         &\le \liminf_{h\downarrow0}\frac R2(s_X+s_Y),\\
   \sup_{t>0}\frac R4\sum_{j\in\mathbb Z}
          \frac{D^\epsilon(2^jt,2^jt)}{2^jt}
         &\le \liminf_{h\downarrow0}\frac R2(s_X+s_Y),\\
   \limsup_{h\downarrow0}\frac R2(s_X+s_Y)
         &\le \Delta(P_R)+C\sqrt\epsilon .
 \end{aligned}}                                                     \tag{3}
$$

最后一行是[每步费用 (4) 及其物理换元](repeat.md#物理单位)，$\Delta=+\infty$ 时按扩展实数读。第一行取 $mh\to u,nh\to v$。对每个固定 $\epsilon$，纯词的 $b$ 在各步端点等于匀速的值，步内差至多 $2h/R$。因此 $b,c$ 在固定时长内一致收敛，实际臂的[起终半圆、两条光边及投影](../armmotion/tube.md#任意字的两种读法)随之一致收敛。极限开臂中的任意紧片满足所有严格不等式，最终都在逼近臂中。于是极限臂的条件信息不超过逼近臂的下极限。具体说，用[内矩阵和链式](../fixed/matrix.md#定义与结论)把两臂的条件信息写成两侧有限输出、给定同一盘的上确界。任一这样的输出可由臂内有限个紧支算子强星逼近，对正 Choi 矩阵平方根作逼近再归一。联合态与盘的配对在范数下收敛，见[有限端的连续性](../modular/contact.md#给定一份矩阵读数)。于是只须测两份紧内的输出，便可用[有限拼接 (2)](repeat.md#不等长的拼接及全尺度求和)第一行。第二行先取有限指标 $-l\le j\le l$，取 $mh\to 2^{-l}t$，全用同一组步数 $2^{j+l}m$。有限拼接第二行及 $C\ge0$ 给出上界，再令 $l\to\infty$。这些论证只用了严格速度，未给临界光面赋予严格类空开臂。

特别地，(3) 前两行左侧的任一量在 $\epsilon\downarrow0$ 有正上极限，即推出 $\Delta(P_R)>0$。对固定严格速度，只要任一有限读数给出的下界超过 $C\sqrt\epsilon$ 也足够。

另有一个只需固定步长的判据。允许在同一网中取[保留整条续臂的标记费用 (2)](../surplus/trial.md#结论)，记帐篷半宽为 $H>0$，单次费用为 $b_i$，定义
$$
     A_{\epsilon,h}=
         \max\left\{\frac R2(s_X+s_Y),\,
           \frac R{C_0(H+h)}
           \limsup_{2\mid n,\ n\to\infty}\min_{n/3\le i\le2n/3}b_i
             \right\}.
$$
取上述标记费用中的共同常数 $C_0$。整个右续臂包含于测试端。写 $v=4h/R$，则 $v$ 充分小时
$$
 \boxed{\quad
        A_{\epsilon,h}\le
          7[q_v(P_R)-z(P_R)]
            +C\left(v^\gamma+v/\epsilon+\sqrt\epsilon\right).
        \quad}                                                       \tag{4}
$$
事实上[同向词 (1)](repeat.md#每一步的极限费用)和该标记上界给同一首项 $q_v-z+6(q_v-q_{2v})$，用 (2) 于 $2v$ 即得。固定参数上，只要一项试验超过 (4) 的误差就使一根指定长度的直臂留下严格正差。检验第一项时，由[拼接 (2)](repeat.md#不等长的拼接及全尺度求和)，任何两种同向词的条件信息之和乘 $R/(2h\min(m,n))$ 就是下界。检验第二项时须保留对位置的最小值。

特别地，$\limsup_{\epsilon\downarrow0}\limsup_{h\downarrow0} A_{\epsilon,h}>0$ 或 $\epsilon=(h/R)^{2/3}$ 下 $\limsup_{h\downarrow0} A_{\epsilon,h}>0$ 都使 $\Delta(P_R)>0$。在 $\alpha(P_R)<\infty$ 时，按原首项过极限，这两种极限上盖均可取 $\Delta(P_R)$，无系数七。若 $\Delta(P_R)=0$，则在后一取法有 $A_{\epsilon,h}\le C v^\gamma$。这些上界给费用的充分小量，试验本身如何识别共形群还需其它论证。

## 给所有短臂共用的连续下界

令 $u_j=2^{-j}$，$j\ge1$，$\psi(x)=\min\{1,\max\{x,0\}\}$，定义
$$
  B(P)=\sup_{j\ge1}u_j^\gamma\psi(q_{u_j}(P)-z(P)),\qquad
  B_*(t)=\sup_{j\ge1}u_j^\gamma\psi(F_{u_j}(t)-X(t)).
$$
这两个量只用真实有限臂和条带。$B$ 连续，$0\le B\le\Delta$，且 $B>0$ 等价于 $\Delta>0$。在 (1) 的每一份列上
$$
                   B_*(t_j+s)\longrightarrow B(S_sP)
                      \quad\text{在紧区间一致}.                     \tag{5}
$$
事实上上确界中 $j>l$ 的部分一致不超过 $2^{-l\gamma}$，其余直接用 (1)。

存在共同常数 $C$，对每个 $0<v\le1$ 有 $T_v<\infty$，使
$$
   \boxed{\begin{aligned}
       q_w(P)-z(P)&\ge B(P)-C v^\gamma
                 &&(P\in\mathcal P,\ 0<w\le v),\\
       F_w(t)-X(t)&\ge B_*(t)-C v^\gamma
                 &&(t\ge T_v,\ 0<w\le v).
   \end{aligned}}                                                   \tag{6}
$$
第一行取 $w=v$ 即可。$u_j\ge v$ 的各项至多为 $[q_v-z]_+$，$u_j<v$ 的各项至多为 $v^\gamma$，再用 (2)。第二行也只须取 $w=v$，由 (1)、(5) 取反例列的磁聚点，给第一行的常数加一即得。特别可以在实际格距上先定任意小的误差，再使**所有更短的臂**共同满足这个误差。没有断言开始时间 $T_v$ 对 $v$ 一致。

固定 (3) 或 (4) 的任一足以推出 $\Delta(P_R)>0$ 的末端试验。取 $0<4\kappa<B(P_R)$。有晚期场律紧闭包中的开邻域 $\mathcal U\ni P$、$l>0$ 及 $T<\infty$，使
$$
 \begin{aligned}
       B(S_sQ)&>3\kappa&&
           (Q\in\mathcal U\cap\mathcal P,\ |s-\log R|\le l),\\
       B_*(t+s)&>2\kappa&&
           (t\ge T,\ Y_t\in\mathcal U,\ |s-\log R|\le l).
 \end{aligned}                                                       \tag{7}
$$
先在第一行用联合连续性，连同邻域闭包取得严格余量。第二行若无统一的晚期起点，取反例列的磁聚点与时间偏移极限就与 (5) 矛盾。由 (6)，缩小 $v_0$ 再增大 $T$，第二行所有时间均有 $F_w(t+s)-X(t+s)\ge\kappa$，同时适用于 $0<w\le v_0$。若只要此项严格差额，单独用一根合适的固定臂和 (1) 也足够。

## 实际开角的斜率

用[双标签](../selection/transport.md#读数)的 $\varphi,\chi$，令
$$
  K(s)=\int[\varphi(s-\xi)+\varphi(s-\zeta)]\,d\chi(\xi,\zeta),
       \qquad \mathcal B(t)=\int K(s)B_*(t+s)\,ds .
$$
$K$ 非负紧支，积分为二。取[固定角局部输运 (2)](../secant/local.md#结论)的 $M,A,W,Z,c,p$。对任一固定 $0<v\le1$，在整条充分晚的时间尾部同时有
$$
 \boxed{\begin{aligned}
   G_w(t)&\ge \mathcal B(t)-C v^\gamma,\\
   \partial_t M(t,b)
       &\ge c A(t,b)+\tfrac\pi2 W(t,b)+p Z(t,b)
                              +\tfrac\pi2\mathcal B(t)-C v^\gamma
 \end{aligned}}                                                     \tag{8}
$$
只须 $0<w\le v$ 及 $0<b\le\min\{b_*,w^{16}\}$。确实第一式是 (6) 的积分，第二式用 $b^{1/32}\le\sqrt v\le v^\gamma$。尤其取 $v_j=e^{-j}$、$b_j=\eta v_j^{16}$，其中 $0<\eta$ 固定充分小。每张表只付 $C e^{-j\gamma}$，误差和有限。这给[全格距选择的直臂下界和固定角条件](../selection/endpoint.md#只比较固定开角)以及[轨道增量的原格输入 (3)](../secant/flow.md#固定角以后的一致上盖和下盖)。

对 (7) 的邻域，固定一个 $s_*$ 使 $m_*=\int_{|s-s_*|\le l/2}K(s)\,ds>0$。当 $Y_t\in\mathcal U$ 且 $t$ 充分晚，
$$
     \mathcal B(t+\log R-s_*+a)\ge 2\kappa m_*
                          \qquad(|a|\le l/2).
$$
故在这一整段上，(8) 的两个下界都能得到固定严格增益，只需先选一个足够小的 $v$ 再送时间。该结论允许实际臂长和角度随后任意缩短，误差仍按已经选定的 $v$ 支付。

## 平静列和轨道的两头

若 $t_j\to\infty,\ Y_{t_j}\to P,\ b_j\downarrow0$，且对每个固定 $D>0$ 都有
$$
              M(t_j+D,b_j)-M(t_j-D,b_j)\longrightarrow0,
$$
则对所有 $R>0$ 有 $\Delta(P_R)=0$。确实固定 $v$，最终 $b_j\le v^{16}$，用 $w=v$ 在 (8) 中积分，由 (5) 过极限，得
$$
    0\ge\frac\pi2\int_{-D}^D\int K(s)B(S_{a+s}P)\,ds\,da
                                             -2C Dv^\gamma .
$$
先送 $v\downarrow0$ 再扩大 $D$，连续非负函数 $B(S_\cdot P)$ 恒为零。若只知某列 $w_j\downarrow0$ 的 $G_{w_j}$ 在这些区间上的积分趋零，用 (8) 第一行同理。没有要求 $t_j$ 达到对应 $w_j$ 或 $b_j^{1/16}$ 的误差起点。

更一般地，由 (6) 接入[全轨道总增量 (1)](../secant/flow.md#量和次序)，得
$$
 \boxed{\quad
    \sup_{P\in\mathcal P}\int_{\mathbb R}\Delta(S_sP)\,ds\le C,\qquad
    \sup_{D>0}\limsup_{t\to\infty}
             \int_{-D}^D B_*(t+s)\,ds\le C .
       \quad}                                                       \tag{9}
$$
第二式逐个固定 $D$ 取实现上极限的列，按 (5) 及 $B\le\Delta$ 得到。若 $S_{s_i}P\to Q$ 且 $s_i\to+\infty$ 或 $-\infty$，则在 $Q$ 的全部伸缩上都有 $\Delta=0$。否则 (7) 迫使 $P$ 的轨道上无穷多段互离的固定长度区间各付固定正量，与第一式矛盾。对实际格距，(7)、(9) 给出任一固定长时间窗内，充分晚后以 $\mathcal U$ 中时刻为中心的互离长 $2l$ 区间至多 $C/(4\kappa l)$ 个。这个上界与窗长无关，开始时间可依赖窗长，不能由此推出在原格整条时间尾部只访问有限次。

因此每份平静极限及任一轨道两头的聚点，在任一固定物理半径上都可把 (3) 的三行同时压到 $C\sqrt\epsilon$。这给出同一个场上的全部严格速度逼近，未由数值消失直接判定该场的伸缩或共形协变。
