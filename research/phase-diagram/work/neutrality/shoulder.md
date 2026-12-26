# 小增压区段里的磁二点上界

**研究推导，待复核。** 三维最近邻零场铁磁 $O(N)$，任意固定 $N\ge2$。取 $\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。沿用[化学势增压与实场](plateau.md)的 $g,M,\chi,p=hM=r^{-3},C(r)=\chi(h(r))$，$G$ 为严格零场点积。令 $a=R^3g(1/R)\le1$，$R$ 充分大。则在 $R\le L\le R/a$ 有
$$
 \boxed{\qquad
     G(\lceil L\rceil e_1)\lesssim
       \frac{C(R)}{L^3}
       \left[e^{-c L/R}+\frac{aL}R
                       +\left(\frac{aL}R\right)^3\log^2 R\right].
 \qquad}                                                            \tag{1}
$$
同样的上界适用于最大范数至少 $L$ 的全部位移。$N\le4$ 时可以去掉末项，并可用 $X_R$ 替换 $C(R)$。$N\ge5$ 时若 $a^2\log R$ 足够小，也可以作后一替换。这里第一项在 $L/R$ 上指数衰减，第二项只按一次幂增长。

## 用与距离相配的场

对任何 $R\le l\le R/a$，取
$$
       \mu=1/(2R),\qquad r=(R l^2/a)^{1/3},\qquad h=h(r).
$$
此时 $R\le r\le R/a$，$g(2\mu)/p=l^2/R^2$。记 $T_h,H_h$ 为[层段估计](slab.md)的两种实场核。故由该页 (1) 和[场区间比较 (2)](plateau.md#增压与定荷能)，
$$
        \sum_{l\le |x|_\infty\le 2l}
                  [T_h(x)+H_h(x)]
           \lesssim C(R)\,[e^{-c l/R}+a l/R].                    \tag{2}
$$
此式只在同一份 $h$ 上使用一圈。$N=2,3,4$ 时，纵向**未中心化**二点随场不减，见[两块比较 (3)](../disorder/charge.md#两个平面比较)，两分量用 Ginibre。故
$$
               G(x)/N\le H_h(x)+M(h)^2
                         \le T_h(x)+H_h(x)+M(h)^2 .
$$
又 $l^3 M(h)^2=l^3r^{-3}C(r)\lesssim a l C(R)/R$。即已得到严格零场的壳层式。

## 任意分量的撤场费用

在同向场路线上直接用[混合三阶式](slab.md#任意两张正荷源表)。设 $B_t(x)=T_t(x)+H_t(x)$，则
$$
                  |\sqrt{B_h(x)}-\sqrt{B_0(x)}|
                            \le C\int_0^h \chi(t)\,dt.             \tag{3}
$$
确实两张源表均取 $t/2$，设 $D_t=T_t-H_t$。对两种场导数求和后，平方根的导数由两份
$\sum_j\sqrt{D_t(i,j) B_t(j,k)}$ 的固定倍数控制。由非负性及 $D_t+B_t=2T_t$，Cauchy 给 $C\chi(t)$。可先在偶周期图的两个固定正场之间积分，由磁化上界传体极限，再将小的一端送零。此时零场平移不变态唯一，故 $B_0=2G/N$。

令 $h_*=h(R/a)$。在 $[h_*,h]$ 上用 (2) 引用的区间比较，$[0,h_*]$ 上用 $M$ 不减和[零磁化点的弱场上界](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)，得到
$$
         \int_0^h\chi(t)\,dt\lesssim M(h)+M(h_*)\log R .
$$
具体地，$M(t)\lesssim t^{1/125}$，可先在 $[0,h_*^{250}]$ 积分，在其余部分用 $M(t)\le M(h_*)$。$M(h_*)\gtrsim h_*$，且由[增压的全尺度下界](plateau.md#增压与定荷能)和 $h_*^{-2}=(R/a)^3 C(R/a)$ 有 $\log(1/h_*)\lesssim\log R$。所以
$$
            l^3M(h_*)^2\lesssim (a l/R)^3 C(R).
$$
以 (3) 将 (2) 换为零场壳层上界，得到 (1) 括号中的三个误差。

## 读出轴值

若 $L$ 大于 $R$ 的某个固定大倍数，取 $l$ 为 $L$ 的一个小固定倍数。由[实空间旋转误差](transverse.md#结论)和轴值不增，可用 $l^{-3}$ 乘此壳层和上控 $G(\lceil L\rceil e_1)$。这里用小于 $L$ 的全部壳半径上[切面下界](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论) $G(n e_1)\gtrsim n^{-2}$，因而 $O(l^{-3}\log^{10} l)$ 的角误差可吸收。$R\le L\lesssim R$ 时，轴值至多 $C X_R/R^3\lesssim C C(R)/R^3$，由[零场方和的单向比较](plateau.md#回到严格零场的方和)。最后用中面反射压到轴上，完成 (1)。

例如 $a\downarrow0$ 且 $N\le4$ 时，在 $L=A R\log(1/a)$ 取充分大的固定 $A$，有
$$
             G(\lceil L\rceil e_1)\lesssim
                              \frac{a X_R}{R L^2}.
$$
这给小增压时磁二点须在多短的距离内开始变小。尚未排除其后的缓慢变化。
