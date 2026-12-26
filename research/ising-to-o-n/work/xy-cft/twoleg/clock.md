# 首次磁矩损失以前的所有入口

**条件定理，研究推导待复核。** 三维最近邻临界自由 XY，$\beta_\chi$。假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率上界 H](../../os/vector/twist.md)。则有
$$
 \boxed{\qquad
    \sup_s M_1(s)<\infty,\qquad
    \mathrm U,\qquad
    \sup_s\Lambda_L(s)<\infty .
 \qquad}                                                            \tag{1}
$$
$M_1$ 是[单根的硬端比较](../screening/single.md#单根条件)，U 是[自由环的固定剂量正场检验](../winding/replace.md)，$\Lambda_L$ 是[两枚普通弱端的命中常数](../wire/hard.md)。$L$ 取等价判据中的充分大固定整数。下面证明第一项，后两项由[单根等价判据 (3)](../screening/single.md#单根条件)得到。这里没有从 W 推出 H。

给同一条到场路选许多首入层。每次从这层改接到同一宏观磁窗，一条普通桥可能为许多次改接付费。为控制这个重数，每次只计这条桥后段在一座随前缀选择的小窗上造成的磁矩损失。用**同一份有场磁矩**给普通桥设一个停止时刻。停前的损失逐窗小，停后把所有早先的窗看作已知的一维阵列，用双副本开迹的一访、二访同时上盖。在相反的方向，每座新窗都在当时的完整区域内，用定向数 Gram 不等式和双窗损失下界。

## 单根纪录与共同时钟

记 $Q_r(z)=z+[-r,r]^3$，$Q_r=Q_r(0)$，$g_r=a_r^2=G_\infty(0,r e_1)$ 为全格点积。写 $q=2\Delta$，有 $1<q<3/2$，$a_r$ 正规变化指数为 $-\Delta$，见[三半端点](../endpoint/coincidence.md)。$G$ 为当前有限图无场点积，$C_h$ 为非负纵场 $h$ 下的复荷矩。$p$ 表当前振幅，$G^p,C_h^p$ 计入实际振幅，键及场也随之改变。初始振幅可吸收到参数中，以后在初图上从一开始扣平方振幅。概率窗用作腿时各自独立平均。

若第一项失效，用[单根纪录 (3)、(4)](../screening/half.md#假定单根比较有无界损失)。存在 $s\to\infty$、$A=A(s)=\max_{l\le s} A(l)\to\infty$，有限原格删弱图在 $Q_{12s}$ 完整，$x$ 在其外，$h\ge0$ 是 $Q_s$ 内的有限场。令 $m=m_h(x)>0$，则
$$
      m_{Q_{6s}}(x)\le C m,\qquad
      \sum_{i\in Q_{10s}}G(x,i)\le C s^3 a_s m/A .                 \tag{2}
$$
$m_B$ 只把 $B$ 全钉正。在**任意**这类图中，若 $Q_{12l}(z)$ 完整且 $u$ 在其外，$l\le s$，则
$$
             m_{Q_l(z)}(u)\le A\, G(u,F_{10l,z})/a_l              \tag{3}
$$
其中 $F_{r,z}$ 是 $Q_r(z)$ 上均匀概率。此处及下文根上原有的非负读数因子可以乘在两侧。

取 $F$ 为厚带 $D=Q_{5s}\setminus Q_{3s}$ 上的均匀概率。记
$$
    X=G(x,F)\le C m a_s/A,\qquad
             \mathcal L(p)= C_h(F-F)-C_h^p(F-F).
$$
这份量在原图上取值零，随振幅削弱连续不减。记 $\mu$ 为 $x$ 到全部 $h$ 的真实横路，质量为 $m$。在这条路上按绝对时间逐次扣减平方振幅，末表为 $p_{\rm end}$。有
$$
           \int\mathcal L(p_{\rm end})\,d\mu
                        \le C a_s X\le C m g_s/A .                \tag{4}
$$
确实[带号配偶损失 (4)](../aperture/charge.md#前缀上所有固定比例的磁矩)只用有限图的实际配偶。对 $F-F$，右边的两项各为 $G(x,F)m_h(F)$，且 $m_h(i)\le C a_s$ 于 $D$，由[全正一臂](../crown.md)及与场的间隙。

取充分大的整数 $K$，再送纪录 $s\to\infty$。令 $t=\lfloor s/K\rfloor$。下文只用宽度介于 $c_*t K^{-\theta}$ 与 $t$ 之间的小窗，其中 $c_*>0$ 与小的 $\theta>0$ 在取 $K$ 前固定。窗是 $U=F_{l,z}$，中心距 $\partial Q_b$ 至多 $2t$，$7s/2\le b\le4s$。定一个足够小的数 $\eta_K>0$，只依赖 $K$ 和这些固定参数。若 $\mathcal L(p)\le\eta_K g_s$，则对所有这些窗同时有
$$
 \begin{split}
     0\le G(U,U)-G^p(U,U)&\le C g_s,\\
   |\{i\in Q_l(z):G^p(i,F)<c g_s\}|&\le K^{-2}|Q_l(z)| .
 \end{split}                                                       \tag{5}
$$
常数 $c,C$ 不依赖 $K$。为证，先注意对 $i,j\in D$ 有
$$
 0\le G(i,j)-G^p(i,j)
     \le C_h(i-j)-C_h^p(i-j)+C_0 g_s .
$$
在初图用 Ginibre，在余图用[中性矩的场损失 (3)](../../large-charge/cavitymoment.md#从撤场图回到零场)，即 $C_h^p(i-j)\le G^p(i,j)+m_h^p(i)m_h^p(j)$，再用 $m_h^p\le m_h$。有场差逐项非负。取
$$
       B_K=C K^{3(1+\theta)}\ge\sup_U |D|/|Q_l(z)|.
$$
故第一行可用 $C_0+B_K^2\eta_K$ 作常数。

对第二行，取固定小 $\rho>0$，$Q_{\lfloor\rho s\rfloor}(i)\subset D$ 对所有候选点成立。初图在该盒两点间有 $G(i,j)\ge c_1 g_{\lfloor\rho s\rfloor}$，由[完整盒的下界 (1)](../winding/quorum.md)，$c_1$ 独立于足够小的 $\rho$。取 $\rho$ 足够小，使其下界超过 $(C_0+1)g_s$。只在这座邻盒上求和，得
$$
       G^p(i,F)\ge c_2 g_s
          -\sum_j F(j)\big[C_h(i-j)-C_h^p(i-j)\big]
$$
其中 $c_2>0$ 固定。末项对 $i$ 在任何 $U$ 上的平均至多 $B_K\eta_K g_s$。可取 $B_K^2\eta_K\le1$ 且 $B_K\eta_K\le c_2 K^{-2}/2$。这就证明 (5)。

## 在一个入口旁选一座完整小窗

对每个整数 $b\in[7s/2,4s]$，从 $x$ 读至首次到达 $\partial Q_b$ 的点 $u$，不读这次停留。写 $p$ 为前缀余振幅，$M=m_h^p(u)$。前缀不含余段的权分别为 $d\alpha_h$ 与 $d\alpha_0$，后一种撤去全部场。按[首次入口的重拼](../erasure/entrance.md#首次进入时重拼)，
$$
       d\alpha_h\le d\alpha_0,\qquad
       \int M\,d\alpha_h=m,\qquad
       \int G^p(u,F)\,d\alpha_0\le X .                             \tag{6}
$$
最后一式是整条 $x$ 到 $F$ 普通桥上确有该次首入的部分。终点也可在该层以外，重拼过后仍能从步列读出唯一的首入时刻。$M>0$ 在到场路的前缀律 $M\,d\alpha_h$ 下几乎处处成立。

取[小接线](../smoothing/pin.md)的一个固定 $1/2<\gamma\le\Delta$，再取
$$
  3-2\gamma<d<2,\qquad \chi=1+2\gamma-d>0,\qquad
  0<\theta<1,\qquad
        \xi=\Delta-\gamma+(3+\Delta)\theta<1/3.                    \tag{7}
$$
可以这样选，因为 $\Delta<3/4$。下面的入选条件只看该次前缀。

* $\mathcal L(p)<\eta_K g_s$，且 $G^p(u,F)\le C_1 M a_s/A$。
* 以 $S$ 表已读支撑，$M_l=m^p_{\partial Q_l(u)}(u)$。对所有 $1\le a\le l\le c_0s$，
  $$
        N_a(S\cap Q_l(u))\le C_1(s/l)^\epsilon(l/a)^d,\qquad
        M_l\le C_1(s/l)^4 M .
                                                                    \tag{8}
  $$
  $N_a$ 是半径 $a$ 的格盒覆盖数。固定 $\epsilon<\theta\chi/2$，$c_0$ 充分小。

在 $b$ 均匀、前缀按 $M\,d\alpha_h/m$ 取样时，两项可同时以至少 $c>0$ 的概率成立。确实 (8) 用[贴面和局部覆盖 (1)](../screening/face.md#贴面和局部的覆盖数)及[同一份根的壳响应 (1)](../screening/growth.md)，只须保留该处的正概率。它们的常数在 $K$ 前选定。由 (2)、(6) 可增大 $C_1$ 使首项的第二个限制损失任意小的概率。首项的第一个限制由 (4) 及路径上的单调性，损失至多 $C/(\eta_K A)$，对固定 $K$ 趋零。这里不要求一条路的每次首入同时合格。

对每次合格首入，在 $Q_t(u)$ 内可依前缀选定一座 $U=F_{l,z}$，有
$$
 \begin{gathered}
    c_* t K^{-\theta}\le l\le t,\qquad
     \text{$U$ 的充分大固定倍邻域在余图仍完整},\\
     \boxed{\qquad
          G^p(u,U)\ge c\,M a_l K^{\gamma-3\theta}/A .
     \qquad}                                                       \tag{9}
 \end{gathered}
$$
完整倍数在取 $K$ 前确定，足供下节所有使用。先由[硬端串联 (1)](../../lee/series.md#串联与分片)把 $h$ 换成共同自由点，经过 $u+\partial Q_t$ 传到距 $u$ 固定倍 $s$ 以远，得
$$
                         M\le C K^{-\gamma} M_t .
$$
第二段可在 $u+\partial Q_{\lfloor s/4\rfloor}$ 再串联，补满环带，内外小接线给出所需的幂。

令 $l_i=\lfloor t/8^i\rfloor$，$N_i=\lceil K^\theta 8^{i\theta}\rceil$，$r_i=\lfloor l_i/N_i\rfloor$。以下只做固定 $n$ 步，取 $n\theta\chi/2>5$。用[有孔壳的原路式 (2)](../report/cut.md#从根到硬外沿的真实路径)，把好中心的硬响应按 (3) 换成小窗。得到
$$
  M_{l_i}\le
      C N_i^3 A\max_{z\ \mathrm{好}}G^p(u,F_{10r_i,z})/a_{r_i}
        + C(K 8^i)^{-\theta\chi/2} M_{l_{i+1}} .                   \tag{10}
$$
空集的最大值取零。中心距 $u$ 在 $[l_i/4,3l_i/4]$，格距 $r_i$。好中心要求 $Q_{B r_i}(z)$ 不碰 $S$，$B$ 足够大且固定。$K$ 大时所有这些放大盒仍在 $Q_{l_i}(u)$ 内。中心总数至多 $C N_i^3$，坏中心至多 $C_B(s/l_i)^\epsilon N_i^d$，每个坏中心的系数至多 $C N_i^{-1-2\gamma}$，给出 (10)。

迭代后末项至多 $C_n K^{4-n\theta\chi/2} M$，用了 (8)。它小于 $M_t/2$。每一主项中 $N_i^3\le C_n K^{3\theta}$，$a_{r_i}\asymp a_{10r_i}$。因此至少一个好中心的窗满足 (9)。这些宽度还满足 $l\le C_*t K^{-\theta}$，其中 $c_*,C_*$ 仅依赖固定参数。取确定次序选第一座符合者。

## 每次改接到同一磁窗

在合格前缀留下的图上，撤场，写
$$
      a=G^p(u,U),\quad b_0=G^p(u,F),\quad
                 B=C_0^p(2U-u-F).
$$
这里 $2U$ 表两枚独立取样的标签。以 $i,j$ 表 $U$ 中的均匀样本，$E_{i,j}$ 只对这两枚标签平均。则
$$
           \boxed{\quad
           \frac B{g_l}\ \ge
              c\,\frac{(a g_s/g_l)^3}{b_0^2} .
           \quad}                                                   \tag{11}
$$

确实由完整窗的[单点下界 (2)](../amplitude/point.md#三维窗)，$G^p(u,i)\ge c a$ 在整座 $U$ 成立。取完整倍数足够大即可保证该文全部行合格，见[双窗到真二荷的条件](../wire/pair.md#两枚端点可在窗内或取场点)。又由 (5)，$G^p(i,F)\ge c g_s$ 在至少一半点成立。对 $F$ 的每个样本 $y$ 用[定向数 Gram 公式 (1)](../pole/gram.md#有限图内积)的一枚标签版，取 $e=N_{u-y}$、$v_i=N_{u+y-2i}$，第二向量对 $i$ 平均。对 $y$ 也可用直和平均各个内积。给 $e,v_i$ 同乘 $u,y$ 处读数振幅乘积的平方根，$i,j$ 的振幅均为一。于是
$$
 \begin{aligned}
    c (a g_s)^2
     &\le \big(E_i G^p(u,i)G^p(i,F)\big)^2\\
     &\le b_0 E_{i,j}\big[G^p(i,j) C_0^p(i+j-u-F)\big] .
 \end{aligned}                                                     \tag{12}
$$
即使标签重合也按原标号计入。左边为正，所以 $b_0>0$。

对每个 $i$，普通行和及平方行和分别给
$$
        G^p(i,F)\le C g_s,\qquad E_j G^p(i,j)^2\le C g_l^2 ,
$$
因为 $2q<3$，可补满全格。用复 Wick，
$$
    C_0^p(i+j-u-F)\le C g_s\big[G^p(u,i)+G^p(u,j)\big].
$$
故 (12) 末项中平均的上界为
$$
    \sqrt{B}\sqrt{ E_{i,j}\big[G^p(i,j)^2 C_0^p(i+j-u-F)\big]}
                    \le C g_l\sqrt{B a g_s}.
$$
代回即证 (11)。这里需要平方行和；不要求近对的磁矩由其全窗平均逐点控制。

记 $\nu_{uF}^p$ 为这份余图的零场普通桥，质量为 $b_0$，用 $p'$ 表桥走完后的振幅。由[双窗与一访 (1)](../wire/pair.md#结论)及[双窗与损失 (1)](../wire/loss.md#结论)，
$$
  \int\frac{G^p(U,U)-G^{p'}(U,U)}{g_l}\,d\nu^p_{uF}
        \ge c\,B/g_l
        \ge c'\, K^{-3\xi}\,M a_s/A .                              \tag{13}
$$
只在这里使用 $U$ 周围的大固定倍完整邻域。两份引理逐个终点适用，随后再对 $F$ 平均。最后一步用 (11)、$b_0\le C_1 M a_s/A$ 及 (9)，因为
$$
       a g_s/g_l\ge c \,K^{\gamma-3\theta}\frac{a_s}{a_l}
                              \frac{M a_s}{A}
                    \ge c' K^{-\xi} M a_s/A .
$$
只有先固定 $K$ 再送 $s$，才在最后一步按固定倍率的正规变化使用 $a_s/a_l\gtrsim K^{-(1+\theta)\Delta}$，比较常数不依赖 $K$。

## 停止以前选出的整列窗只付一份损失

将整数 $b$ 按除以 $20t$ 的余数分组。由合格事件的联合概率下界，至少有一组 $\mathcal I$ 满足
$$
       \sum_{b\in\mathcal I}
               \int_{\mathrm{合格}} M\,d\alpha_h\ge cK m .
$$
组中至多 $C K$ 个半径，每两个相隔至少 $20t$。现在改读初图的**零场**普通桥 $\nu_{xF}$。每次确有首入且当时前缀合格时，按 (9) 选一座窗 $U_b$，半径记作 $r_b$，前缀余振幅为 $p_b$。设整桥末表为 $p_{\rm fin}$。只对选出的窗作和，令
$$
         Z=\sum_b\frac{G^{p_b}(U_b,U_b)
                               -G^{p_{\rm fin}}(U_b,U_b)}{g_{r_b}} .
$$
这些和在普通桥上定义，是否合格仍用同一 $h$ 和同一函数 $\mathcal L$ 检查。由 (6) 中的前缀比较及 (13)，
$$
            \int Z\,d\nu_{xF}\ge c K^{1-3\xi} m a_s/A .            \tag{14}
$$
具体地，每项先对首入以后的后段用 $\nu_{uF}^{p_b}$ 积分，外面的 $d\alpha_0$ 至少为 $d\alpha_h$。进入以前尚未使用任何终点因子，因而所有层用的是同一整桥。

下证相反方向有
$$
                    \boxed{\qquad \int Z\,d\nu_{xF}\le C X .\qquad} \tag{15}
$$
在该普通桥上，第一次 $\mathcal L(p)=\eta_K g_s$ 时停下；始终未到则读到终点。用 $p_*$ 表停止时余振幅。**全部选窗在此时都已知**，因为以后不再合格。由 (5) 及 $g_s/g_{r_b}\le C K^{-q}$，停前的部分逐路至多 $C K^{1-q}\le C$。若停在终点即无后项。

否则在停止时给定前缀，当前位置为 $w$，后段按 $\nu^{p_*}_{wF}$ 除以 $G^{p_*}(w,F)$ 取样。说明停在一次停留内部也成立。按[绝对时间密度 (3)](../../os/vector/suffix.md#时间密度)，给定已走的步及所有已结束停留后，从本次停留开始到首次达到门槛所需的时间已确定。若这次停留足够长，把它减去已用部分，积分变量的 Jacobian 为一。配分比在 $p_*$ 处分成两段，恰给上述条件律。恰好结束时到门槛的事件可忽略，因给定这次访问以前的资料后，各有限后续步列上的停留积分都对 Lebesgue 量绝对连续。与读至终点的情形分开时只问能否先到门槛，不在后段上保留额外条件。

略去 $p_*$ 的上标，当前图的核暂写为 $G_*$。在各窗内只留下
$$
                       E_b=\{i\in U_b:G_*(i,F)\ge c g_s\},
                       \qquad E=\bigcup_b E_b .
$$
这里用 $U_b$ 兼表支撑。任一端点不在 $E_b$ 的部分在 $Z$ 的停后损失中至多再给 $C K^{-1}$。确实各窗均至多删去 $K^{-2}$ 比例，对每一删去点的另一端平均用 $C g_{r_b}$ 作上界，见 (5) 和普通行和。

对留下的点，在任意刚才的余图中有
$$
 \int [G_*(i,j)-G^{p_{\rm fin}}(i,j)]\,d\nu^{p_*}_{wF}
   \le \tfrac12 C_0^{p_*}(i+j-w-F)
   \le C g_s\,[G_*(w,i)+G_*(w,j)] .                                \tag{16}
$$
第一步是[任意图的删路二点 (3)](../wire/anchor.md#弱端只出现一次)，第二步用复 Wick。这里**不再要求小窗完整**。

令 $r_*=\lfloor c_* t K^{-\theta}\rfloor$。各 $r_b\asymp r_*$，比较常数与 $K$ 无关。由于各中心和自己的首入位置相距不超过 $t$，首入位置按最大模相隔至少 $20t$，有
$$
              \sup_{i\in E}\sum_{j\in E}G_*(i,j)
                      \le C r_*^3 g_{r_*} .                        \tag{17}
$$
同窗用通常行和，其余窗按与当前层相隔的层数 $n$ 付 $C r_*^3 g_{r_*}n^{-q'}$，任取 $1<q'<q$，用全格上界和正规变化。故沿一维层列可和。

使用[双副本开迹 (1)](../../switch/background.md#定理)，取零背景，从 $w$ 至 $F$，以 $\mathcal M$ 表其测度，质量为 $G_*(w,F)$。这一步只估二点的和，没有把该开迹视为先前的普通桥。对实际振幅 $p_*$，把振幅吸进键强，再将起点和终点的读数因子乘在测度外，对各 $F$ 终点加权求和。给每个访问过的 $i\in E$ 计一次 $p_{*,i}^2$，总和记作 $N$。一访、二访分别给
$$
 \begin{aligned}
  \int N\,d\mathcal M
       &=\sum_{i\in E}G_*(w,i)G_*(i,F)
                          \ge c g_s \sum_{i\in E}G_*(w,i),\\
  \int N^2\,d\mathcal M
       &\le 4\sum_{i,j\in E}G_*(w,i)G_*(i,j)G_*(j,F)\\
       &\le C r_*^3 g_{r_*}\,g_s\sum_{i\in E}G_*(w,i).
 \end{aligned}
$$
对角项也由同一式上盖，因 $G_*(i,i)=p_{*,i}^2$。用了 (17) 和 $G_*(j,F)\le C g_s$。因此由 Cauchy，
$$
            \frac{g_s}{r_*^3g_{r_*}}\sum_{i\in E}G_*(w,i)
                               \le C G_*(w,F) .                    \tag{18}
$$
对 (16) 在各 $E_b$ 上按原窗权平均后除以 $g_{r_b}$ 再求和，至多为 (18) 左侧的固定倍数。除以后段的质量即得**同一份前缀**下的常数上界。零质量前缀无须计入。合并停前、删去点与停后部分，得到 (15)。

## 收支及依赖

由 (2)、(14)、(15)，$K^{1-3\xi}\le C$。常数独立于充分大的固定 $K$，而 (7) 中 $1-3\xi>0$，故矛盾，得到 (1)。

本证明的各层使用顺序如下。

* 先固定 W、H 给出的指数、完整倍数、覆盖参数和 (7) 的小幂，继而固定 (10) 的有限迭代次数 $n$。在选足够大的 $K$ 后定 $\eta_K$，最后在同一列纪录上令 $s$ 充分大。停前监视仅用 (4) 的损失趋零，不要求固定倍率磁矩收敛的速率。
* 在每一个合格首入的完整窗上，(11) 用平方行和，(13) 用 W 下任意两弱端的双窗比较与损失。两次改接到 $F$ 之间没有假设独立或同时发生。收回重数时只对停前选出的整列窗用 (17)。此处需要一荷二点幂严格超过一，前面的平方行和则需要它严格小于三半。
* H 通过一臂和小接线、首入记录的局部覆盖与硬壳增长、有孔壳比较以及单根等价判据使用。无需给同号高阶团另加联合主幂、对数间隙或正场质量下界。
