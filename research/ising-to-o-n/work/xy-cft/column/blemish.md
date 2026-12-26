# 无界柱纪录强迫的零场小窗

**原格推导，待复核。** 三维临界自由 XY，假设[非零全格距磁极限 W](../normalization.md)。用[齐次场的尺度选择](../surplus/selection.md)及其[带场时间推论 (1)](clock.md#硬端之间的时间上界)。沿一列假想无界纪录写
$$
 T=\mathcal T_R=\max_{l\le R}\mathcal T_l,\qquad
 J=T^{1/3},\quad s=\lfloor R/J\rfloor,\quad
 t=\lfloor s J^{-\delta}\rfloor,\qquad
          0<\delta<1/(2-D_2).
$$
$1/2<\Delta<3/4$，$2\Delta<D_2<3/2$。$a_s^2,b_s^2$ 是全格一、二荷轴距 $s$ 的二点，$\Gamma_s=s^3 b_s$。因 $T\lesssim R$，$s\gtrsim J^2$ 且 $t\to\infty$。

## 结论

固定任意 $L\ge20$、$0<\eta<2\Delta-1$ 和 $0<\xi<1-\delta(2-D_2)$。沿上述纪录有有限自由原格子图上的两点 $x,y$，以及一座立方格盒 $B=Q_t(z)$。两点都在 $Q_{Lt}(z)$ 外，$Q_{100Lt}(z)$ 内所有原格边齐全。允许逐点振幅 $p_i\in[0,1]$，普通边强为 $\beta_\chi p_ip_j$，读数也乘振幅。**没有纵场**。记 $G_p$ 为这张图的零场点积，$\mu^p_{xy,0}$ 为零场普通桥，取实色单位，不按总量归一。可以同时要求
$$
 \boxed{\begin{aligned}
  H_B&=\mu^p_{xy,0}\{\gamma\cap B\ne\varnothing\}>0,\\
  \int T_{10B}\,d\mu^p_{xy,0}
          &\le C J^{-\xi}\Gamma_t H_B,\\
  |\{i\in Q_{Lt}(z):p_i<1\}|&=o(\Gamma_t) .
 \end{aligned}}                                                     \tag{1}
$$
$T_{10B}$ 是实际时间。可以把第一行命中的事件加强为命中 $B$ 后在 $10B$ 内通过至少 $8t$ 层，因端点在 $10B$ 外，路必走出去。

还有以下同时成立的多尺度条件。对每个二进 $l\le t$，在步长 $l$ 的格网上取覆盖 $Q_{Lt}(z)$ 的 $l$ 盒族 $\mathcal D_l$，例如所有与之相交的半径 $l$ 盒。对 $D\in\mathcal D_l$，记 $f_D$ 为均匀概率，
$$
          e_D(p)=\frac{G_\infty(f_D,f_D)-G_p(f_D,f_D)}{a_l^2}\ge0 .
$$
$G_\infty$ 是全格自由点积。则可取 $\omega>0$，使
$$
 \boxed{\qquad
  \sum_{l\le t,\ l\ {\rm 二进}} (t/l)^{2\Delta-\eta}
       \frac{\sum_{D\in\mathcal D_l} e_D(p)}{|\mathcal D_l|}
                                    \le C J^{-\omega}.
 \qquad}                                                           \tag{2}
$$
特别对每个 $l$，$e_D(p)\ge\epsilon$ 的盒数至多
$$
           C\epsilon^{-1}J^{-\omega}(t/l)^{3-2\Delta+\eta}.
$$
最后一个指数严格小于二。这控制有固定平均方差亏损的盒，不能换成覆盖所有削弱点的盒。

## 有许多次穿越可用

取 $n=\lfloor R/32\rfloor$，在 $Q_{4n}\setminus Q_n$ 的完整图上，内外全正，纵场 $h=u+v$。由[标准柱分片 (5)](annulus.md#一次求和给-h)，两端间真实横向路 $\mu=\mu_{uv,h}$ 的质量至少 $c T$。取步长 $t$ 格网的半径 $t$ 盒族 $\mathcal B$，覆盖半径 $[7n/4,9n/4]$ 的方环，只留与该环相交的盒。$|\mathcal B|\lesssim (R/t)^3$，$10B$ 的重叠有界。全部 $100L$ 倍盒都在距纵场至少 $cR$ 的完整区，每个 $D$ 也有半径 $cR$ 的完整邻域。置
$$
                   A=\sum_{B\in\mathcal B}\mu\{\gamma\cap B\ne\varnothing\}.
$$
每路至少触及 $cR/t$ 个不同盒。因而
$$
     A\gtrsim (R/t)J^3,\qquad
     \frac1{A\Gamma_t}\sum_{B\in\mathcal B}\int T_{10B}\,d\mu
         \lesssim \frac{R^3 b_s}{A\Gamma_t}
         \lesssim_\epsilon J^{-1}(s/t)^{2-D_2+\epsilon}
         \lesssim J^{-\xi}.                                       \tag{3}
$$
第一项上界用[硬端时间 (1)](clock.md#硬端之间的时间上界)，末步取小的 $\epsilon$。此后给每个被触及的盒一票，按 $A$ 归一；给定盒和桥仍保留两枚实际端点。

## 先标贯穿，再抽其它场路

按[两种抽路次序](../pole/unmarked.md#先抽场路)联立给定一条横向路及纵场腿间的全部场路。以 $q$ 记只扣去指定贯穿的**平方**振幅表。再抽其它场路，让 $p_i^2$ 为只扣这批其它场路、尚未扣指定贯穿时的平方振幅。全部扣完的平方振幅是 $q+p^2-1\le p^2$。这三个量按同一时间单纯形给出。给定 $B$、贯穿及 $q$，其它场路在平方振幅 $q$ 的带场图上用真空律，不受投票的再影响。

在每一处内区点 $i$，若 $q_i>0$，其它场路在这里消耗的总时间均值是该图的真实二荷
$$
                   q_i\langle\cos(2\theta_i)\rangle_{q,h}
                                  \le C q_i b_s .                  \tag{4}
$$
角均值下标 $q$ 指平方振幅，式外 $q_i$ 是读数因子。等式是[实路单点切口](../arm/pairing.md#一枚访问点)对全部开路求和，有序端点计两遍。上界先对单位角二荷用 Ginibre 恢复全部振幅，再用 (3) 中的二荷上盖。在给定其它场路的步列、积分掉真空圈和本点之外的时间后，若本点实际访问次数为 $k\ge1$，其合计时间除以 $q_i$ 的密度是 $u^{k-1}$ 乘余图配分再归一，$0<u<1$。后者的最大最小比有统一上界，由本点的有界总邻强及无场。这与[访问点的时间](../arm/path.md#一个独立探针的命中与范围)的单路计算相同，多条标号路只需把该点全部停留合并。故发生访问时均值至少 $c q_i$。$q_i=0$ 时不能再访。由 (4) 每点被其它场路触及的条件概率至多 $C b_s$，允许该点曾被指定贯穿访问。因此按投票律，
$$
      \mathbb E\frac{|\{i\in Q_{Lt}(z): p_i<1\}|}{\Gamma_t}
                      \lesssim_L b_s/b_t \le C J^{-\omega_0}
                                                                    \tag{5}
$$
对某个固定 $\omega_0>0$ 成立。

## 余图的多级方差

用 $P,M$ 表初始带场点积和同号两腿，$P^q,M^q$ 表只扣贯穿后的带场量，含实际振幅。先固定贯穿。按 Ginibre 和[先抽场路 (1)](../pole/unmarked.md#先抽场路)，逐对普通点有
$$
      \mathbb E[G_p\mid\gamma,q]\ge
          \mathbb E[G_{\sqrt{q+p^2-1}}\mid\gamma,q]
                 =2K_{\sqrt q,h}=P^q-M^q .
$$
上述开方表示振幅。$P\ge G_0^{\rm 原图}$，原图零场点积与全格值之差在 $D$ 内至多 $C a_R^2$，只丢[离开完整邻域的普通桥](../amplitude/reach.md)。$M^q\le M\lesssim a_s^2$，因内区单臂上盖。逐份得到
$$
   a_l^2 \mathbb E[e_D(p)\mid\gamma,q]
              \lesssim a_s^2+(P-P^q)(f_D,f_D).                     \tag{6}
$$
前项先保留投票限制。末项非负，可放开触及 $B$ 的要求，按[带场的同号费用 (3)](excess.md#两种实际配偶)，对 $\mu$ 的积分至多 $C M(f_D,f_D)$。对任意 $0<\alpha<D_2-2\Delta$，这又由[内区裂腿](packing.md#适用区域)至多为 $C_\alpha a_s^2(l/s)^\alpha$。

对固定 $l$ 先在每个 $B$ 的 $D$ 上平均，再对所有票取期望。$|\mathcal B|/A\lesssim (s/t)^2/J$。由 (6) 及正规变化，对任意充分小 $\epsilon>0$，
$$
 \begin{aligned}
 \mathbb E\frac{\sum_{D\in\mathcal D_l} e_D(p)}{|\mathcal D_l|}
    &\lesssim_\epsilon (l/s)^{2\Delta-\epsilon}
          +J^{-1}(s/t)^2(l/s)^{D_2-\epsilon}\\
    &\lesssim_\epsilon (l/t)^{2\Delta-\epsilon}
             \left[(t/s)^{2\Delta-\epsilon}
                         + J^{-1}(s/t)^{2-D_2+\epsilon}\right].
 \end{aligned}
$$
取 $\epsilon<\eta$ 且 $\delta(2-D_2+\epsilon)<1$，按 (2) 权重求和只付一个常数，所余为 $J$ 的负幂。

## 把指定贯穿留给零场图

交换抽路次序，先抽全部纵场路，得到 $p$。此时每个 $B,x,y,p$ 的投票边缘是原场路律乘
$$
          u_x v_y\,\mu^p_{xy,0}\{\gamma\cap B\ne\varnothing\}.
$$
正是 (1) 的命中质量以实际外端系数加权。用同样的抽路次序对 (3) 的时间积分计算，此时不要求命中。因此按票平均的
$$
             \frac{\int T_{10B}\,d\mu^p_{xy,0}}
                  {\Gamma_t\,\mu^p_{xy,0}\{\gamma\cap B\ne\varnothing\}}
$$
至多是 (3) 右端，零分母没有票。结合 (5) 和多级方差估计，用 Markov 不等式同时选一份 $B,x,y,p$ 即得 (1)、(2)，$\omega$ 可缩小。所有由这批其它场路造成的削弱点，还由真实格步列接到内外端之一。

所以若[零场命中比较](../screening/layer.md#条件和结论)在满足 (1) 末行和 (2) 的这类局部小损伤下仍有统一常数，就先有 H，再由没有损伤的分支得 U。这里没有证明这种稳定性，也不主张 U 已推出任意稀疏删点下的反向统一界。
