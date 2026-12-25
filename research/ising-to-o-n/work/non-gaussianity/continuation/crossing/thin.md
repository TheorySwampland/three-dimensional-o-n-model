# 在首达之后留出一段路，保住幂次下界

**研究推导，待复核。** 限 $N=3,4$ 和 $x=1$。不假设四点 Wick，沿[末步首达下界](../next/arrival.md#只在末步碰到面)使用的宽纪录，无需附加 $X_R/R$ 的对数上界，就有
$$
                 \sum_y b_y^2=R^{1+o(1)}.                         \tag{1}
$$
因而[负响应余项](../beyond/thin.md)在这个分支必须出现。下面证明它还要求两条路径各自有很大的**正**密度增量，且混合导数与共同续接质量都比此前的临界数量级大一个幂次。

采用[临界态和单位](../further/README.md#模型和所求结论)，即三维最近邻铁磁单位球面，零场，偶周期磁化率阈值 $\beta_*$ 的周期极限态，不作自发磁化阈值假设。$G(i,j)=\langle z_i\bar z_j\rangle$，$z=s^1+\mathrm i s^2$，
$X_R=\sum_{Q_R}G(0,j)$，$x=\limsup\log_R X_R$，$a_R^2=X_R/R^3$，$A_R=1+X_R/R$。取[首达和两桥](../further/separation.md#记号与结论)的两窗 $w,f$、留盒事件 $\mathcal C$、目标层 $|h|\le R/4$ 及其中的目标点集 $\mathcal D_R$。$b_y$ 是留盒且末步首次达到高度 $y_1$ 的原图 $w\to y$ 桥质量，$\mathcal M$ 是按 $y\in\mathcal D_R$ 求和的两份这种桥的乘积。距离取最大模。逐个 $R$ 先在充分大偶周期图上做，下界取热力学下极限，上界取上极限。不要求有限图桥律本身沿全列收敛。

## 在两条外段之间留一段路

普通桥用[绝对时间密度 (4)](../../traceaxis/active.md#普通链的绝对时间)，$H(p)=Z(p)\prod_i p_i^{N/2-1}$，$Z$ 为平方半径表 $p$ 下的方向配分。给定前缀 $P$，当前位置 $i$，余表 $p=1-T^P$。前缀可截在入步后未停留时，亦可在一次停留内部作时间标记。对从 $i$ 到 $z$ 的后段，要求 $|i-z|\ge m$，$m\ge 2$ 为整数。在它第一步到达 $|v-i|=m$ 时，再作一次切口。记该步为 $u\to v$，从 $v$ 开始的整段（含该次停留）为 $S$。设
$$
     L_m=\log\frac{H(1-T^P-T^S)H(1)}
                        {H(1-T^P)H(1-T^S)}.
$$
中间暂未读的部分包括从 $i$ 到 $u$ 的整路和走出的一步。给定 $P$，对任意实数 $a$ 有
$$
 \boxed{\quad
   \frac{\mu^p_{iz}\{L_m\le a\}}{p_i}
     \le C e^a\sum_{v:\ |v-i|=m}G(v,z).
 \quad}                                                           \tag{2}
$$
事实上先读 $S$，相对于原图 $\mu_{vz}$ 的密度因子为 $e^{L_m}$，再按 $q=p-T^S$ 读中段。放开中段限制，得到 $(\beta_*/2)G_q(i,u)$，至多 $C q_i\le C p_i$，见[异点端腿估计](../../stair/outer.md#把中段命中保留成一份核)。这一上界允许将 $q$ 不可用的续接直接置零。每个 $v$ 只有有界多个 $u$，得 (2)。若终点是窗且距 $i$ 至少 $m$，按窗求和即可。

对一条实际完整路，前缀截止时刻为 $t$，寿命为 $\tau$，$I_r$ 为位置。写
$$
 \begin{aligned}
 p(r,s)&=1-T_{[0,r]}-T_{[s,\tau]},\
 D_p(k,l)&=\langle z_k^2\bar z_l^2\rangle_p/(p_kp_l)^2,\
 d(r,s)&=\max_{r\le a'\le s}|I_{a'}-I_r|,\
 F_t(M)&=\int_{r<t<s,\ d(r,s)\ge M,\ I_r\ne I_s}
          D_{p(r,s)}(I_r,I_s)\,dr\,ds .
 \end{aligned}
$$
则
$$
                       (L_m)_+\le C F_t(m/2).                    \tag{3}
$$
由[两外段公式 (1)](../../stair/outer.md#先扣两外段)，这里只积 $r$ 在 $P$ 内、$s$ 在 $S$ 内的混合导数；同点非正，异点由 $C D_p$ 上控。两标记间必经过 $i,v$，故 $d(r,s)\ge m/2$。特别，(2) 用**两外段**的配分比。若先扣掉靠切口的短段再算远段的配分比，(3) 的半径表就会改变。

## 首达率只损失 $A_R$ 的固定次幂

取两窗分居目标层上下，均离目标层至少 $c_0R$，并有[跨盒桥下界](../excursion.md#原图桥直到最后一步才碰到终点面)。令 $u_h$ 为首次达到高度 $h$ 的入步时刻，$d\nu_h$ 为留盒首达前缀的裸测度，未读落点停留。按 $\mu_{wf}$ 积分留盒路径并对目标高度求和除以 $R$，所得质量有正下界。由 (3) 和[大游程尾界 (2)](../excursion.md#设置和结论)，此测度下 $L_m>1$ 的质量至多 $C A_R m^{-1/10}$。选 $m=\lceil C_2 A_R^{10}\rceil$，$C_2$ 充分大，因 $x=1$ 有 $m=o(R)$。故 $L_m\le1$ 的质量仍有正下界。对每个前缀用 (2)，各 $G(v,f)\lesssim a_R$，有
$$
           c\le \frac{C m^2 a_R}{R}\sum_h\int d\nu_h .
$$
在首达点只接一段 $[1/4,1/2]$ 内的停留，质量有固定下界，且由末步唯一恢复前缀。故
$$
 \sum_y b_y\gtrsim R a_R^{-1} A_R^{-20},\qquad
 \sum_y b_y^2\gtrsim R A_R^{-41}.                                  \tag{4}
$$
末式用 $\#\mathcal D_R\lesssim R^3$ 和 $R^2a_R^2\le A_R$。上界 $\sum_y b_y^2\lesssim R^3a_R^2$ 显然，得 (1)。

## 任意时间切口处的长游程

在 $w\to y$ 桥中令 $p_t=1-T_{[0,t]}$，$p_t(I_t)$ 表当前位置的剩余平方半径。对 $2\le m\le d/4$，$d\lesssim R$，有
$$
 \boxed{\quad
 \sum_{y\in\mathcal D_R}\int_{\mathcal C}d\mu_{wy}
     \int_{d\le1+|I_t-y|<2d}
        \mathbf1_{\{L_m>1\}}\frac{dt}{p_t(I_t)}
       \lesssim_\epsilon R^{3+\epsilon} a_R d\,m^{-1/20}.
 \quad}                                                           \tag{5}
$$
先去掉分母。对任一 $\epsilon>0$，可同时要求每个边长 $r\ge1$ 的盒占时至多 $R^\epsilon r$（$r\lesssim R$），只付任意负幂误差。确实[分离标记 (4)](../next/arrival.md#一用大阶时间标记控制依首达点选出的盒)给出任意固定奇数阶的时间矩，终窗取 $\mathbf1_{\mathcal D_R}/(R^3a_R)$，取其中 $1<\gamma<1+\epsilon/2$，用并界及充分大阶数，再恢复终窗。在例外上以整盒体积上控切口时间，不在例外上积分 $F_t$。

用 (3)，将 $|I_r-I_s|$、$d(r,s)$ 分入 $[L,2L)$、$[U,2U)$，$1\le L\lesssim U$，$U\ge m/4$。固定两时刻 $r,s$，可以选的 $t$ 的总长度至多 $C R^\epsilon\min(U,d)$，因为位置同时在 $I_r$ 的 $2U$ 盒和 $y$ 的 $2d$ 盒内。还可保留 $|I_s-y|\le C(U+d)$。对 $k=I_r,l=I_s$ 用[两外段的逐对估计 (3)、(4)](../excursion.md#对高度求和)，其中终窗逐个取单点 $y$。这些逐对界是有限图的 $G(w,k)G(l,y)$ 乘原图核，不需要单点窗满足平滑窗的逐点界。此处
$$
        G(w,k)\lesssim a_R,\qquad
        \sum_{|y-l|\le C(U+d)} G(l,y)\lesssim_\epsilon
                         R^\epsilon(U+d).
$$
因此切口长度乘端点求和的尺度因子至多 $C R^{2\epsilon}Ud$。具体地，去掉 $C R^{3+2\epsilon}a_R d$，每档至多
$$
 L^3
 \begin{cases}
    U u_L^{11/5}, & U<32L,\\
    \min\{U u_L^{11/5},u_L U^3 u_U^2\},& U\ge32L,
 \end{cases}
 \qquad u_L=(1+L)^{-2+1/50}.
$$
第一项直接放开中段，第二项在中段远游时数至少 $cU$ 次穿壳的步。与所引文相同，按 $L\le U^{5/6}$ 与否求和，得 $C m^{-1/10}$。这就证明无分母的 (5)，且指数为 $-1/10$。

最后，无 $L_m$ 限制而分母用 $p_t(I_t)^2$，按 $t$ 积分，在命中 $i$ 时总贡献为 $T_i/(1-T_i)$。在完整未筛选桥上，[命中后的时间比例](../../traceaxis/slope.md#同一点的时间分布)为 $\mathrm{Beta}(1,N/2)$，故此量期望有界。每个 $i$ 的命中质量至多 $C G(w,i)G(i,y)$，见[一访的应用](../further/separation.md#远离端点的近接及小响应)。按位置求和得 $C_\epsilon R^{3+\epsilon}a_R d$。Cauchy 即给 (5)。

## 两条大正增量与更强的负响应同时出现

沿用[可用时间对和 $J$](../further/separation.md#记号与结论)及[双前缀记号](../beyond/thin.md#保留的时间对)。此处把可用门槛减到 $b=2^{-18}\log R$，可用定义与分母都用此值。原证明仍适用，近端只付 $e^b$，$1/b$ 只改常数。取任意固定 $0<\delta\le1$。按两个标记 $i,j$ 到 $y$ 的距离加一分二进档 $d\le D$，必要时交换两桥。令 $l=|i-j|$，$p=1-T$、$p'=1-U$ 为两条前缀各自的余表，$q=1-T-U$。在可用时间对上写
$$
 W=q_iq_j V(t,s),\qquad h_*=\frac{G_q(i,j)}{q_iq_j},\qquad
 c_i(z)=\frac{G_p(i,z)}{p_i},\qquad c_j(z)=\frac{G_{p'}(j,z)}{p'_j}.
$$
此处 $V$ 是两前缀的负混合导数正部。$E$ 为同时满足上述两距离档的全部目标点，$A_i,A_j$ 为分别在 $E$ 上求和的 $c_i,c_j$，$M=\sum_{z\in E} c_i(z)c_j(z)$。置
$$
    m=\lfloor D^{1/32}\rfloor,\qquad \rho=1/2000.
$$
令 $J_*$ 是在 $J$ 上再保留以下所有条件所得的积分，
$$
 \begin{aligned}
 & d>D^{5/6},\quad l>D^{3/4},\quad A_i>d^{9/8},\quad A_j>D^{9/8},\\
 & c_i(y)>D^{1/8}d^{-2},\qquad c_j(y)>D^{1/8}D^{-2},\\
 & L_m^{(1)}>(\log D)/32,\qquad L_m^{(2)}>(\log D)/32,\\
 & \boxed{\quad W\ge D^\rho\frac{D^2}{d\,l^3},\qquad
        D^{-\rho}l^3 W h_*\le M\le D^\rho(d/D)^{4/3}l W^{1/3}.\quad}
 \end{aligned}                                                     \tag{6}
$$
两个 $L_m$ 分别在各自**实际走完的路**上以这两枚切口算，不在共同的余图上算。第三行可加强成对从 $2$ 到 $m$ 的每个二进整数及 $m$ 本身同时成立。由 $l\le4D$、$d\le D$ 及 $W\lesssim h_*^2$，必有
$$
               W\gtrsim D^{-2+\rho},\qquad M\gtrsim D^{\rho/2}.     \tag{7}
$$
存在 $\eta>0$ 使
$$
 \int(J-J_*)\,d\mathcal M\lesssim R^{1-\eta},\qquad
 \sum_y b_y^2\le C_\delta R^{1-\eta_\delta}
                   +\int\min(1,J_*/b)\,d\mathcal M.               \tag{8}
$$
下面证明新增的部分。第一行限制及 $M$ 的两个界由[前缀四阶矩及两桥估计 (2)、(10)、(11)](../beyond/thin.md)给出。那里 (10) 取更小的 $\rho$ 即可，$e^b D^{-\rho}$ 仍节省一幂，因为 $D\gtrsim R^{1/16}$。

设第二或第三行中 $i$ 段的条件失败。对该段从切口到 $z$ 的后段质量，除以 $p_i$ 后，第二行相应项失败给出 $D^{1/8}d^{-2}$ 上界。第三行失败时，按 (2) 取 $a=(\log D)/32$，上界至多
$$
        C_\epsilon D^{1/32}m^2 d^{-2+\epsilon}
          \lesssim_\epsilon D^{1/8+\epsilon}d^{-2}.
$$
这对任意更小的所列半径也成立，因 $m\ll d$。若考察 $j$ 段，同样将 $d^{-2}$ 换成 $D^{-2}$。故在[两桥求和式 (9)](../beyond/thin.md#两条前缀和共同终点)的证明中，可将 $M$ 直接代为
$C_\epsilon D^{1/8+\epsilon}d^{-2}A_j$ 或 $C_\epsilon D^{1/8+\epsilon}D^{-2} A_i$。这一步在给定两前缀后先积后段，所以也允许依赖未来的第三行。由同文 (4) 的一、四阶插值，写 $\mathsf E$ 为用两份独立的 $\mu_{wi}/a_R,\mu_{wj}/a_R$ 积分，则
$$
 \begin{aligned}
 \mathsf E(d^{-2}A_j)^{5/3}
     &\lesssim_\epsilon D^\epsilon d^{11/9}D^{-22/9},\\
 \mathsf E(D^{-2}A_i)^{5/3}
     &\lesssim_\epsilon D^\epsilon d^{19/9}D^{-10/3}.
 \end{aligned}
$$
同乘 $D^{5/24}$ 至多为 $C_\epsilon D^{-1-1/72+\epsilon}$。按 (9) 即得幂次节省，允许对半径再取对数次数的并集。

最后只剩提高 $W$ 的下界。在 $l\in[\ell,2\ell)$ 档若新界失败，直接上控
$$
     V(t,s)\le D^\rho D^2/(d\,\ell^3 p_i p'_j).
$$
因为前缀不交，分母中两个余量恰是单路余量。对每条第一路、终点 $y$ 和第一标记 $i$，第二路的 $ds/p'_j$ 积分连同桥测度，放开其它限制后至多
$C_\epsilon a_R\ell^3D^{-2+\epsilon}$，由 $O(\ell^3)$ 个位置和 (5) 末段的逐点命中界。第一路保留 $L_m^{(1)}>1$，用 (5)。相乘，该档被删去的积分至多
$$
          C_\epsilon R^{3+\epsilon} a_R^2 D^\rho m^{-1/20}.
$$
由于 $1/640>\rho$，吸收所有任意小幂和档数仍有幂次节省。这就给出 (8)。

由 (4)、(8)，沿所用宽纪录，把 $\mathcal M$ 除以质量作概率，则对每个固定 $0<\xi<1$，
$$
                     \mathbb P\{J_*\ge(1-\xi)b\}\longrightarrow1.
$$
在 $x=1$ 下这里已无对数增长条件。尤其若能将 (6) 的余项证为 $O(R^{1-\eta'})$，$\eta'>0$，就能排除整个 $x=1$ 分支。当前 (5) 给单路坏切口的时间节省；在 $d,l\asymp D$ 时，[先前的上界](../beyond/thin.md#共同续接质量和负导数必须同时落在窄区间)仍容许 $W$ 达到 $D^{-12/7+o(1)}$ 的量级（让门槛的对数系数和 $\rho$ 依次取任意小常数），两路的联合费用尚未估够。也未由此控制其它增长分支或否定四点 Wick。
