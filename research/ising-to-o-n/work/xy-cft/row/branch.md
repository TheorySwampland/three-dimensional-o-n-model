# 原格平面内的连通细集使整张首达表失去常数

**研究推导，待复核。** 三维最近邻零场铁磁 XY 固定 $\beta_\chi$。在[任意非负割秩的比较](../saddle/dispatch.md)中，若直接采用普通桥的整张首达表，不能对任意割集把其中 (1)、(6) 的秩损失换成绝对常数。以下例子在充分大、所有内边保留临界强度的自由立方盒里成立。所取集合可为同一格面内的一条自避路径的顶点集。例子不涉及割集必须填满一张面时的比较。

## 首达权和带终点的桥

用 $G$ 表示有限图的点积二点，$\mu_{uv}$ 是质量 $G(u,v)$ 的普通复桥。给定 $S$ 及外面一点 $u$，在首次进入 $S$ 时停止，不读当次停留或是否结束。设 $p_v$ 是停在 $v$ 的前段传递权，余下表为 $q$，$F_q$ 为余图带腿二点。写 $K(v,w)$ 为对这份前段权按 $p_v$ 归一、再平均 $F_q(v,w)$ 的结果；$p_v=0$ 时按零处理。由[首达分解 (4)](../../large-charge/firstsurface.md#证明与精确余项)及 $q_v=1$，
$$
 \begin{aligned}
       p_v &=\mu_{uv}\{\text{首次进入 }S\text{ 的位置为 }v\},\\
       G(u,w)&=\sum_{v\in S} p_v K(v,w)
                 \qquad(w\in S),\qquad K(v,v)=1\quad(p_v>0).
 \end{aligned}                                                     \tag{1}
$$
这里可把 $u$ 换成任意非负窗。在给定实际前段后若剩余终点是 $v$，后段是允许离开再回到 $v$ 的完整根闭迹，其质量恰为一。故 $p_v$ 并不只计末步立即结束。

## 一张方网

取任意趋于无穷的[普通超三半纪录 (3)](../drift/record.md#全部前缀) $R$。在全格写 $a_R=X_R/R^3$、$g_j=G_\infty(je_1)$，有
$$
 R^{-3/2}\lesssim a_R\lesssim R^{-1},\quad
 g_d\lesssim a_R(R/d)^{3/2}\quad(1\le d\le R),\qquad
 G_\infty(i-j)\gtrsim a_R\quad (|i-j|\le10R).
                                                                    \tag{2}
$$
此处及下文用最大范数，最后一项由纪录的固定倍位置比较。取[同号一访的相对幂降 (1)](../drift/cone.md)的指数 $\epsilon>0$，固定 $0<\delta<\min(1/8,\epsilon/8)$。

先取 $S$ 为 $[-R,R]^2\times\{0\}$ 中间距
$$
              l=\left\lfloor (R^2 a_R R^{-\delta})^{1/2}\right\rfloor
$$
的方网，点数 $n\asymp R^\delta/a_R$，且 $l\gtrsim R^{1/4-\delta/2}$。令 $u=(0,0,-3R)$。则对 $v\in S$ 一致有
$$
          (1-O(R^{-c}))G(u,v)\le p_v\le G(u,v)                      \tag{3}
$$
其中 $c>0$ 固定。事实上由[普通单访](../../switch/visit/ordinary.md)和 Ginibre，归一 $u\to v$ 桥命中其余网点的概率至多
$$
 \begin{aligned}
   \frac1{G(u,v)}
    \sum_{w\in S,\ w\ne v} C_\infty(2w-u-v)
      &\lesssim l^{-\epsilon}
                      \sum_{w\in S,\ w\ne v}G_\infty(v-w) \\
      &\lesssim l^{-\epsilon} n a_R\lesssim R^{-c}.
 \end{aligned}
$$
第二行按距离 $d$ 作二进分档，格点数 $\lesssim(d/l)^2$，用 (2) 求和。所有有限图的分母可由充分大自由盒穷竭取到全格值的一半以上，按固定 $R$ 处理即可。由 (1) 得 (3)。

因此原图的整张首达表与实际余图对所有 $w\in S$ 同时满足
$$
 \boxed{\quad
    G(p,w)\gtrsim R^\delta G(u,w),\qquad
       \sum_{v\in S,\ v\ne w}p_v K(v,w)\lesssim R^{-c}G(u,w).
 \quad}                                                            \tag{4}
$$
第一式直接用 (2)、(3) 及 $n a_R\asymp R^\delta$，第二式用 (1)。可见在这些尚未耗时的点之间，恢复原图会丢掉整个幂次。特别 $G(p,p)\gtrsim R^\delta G(u,p)$。

## 连通的一条线

仍在这张格面内，取行间距
$$
                 l=\lfloor R^2 a_R R^{-\delta}\rfloor .
$$
铺设横向整行，在两侧交替用竖向格步串起相邻两行，得一条自避路。将顶点集作为 $S$，则 $n\asymp R^\delta/a_R$，$l\gtrsim R^{1/2-\delta}$。任意半径 $d$ 的格盒内的点数至多 $C(d+d^2/l)$（$d\ge1$），含两侧连接段。在任一 $u\to v$ 桥上，$v\in S$，距 $v$ 超过固定 $M$ 的其它 $S$ 点被命中的总概率至多
$$
          C_1 M^{-\epsilon}+ C_2 l^{-\epsilon} n a_R.             \tag{5}
$$
确实，在 $M\le d\le l$ 的二进档，用滑动红外 $g_d\lesssim d^{-1}$，点数至多 $C d$，再用一访额外的 $d^{-\epsilon}$；其余档用方网的相同计算，将 $(d/l)^2$ 换成 $d^2/l$。先取 $M$ 足够大，再让 $R$ 充分大，(5) 小于一半。按 (1) 分解，$K(w,v)\le1$，故
$$
                  \sum_{w\in S:\ |w-v|\le M}p_w\gtrsim a_R .
$$
求和可得 $\sum_{w\in S}p_w\gtrsim n a_R$；固定的 $M$ 吸入常数。于是 (4) 第一式和二次型结论在这条连通线上仍成立。线上的每点都是割边端点，另一侧可取整个补集。

最后，$u$ 处还可取点积二阶矩为常数量级的非负体窗 $f$，例如在 $u+Q_{\lfloor R/4\rfloor}$ 上取常数 $1/(R^3\sqrt{a_R})$。上面对源点的估计在此盒内一致，故 (4) 第一式与二次型结论保持不变。此时 $G(f,p)\asymp R^\delta$，但再次用普通单访和同号幂降，
$$
     \mu_{ff}\{\text{到过 }S\}\lesssim R^{-\epsilon}
         \sum_{v\in S}G_\infty(f,v)^2\lesssim R^{\delta-\epsilon}.
$$
因此有问题的步骤是恢复整份原图后再用首达表计费。例子不否定真正的[命面补偿](surface.md)，也不否定可以另选非负表。
