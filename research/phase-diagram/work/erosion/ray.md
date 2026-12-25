# 单臂上温度响应的负曲率必须多大

研究推导，待复核。三维最近邻零场 XY，取自由全格。以下把中间温带矛盾压到单臂的稀疏子表上。对剩余半径作一条直线插值，只须控制归一化的负二阶导数在这批位置的作用。每个受扰位置允许一个小于一的对数幂次损失。

## 记号

若 $\beta_\chi<\beta_c$，取开区间内几乎每个 $\beta$。写 $G$ 为全格点积，$p\in(1,3/2)$ 满足 $G(z)\le C(1+|z|)^{-p}$，见[严格幂](../xy/endpoint.md)。固定任意两点 $x,y$。从 $y$ 按[普通单臂](../../../ising-to-o-n/work/xy-threshold/arm.md)抽一次，记 $T_v$ 为各点的实际时间，$0\le T_v<1$。置 $r_v=2+|v-x|$，距离为最大范数。

对不含 $x$ 的有限集 $D$，只在 $D$ 让半径 $s_v$ 改变，其余为一，实际边强 $\beta s_v s_w$。定义
$$
   F(s)=\lim_{|b|\to\infty}\frac{G^s(x,b)}{G(x,b)},\qquad
   h_v(s)=\partial_{s_v}F(s),\qquad L_{vw}(s)=-\partial_{s_v}\partial_{s_w}F(s).
$$
此处 $s$ 是半径本身。极限和局部微分来自[一荷秩一](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)。具体地，有限个改动放回原角律，分子加上相应指数，分母加同样的指数而无源。分子逐项的每个 $l$ 次项在除以 $G(x,b)$ 后，由[跨团腿上界](../../../ising-to-o-n/work/xy-threshold/separation.md#固定局部更改下的短程项)拆出 $b$ 的伙伴，至多付 $C_D(1+l)$ 再乘指数级数的系数上界。故在紧集一致收敛，分母在正实半径有正下界。由 Ginibre 及[逐键预算](../xy/direction.md#结论)，
$$
      0\le h_v(s),\qquad h_v(\mathbf1)
                       \le C r_v^{-3}\log^C r_v .                   \tag{1}
$$

在各处沿 $s_v(t)=1-tT_v$ 插值，$0\le t\le1$，只改动 $D$ 内的位置。由[完整一条普通臂耗尽远腿](../../../ising-to-o-n/work/embedding/association/last-exit.md#结论)，以 $\sqrt{1-T_v}$ 为剩余半径已使每个根的无穷包络为零。有限处正削弱不改变耗尽与否，见[耗尽次序](../../../ising-to-o-n/work/embedding/association/tail-cost.md#耗尽次序)。结合 $1-T_v\le\sqrt{1-T_v}$ 得到，对几乎每份轨迹，任意 $M$ 都有
$$
             \inf_{D\subset\{v:r_v\ge M\},\ |D|<\infty}F(s(1))=0.    \tag{2}
$$

## 一个只看轨迹的矩估计

对任意 $3-p<d<3$ 有
$$
  \boxed{\quad
     U_v(d)=\sum_w\frac{T_w}{(1+|w-v|)^d}
       \le C(\Gamma,d)\, (\log r_v)^{(3-d)/p}
               \quad\text{几乎必然，同时对所有 }v.
     \quad}                                                         \tag{3}
$$
这里指数严格小于一。特别适用于 $d$ 略小于 $2p$，这用到了 $p>1$。

先给出任意非负有限表 $a$ 的时间矩上界，
$$
       \mathbb E_y\Big(\sum_w a_w T_w\Big)^m
        \le m!\left(\sup_z\sum_w G(z-w)a_w\right)^m .              \tag{4}
$$
在从 $y$ 到远点 $b$ 的普通链上插入按时间先后排列的 $m$ 枚标记，位置依次为 $w_1,\ldots,w_m$。在各处切开停留时间，按[任意余图的分段](../xy/segment.md#任意余图上的时间矩)逐段把余图点积放大到未动的全格。未除以 $G(y,b)$ 的质量至多为
$$
          G(y,w_1)G(w_1,w_2)\cdots G(w_{m-1},w_m)G(w_m,b).
$$
反复访问及零步段均可保留。也可直接用[路径时间公式](mark.md#生成式和剩余半径)，每切一段消耗实际时间，换成该余图相对时间时多出的端点半径不超过一。固定有限位置送 $b$ 到无穷，最后一个点积比趋一。对单臂只须先读固定步数前缀，再单调放宽，就得 (4)。最后可去掉 $a$ 的支撑限制。

在 $U_v(d)$ 中只取 $|w-v|\ge l$，所得权在 (4) 的上界括号内至多为 $C l^{3-d-p}$，对 $l\ge1$ 成立。事实上对半径 $L$ 的球，$G(z-\cdot)$ 在其上的和至多为 $C L^{3-p}$，再分二进壳即可。故该尾和除以 $C l^{3-d-p}$ 后有一致指数尾。在各点取 $l=\lceil(\log r_v)^{1/p}\rceil$，用足够大的常数乘 $\log r_v$ 作门槛，并用 Borel–Cantelli；近项按 $T_w\le1$ 直接付 $C l^{3-d}$。两者同阶，得到 (3)。

## 必须发生的曲率放大

取 $0<c<\min(p,6(p-1))$，令 $a_v(t)=r_v^{c(1-t)}$。几乎每份轨迹上，对任意大的 $M$ 都能取有限 $D\subset\{r_v\ge M\}$ 及 $t\in[0,1]$，使在相应插值点
$$
    \boxed{\quad
       \sum_{v,w\in D} a_v(t) T_v T_w L_{vw}
             > c\sum_{v\in D} a_v(t)(\log r_v) T_v h_v .
    \quad}                                                         \tag{5}
$$
这里保留左侧的完整符号，外面的 $\log r_v$ 既不取全图最大值，也不取 $D$ 中的最大值。

事实上 $N(t)=\sum_{v\in D} a_v(t)T_v h_v(s(t))$ 的导数正是 (5) 左减右。初值沿所有这样的 $D$ 一致趋零，因为由 (1)、(4)，
$$
     \mathbb E_y\sum_v r_v^c T_v h_v(\mathbf1)<\infty .
$$
若对某个充分大的 $M$ 不可能取到 (5)，则 $N(t)$ 不增。于是 $1-F(s(1))\le\int_0^1 N(t)\,dt=o(1)$，与 (2) 矛盾。

特别地，对几乎每份轨迹，不能存在任何有限常数使
$$
     L_{vw}(s(t))\le
          C\,G(v-w)^2\sqrt{h_v(s(t))h_w(s(t))}
                                                    \quad (v,w\in D)\tag{6}
$$
在上述所有充分远的 $D$ 及其插值点上成立。的确，代入左边，用两次方和控制
$\sqrt{a_v h_v}\sqrt{a_w h_w}$，并用
$\sqrt{a_v/a_w}\le(1+|v-w|)^{c/2}$ 及其反向，得到上界
$$
       C'\sum_{v\in D} a_v T_v h_v U_v(2p-c/2).
$$
由 (3) 这与 (5) 矛盾。这里甚至可以在 (6) 乘上 $(\log(r_v r_w))^\eta$，只要固定 $\eta>0$ 充分小。用
$\log(r_v r_w)\le 2\log r_v+\log(1+|v-w|)$，第二项付出任意小的距离幂，第一项仍使 (3) 给出的总对数幂严格低于一。

## 无条件的对角界

有限图上以普通两点代替 $F$，或把两点再除以未改图的初值。设 $Z(s)$ 为未插入配分。则 $Z(s)^2h_v(s)$ 是半径的非负系数幂级数。确实每条接触边的导数都可用[定向数之差的平方](../../../ising-to-o-n/work/embedding/energy.md#精确比较)，另乘非负半径因子。于是
$$
   L_{vw}\le2 h_v\partial_{s_w}\log Z(s)
              \le12\beta\min(h_v,h_w),
$$
最后一步还用两位置交换。过自由极限及远腿极限后不变。故 (5) 的对角及任何固定距离内的贡献不能造成放大。还缺的是在稀疏的实际轨迹上控制远处的联合贡献。一般的[负三阶累积量反例](winding.md)中相应远点积没有趋于零，不能单由那个例子排除带普通点积因子的估计。此处也没有要求先知道每个 $L_{vw}$ 的绝对值上界，若直接对 (5) 的左边估计则只须一个方向。
