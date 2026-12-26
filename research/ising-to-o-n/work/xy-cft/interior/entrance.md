# 首入前的避让使硬壳增长指数严格下降

**原格条件推导，待复核。** 假设[非零全格距磁极限 W](../normalization.md)、[标准柱曲率界 H](../../os/vector/twist.md)。采用[半盒纪录 (3)、(4)](../screening/half.md#假定单根比较有无界损失)与[随机首入面](../screening/face.md)的记号。若正场环检验 U 失效，$A=A(s)\to\infty$ 为单根纪录，原图在 $Q_{12s}$ 完整，$x$ 在其外，场 $h$ 支于 $Q_s$，
$$
       m=m_h(x)>0,\qquad
       \sum_{i\in Q_{10s}} G(x,i)\le 4 v_s m/A,\qquad
       v_s=s^3 a_s .
$$
$G$ 是原图零场复点积。用真实 $x$ 到场路，读至首次进入 $Q_t$ 的点 $u$，不读该次停留，$7s/2\le t\le4s$。以 $d\alpha_h$ 表不含余程的前缀权，$p'$ 为余振幅，$M=m_h^{p'}(u)$。给定 $t$ 的前缀律是 $M\,d\alpha_h/m$。

## 结论

令 $r=\lfloor\eta s\rfloor$，$\eta$ 为充分小的固定正数。用 $M_l=m^{p'}_{u+\partial Q_l}(u)$ 表只硬钉这一座壳的磁化，$F_l$ 为 $Q_l(u)$ 的均匀概率。固定整数 $b\ge2$，用 $G^{[l]}$ 表撤场并将 $p'$ 图自由切到 $Q_{b l}(u)$ 的复点积，读数带实际振幅。存在固定 $\kappa>0$，可令
$$
                     \beta=2-\Delta-\kappa>0 .
$$
对于每个预定的 $t$，可在任意接近一的概率上使所有 $1\le l\le r$ 同时满足
$$
   \boxed{\qquad
       \frac{G^{[l]}(u,F_l)}{a_l M}\le \frac{C}{A}(s/l)^\beta ,
             \qquad
                1\le \frac{M_l}{M}\le C(s/l)^\beta .
         \qquad}                                                     \tag{1}
$$
常数 $C$ 可依赖所容许的例外概率及 $b$。入口层均匀随机时，(1) 可和[局部覆盖、初始软响应与窗口损伤 (1)–(3)](../screening/face.md#一个同时成立的结论)在同一正概率事件上实现。第一式里自由切口的距离要与 $l$ 同阶。第二式中的硬壳本就分隔内外，故直接改进[壳增长 (1)](../screening/growth.md#首入面上各级硬壳响应的同一份上界)的指数。

## 自由切口和受限的真实路

对每份前缀、$i\in Q_l(u)$，有固定大整数 $D$ 使
$$
          G^{[l]}(u,i)
             \le 2\Pi^{p'}_{ui}\{\text{整路留在 }Q_{D l}(u)\}.       \tag{2}
$$
$\Pi^{p'}$ 是未切图的零场普通复桥。为证，按[删圈保护 (1)、(3)](../fractal/protect.md)在 $Q_{D l}(u)$ 外给常值时间剂量 $v$，保护 $Q_{b l}(u)$。取 $D/b$ 充分大，保护概率至少 $1/2$，即使原来的 $p'$ 已有孔。保护成功后，删圈图中的两点由 Ginibre 至少为 $G^{[l]}(u,i)$，因再切断外部正好给出这座自由盒。故右边的受限质量先以整路剂量折扣代替时已有 (2)。令 $v\to\infty$，利用每次停留几乎处处严格正即得。这一步避开了直接比较一条留盒步列在切断前后的权重。

固定 $t$，先考虑 $l\le c_0 s$，$c_0$ 依赖 $D$ 充分小。由[首次进入重拼 (6)](../erasure/entrance.md#首次进入时重拼)，$d\alpha_h\le d\alpha_0$。将 (2) 的桥接到这一撤场前缀。前缀在到达 $u$ 以前全在 $Q_t$ 外，后段留在 $Q_{Dl}(u)$，整条新路不进 $Q_{t-Dl-1}$，且 $\big||i|_\infty-t\big|\le l$。对每个给定的 $i$，首次进入的切口唯一，即使 $i$ 在前缀上出现过。将整路反向，得到
$$
  \int G^{[l]}(u,F_l)\,d\alpha_h
        \le \frac{C}{l^3}
              \sum_{\big||i|_\infty-t\big|\le l}
                \Pi_{ix}\{\text{未进 }Q_{t-Dl-1}\}.
                                                                    \tag{3}
$$
右侧是原图零场桥，未给终端位置附加任何权。反向保留整路支撑。

## 从终点向内的一串小盒

用 $O(l)$ 张边长 $n=\lfloor c_1s\rfloor$ 的坐标正方格块覆盖 (3) 中的求和层。确实每个整数半径有六张面，每张面只需固定多块。先取 $c_1$ 固定充分小，使每块的[面窗前缀](window.md)所需完整邻域都在 $Q_{10s}$ 中，并使 $x$ 在外。取 $c_0\ll c_1/D$。

在每块上用[首达前时间 (1)](return.md#结论)的第二式，尺度为 $n$。对每枚起点 $i$ 和每一档半径 $R\ge C_0 l$，按三坐标各自向原点移 $\lfloor3R/4\rfloor$，零坐标任选一侧。以所得点为心取半径 $\lfloor R/16\rfloor$ 的格盒。这个盒相对 $i$ 位于 $Q_R\setminus Q_{\lfloor R/2\rfloor}$，可取固定小的体积比例。对 $C_0$ 充分大，$C_0 l\le R\le n$，盒内各点的最大模至多
$$
           \max\{ |i|_\infty-R/2, R\}\le t-Dl-1
$$
当 $\big||i|_\infty-t\big|\le l$。这些盒在读桥前给定，包括棱、角附近的起点。故 (3) 的避让蕴含在所选各档中首达前的时间为零。把时间阈值送到零，对每张格块 $P$，
$$
 \sum_{\substack{i\in P\\\big||i|_\infty-t\big|\le l}}
             \Pi_{ix}\{\text{未进 }Q_{t-Dl-1}\}
       \le C(l/s)^\sigma \sum_{i\in P} G(x,i)
       \le C(l/s)^\sigma s^{-1}\sum_{i\in Q_{10s}}G(x,i).          \tag{4}
$$
这里 $\sigma>0$ 固定。最后一步由[面窗到体窗 (2)](../arm/plane.md#保留好点的面窗与体窗)，以 $P$ 作底取同边长完整立方块。选 $c_1$ 充分小，全块行损失小，由全格六面截断可让每一点都属于该文的好集。对于 $l\ge c_0 s$，所需 $(l/s)^\sigma$ 已可由常数支付，直接对重拼所得的全部质量使用同一面积上界即可。

将 (4) 代回 (3)，用纪录和正规变化，有
$$
  \frac1m\int \frac{G^{[l]}(u,F_l)}{a_l}\,d\alpha_h
     \le \frac{C}{A}\frac{v_s}{s l^2 a_l}(l/s)^\sigma
     \le \frac{C'}{A}(s/l)^{2-\Delta-3\kappa}                      \tag{5}
$$
其中取 $0<4\kappa<\min(\sigma,2-\Delta)$。因此在真实前缀律下，用 Markov 及二进求和，可令 (1) 第一式以 $2-\Delta-2\kappa$ 替 $\beta$ 同时成立，例外概率任意小。由非负求和、Ginibre 对切口的单调性和相邻尺度换算即可补齐中间整数，二进列表可在末端加上 $r$。

## 同一前缀上逐级改切口

固定 $3-2\gamma<d<2$，$\chi=1+2\gamma-d>0$。选小的 $\theta>0$、$\epsilon>0$，满足 $3\theta<\kappa$、$\epsilon<\chi\theta$。按[局部覆盖的末式](../screening/face.md#贴面和局部的覆盖数)，去掉任意小的例外概率后，
$$
    N_a(S\cap Q_l(y))\le C_2(s/l)^\epsilon(l/a)^d
          \qquad(1\le a\le l\le r,\ y\in\mathbb Z^3).
$$
$S$ 为 $Q_{8r}(u)$ 内前缀动过的点。该末式的证明先在整个原环带计整路，因而也适用预定的 $t$。

令 $N=\lceil N_0(s/l)^\theta\rceil$，$N_0$ 为充分大的固定整数。在 $l\ge N$ 时，令 $a=\lfloor l/N\rfloor$。在**半径 $b l$ 的切图**上应用[有孔壳 (2)](../report/cut.md#从根到硬外沿的真实路径)及其坏中心估计。好中心 $z$ 的 $Q_{32a}(z)$ 完整，$u$ 位于 $Q_{12a}(z)$ 外。由[纪录 (3)](../screening/half.md#假定单根比较有无界损失)和 $A(a)\le A$，钉正 $Q_a(z)$ 的响应至多为
$$
            \frac{A}{v_a}\sum_{i\in Q_{10a}(z)}G^{[l]}(u,i).
$$
这些十倍盒均在 $Q_l(u)$ 中且重叠数有界。坏中心数至多 $C C_2(s/l)^\epsilon N^d$。保留所有根处的真实振幅，利用 $a_a\gtrsim a_l$ 得
$$
     M_l\le C N^3 A\, G^{[l]}(u,F_l)/a_l
          + C C_2(s/l)^\epsilon N^{-\chi} M_{\lfloor l/8\rfloor}.
                                                                    \tag{6}
$$
这里 $M_l$ 和 $M_{\lfloor l/8\rfloor}$ 均不受切口影响，所以下一级可重新缩小切口。若 $l<N$，因首次入口处尚未读停留，$G^{[l]}(u,u)=1$，$M_l\le1$ 已由 (6) 首项上盖。

以 (5) 后选出的逐级上界代入 (6)，首项至多 $C_{N_0} M(s/l)^\beta$。取 $N_0\ge16$ 充分大，使 $C C_2 N_0^{-\chi}16^\beta<1/2$，由小半径起归纳即得 (1) 第二式。下界只用加硬壳和分隔。

作为应用，在[重设硬壳](../aperture/charge.md#反复换壳)中，未切图的软响应继续只按原来的面积上界估计。那里每张固定比例清单先取定，故软响应的 $1/A$ 已够支付全部误差。最后一步才对 $M_{R_n}/M$ 用 (1)，给出 U 失效的必要条件
$$
           P_j(K)\le C_{j,\nu} K^{2-\Delta-\kappa-\nu}
               \qquad(0<\nu<\lambda_{j+1},\ K\ge64).
$$
这里未证明全格 $P_j$ 违反这一条件，亦未在未切图的软响应上得到同样的指数改进。
