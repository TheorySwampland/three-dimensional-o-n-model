# 无界柱纪录下同一张诱导图上的多层弱根

**原格条件推导，待复核。** 三维最近邻临界自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)，反设[标准柱曲率界 H](../../os/vector/twist.md#把三维环带压到一个标准柱体)失效。使用[齐次场的尺度选择](../surplus/selection.md)。这里的参数由无界纪录决定，不要求柱曲率已有固定正幂的增长。与[两组有限场的稀疏诱导环](../pruning/dilute.md)相比，入口本身是一枚弱根，可在一串尺度上同时删到体积分数很小。把弱根换成硬壳还有一个增长因子，文末给出它对结论的影响。

## 一张图与多座环

取[首入中面](../column/front.md#首入以后)的无界纪录
$$
  T=\mathcal T_R=\max_{l\le R}\mathcal T_l\longrightarrow\infty,\quad
  J=T^{1/3},\qquad s=\lfloor c_*\lfloor R/J\rfloor\rfloor .
$$
柱的横向半径 $r$ 首先按每个固定的 $R$ 取充分大，$h=u+v$ 是两端硬面传入的非负场。以真实横色路测度 $\mu_{uv,h}$ 除以其质量取样，记 $y$ 为从 $u$ 起首次到达中面的点，$p$ 为不读该次停留时的余振幅。记 $M=m_h^p(y)>0$。把 $h$ 接到一枚共同自由角 $w$，记 $G$ 为这张余图的零场增广点积，保留读数振幅。此时 $G(y,w)=M$。

任取 $0<\epsilon<\Delta$，可取充分小的固定 $\delta>0$，令
$$
 \mathcal I=\{t\in 2^{\mathbb N}:sJ^{-1/2-\delta}
                      \le t\le sJ^{-1/2+\delta}\},\qquad t_0=\min\mathcal I .
$$
所有这些半径趋于无穷，$|\mathcal I|\asymp_\delta\log J$。在概率趋一的前缀上，存在一份包含 $y,w$ 的诱导图 $P$，使
$$
 \boxed{\begin{aligned}
       G^P(y,w)&\ge(1-o(1))M,\\
       |P\cap (y+Q_{8t})|&\le C_\epsilon J^{-\Delta+\epsilon} t^3
                                           &&(t\in\mathcal I).
 \end{aligned}}                                                     \tag{1}
$$
诱导图仍用余振幅图的边强。这里概率只要求先取 $r$ 使[侧壁例外](../column/merge.md#对局部稀疏支撑的排除)趋零。所有 $o(1)$ 都可取为确定数。

写 $M_l$ 为这份前缀余图内只把 $y+\partial Q_l$ 硬钉正时 $y$ 的磁化。对每个 $t\in\mathcal I$，仅留
$$
        D_t=P\cap\{i:2t<|i-y|_\infty<4t\}
$$
与两层完整边界，将两层分别接线，恢复所有保留点及键的原格强度。记这两角的点积为 $\tau_t$。则
$$
  \boxed{\qquad
    \prod_{t\in\mathcal I}\tau_t
          \ge(1-o(1))\,\frac{M}{M_{2t_0}},\qquad
    \frac{M_{2t_0}}M\le C R^2 .
       \qquad}                                                      \tag{2}
$$
第二项只要求在趋一事件上成立。若在不消失概率的前缀上有 $M_{2t_0}/M\le J^C$，则可取一座体积分数至多 $C_\epsilon J^{-\Delta+\epsilon}$、接线点积与角曲率均有固定正下界的环。特别若沿子列 $T\ge R^\eta$，$\eta>0$ 固定，结论自动成立。

## 两个归一响应

写 $F_t$ 为 $y+Q_{8t}$ 的均匀概率，$a_t^2=g_t$ 为全格点积轴值。$G_p^0$ 指撤掉 $h$ 和 $w$ 的点积。取 $\delta$ 充分小，置
$$
          d=\Delta/2-\epsilon/8>0 .
$$
在概率趋一的前缀上，以下估计同时成立。
$$
 \begin{aligned}
 \sum_{t\in\mathcal I}
    \left[\frac{G(y,F_t)}{M a_t}+\frac{G(w,F_t)}{a_t}\right]
       &\le J^{-d},\\
 \sum_{t\in\mathcal I}
    \frac{G_\infty(F_t,F_t)-G_p^0(F_t,F_t)}{g_t}
       &\le J^{-2d}.
 \end{aligned}                                                       \tag{3}
$$
由[增广二点比较](../wire/pair.md#两枚端点可在窗内或取场点)或横向撤场、同号次乘性，
$$
       G(y,F_t)\le G_p^0(y,F_t)+M m_h^p(F_t),\qquad
       G(w,F_t)=m_h^p(F_t)\le C a_s .
$$
后一步用[无界纪录上的一臂](../column/projection.md#用有限场改善单臂)。对命中侧壁例外以外的前缀，[首入面三式 (1)](../column/front.md#首入以后)对第一行中每个尺度的期望给出上界
$$
       C_\xi\left[J^{-1}(s/t)^{2-\Delta+\xi}+(t/s)^{\Delta-\xi}\right].
$$
对第二行每个尺度的期望给出
$$
       C_\xi\left[J^{-1}(s/t)^{2-D_2+\xi}+(t/s)^{2\Delta-\xi}\right].
$$
两行都非负。令 $\delta,\xi$ 趋零时，按 $J$ 的负幂计，第一行最小指数趋于 $\Delta/2$，第二行趋于 $\min(D_2/2,\Delta)=\Delta$。取它们足够小，分别严格大于 $d,2d$ 后对数档求和，应用 Markov 即得 (3)。

## 一次分区

在增广图中取
$$
        e=\delta_y/M+\delta_w,\qquad
        f=\sum_{t\in\mathcal I}F_t/a_t,\qquad
        b=J^{d-\epsilon/4}.
$$
对 $e-b f$ 用[有号源最佳分区 (2)](../kelvin/bond.md#有号源的最佳分区上界)。振幅先吸入耦合和对应外腿。得到一对互补诱导子图 $P,L$，有
$$
   (G-G^P)(e,e)+b^2(G-G^L)(f,f)
                          \le 2b G(e,f)\le 2J^{-\epsilon/4}.
$$
非负源的支撑允许相交。差均逐项非负，第一项中保留 $y,w$ 之间的两项即得 (1) 首式。又 $G\ge G_p^0$，所以对每个 $t$ 有
$$
  \frac{1}{g_t}\sum_{i\in P}F_t(i)G_\infty(i,F_t)
    \le \frac{(G_\infty-G_p^0)(F_t,F_t)}{g_t}
                     +(G-G^L)(f,f)
    \le J^{-2d}+2J^{-2d+\epsilon/4}.
$$
用了 $G^L$ 在 $P$ 上为零。全格行和对每个窗内点至少 $c g_t$，由盒内的固定比例子盒及[全格二点比较](../normalization.md)即得。这给 (1) 的点数式。这里无需控制 $p$ 的实际削弱支撑的覆盖数。

## 从入口到硬壳

在 $P$ 中依次把各个分隔层接成自由角。由 Ginibre，$y,w$ 的点积只增。在接好线的图上，对每个分隔角条件独立，旋转协变使两端点积等于各段点积之积。也可逐层用[串联 (1)](../../lee/series.md#串联与分片)。最内段补回前缀余图至多得 $M_{2t_0}$，各中段恢复原格至多得 $\tau_t$，最外段至多为一，故得 (2) 的乘积式。

说明其末项。记 $d\alpha_h$ 为到 $y$ 为止的前缀权，含起点 $u$ 的权。前缀的未归一质量为 $K_{p,h}(y,v)d\alpha_h$，$K_{p,h}(y,v)\le M$。对每个预定的中面点 $z$，
$$
  \int_{\{y=z\}} K_{p,h}(z,z)\,d\alpha_h\le K_h(u,z)
                                  \le m_h(z)\le1 .
$$
确实在首入处把终点换成 $z$，只用[带场的同图重拼](../wire/front.md#任一小窗)。$p_z=1$，给定其它自旋后该点的总作用有统一上界，故 $K_{p,h}(z,z)\ge c$。对中面至多 $C r^2$ 个点求和，由[柱面平铺](../column/merge.md#任意逐壳选择)的 $\mu_{uv,h}(1)\ge c(r/R)^2T$ 得
$$
              \mathbb E\frac{M_{2t_0}}{M}
                  \le\mathbb E\frac1M\le C R^2/T .
$$
在侧壁处 $M_{2t_0}$ 可按一作上盖。Markov 即给 (2)。

若增长因子至多 $J^C$，取乘积的几何平均得到 $\sup_t\tau_t\ge c_{\delta,C}>0$。相应的角曲率由[角度与点积 (4)](../../lee/phase/angle.md#反向控制与等价判据)有同样的正下界。若要求每点入图概率一致小，可以把保留点独立于前缀地整体均匀平移一个半径 $\lfloor t/8\rfloor$ 的格向量，再截取到半径 $\lfloor5t/2\rfloor$ 与 $\lfloor7t/2\rfloor$ 之间的环。内外分别接线，点积只增，逐点概率至多 $C_\epsilon J^{-\Delta+\epsilon}$，见[平移并收短环](../pruning/dilute.md#平移并收短环)。

若 $T$ 慢于 $R$ 的一切正幂，目前由 (2) 只能给某座环点积 $\exp[-C_\epsilon\log R/\log J]$ 的下界。尤其不能由 (1) 中两端的相对保留直接消去 $M/M_{2t_0}$。即使点积有固定下界时，全环曲率也只知随纪录有上界，不能直接沿用 H 下的打包矛盾。
