# 每个相遇位置的多点邻域与全部小平移

**研究推导，待复核。** 采用[交点次序](order.md)中的模型、两条普通桥 $A,B$、尺度 $R$、位移 $v$ 与全部假设。令 $S(v)=A\cap(B+v)$，$r(x,y)=1+|x-y|_\infty$。

## 历史量可与邻域半径同阶

固定 $\lambda,\epsilon>0$，$\epsilon<\lambda/4$。任给正整数 $m$，有 $\kappa>0$，使除去 $O(R^{-\kappa})$ 的质量外，对 $|v|_\infty\le R^\kappa$、$1\le s\le R,\ L_s\ge R^\lambda$ 和 $x\in S(v)$ 同时成立如下结论。可取 $m$ 个点 $p_i\in S(v)\cap(x+Q_s)$，使
$$
     \boxed{\qquad
        \min_{i\ne j} L_{r(p_i,p_j)}\ge R^{-\epsilon}L_s .
            \qquad}                                                 \tag{1}
$$
这还可以在 $A$ 上限定于从 $x$ 的任一次指定相遇向两侧遇到首个盒外交点以前的时间段，所有取定的到达均在此段内。

取 $0<\tau\ll\epsilon$，允许依赖 $m$。按[相遇表长度](many.md#统一的分离指数)，可令按 $A$ 时刻排列的相遇表 $q_1,\ldots,q_N$ 满足 $N\le R^\tau$。对任意闭区间 $[a,b]\subset[1,N]$，令
$$
      h=r(q_a,q_b),\quad l_-=r(q_{a-1},q_a),\quad
      l_+=r(q_b,q_{b+1}).
$$
缺失的 $l_\pm$ 取 $R$。

按[任意内段的乘积 (1)](../axis/gap.md)只删 $[a,b]$ 这一段，截短端正取存在的相邻两个表点，得
$$
              L_h\gtrsim R^{-\tau}\min(L_{l_-},L_{l_+}) .           \tag{2}
$$
确实两端都在时，若 $h>\max(l_-,l_+)$ 便已足够，否则 $r(q_{a-1},q_{b+1})\le 3\max(l_-,l_+)$，用[历史量 (1)](../virial/envelope.md)的固定倍率比较即可。恰有一端或全表时，直接用引文的另外两种情形。

从指定的 $x$ 出发，向两侧各自切在第一根 $r$ 值至少 $sR^{-2\tau}$ 的相邻弦，若未遇到就保留至该侧端头。这样截出的相遇子表各点到 $x$ 的距离至多为 $N s R^{-2\tau}\le s$。两侧的 $L_{l_\pm}\gtrsim L_s R^{-\tau}$。按 (2)，首末弦的 $L$ 值至少为 $cL_s R^{-2\tau}$，故该块不止一个时刻。块内最长相邻弦的 $r$ 值至少为 $h/N$，其 $L$ 值至少为 $c' L_s R^{-3\tau}$。以它切分子表，两个孩子的两根边界弦便都有这个下界。

如此切 $m$ 次，任择一块继续。每次至多再损 $CR^{2\tau}$，只须 $(2m+4)\tau<\epsilon$ 即始终可以切分。取所有选中弦的起点作 $p_i$。对任意两根不同弦，从较早起点到较晚起点的相遇子表包含较早的弦，故[交点次序 (1)](order.md)用指数 $\tau$ 给两起点的距离加一至少为该弦的 $r$ 值乘 $R^{-\tau}$。由 $L_d/L_e\lesssim (d/e)^{1/2}$ 即得 (1)。

## 两路局部时段中的全部小平移

给定 $0<\theta<1$ 及常数 $b>0$，存在 $\eta>0$，除去 $O(R^{-\eta})$ 质量，对 $|v|_\infty\le R^\eta$ 和任意一对相遇时刻 $A_i=B_j+v=x$，记 $I,J$ 为各自含 $i,j$ 且完全留在 $x+Q_{R^\theta}$ 的最大时间段，第二路按 $B+v$ 计。那么
$$
     \boxed{\qquad
       \min_{|w-v|_\infty\le R^\eta}|A_I\cap(B_J+w)|
                               > b\log R .
      \qquad}                                                       \tag{3}
$$
特别，两个原像时刻都可以指定，且位移 $w$ 可以依赖全部步列。

事实上先用[短弦禁远游 (1)](../virial/return.md)于两桥、指数 $\theta/2$，取充分小的 $\sigma>0$。则任一 $x+Q_{\lfloor R^\sigma\rfloor}$ 内的交点，其在两桥的所有对应时刻都落在 $I,J$ 内。因为与 $i$ 或 $j$ 相接的那段首末间距至多 $R^\sigma$，且含一个交点。这里可先平移第二条桥再用固定倍大窗并作并界。

取 $s=\lfloor R^\sigma\rfloor$，由[严格下幂](../virial/envelope.md)可取固定 $\lambda>0$ 使 $L_s\ge R^\lambda$。用[时间矩形 (2)](patch.md)于 $r=\lceil R^\lambda\rceil$，得 $n,\gamma$。再在 (1) 取 $m=n+1$，各点距离至少为 $r$，因为 $L_l\lesssim l^{1/2}$。于是同一矩形在半径 $r^\gamma$ 的任意位移下都保持超过 $b\log R$ 个不同交点。最后缩小全部指数取公共的 $\eta$ 即可。
