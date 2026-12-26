# 纵向叠加厚方环后，稀疏子层中的真实扭转方差

研究推导，待复核。将[真实能量差](twist.md)与[单个稀疏子层](onset.md)放到同一张三维最近邻零场 XY 图上。保留固定的强背景，只有一个方向的平行穿键分两级削弱。两张角图的配分比有固定正下界，使用的切口角可以小于任意预定负幂。两图的能量均值差在子层整体上仍很小，方差差额除以它却严格超过任意常数倍的对数。

## 结论

假设 $\beta_\chi<\beta<\beta_c$，其中 $\beta$ 固定。取[全格严格幂](../xy/endpoint.md#结论) $1<p<3/2$。任给 $0<\alpha<2p-2$ 和 $M>0$，可取充分大的固定整数 $b$ 及无界尺度列 $R$。在自由诱导子图
$$
     V_{R,B}=\{(a,d,z):2R\le\max(|a|,|d|)\le6R,\quad |z|\le B\},
                        \qquad B=R^b
$$
内，只有左臂 $-6R\le a\le-2R$ 上从深度 $d$ 到 $d+1$ 的全部穿键可能改变强度。所改深度取两层集合 $I'\subset I\subset[-R,-R/2]$，满足
$$
   \operatorname{diam} I\le R^{1/4},\qquad
        \sup_x |I\cap[x,x+l]|\le C(1+l)^\alpha.
$$
$I\setminus I'$ 的穿键强度为 $s_+$，$I'$ 的穿键强度为 $s$，其它均为 $\beta$。有
$$
      1/20<s<s_+<\beta,\qquad s,s_+\to\sigma\in(1/20,\beta_\chi].
$$
记所有 $I'$ 穿键为 $D$。相位仍只加在左臂 $d=0$ 到 $1$ 的穿键上，角度 $0<t\le R^{-M}$。用[能量差记号](twist.md#结论) $H=\log(Z_0/Z_A)$、$S=\sum_{i\in D}\cos\nabla_i\theta$、$h_i=\partial_{J_i}H$。则存在固定 $c,\lambda>0$，
$$
 \boxed{\begin{aligned}
      &c\le e^{-H}\le1-c,\qquad h_i\ge0,\qquad
        R^{-2\lambda}\le\langle S\rangle_0-\langle S\rangle_A
                                           \le R^{-\lambda},\\
      &\frac{\operatorname{Var}_A S-\operatorname{Var}_0 S}
               {(\langle S\rangle_0-\langle S\rangle_A)\log R}
                                              \longrightarrow\infty .
 \end{aligned}}                                                     \tag{1}
$$
可取 $e\in D$ 和 $U\subset D\setminus\{e\}$，使 $E=\{e\}\cup U$ 最小键距趋于无穷，且
$$
 \boxed{\begin{aligned}
   &\sup_{i\in E}\sum_{j\ne i,\ j\in E}
                    (1+\operatorname{dist}(i,j))^{-2p}=o(1),\\
   &h_e\ge R^{-C_b},\qquad 0<h_f\le h_e,\qquad
       K_{ef}=\operatorname{Cov}_A(C_e,C_f)
                   -\operatorname{Cov}_0(C_e,C_f)>0\quad(f\in U),\\
   &\frac{\sum_{f\in U}K_{ef}}{h_e\log R}\longrightarrow\infty,\qquad
      \frac{\sum_{f\in U}(2\mathbb E_0N_f-\mathbb E_{\nu_e}k_f)}
                     {\log R}\longrightarrow\infty .
 \end{aligned}}                                                      \tag{2}
$$
最后的 $\nu_e$ 是[两份普通真空的改权](twist.md#两份普通真空上的改权)。$N_f$ 是单份物理真空的两向总数，$k_f$ 为两份的合计总数。无需在任一角图添加外荷。

## 将子层穿越变成指定整数绕数

取[分层构造 (4) 至 (8)](onset.md#每次把子层数加倍)的 $W_k=W_0 A_0^k$、$\delta=\log_{A_0}2<\alpha$，$k$ 偶，$R=W_k^4$。在左臂内放一段以 $-3R/4$ 附近为中心、宽 $W_k$ 的第 $k$ 级层。其全部例外深度为 $I$。以下先用普通高度 $B=R$。当例外键都取共同强度 $u\ge\sigma$ 时，存在 $C_0$ 与 $u,k$ 无关，使
$$
                         \Pr(W=1)\ge R^{-C_0}.                      \tag{3}
$$
这里 $W$ 是绕孔净数，只需讨论 $\sigma\le u\le\beta$。

证法是用[增添一个角](winding.md#增添一个角)的增广图。沿 $z=0,\ \max(|a|,|d|)=4R$ 的正方形走一周。左臂穿越所放的第 $k$ 级层作为单独一段。其它各段沿轴取长度至多 $R/16$，在转角处截断，段数有固定上界。穿越段只保留两端深度之间的左臂子图，用[截断后的下界 (7)](onset.md#只调一个较小的子层)的中段论证，端点点积至少为 $R^{-C_1}$。具体地用 $Q_k(u)\ge W_k^{-C}$，截去横向距两端轴 $R/2$ 以上的位置只损失 $C R W_k\exp(-c R/W_k^2)$。其余各轴段只用本段两端深度之间的全强方盒，按[强段 (5)](onset.md#每次把子层数加倍)同样至少为 $R^{-C_2}$。横段在 $d=\pm4R$，竖段在相应臂中央，所需横向余量均有。

各所留子图上切口都是纯规范。沿规定方向取每段起点减终点，并加上本段已确定的切口净数，作为一枚增广荷。其增广矩在所留子图上等于刚估计的点积，增键回原图仍不减。所有段的荷相加，物理散度消失，切口净数为一。对任意两枚可达增广荷 $a_1,a_2$，以 $c$ 表增广矩，有
$$
      c(a_1+a_2)c(a_1-a_2)\ge c(a_1)^2 c(a_2)^2 .
$$
这是[同时位移 (1)](displacement.md#三种位移)对精确绕数读数的极限，给 $W$ 的精度送无穷即可。由于矩至多一，合并固定次得到 $\Pr(W=1)/\Pr(W=0)\ge R^{-C_3}$。又 $\Pr(W=0)$ 最大，$\mathbb E W^2\le C R^2$，故 $\Pr(W=0)\ge c/R$。证明了 (3)。这里不需要分层尺度落在[普通厚环的纪录列](winding.md#结论)上。

## 在纵向取出互不相连的厚方环

把高度半宽取为 $B=R^b$。删键后可留下至少 $c B/R$ 份互不共点的普通高度方环。相位费用随每条真键强度不减，分离后相加，故例外键同取 $u\ge\sigma$ 时对 $0\le t\le\pi$ 有
$$
           c R^{b-1-C_0} t^2\le H(t),\qquad
              1-e^{-H(t)}\le C R^{b+1} t^2 .                        \tag{4}
$$
下界在每份只取 (3) 及 $1-\cos t\ge2t^2/\pi^2$。上界取 $\mathbb E W^2\le C R B$，即按切口跨键总数计。先固定 $b>C_0+2M+3$，因此同取 $u\ge\sigma$ 时 $1-e^{-H(\pi)}\ge1/2$。按[选择起点](twist.md#在一批角中选取起点)，在 $0\le j\le C_b\log R$ 的 $t=\pi 2^{-j}$ 中总有使 $1/16\le1-e^{-H(t)}\le1/4$ 的角。由 (4)，任何这样的角都至多 $R^{-M}$。

另一方面，任取一份第 $k/2$ 级子层，只把这一份的全部例外深度 $I'$ 的穿键降到固定 $u_-<\sigma$，$u_->1/20$，其它强度至多 $\beta$。仍有
$$
           \Pr(W\ne0)\le C_b R^{2b+2} W_{k/2}^C
                                    e^{-2^{k/2}\tau(u_-)} .         \tag{5}
$$
确实[左臂截断 (3)](twist.md#强度降到磁化率起点以下)中打开一步、标记另一步，进出步至多 $C(RB)^2$ 种可能。把中间限在这一子层的穿越段按[层内行和 (6)](onset.md#每个零点右侧都有幂次下界)估计。$\tau(u_-)>0$ 是该文分层衰减率。故对固定 $u_-$，(5) 低于任意固定负幂。上界可用于任何 $t$，因 $1-e^{-H(t)}\le2\Pr(W\ne0)$。

## 选择一个子层

取 $\epsilon_k\downarrow0$，$\epsilon_k\ge1/k$，使 $u_-=\sigma-\epsilon_k$ 时 (5) 仍趋零。在 $[\sigma,\sigma+\epsilon_k]$ 内积分所有 $I$ 上共同强度的导数，各角只积 $1/16\le1-e^{-H(t)}\le1/4$ 的部分。每角的预算为常数，所有角的预算为 $O_b(\log R)$。故有 $s_+>\sigma$ 和固定一个 $t$，使门槛成立而其中一份子层的例外穿键 $D$ 满足
$$
               D_DH\le C_b (\log R)\epsilon_k^{-1} 2^{-k/2}
                                    \le R^{-3\lambda},
          \qquad \lambda=\delta/40 .
$$
这里分母 $2^{k/2}$ 来自所有候选子层互不重叠，此时还未改变其中任意一份的强度。只降低所选 $D$ 上的强度，由 (5) 必将 $H$ 降至 $o(1)$。按[均值差门槛](twist.md#从小均值差读出方差差额)，可在首次达到 $D_DH=R^{-\lambda}$ 前选到
$$
                 -D_D^2H\ge\frac{\lambda\log R}{2\epsilon_k}D_DH ,
                  \qquad R^{-2\lambda}\le D_DH\le R^{-\lambda}.
$$
这给出 (1)。

最后在 $D$ 取间距 $m=\lceil\epsilon_k^{-1/6}\rceil$ 的精确二点抽样。按[单键选择](twist.md#从小均值差读出方差差额)仍有 (2) 的两个比值至少 $c\epsilon_k^{-1/2}$，只须在舍去小响应接收端时将门槛改为 $R^{-C_b}$，取 $C_b>2b+10$，因为 $|D|\le C R^{b+2}$。对任一入选位置，半径 $r\ge m$ 内的入选数至多为 $C(r/m)^2(1+r)^\delta$。故平方行和至多 $C m^{\delta-2p}$，趋于零。这同时适用于将核换成各真键端点间四项普通全格平方点积之和。对应改权密度在 $k_e\le\log^2 R$ 时至多 $C_b R^{C_b}\log^2R$，其余部分由真空单键阶乘尾控制。尚未排除这种改权使另一批稀疏穿键出现 (2) 的大亏量。
