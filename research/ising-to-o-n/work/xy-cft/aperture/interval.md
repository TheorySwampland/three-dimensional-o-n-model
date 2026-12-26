# 从两头的首次入口得到任意区间的二荷增长

**原格条件推导，待复核。** 三维最近邻铁磁 XY，磁化率端点 $\beta_\chi$，零场全格自由态。写
$$
 X_R=\sum_{x\in Q_R}G(0,x),\quad g_R=G(0,Re_1),\qquad
 b_R^2=C(2\cdot0-2Re_1),\quad Y_R=\sum_{x\in Q_R}C(2\cdot0-2x),
 \quad W_R=R^3 b_R^2,\quad \Gamma_R=R^3 b_R .
$$
假设

* $X_t/X_R\lesssim(t/R)^{1+\eta}$ 于 $1\le t\le R$，$\eta>0$。
* 按盒方差归一的磁场没有高斯弱聚点。
* 对某个固定大整数 $L_0$，[零场普通桥命中常数](../wire/hard.md)有 $\sup_t\Lambda_{L_0}(t)<\infty$。即在任意有限原格删弱图中，只要 $Q_{L_0t}(z)$ 完整，$u,v$ 在其外，普通桥 $\mu_{uv}$ 满足
$$
           \mu_{uv}\{\text{命中 }Q_t(z)\}
              \lesssim \Gamma_t^{-1}
                           \int T_{Q_{10t}(z)}\,d\mu_{uv}.            \tag{1}
$$
  这里 $T$ 是实际停留时间，桥的总质量为当前图的复点积二点。

则存在 $\gamma>0$ 使
$$
  \boxed{\qquad Y_R\asymp W_R,\qquad
            W_t/W_R\lesssim (t/R)^\gamma
                            \quad(1\le t\le R).\qquad}              \tag{2}
$$
在首项假设加强为超三半增长时，前两项已由[两弱端的命中](product.md)推出 (1)。这里单列 (1) 是为了保留超一次的门槛。推导使用[根标记移位](../endpoint/chronology.md)和[反向配偶](../virial/couple.md)。把一小团相遇改成时间标记时，只保留两条桥各自的两份外段。重拼两条新的中段后，原交点可以全部消失。

## 先得到所有尺度的单向比较

可先取二进半径，由[普通增长历史](../pole/history.md)有
$$
  g_R\asymp X_R/R^3,\qquad b_t/b_R\lesssim(R/t)^\rho,\qquad
   d_R/d_t\lesssim(t/R)^\alpha,\qquad d_R=b_R/g_R ,
$$
其中 $3-\eta<\rho<3$，$\alpha>0$，$\eta$ 可先缩小到 $(0,1/4)$。任意固定倍率上 $g,b$ 均可比。特别前两项的包络与实际值可比。

各充分大半径的同盒四阶亏损一致为正。事实上在 $Q_R$ 内选两座距离 $\asymp R$ 的半径 $\delta R$ 小窗，在一座取两正腿、另一座取两负腿。[裂腿上界 (3)](../pole/history.md)给这类四点至多 $C\delta^\alpha g_R^2$，对应普通配对积至少 $c g_R^2$。取小的固定 $\delta$，在两窗中求和，再用所有其余标号组合的 Wick 亏损非负即可。由此及[内交点取法 (2)](../endpoint/cost.md#半径序列)，对
$$
       f=\mathbf1_{Q_R}/(R^3\sqrt{g_R}),\qquad
       P=\mu_{ff}\otimes\mu_{ff}
$$
有固定 $c_*,C_*,d>0$，使两条独立桥 $A,B$ 的交点集 $\mathcal I$ 满足
$$
 P(E_R)\ge d,\qquad
 E_R=\{\varnothing\ne\mathcal I\subset Q_{C_*R},
       \ \mathcal I\text{ 的每个点距全部四端都至少 }c_*R\}.           \tag{3}
$$
这里及下文先在充分大自由盒上作，采用相应热力学下极限或上极限。也可在每个固定 $R$ 先取充分大的自由盒，使有限多项估计达到所需精度，再作对角选取。

固定一座 $Q_t(z)$，$t\le c_0 R$，$c_0$ 足够小。将端窗限制在距 $z$ 至少 $c_* R/2$ 的部分，不再归一。在 (3) 的几何范围，用[分离三点上界](../../large-charge/onefar.md)及一访切口，
$$
     \int T_i\,d\mu_{ff}\lesssim b_R\quad(i\in Q_{10t}(z)),\qquad
          \mu_{ff}\{\text{命中 }Q_t(z)\}\lesssim b_R/b_t .          \tag{4}
$$
后式用 (1)。用网格间距 $t$ 的这些盒覆盖 $Q_{C_*R}$，按两桥独立性，在 $E_R$ 下含有交点的盒数积分至多为
$$
                    C(R/t)^3(b_R/b_t)^2=CW_R/W_t .                 \tag{5}
$$
由 (3) 和固定倍率比较得 $W_t\lesssim W_R$ 于所有 $t\le R$。尤其 $W_R\gtrsim1$。

至此，[联合纪录 (1)](../virial/slope.md#两项同时的单向比较)的所有输入对每个充分大二进指标可用。两包络比值的增量下界就是 $d_R/d_t$ 的幂降，末端下界由刚证的单向比较给出。可以取全部充分大指标作为相应论证中的 $\mathcal E,\mathcal D$，不受原先选列间隙的影响。特别[普通核的双边比较 (2)](../axis/marked.md#纪录上普通二点的双边比较)适用。

## 长区间上的标记迟返

若 (2) 中的相对幂不成立，就有 $r_n\le R_n$，$R_n/r_n\to\infty$，在整个 $[r_n,R_n]$ 内
$$
                 W_t\asymp W_{R_n} .                               \tag{6}
$$
确实若有一个固定二进倍率使每处右端值至少为左端两倍，则迭代及有界倍率比较已给正幂。反之取倍率趋于无穷而总增长不到两倍的区间，用单向比较即可。下文写 $R=R_n$，先固定任一小倍率 $a>0$，$t=\lfloor aR\rfloor$，再送 $n\to\infty$。于是 (6) 的常数对这些 $a$ 一致。

在与端窗保持宏观间隙的有界宏观格胞 $V$ 内，对一条桥以实际时间 $v$ 取标记，位置为 $x_v$，
$$
       \mathscr M(F)=\Gamma_R^{-1}
           \int\!\int_{\{x_v\in V\}} F\,dv\,d\mu_{ff}.
$$
所需格胞及其固定小比例加厚可取有限多个，各自对端窗作相应限制。对每个充分小固定的 $h>0$，从标记向前后分别首达距 $x_v$ 为 $\lceil hR\rceil$ 的位置后，两段余程合计的时间表记为 $T^{\rm out}_{v,h}$。有
$$
  \limsup_n\mathscr M\left[
     T^{\rm out}_{v,h}(x_v+Q_{4t})/\Gamma_t\right]\lesssim_h a^\beta
                                                                \tag{7}
$$
对某个固定 $\beta>0$。用[内部标记迟返 (1)](../axis/marked.md)，该处指数加权的历史最大值至多 $C\sqrt{W_R}$，由 $W_l\lesssim W_R$ 及 $W_R\gtrsim1$。该文两枚端权各要除以 $\sqrt{g_R}$，故在上述单位只多付 $C\sqrt{W_R/W_t}$，由 (6) 可去。其半径下限由先固定 $a$ 保证。

还需要两个推论。以 $S_v^\pm$ 表在两个方向上到各自首达前的时间，则
$$
   \lim_{\epsilon\downarrow0}\limsup_n
       \mathscr M\{\min(S_v^+,S_v^-)<\epsilon\Gamma_R\}=0 .          \tag{8}
$$
把 $V$ 分成边长 $t$ 的格块。块内全程时间小于 $c\Gamma_t$ 的标记质量由 (4) 至多
$$
           C\,\Gamma_R^{-1}(R/t)^3 (b_R/b_t)c\Gamma_t=Cc .
$$
其余各格块按在其中的累计时间，舍去最前和最后的 $\zeta$ 比例，所舍标记质量至多 $C\zeta$。留下的标记在前后两方向都有至少 $c\zeta\Gamma_t$ 的同格时间。由 (7) 舍去迟返时间超过一半的标记，费用上极限至多 $C_h a^\beta/(c\zeta)$。先取小的 $c,\zeta$，再固定足够小的 $a$。此时 $\Gamma_t/\Gamma_R$ 有依赖 $a$ 的正下界，得 (8)。

由此用[从单侧时间到迟返命中 (2)](../endpoint/clock.md#用余下时间测已经到达过的小邻域)，
$$
   \lim_{\delta\downarrow0}\limsup_n\mathscr M
       \{\text{任一方向首达 }hR\text{ 后还访问 }
                            x_v+Q_{\lfloor\delta R\rfloor}\}=0.    \tag{9}
$$
所用的全程时间矩和停后小集界均为[体窗的停后小集 (4)](../axis/marked.md)，历史时间单位由单向比较与 $\Gamma_R$ 同阶。特别 (9) 只须一次步列到访，不要求该次停留达到任何下限。

## 保留外段再换中段

由 (5)、(6)，在 $E_R$ 下 $\mathcal I/R$ 中相互分隔大于 $a$ 的点的最大个数，其积分对每个固定 $a>0$ 的上极限有同一常数上界。确实取格宽小于 $aR/4$。故可取紧集律的子列，使极限集几乎处处有限。按[隔开不同位置的相遇 (1)](../endpoint/chronology.md#隔开不同位置的相遇)，有固定 $\sigma\in(0,c_*/100)$ 及 $d_0>0$，使每个固定 $0<\delta<\sigma$ 都有
$$
  \liminf_n P\{E_R,\quad
       \forall i,j\in\mathcal I,\quad |i-j|<\delta R
                                   \text{ 或 }|i-j|>8\sigma R\}
                       \ge4d_0 .                                  \tag{10}
$$

给定 $0<\lambda<\sigma/100$，下文依次选 $\delta\ll\lambda$、$a\ll\delta/L_0$，令 $t=\lfloor aR\rfloor$。对 (5) 的每一座格盒 $Q_t(z)$，要求四个端点距 $z$ 均至少 $c_*R/2$，至多 $2C_*R$，必要时放大一次 $C_*$。两条桥各从两头读到首次进入
$$
                         D_z=Q_{(L_0+1)t}(z).
$$
首入点的本次停留不读。只处理两桥均命中 $Q_t(z)$ 的情形，正向首入和反向首入之间各有一段普通桥，允许离开 $D_z$ 再返回。对四个前缀保留如下条件 $\mathcal A_z$，包括端距限制。在两条桥的已读位置之间，全部共同点 $i$ 都满足
$$
                   |i-z|\le 2\delta R\quad\text{或}\quad
                   |i-z|>7\sigma R .
$$
于是 (10) 去掉交点计数的重数后给
$$
 \liminf_n\sum_z P\{\mathcal A_z,\ A,B\text{ 均命中 }Q_t(z)\}
                                                           \ge4d_0,
$$
因为任一交点所属的格盒都合格。

在每个固定的 $z$ 先保留这四份前缀。按[两个首次入口的重拼 (7)–(8)](../wire/hard.md#读到两个首次入口再拼成一条普通桥)，在各自的余图上两段未读桥按原权独立，$Q_{L_0t}(z)$ 内仍完整。对两段中间桥分别应用 (1)，将命中改为 $Q_{10t}(z)$ 内一次时间标记的积分。对两份前缀接回去，有
$$
 \liminf_n\frac1{\Gamma_t^2}
  \sum_z\int\!\!\int\!\!\int
    \mathbf1_{\{\mathcal A_z,\ x_v,y_u\in Q_{10t}(z)\}}
                                   \,dv\,du\,dP\ \ge c_1>0 .       \tag{11}
$$
可令 $L_0>20$。两枚标记分别在本桥的两次入口之间，记为 $x=x_v,y=y_u$。对给定整桥及 $z$，四份前缀和两段中间桥都能由各自首次、末次入盒唯一恢复。这一步不在新路径上要求保留 (10) 或任何实际相遇。

## 交点只许在两个内段或远处

以 $x$ 为共同中心。由两枚标记分别向两侧读，两桥在首达 $\partial Q_{\lfloor\lambda R\rfloor}(x)$ 前的部分记作 $A_{\rm in},B_{\rm in}$，其余为 $A_{\rm out},B_{\rm out}$。记 $A_{\rm mid}$ 为第一桥在两向首达 $\partial Q_{\lfloor\sigma R\rfloor}(x)$ 前的部分，令
$$
       \mathcal J=(A_{\rm out}\cap B_{\rm in})
                             \cup(A_{\rm mid}\cap B_{\rm out}).
$$
在 (11) 下，一条桥的标记事件若在 $\mathscr M$ 下的质量为 $e$，在该式的计费至多为
$$
              C e\,\Gamma_R t^3 b_R/\Gamma_t^2
                        =C e W_R/W_t\lesssim e .                   \tag{12}
$$
这里用 $|x-y|\le20t$、格盒的有界重叠、另一桥的 (4)，以及固定多座宏观格胞放宽端窗限制。只在各固定倍率先送 $n\to\infty$ 后用最后的统一常数。

* 先用 (9) 取 $h=\lambda/3$，令 $\delta$ 足够小。除去 (12) 下任意小的质量，两桥在各自标记的任一方向走到 $hR$ 后都不会再回到距本标记 $6\delta R$ 的范围。于是 $A_{\rm out},B_{\rm out}$ 都不能再碰 $Q_{3\delta R}(z)$。
* 固定这一 $\delta$，再用 (9) 取 $h=\delta/2$，令 $a$ 足够小。若某一段换过的中间桥走出 $Q_{\delta R}(z)$，从该桥标记朝此位置前进，就会在到达距离 $\delta R/2$ 后再访问一个首入点，距标记至多 $(L_0+12)t$。故也只舍去任意小的质量。

留存者若出现两桥交点，至少一头属于换过的中间桥时，交点距 $z$ 至多 $\delta R$。否则按 $\mathcal A_z$，交点要么距 $z$ 至多 $2\delta R$，要么超过 $7\sigma R$。近处各次访问均不在两条外段上，远处访问均不在 $A_{\rm mid}$ 或 $B_{\rm in}$ 上。因此 $\mathcal J=\varnothing$。舍去 $z$ 的计数，仍由有界重叠，(11) 给出
$$
 \liminf_n\frac1{\Gamma_t^2}\int\!\!\int\!\!\int
     \mathbf1_{\{D(x),\ |x-y|\le20t,\ \mathcal J=\varnothing\}}
                            \,dv\,du\,dP\ge c_2>0 .                 \tag{13}
$$
$D(x)$ 是 $|x|\le2C_*R$ 且四端距 $x$ 在 $[c_* R/3,3C_*R]$。这里 $c_2$ 不依赖 $\lambda$，对每个充分小的 $\lambda$ 都可先定 $\delta$ 再取任意充分小的固定 $a$。

## 反向平方的矛盾

使用[反向项的估计](../endpoint/power.md#反向项不容许这一团)。给定 $\varepsilon>0$，在 $h=\sigma/2$ 上由 (8) 取 $\tau_*>0$，再由[最高占据 (4)](../axis/marked.md#体窗的停后小集)取 $\theta>0$。除 $\mathscr M$ 下质量上极限至多 $\varepsilon$ 的标记外，第一桥两侧在首次走到 $\sigma R/2$ 前各有至少 $4\tau_*\Gamma_R$ 时间，且该区域内任一半径 $2\theta R$ 小盒中的总时间至多 $\tau_*\Gamma_R$。在标记测度的使用由该处全程高矩经 Cauchy 得到。于是 $\lambda$ 充分小时，两侧都能在首达 $\lambda R$ 后、首达 $\sigma R$ 前选出距中心至少 $\theta R$ 的时间，且两处互距至少 $\theta R$，符合[反向配偶 (1)](../virial/couple.md)。实际筛选可只看两段中段中是否有这些时间，不对外部续段加限制。

由[两份前缀的两个平方 (2)](../virial/palm.md#两个平方)，$\mathcal J$ 空时两份真实运动的相对振幅费用为一。因此[反向配偶 (2)](../virial/couple.md#结论)给每对合格标记位置的端窗积分至多
$$
                  C b_R^2\lambda^{\epsilon_0}
                           \theta^{-C_0}(1+1/\tau_*) .
$$
两文只用开头所列的联合纪录。$|x-y|\le20t$ 保证 $y$ 也在最内盒的半径一半以内。位置对有 $O(R^3t^3)$ 个，除以 $\Gamma_t^2$ 后再用 (6)。例外费用用 (12)。所以 (13) 左边至多
$$
                  C\varepsilon+
                      C\lambda^{\epsilon_0}\theta^{-C_0}(1+1/\tau_*).
$$
先取小的 $\varepsilon$，再按上面次序取 $\tau_*,\theta$ 和小的 $\lambda$，最后取 $\delta,a$，矛盾。故相对正幂成立。由[二荷位置比较](../../switch/visit/macro.md)，$Y_R$ 至少为 $cW_R$，按二进壳求和及该幂又至多为 $CW_R$，证得 (2)。

## 只给普通盒和

综合上面各步，以下两项等价。

* 对某个 $\delta>0$ 有 $X_t/X_R\lesssim(t/R)^{3/2+\delta}$ 于所有 $1\le t\le R$。
* 对某个 $\gamma>0$ 有 $Y_t/Y_R\lesssim(t/R)^\gamma$ 于所有 $1\le t\le R$。

事实上第二项由[两方向的纪录传递 (4)](../winding/record.md)推出第一项。若只有第一项，仍可由[尺度放大 (7)](../recurrent/chain.md#去掉全部接触)排除高斯弱聚点。如[任意半径判据的末步](../endpoint/uniform.md#从不变概率到所有半径)，否则同盒四阶亏损 $D_R$ 可沿历史最小值趋零。每个有限半径的 $D_R>0$，而所引放大界将给任意固定小 $a>0$ 有 $1\le\limsup D_{\lfloor aR\rfloor}/D_R\lesssim a^{2\delta}$，矛盾。故[双弱端命中 (2)](product.md)可用，得到本页 (1)，于是本页 (2) 给第二项。在这两个等价条件下，[齐次场的自然尺度](history.md)和[标准柱曲率界](../column/history.md#只检验真二荷磁化率)也都成立。

用[大响应窗的势上界与分类 (1)](../screening/potential.md)还可再加一项等价条件，即普通盒和有全尺度超一次增长，且按盒方差归一的磁场没有高斯弱聚点。该条件由上述第一项及亏损放大推得，反向由该文给本页 (1)，遂得 (2)。
