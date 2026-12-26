# 两个硬端间按时间取标后的双侧首达下尾

**条件推导，待复核。** 三维临界自由 XY，假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。下文只用真格点普通场和两荷估计，不假设标准柱曲率有界。以[一枚普通端的首达](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md)和[普通桥的平面版本](ordinary.md)为输入，将[两枚场端的中间尺度](../../../ising-to-o-n/work/xy-cft/pressure/micro.md)提高到整个弱磁化尺度。关键是[定向换端 (2)](relay.md#按同一首段测度读三个问题)保留一枚真正到达普通端的配偶要求。

## 范围和读数

取 $q=2\Delta,\ \alpha=D_2-q>0$，$g_s=a_s^2$ 为零场全格复二点的轴值，$b_s$ 为二荷轴值的平方根，$d_s=b_s/g_s$，$\Lambda_j=j^k b_j$。采用以下两种几何。

* **内区。** 全格普通边，非负纵场 $h$ 仅支在 $Q_N$ 外，先取有限支撑。$P$ 为体格或一张坐标格面，分别取 $k=3,2$。$W=W_{\lfloor N/8\rfloor}$，$s\le N/1000$。使用的格块和同尺度的固定倍邻域均在 $Q_{\lfloor N/100\rfloor}$ 内。也可取全格增场产生的硬钉极限。
* **平板。** 取[无限平行硬端](../../../ising-to-o-n/work/xy-cft/pressure/plate.md)的中面 $P$，$k=2$。$W$ 为中面实际纵磁化，$s$ 不超过到端面的距离，$h$ 为两端在板内产生的场。

均选 $c_0 a_s\le W\le\epsilon_0 a_s$，$c_0>0$ 固定，$\epsilon_0$ 充分小。可在所给范围内取满足上侧的最大 $s$，下侧用[正边界下界](../../../ising-to-o-n/work/xy-cft/amplitude/natural.md#齐次场和正边界)及[中面自然半径](../../../ising-to-o-n/work/xy-cft/pressure/plate.md#中间点与中间方块)。对真实有序场路 $\mu_{hh,h}$，取其位置落在 $P$ 中的实际时间切口 $v$。以 $S_\pm(v)$ 为从该切口起分别向前和向后到距离 $s$ 的**首次到达以前**所用的 $P$ 上时间。距离总在三维最大范数中读取。切口当次停留按方向取各自剩余份额，出口当次停留不计。

给定 $P$ 中一枚边长 $s$ 的格块 $E$，则有固定 $C,c>0$ 使
$$
 \boxed{\quad
       \int\!\!\int_{\{x_v\in E\}}
          \mathbf1_{\{\min(S_+(v),S_-(v))\le t\Lambda_s\}}
                     \,dv\,d\mu_{hh,h}
              \le C t^c W^2d_s |E|
                          \qquad(0<t\le1).
 \quad}                                                             \tag{1}
$$
只取两个指定场标签之间的真实贯穿时，上界原样成立。首达距离可换成任意固定正比例的 $s$，在最初选择下面的 $D$ 时缩小比例即可。全部常数与 $s$ 及端强无关。

## 一枚普通端的首达半径可缩小一个小幂

把 $E$ 覆盖为固定数目的边长至多 $D/10$ 的子块，其中 $D$ 为 $s$ 的充分小固定比例，子块仍记为 $E$。可令每块边长与 $D$ 可比。在 $P$ 中取普通点 $a$，到该块的距离在 $D$ 至 $2D$ 之间。先设 $1/\Lambda_s\le t\le t_0$，$t_0$ 固定充分小。置
$$
      r=\lfloor D t^\beta\rfloor,\qquad l=\lfloor c_1 r\rfloor,
$$
其中 $c_1$ 固定充分小，$\beta>0$ 将取得足够小。因为 $\Lambda_s\le s^k$，大 $s$ 时 $r,l$ 可一致趋向无穷。以下 $F$ 取两首段读到半径 $l$，其中较少的 $P$ 时间至多 $t\Lambda_s$；可依赖 $x$。记 $A_{a,x}(F)$ 为[一条实际直配](relay.md#按同一首段测度读三个问题)的质量。存在 $\beta_0,\chi_0>0$ 使
$$
       \sum_{x\in E} A_{a,x}(F)
             \le C W\Lambda_D t^{\chi_0}
                   \qquad(0<\beta\le\beta_0).                      \tag{2}
$$
这里要核对首达比例的变化，不能直接将固定比例的常数用于变化的 $l/D$。

确实按[一普通端一场端的两侧首达 (1)](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#两侧下尾)的时间切口，左侧等于该路的相应积分乘数值因子。沿用该文[走远后的证明 (5)–(7)](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#从标记走远之后)，将其中母尺度取为 $D$，首达位移 $H$ 取为 $l$ 或其固定小倍。为区别于本页小半径，记该文两个内宽为 $j=\lfloor\delta D\rfloor$ 和 $j'=\lfloor\delta^L D\rfloor$，$D_2<L<D_2/(2\alpha)$。在 $\delta\ll l/D$ 时，停止以后坏点的积分只用[停时二点损失](../../../ising-to-o-n/work/xy-cft/amplitude/damage.md)，不用 $H$。好点换端后，每个 $z$ 的反读路径先到 $H/2$，再到标记点的 $2j$ 盒。于是该文相对于 $\Lambda_D\Lambda_j$ 的好点上界仍为
$$
       C_\lambda\frac{d_{j'}}{d_D}
             \left[(b_{\lfloor H/2\rfloor}/b_j)^{\lambda/2}
                           + b_D/b_j\right],\qquad 0<\lambda<1 .
$$
这里的[普通桥迟返 (2)](../../../ising-to-o-n/work/xy-cft/amplitude/first.md#首达前的时间和回头的代价)对所有首达距离一致。只有第一项可能多付一个 $(D/l)^C$。因此存在 $\chi,\epsilon_1>0$ 使迟返界改成 $C(D/l)^C\delta^\chi$，只要 $D^{-\epsilon_1}\le\delta\ll l/D$。覆盖 $E$ 的固定比例邻域始终只需固定多个块。

在[时钟证明](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#时钟的两个方向)的正向估计中取 $\delta=t^\tau$，$\tau$ 固定充分小，令 $z=\delta^{\chi/4}$。当 $t\ge1/\Lambda_s$ 时，有 $\delta\ge D^{-\epsilon_1}$ 且 $t\Lambda_s\le z\Lambda_j$，常数可用 $t_0$ 调整。再选 $\beta_0$ 充分小，保证 $\delta\ll l/D$ 且 $(D/l)^C\delta^\chi\lesssim\delta^{\chi/2}$。原来的 $z^{1-p}+(D/l)^C\delta^\chi/z$ 有固定正幂。反向用同文的时钟平移和半径 $H/5$ 的正向估计，门槛至多升为 $\sqrt t$ 的固定倍。再减小 $\beta_0$ 即可。这给出 (2)，没有另用对场路总条数的估计。

## 第二个普通端

将 $E$ 继续分为边长至多 $r/10$ 的格块。在每块旁固定一枚 $b\in P$，使它到这块的距离在 $r$ 和 $2r$ 之间。记 $V_{ab,x}(F)$ 为两个普通端各直配一枚 $x$ 腿的质量。对同一子块内全部位置使用**同一个** $b$。由[普通桥的平面首达 (1)](ordinary.md#普通桥在一张平面上计时的两侧首达)得
$$
   \sum_{x\in E} V_{ab,x}(F)
      \le C (D/r)^k g_D \Lambda_r (t\Lambda_s/\Lambda_r)^{c_2}
      \le C g_D\Lambda_D t^{c_3},                                  \tag{3}
$$
只须 $\beta_0$ 进一步充分小。各子块的端距参数允许固定倍率比较。将全部带场步列和停留时间放回撤场的全格时，端点及完整路均已恢复，故可用逐路撤场。平板时，固定板内路径及实际时间，在全格原图给两张外层纵场趋于无穷，极限正是该路径在板图中的归一权，见[平板上的撤场](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#在好点上恢复两条普通腿)。这里没有直接对任意子图增加普通边。

## 两个场端

按[两场端的换端 (2)](relay.md#按同一首段测度读三个问题)逐 $x$ 求和。第一项用 (2)，根号项用 Cauchy 和 (3)，因此
$$
 \begin{aligned}
     \frac1{|E|}\sum_{x\in E}M_x(F)
       &\lesssim W^2 d_D\, t^{\chi_0}
          + W^2 d_D\sqrt{d_D/d_r}
          +\frac{W b_D}{\sqrt{g_D}}
                           \sqrt{(d_D/d_r)t^{c_3}}\\
       &\lesssim W^2 d_s t^c .
 \end{aligned}
$$
末步用 $D\asymp s$、$W\asymp\sqrt{g_D}$，再固定任一允许的 $\beta>0$，使 $d_D/d_r\lesssim t^{\beta\alpha'}$，$0<\alpha'<\alpha$。从首次到达 $l$ 到首次到达 $s$ 只会增加计时。由两同号腿与真实两场端的时间切口恒等式即得 (1)。

当 $t\Lambda_s<1$，每次到达可计的快标记长度至多 $2t\Lambda_s$。每点到达数积分至多 $C W^2d_s$，由[单点时间与到达次数](../../../ising-to-o-n/work/xy-cft/pressure/micro.md#一点增权的费用)得到。与 $t=1/\Lambda_s$ 的上界取小，仍有固定正幂。$t\ge t_0$ 或有界 $s$ 直接用时间一次矩即可。

## 指定中面点

在无限平行硬端中，取 $k=2$，$x$ 为中面任意指定格点。把由下至上的真实贯穿按 $T_x$ 改权，在其 $x$ 处的时间区间上均匀取切口。由切向平移不变，(1) 左端的每个 $x$ 都有相同贡献。又[指定标记的一次矩](../../../ising-to-o-n/work/xy-cft/pressure/plate.md#固定标记)在真正贯穿上至少为 $c b_s\asymp W^2d_s$。故按此概率，
$$
       \boxed{\qquad
            \Pr\{\min(S_+(v),S_-(v))\le t\,s^2b_s\}
                                     \le C t^c \qquad(0<t\le1).
       \qquad}
$$
这里两侧各自要在首次走到自然半径以前取得中面占据。可将 $s$ 换成更大的首达距离直至端面，计时单位仍为 $s^2 b_s$。结论按时间选点。它不控制以贯穿条数作归一时小占据的比例，这一步对柱曲率仍有必要。
