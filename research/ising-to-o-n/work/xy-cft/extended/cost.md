# 有限高度各荷在真实概率全部阶数上的最优代价

**原格研究推导，待复核。** 在[实际高度指数](../activation/threshold.md#可达高度)及[两向真壁指数 (1)–(3)](../activation/wall.md#两个极限)的同一反例窗口，$L=\log(\mathrm e/d)$。用加法记荷，$a_\chi,b_\chi$ 分别为中心、远点两向指数。设 $a_\chi<\infty$；平凡荷置 $a_0=b_0=0$。$P$ 是原格真律。$X$ 取量为某固定物理大小立方盒内的实际原角插入，允许每格有自己的有限高度，格距极限中有共同的四倍自由盒壁一阶 $m$ 上界。要求其在[一张足够大球上的向量](../pairball/radial.md#结论)有非零 $\chi$ 分量。以下对每个 $X$ 和各个辅助精度先取原格极限，然后才在候选中优化。允许在不同候选中选不同的固定物理大小。

## 最优指数

对 $1\le p\le\infty$，有
$$
  \boxed{\qquad
      \inf_X\limsup \frac{\log\|X\|_{L^p(P)}}L
                    =\left(1-\frac1p\right)a_\chi-\frac{b_\chi}p .
        \qquad}                                                     \tag{1}
$$
$\limsup$ 可读作原超滤极限，允许无穷。真空情形直接用 $|PX|\le\|X\|_p$ 及常数一。对一般荷，下界允许有号、复数或自带本地私有数的 $X$。上界的同一份近似列可取非负并同时用于全部 $p$。更具体地，任给 $\delta>0$，有一份满足要求的 $X\ge0$，可令其非零处和真概率同时满足
$$
 \begin{gathered}
     d^{-a_\chi+\delta}\le X\le d^{-a_\chi-\delta},\\
      d^{a_\chi+b_\chi+\delta}\le P(X>0)
                                    \le d^{a_\chi+b_\chi-\delta}.
 \end{gathered}                                                     \tag{2}
$$
可以在 (1) 的下确界只用壁函数。特别 $b_\chi$ 是可达的真一阶衰减指数上确界。可达的真二阶增长指数下确界为 $(a_\chi-b_\chi)/2$。若两者有严格差，真二阶有界的任何局部读数皆不能见到该荷。

## 真壁典型部分给上界

取半径 $s$ 充分大但固定，同[两向真壁指数](../activation/wall.md)取 $F_s,G_s,\mu_s=F_sG_s\,dP$。$F_s$ 以该壁的半宽为单位，不另带 $s^{-D_\chi}$。有共同 $m_s(F_s)\le C,\ m_s^*(G_s)\le C$。给定 $\epsilon>0$ 充分小，在
$$
     A_s=\{d^{-a_\chi+\epsilon}\le F_s\le d^{-a_\chi-\epsilon},\
                d^{-b_\chi+\epsilon}\le G_s\le d^{-b_\chi-\epsilon}\}
$$
上可使 $\liminf\mu_s(A_s)>3/4$。$X=F_s\mathbf1_{A_s}$ 有共同 $m$ 上界，且有正的本荷底态投影；其底系数正是 $\lim\mu_s(A_s)$，由[真壁的子事件](../pairball/mix.md#在任一子事件上只留同一物理荷)。以
$$
                    P(A_s)=\int_{A_s}\frac{d\mu_s}{F_sG_s}
$$
即得 (2)，先取 $3\epsilon<\delta$。这里各式可在缩点、送远后的迭代超滤上先读。若只用原超滤，取一份分离该底方向、精度足够好的固定有限外行。按[迭代极限的选择](../activation/threshold.md#在同一张更大壁上取得多枚正底)，先固定其余指标，使读数和两份范数界在原超滤仍成立，正投影留有固定余量。支撑及阈值仍是所选的同一壁。也可把 $X$ 改为 $d^{-a_\chi}\mathbf1_{A_s}$ 来读幂，但此改法本身未保留共同 $m$ 上界，这里用原值 $F_s$。

## 一切局部制备的下界

先把任意候选 $X$ 作本壁真预测，$L^p(P)$ 不增，所有外测不变。取实虚及正负部分，使所要的荷仍有非零分量；每份 $m$ 只用预测后的绝对值。用[大壁上的单荷制备 (3)](../activation/threshold.md#在同一张更大壁上取得多枚正底)，对任意小固定 $\epsilon_0$、任意大的预定最小物理半径，在某一更大的固定半径 $s$ 有壁函数 $V$ 满足
$$
       \limsup m_s(V-F_s)<\epsilon_0,\qquad
                      \|V\|_{L^p(P)}\le C_* \|X\|_{L^p(P)}
                                  \quad(1\le p\le\infty).           \tag{3}
$$
说明这里所用的加强。原证明先用真格有限群及正部，再用[单轨道正乘积](orbit.md#结论)提纯正底，最后用[各荷内有限带的相对逼近](orbit.md#各荷内有限能量点的相对逼近)指定单荷。所用每次传递是真条件平均，有界磁因子有固定模界，有限线性组合的系数、位置和次数全部在格距以前选定。平移、反射及群变换保真律。因此把原证明的上确界估计同时换成所有 $p$，至多付同一个 $C_*<\infty$。半径的下限可以任意预定，因为单轨道步骤在固定幂次以后可取任意足够大的固定倍率。若要使用实际制备的进一步迭代极限，(3) 的范数常数允许依赖已选定的几何和候选，但不依赖格距。最后对 $V$ 取正部仍可用 (3)。

取 $\epsilon_0$ 使 $2C\epsilon_0<1/8$，再在取 $s$ 时使 $A_s$ 有上述质量。由
$$
     \mu_s\{V<F_s/2\}
                   \le 2 m_s(V-F_s)m_s^*(G_s)
$$
知 $A'_s=A_s\cap\{V\ge F_s/2\}$ 的质量下极限大于 $1/2$。故 $P(A'_s)\ge c d^{a_\chi+b_\chi+2\epsilon}$。由 (3)
$$
      \|X\|_p\ge c_* d^{-a_\chi+\epsilon+
                                          (a_\chi+b_\chi+2\epsilon)/p}.
$$
送格距后让 $\epsilon\downarrow0$，即得 (1) 的另一方向。对每个固定候选，辅助半径随 $\epsilon$ 变化没有改动其原来的真概率范数。

## 两个推论

* 若 $0\le X\le C\mathbf1_E d^{-h}$，有非零所需分量，则 $h\ge a_\chi$ 且 $\limsup L^{-1}\log(1/P(E))\le h+b_\chi$。当 $h=a_\chi$ 时上限 $a_\chi+b_\chi$ 可按 (2) 达到，取下确界意义。
* 在整个有限高度子群上，
$$
           \boxed{\qquad |b_\alpha-b_\beta|
                                   \le a_{\alpha-\beta} .\qquad}    \tag{4}
$$
  确实用 (2) 及 (3) 把 $\alpha$ 与 $\beta-\alpha$ 的正底同置于充分大的固定单位，在互离小盒内作两枚插入。按[正底相乘](../activation/threshold.md#相乘与整面上界)，乘积有非零 $\beta$ 分量且 $m$ 一致有界，误差可在原格以前固定到足够小。前一枚取真一阶，后一枚取上确界，给 $b_\beta\ge b_\alpha-a_{\beta-\alpha}$，交换即得 (4)。同理 $b_{-\alpha}=b_\alpha$，或对候选取时间镜像共轭并用 (1)。
