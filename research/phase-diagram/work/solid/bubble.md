# 角时间图的逐根平方泡图与二点对数的三次幂尾

研究推导，待复核。取三维最近邻零场 XY 的 $\beta_\chi<r<t\le\beta_c$。在全格自由真空中按 $P_t$ 抽取全部电缆角时间 $\tau$，$u_e=e^{-\tau_e/2}$，在给定时间的圆周热核图上取自由二点 $G_u$。用 $G_r$ 表示未改动的普通二点，$g_r$ 是轴值。下文允许任意预定的位移。$Q_R$ 和距离用最大范数。

## 结论

[角时间的负矩 (1)](axis.md#结论)中可取同一个高保留率独立删键子图 $H$，存在 $m>0$，对全部 $x,y$ 有
$$
       \mathbb E\left[\mathbf1_{\{x,y\in\mathcal I(H)\}}
               \left(\frac{G_r(x-y)}{G_u(x,y)}\right)^m\right]
                              \le C_{r,t}.                         \tag{1}
$$
$\mathcal I(H)$ 是唯一无穷分支。去掉该指标后，仍有
$$
 \boxed{\qquad
     P_t\left\{\log\frac{G_r(x-y)}{G_u(x,y)}>z\right\}
                             \le C_{r,t}(1+z)^{-3}
                   \qquad(z\ge0).
           \qquad}                                                 \tag{2}
$$
在任意固定不同两点，尾幂三不能再提高。特别，
$$
       \mathbb E_{P_t}[-\log G_u(x,y)]\le-\log G_r(x-y)+C_{r,t}
$$
没有随距离增长的附加误差。对于任意预定点对列 $(x_n,y_n)$，若 $R_n=|x_n-y_n|\ge2$ 且 $\sum_n(\log R_n)^{-3}<\infty$，则几乎必然
$$
      R_n^{-o(1)}G_r(x_n-y_n)
            \le G_u(x_n,y_n)
            \le R_n^{o(1)}G_t(x_n-y_n).
$$
上界由[均值等式](../xy/logline.md#全格上的条件角律)和 Markov 即得。该结论加强了[轴上给定距离列](axis.md#固定轴上的端点)。

对固定时间图，$P_t$ 几乎必然对全部根 $x$，
$$
 \boxed{\begin{aligned}
       \sum_{j\ge1}\left(\sum_{2^j\le |y-x|<2^{j+1}}
                                      G_u(x,y)^2\right)^{-1}
                                                  &<\infty ,\\
       \lim_{R\to\infty}\frac{\sum_{y\in x+Q_R}G_u(x,y)^2}
                                  {(\log R)^2}&=\infty .
 \end{aligned}}                                                    \tag{3}
$$
这是[逐根磁化率](../xy/root.md#结论)之外的平方不可和性。此项可由原有[两端分解](../xy/factor.md#结论)直接证明，然后将普通参数从分解适用的满测集移到任意更大值。无需使用新负矩。

## 从小正阶到负矩

在 $r,t$ 间选 $s$。在[角时间的负矩 (1)](axis.md#结论)中以 $s$ 替代右侧参数，取得某个 $0<m<1$ 及 $H$。由[小正阶的常数比较 (1)](moment.md#结论)，
$$
                    \mathbb E_{P_s}G_u(x,y)^m
                              \ge c_{r,s,m} G_r(x-y)^m .
$$
直接代入得到 (1)。该步对 $t=\beta_c$ 也成立，因高矩比较只在 $r,s$ 之间使用。

## 六个彼此分开的起步

在每个端点 $x$ 构造六组格路。记三个坐标向量为 $e_1,e_2,e_3$，下标循环，令 $d=\pm e_i$，先从 $x$ 到 $x+d$。在此处两条支路分别取
$$
       x+d,x+2d,\ldots,x+ld
      \quad\text{和}\quad
       x+d,\ x+d+e_{i+1},\ x+2d+e_{i+1},\ldots,x+ld+e_{i+1}.
$$
六组的全部边彼此不交，每组去掉第一步后的两支也不共边。确实与 $e_i$ 平行的两条长段的横向偏移是零或 $e_{i+1}$，其它组中与 $e_i$ 平行的转弯步的横向偏移是 $\pm e_{i-1}$。

取 $z$ 足够大，$l=\lceil C_0\log z\rceil$。每一条支路的直行段都碰到 $\mathcal I(H)$，仅除去概率至多 $C e^{-c l}$ 的事件。由[填满区域的几何](axis.md#固定轴上的端点)，一条不碰无穷分支的最近邻连通线段须在同一个填满的坏键簇内，该簇大小至少 $c'l$。对已知起点用指数尾再对有限条直行段取并即可。

用 $\tau_e/2$ 作单步费用。对每组，要求第一步费用不超过 $z/32$，而且至少一条支路的总费用不超过 $z/32$。给定该组以外的全部时间，失败概率至多
$$
                         C z^{-1/2}+ C l^3 z^{-1}
                                  \le C' z^{-1/2}.
$$
事实上[单键条件尾](../xy/quenched.md#先验条件尾与增大图)给每支的失败概率至多 $C l^{3/2} z^{-1/2}$，两支边集不交，可依次条件化。对六组再用相同做法，同时失败概率至多 $C z^{-3}$。这里对时间作估计时不条件于 $H$，故可直接使用原条件尾。

对 $x,y$ 各取一次，选 $C_0$ 使 $e^{-cl}\le z^{-3}$。除去概率至多 $C z^{-3}$ 的事件，各有 $x',y'\in\mathcal I(H)$，各自离原端至多 $l+1$，并有
$$
                   G_u(x,x')\ge e^{-z/16},
                   \qquad G_u(y,y')\ge e^{-z/16}.
$$
这用的是单键点积 $u_e$ 和[热核的三角乘积](../xy/quenched.md#补齐所有方向)。由普通图的三角乘积，$G_r(x'-y')\ge e^{-C_r(l+1)} G_r(x-y)$。对所有候选点对用 (1)，除去至多 $C_r (1+l)^6 e^{-mz/2}$ 的概率，都有 $G_u(x',y')\ge e^{-z/2}G_r(x'-y')$。合并得到 (2)。

反过来固定 $x\ne y$，若 $x$ 的全部六条邻键时间都超过 $v$，则 $G_u(x,y)\le C e^{-v/2}$，由[单点角条件密度](../xy/quenched.md#补齐所有方向)。该事件的概率至少为 $c_t v^{-3}$，用[单边先验尾的等价式](../xy/quenched.md)及[条件密度下界 (5)](../xy/clockpower.md#一步读出)逐个条件化。取 $v=2z+2|\log G_r(x-y)|+C'$ 得到固定点对的大 $z$ 下界。

## 逐根泡图

在 $r,t$ 之间取任一[两端分解 (1)](../xy/factor.md#结论)适用的 $s$。先在 $P_s$ 中工作，记 $L_z$ 为该文的单臂密度。写 $R=2^j$，$S_j=\{y:R\le |y-x|<2R\}$。有
$$
        \frac1{|S_j|}\sum_{y\in S_j}
             \left|\frac{G_u(x,y)}{G_s(x-y)}-L_x L_y\right|^2
                    \longrightarrow0\qquad P_s\text{ 几乎必然}.
$$
事实上按该分解左边的期望沿 $j$ 可和。$L_y$ 是平移协变的，时间律遍历，$0<L_x<\infty$ 几乎必然且 $\mathbb E L_x^2<\infty$。对 $L_y^2$ 应用遍历定理并对两个盒取差，得到
$$
       \lim_{j\to\infty}\frac{1}{|S_j|}\sum_{y\in S_j}
                     \left(\frac{G_u(x,y)}{G_s(x-y)}\right)^2
                          =L_x^2\,\mathbb E_{P_s} L_0^2>0 .          \tag{4}
$$
因 $G_s(x-y)\ge g_s(8R)$，由[全格倒数和 (1)](../../../ising-to-o-n/work/infrared/inverse.md#结论)即得 (3) 第一行。对任意尾段用 Cauchy，倒数和可以任意小，遂得第二行。该事件在时间坐标 $u$ 上递增，故由[时间表的随机序](../xy/quenched.md#先验条件尾与增大图)传到 $P_t$。最后对可数个 $x$ 同取满概率。
