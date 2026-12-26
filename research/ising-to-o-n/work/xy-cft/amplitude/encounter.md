# 任意两个普通桥终点与两条无穷臂

**研究推导，待复核。** 采用[首达前缀与探针](shadow.md)的三维零场临界自由 XY、非零全格距磁极限和最大范数。两条独立普通桥 $x\to u$ 与 $y\to v$ 按各自总质量归一。任一端可在无穷远，以[普通单臂律](../../xy-threshold/arm.md)读取。设
$$
          r=1\vee |x-y|\le s/20,\qquad
                |u-x|\ge s,\qquad |v-y|\ge s .
$$
允许两个终点完全相同。以 $p$ 记第一条桥首次到达 $x+\partial Q_s$ 时的余振幅。以 $I$ 记此前的不同位置与第二桥全程的位置交集的基数。对统一的 $C,c,\epsilon>0$，
$$
 \boxed{\begin{aligned}
         \mathbb E_{x\to u}\frac{G_p(y,v)}{G(y,v)}
                       &\le C(r/s)^\epsilon,\\
         \Pr\{I\le c\log(s/r)\}&\le C(r/s)^\epsilon .
 \end{aligned}}                                                     \tag{1}
$$
$v=\infty$ 时第一行读[局部改图的远腿系数](fresh.md#局部改图)。两条无穷臂在各自首次出盒前的版本见下文。未指定一个共同的无穷方向。

## 试验腿略远于截短的首段

仅需处理 $r/s$ 充分小。取固定小数 $\kappa>0$，置
$$
      l=\lfloor\sqrt{rs}\rfloor,\qquad
      L=\lfloor l(l/r)^\kappa\rfloor,\qquad w=x+Le_1 .
$$
令 $p'$ 为第一桥首次到达距 $x$ 为 $l$ 时的余振幅。$G_p(y,v)\le G_{p'}(y,v)$。用[局部削弱的换端 (1)](fresh.md)于 $p'$，把原点取为 $y$、修改半径取 $2l$，得
$$
      \frac{G_{p'}(y,v)}{G(y,v)}
            \le \frac{G_{p'}(y,w)}{G(y,w)}+ C(l/L)^\eta .
$$
这一误差对每个前缀一致。由[两根活动腿 (2)](shadow.md#三维首达应用)，
$$
      \mathbb E_{x\to u}
            \frac{G_{p'}(y,w)}{G(y,w)}
               \le C\,\frac{d_L}{d_r}\sqrt{b_l/b_L}.
$$
这里 $|u-w|\asymp |u-x|$，$4l\le L\ll s$。任取 $0<\delta<D_2-2\Delta$ 与 $\rho>D_2$，右端至多 $C(r/l)^\delta (L/l)^{\rho/2}$。先取 $0<\kappa<\min(1,2\delta/\rho)$ 即得首式。第一桥端点在无穷远时用[真实前缀全变差](fresh.md#真实前缀)即可。

有限端点时第二式按[访问重数](shadow.md#两条独立普通桥)和[适应选点](distinct.md)直接得到。将第二桥端点送到无穷时，不能仅从固定前缀的收敛传递交点下界。下一步把所用的交点都留在两个有限的首段中。

## 限制第二条桥的返回

设 $1\le h\le T/100$，$T\le |v-y|$，先取有限端点。第二条桥首次到达 $y+\partial Q_T$ 后，曾返回 $y+Q_h$ 的概率满足
$$
     P_{h,T}\lesssim \log(2T)\, h^3\sqrt{b_h b_T}+T^{-3}.           \tag{2}
$$
确实，[顺序选点 (2)](distinct.md#顺序选点)只选一个固定点，合并 $O(T^3)$ 个位置，可去掉在 $y+Q_h$ 内任意一点有 $A\log(2T)$ 次以上到达的事件，概率至多 $T^{-3}$。给定整条步列及其它点标记，某位置 $j$ 的 $m$ 次停留的实际时间在正单纯形 $\sum t_i\le1$ 上密度正比于余图真空配分，见[时间密度](../../os/vector/suffix.md#时间密度)。改变 $j$ 的总时间只改变其邻边，故最大与最小密度之比至多为固定常数，每次停留的均值至少 $c/(m+1)$。在保留的步列上，若发生返回，晚到时间总和条件期望至少 $c'/\log(2T)$。由[晚访 (2)](first.md#首达前的时间和回头的代价)求和得 (2)。

在 (1) 中先固定 $r,s$。只计第二桥首达 $T$ 前的交点，至多再付 (2) 于 $h=2s$ 的误差。用前缀全变差送 $v$ 到无穷，最后送 $T$ 到无穷，$b_T=T^{-D_2+o(1)}$ 使误差消失。若第一桥也至无穷，使用两个前缀的乘积即可。对无穷臂，(2) 也成立，因为晚返发生时必发生在某个有限大盒的首次出口以前。

## 同时读到相同半径

对任意固定 $0<\delta<D_2/(6-D_2)$，若 $r\le s^\delta$，记 $I_s$ 为两条桥各在自己首次到达半径 $s$ 以前的不同交点数。存在 $c_\delta,\epsilon_\delta>0$ 使
$$
            \boxed{\qquad
        \Pr\{I_s\le c_\delta\log s\}
                              \le C_\delta s^{-\epsilon_\delta}.
            \qquad}                                                \tag{3}
$$
取 $\delta<\theta<D_2/(6-D_2)$。第一条桥只读到半径 $\lfloor s^\theta\rfloor$。用 (1) 于此半径，第二桥若在首达 $s$ 后才遇到第一段的某处，就有 (2) 的事件，$h=\lceil 2s^\theta\rceil,T=s$。其概率为
$$
     O\left(s^{\theta(3-D_2/2)-D_2/2+o(1)}+s^{-3}\right),
$$
故有严格正幂。对固定起点的两条独立普通单臂，在二进半径求和例外概率并用单调性可知，几乎必然从某半径起每个 $s$ 都有 $I_s\ge c'\log s$。

(3) 的范围限制来自把一次迟返按单点求和。即使 $r/s$ 很小，$r$ 仍可大于所有 $s^\delta$，此时 (1) 对一段和一条整路有效，(3) 尚未涵盖两段。

## 两个首段的全相对尺度界

[固定终点的迟返界](late.md)现在可以去掉 (3) 的范围限制。对本页开头的全部位置，包括任意两条无穷臂，有统一的 $C,c,\lambda>0$ 使
$$
           \boxed{\qquad
              \Pr\{I_s\le c\log(s/r)\}\le C(r/s)^\lambda .
           \qquad}                                                  \tag{4}
$$
取 $l=\lfloor\sqrt{rs}\rfloor$。由 (1) 读第一桥至半径 $l$，第二桥取全程。若第二桥到达半径 $s$ 后不再进 $y+Q_{2l}$，全部这些交点都已在两条首段中。该例外概率由所引迟返界至多 $C(l/s)^\eta$。合并并对有界 $s/r$ 增大常数即得。前述 (2)–(3) 提供不经[稀疏集占据](sparse.md)的较小范围证明。
