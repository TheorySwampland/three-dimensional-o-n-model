# 原表角图中两枚任意弱端命中后的真损失

研究推导，待复核。取[三、四分量减量带 (A)](../passage/scale.md)的好参数，采用[三分量的移用范围](../loading/ratio.md)。用相对幂
$$
 (R/r)^{1+\delta}\lesssim g_r/g_R,\qquad
 (R/r)^\delta g_r/g_R\lesssim b_r/b_R\lesssim (R/r)^{3/2-\delta},
 \qquad d_r=b_r/g_r,\quad M_r=r^3b_r .
$$
取原表 $\lambda_q$，$G,C$ 表当前零场角图的点积和复词，均带实际半径。允许从原表在完整盒外降半径、删弱角键及删点。$r$ 为二进数，$J=Q_r$、$Q=Q_{10r}$，$f$ 为 $Q$ 的均匀概率。取充分大固定数 $A$，当前图在 $Q_{Ar}$ 完整。$X,Y$ 是在此盒外的任意两枚弱端，可重合。$\nu_{XY}$ 是质量 $G(X,Y)$ 的普通实际桥，$p$ 是读整条桥的余表，$G^p$ 在余表上读。以 $\mathcal P(E)$ 表命中 $E$。

## 结论

在一张好表上有
$$
   \boxed{\quad
     \nu_{XY}(\mathcal P(J))
       \le \frac{C_\varepsilon}{g_r}
                \int_{\mathcal P(Q)}[G(f,f)-G^p(f,f)]\,d\nu_{XY}
                         +\varepsilon\nu_{XY}(\mathcal P(Q_{Ar})) .
          \quad}                                                    \tag{1}
$$
$A$ 可先固定，再取任意固定 $\varepsilon>0$。对任一多项式区域和任一给定例外幂，同时在所有相应平移及上述删弱图成立。可以把 $r$ 换成整数，对相邻二进尺度略放大 $Q,A$。

与[固定半径的局部损失 (3)](../../../ising-to-o-n/work/xy-cft/twoleg/annulus.md#零场中保留放大盒命中)相比，本页只对**选出的一批标记点**同时下估一次时间、上估二次时间。允许这批点读两枚弱端及其全部外部删弱。不要求时钟比值在任意稀集上的一致高阶估计。

## 先停一次

首次入 $Q_{Ar}$ 时切开，余图仍在 $Q_{(A-2)r}$ 内完整。以下 $X,Y$ 换为切口及另一端，取余图为当前图。写
$$
        H=G(X,Y),\quad
      \alpha=G(X,V),\quad \beta'=G(Y,V),\quad g=g_r,\quad b=b_r,
$$
$V$ 为 $Q_{3r}$ 的均匀概率。由[任意弱端的命中 (1)](harbor.md)和[反平均 (3)](link.md#两个任意弱端)，
$$
      \nu_{XY}(\mathcal P(J))\le C\alpha\beta'/g,\qquad
                                 \alpha\beta'\lesssim H g .         \tag{2}
$$
若左侧不超过 $\varepsilon H$，按前缀重拼即为 (1) 末项。以下只论 $H>0$ 及
$$
               \varepsilon H g/C\le\alpha\beta'\le C H g .
$$

## 同一批标记点

选一座边长为小固定比例 $r$ 的格盒 $B_0\subset J$。在 $V$ 内距它 $\asymp r$ 处取远窗 $W$，它的边长也为 $r$ 的固定比例。取 $u=2^{-n}r\ll r$，$n$ 稍后固定。把 $B_0$ 分成与它相似、按 $u$ 定标的格盒。每座再分为边长 $\theta u$ 的小格 $U$，$\theta$ 充分小，允许为取整调整固定倍率。以下数值常数不读 $n$。

每档 $v=r,u$，对刚才的 $v$ 盒取[局部二荷](collapse.md#核心行与局部二荷)的辅助窗 $S_v$，由两座距该盒及彼此均 $\asymp v$、边长 $\asymp v$ 的格胞合成。用包含较大固定邻域的自由图读
$$
                 p_i(v)=C_{\rm free}(2i-S_v-S_v)/(b_v g_v).
$$
给定任意小固定 $\eta>0$，只要完整倍数取得足够大，取小 $c_\eta>0$，各盒中 $p_i(v)<c_\eta$ 的比例都至多 $\eta$。这里的倍数可按整个 $v$ 盒选，不需读 $\theta,n$。说明这一点。在全图中只计取两普通端分别落在两座互离格胞的项。按[有二荷的端因子 (1)](fork.md)与[真三点下盖](azimuth.md)，该项的无量纲读数在每点至少为
$$
               c J_i\,(\operatorname{av}_{S_1}L)
                        (\operatorname{av}_{S_2}L)
$$
减表一阶的负幂误差。三个因子的低尾都一致消失，用它们的小阶负矩与 Jensen。降到自由图的损失按标记位置平均可任意小，由[保留一条有标记的普通链](margin.md#整表平均的保留路)，如[局部二荷](collapse.md#核心行与局部二荷)所用。故先在表平均得低尾。再取一条在 $c_\eta,2c_\eta$ 间由零上升到一的折线，其空间均值的任意高阶偏差由 $c_\eta^{-1}\operatorname{av}p_i(v)$ 的控制，按[关联表的切线比较](port.md#大部分行的固定比较)。这里可以始终只用跨两个格胞的部分，其平均偏差由[自由图的积分](margin.md#给定真表的上界)给负幂。于是得到所需的任意幂好概率。


下面取 $0<\kappa<\delta/2$。对 $r^{1/4}\le d\le 2r$ 的每个二进档，按边长 $d$ 分盒，给各盒选一座相距 $[10d,20d]$、边长 $d$ 的窗 $W_{i,d}$，对同盒 $i$ 取同一窗。能在 $B_0$ 选出集合 $S$，并使每一非空 $S\cap U$ 在 $U$ 内密度至少固定常数，满足
$$
 \begin{gathered}
       |S|\gtrsim r^3,\qquad p_i(r),p_i(u)\gtrsim 1,\quad l_i\asymp1,
               \qquad G(X,i)\asymp\alpha,\quad G(Y,i)\asymp\beta',\\
    G(i,W)\gtrsim g,\qquad G(i,W_{i,d})\gtrsim g_d,\qquad
                    G(i,j)\gtrsim g_d\quad(d\le |i-j|_\infty<2d),\\
    C(2i-X-W)\lesssim b\alpha,\qquad
    C(2i-X-W_{i,d})\lesssim b_d\alpha(r/d)^\kappa .
                                                                    \tag{3}
 \end{gathered}
$$
最后一行也取 $Y,\beta'$ 版本，全部 $i,j$ 均限于 $S$。同时令它们是[核心行](collapse.md#核心行与局部二荷)在 $r,u$ 所需几何下的核心点。

给出选择细节。

* 先固定 $\eta$ 小。$l_i$ 是[普通端单位](carrier.md#用同一个局部普通端单位)，相差固定倍乃至各 $d$ 所需的 $l_i$ 可同时限在固定正紧区间，只损任意小固定比例。确实先在 $r$ 用 $L_i$ 的低尾和切线比较，再对每档的 $l_i(d)-l_i(r)$ 用同一比较，表一阶为 $O(d^{-c})$，两者在 $d$ 盒中平均后的偏差均为负幂。后者按该处 (4) 的端窗边缘费用，两个边缘即使在 $r$ 尺度上也都有最大原子 $O(d^{-3})$。剔除各档的多项式稀疏点仍只损负幂。$G(X,i),G(Y,i)$ 的下盖用[核心弱端的反平均](sprout.md#由乘积给一访下界)，上盖按定义用 Markov。$G(i,W)$ 和 $G(i,W_{i,d})$ 用相应尺度的好对及 $l$ 的窗均值。要得每一对 $G(i,j)$ 的下盖，在 $W_{i,d}$ 留下同时与 $i,j$ 为好对、$l$ 有固定上下盖的核心点。它们占正比例，带权行和为 $O(g_d)$，故对目标 $j$、起点 $i$ 用[零背景反平均值](collapse.md#核心行与局部二荷)即可。完整倍数按最大辅助邻域预留。
* 由[单弱端的时钟 (1)](mass.md)，每座 $d$ 盒 $D$ 有
$$
      \sum_{i\in D} C(2i-X-W_{i,d})
                    \lesssim b_d\sum_{j\in D^+} G(X,j).
$$
$D^+$ 是固定扩盒，先将标记、终点均放大到该盒按一访读。扩盒重叠有界，$\sum_{Q_{C r}}G(X,j)\lesssim r^3\alpha$ 用[弱响应](port.md#结论)。故按 $(d/r)^\kappa$ 分配删点比例，用总量 Markov 可得末行。$W$ 用 $r$ 档的同一论证。
* 所有门槛选到只共损小固定比例，$r$ 档与 $u$ 档的局部二荷门槛也在其中。最后才选 $\theta$，删去密度小于 $1/4$ 的 $U$ 中全部剩余点。所需的各固定几何的稀疏坏行可在此之前去掉，$u/r,\theta$ 先固定再放大格距。$A$ 只须读上述固定完整倍数，细划时的普通下盖可用更近的自由小盒，见[核心好对](collapse.md#核心行与局部二荷)。特别 $A$ 不读 $\varepsilon$。

## 正密度部分的一访

记 $H_i=C(2i-X-Y)$、$S_i=C(2i-Y-W)$，由[三点的交换](sprout.md#固定比例的三类上盖)及 (2)–(3)，在 $S$ 上
$$
       H_i G(i,W)
        \le G(i,Y) C(2i-X-W)+G(i,X)S_i,\qquad H_i\lesssim b H.
                                                                    \tag{4}
$$
用 $T_E$ 表在 $E$ 的实际绝对时间，有
$$
              \int T_S\,d\nu_{XY}\gtrsim\varepsilon^2 M_r H .
                                                                    \tag{5}
$$
按[正密度一访 (3)–(4)](harbor.md#不要求第二枚外端正常)，其中的 $q'_i$ 改为 $\mathbf1_S$ 限在一座边长 $\theta r$ 的正密度小格上。该证明只须 $p_i(r)\gtrsim1$ 在留下的点上，$A_i=G(Y,[i])$ 的上盖也只须在这些点上。最后一步 Gram 中右侧的 $H_i$ 仍可只在 $S$ 求和。由此得 (5)。

在每一非空 $D=S\cap U$ 上，同一个[一访合并 (4)](harbor.md#不要求第二枚外端正常)及该处的公共好伙伴给
$$
 \begin{aligned}
   \sum_{i\in D} C(i+D-X-Y)&\lesssim d_u^{-1}\sum_{i\in D}H_i,\\
   \sum_{i\in D} C(i+D-Y-W)&\lesssim d_u^{-1}\sum_{i\in D}S_i .
                                                                    \tag{6}
 \end{aligned}
$$
词中的 $D$ 表该集合的均匀概率。此处 $A_i$ 以上下可比的 $\beta'$ 计，合并要求其在附近辅助窗的核心点上有同阶下盖。直接由 $r$ 档的反平均下盖及 $l_i(r),l_i(u)$ 在去掉多项式稀疏点后可比得到。确实其空间平均差为负幂，再截去低于 $r^{-\zeta}$ 的部分即可。故 $\theta$ 只按固定的比较常数选，不随 $n$ 改变。特别 (6) 的常数不读 $n$。


## 二次时间只需两处二荷

有一致上界
$$
                          \int T_S^2\,d\nu_{XY}\lesssim M_r^2 H .    \tag{7}
$$
对距离小于 $2r^{1/4}$ 的点对，直接用 $T_j\le1$ 及 (4)，至多 $C r^{3/4}M_r H$。以下按 $d\le |i-j|_\infty<2d$ 分档。由[交替切口 (2)](../../../ising-to-o-n/work/non-gaussianity/branch/cumulant.md#带符号的格点恒等式)，
$$
         4\int T_iT_j\,d\nu_{XY}
             \le C(2i-Y-2j+X)+C(2i-X-2j+Y).
$$
右侧还允许两标记都留在真空。取第一项，另一项交换两端。同[异号二荷的两根辅助腿](../distant/nearest.md#两个带辅助腿的双荷)的有限交换，写 $H_i(a,b)=C(2i-a-b)$，有
$$
 \begin{aligned}
  C(2i-Y-2j+X)G(i,j)
    &\le H_i(j,Y)H_j(i,X)\\
    &\quad+[G(i,j)H+G(i,Y)G(j,X)]\,C(2i-2j),\\
 H_i(j,Y)G(i,W_{i,d})
    &\le H_i(j,W_{i,d})G(i,Y)+G(i,j)H_i(W_{i,d},Y).
 \end{aligned}                                                      \tag{8}
$$
每式各个位置的半径重数平衡。第二行的交换对 $j,X$ 也用一次。

对 $i,j$ 在相邻或相距常数倍 $d$ 的两座 $d$ 盒各自按体积平均，仍限制到前述距离段。下列量各有一致的二次平均上界，
$$
           \frac{C(2i-2j)}{b_d^2},\qquad
           \frac{G(i,j)}{g_d},\qquad
           \frac{H_i(j,W_{i,d})}{b_d g_d}.
$$
先将各词补全到原表全图，取边长 $c d$ 的更细小盒放大分离积分域，末项用 Jensen。应用[多份有场角词 (4)](shale.md)于充分小场 $h=r^{-B}$，$B$ 固定充分大。此时 $s(h)\ge 100r$，按[有场分离上盖 (2)](spar.md)用 $d$ 档的单位即可。原表上的无场上盖由[两种表的单调性](../passage/field.md)和逐表 Ginibre 得到，若读全图先在有限角图上补场，再耗尽即可。无须对该删弱图或其决定的集合施加另一次表浓缩。

因此 (8) 右侧的第一项在这对盒中至多 $C b_d^2\alpha\beta'(r/d)^{2\kappa}$，用 Cauchy。再除以 (3) 的下盖 $G(i,j)\gtrsim g_d$，用 $\alpha\beta'\lesssim H g\lesssim H g_d$，两项合计至多 $C H b_d^2(r/d)^{2\kappa}$。相应点对至多按 $C r^3 d^3$ 计，故总和至多
$$
               C H M_r^2\sum_d(d/r)^{2\delta-2\kappa}.
$$
这证明 (7)。此处真正使用了二荷幂的三半以下余量。

## 留下实际磁损失

由 (3)，每个非空的上述 $D$ 有 $G(D,W)\ge c g$。若某个 $D$ 的 $G^p(D,W)$ 小于 $c g/2$，则
$$
             \Delta=G(f,f)-G^p(f,f)\ge c_1(u/r)^3g .
$$
这是因为 $D,W$ 分别在 $Q$ 中占至少 $c(u/r)^3,c$ 的比例，所有逐对损失都非负。对其余路，在 $D$ 求和，用[一枚时间和一对余端 (9)](sprout.md#留下损失足够大的路)，
$$
 \int T_i G^p(D,W)\,d\nu_{XY}
   \lesssim \frac{S_i C(i+D-X-Y)+H_i C(i+D-Y-W)}{G(i,Y)} .
$$
故由 (3)、(4)、(6)，
$$
      \int_{\{\Delta<c_1(u/r)^3g\}} T_S\,d\nu_{XY}
          \lesssim \frac{r^3 b^2 H}{g d_u}
                         \lesssim (u/r)^\delta M_r H .
$$
至此才依 $\varepsilon$ 取 $n$，使此式不足 (5) 的一半。由 (7) 与 Cauchy，
$$
         \nu_{XY}\{\mathcal P(Q),\ \Delta\ge c_1(u/r)^3g\}
                                   \gtrsim \varepsilon^4 H .
$$
这里保留 $\mathcal P(Q)$，因为 $T_S>0$ 只在命中时发生。于是此类前缀后的全部 $H$ 可用 (1) 的损失项支付。实际前缀若在 $Q$ 外减了半径，把初始读数换回切步前只会增大损失。对两类前缀求和即证 (1)。
