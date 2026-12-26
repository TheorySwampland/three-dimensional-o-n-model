# 固定横向宽度的费用足以消去八段差

**条件定理，研究推导待复核。** 采用[两条八段路径](../fixed/pulse.md#两种替换)的有限实值表，$h>0$ 和脉冲速度先固定。增加两项可分别检查的条件。第一项是给切口两边续臂时相应条件信息不减。第二项只在一个横向物理宽度上给出两侧剖面的局部费用。不需任意大横向宽度上的可和估计。

## 水平词间的切口

记长度 $|w|$ 为脉冲数，一枚 $D$ 计四步。写
$$
 d(p,q)=C(pq)-C(p)-C(q)\ge0,\qquad J(w)=C(w)-I(w).
$$
设 $J$ 在水平词上满足[两类局部差 (3)](../fixed/pulse.md#两种替换)，$I(D^m)=0$，$C$ 全部有限，在纯词（只含 $X,Y$）上有
$$
              d(p,q)\le d(lp,qr).
$$
例如两侧各增加一片对易代数时，由[条件信息链](../fixed/matrix.md#定义与结论)得这个不等式。实际几何还需验证子臂是延长臂的子代数。另设 $0\le C(D^m)\le C_h m$。

若 $p,q$ 是水平纯词，长度分别 $4m,4n$，则
$$
 \boxed{\quad
    d(p,q)=d(D^m,D^n)+I(pq)-I(p)-I(q).
       \quad}                                                       \tag{1}
$$
这是 [Ising 水平替换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Extension/Replacement.lean#L17)只需两类局部差的版本。

事实上，用 $x_i$ 记第 $i$ 个 $X$ 在纯词中的位置，从一计起。若各有 $s$ 枚字母，则水平条件为
$$
                 \sum_{i=1}^s x_i=s(2s+1)/2 .
$$
这由最后高度为零及高度积分为零直接得到。因此 $s$ 为偶数。记 $a_i=x_i-i$，即在这枚 $X$ 以前的 $Y$ 数。它们非降，在 $[0,s]$ 中，平均为 $s/2$。若不全相同，取最后一枚达到最小值的 $X$ 和第一枚达到最大值的 $X$，把前者向右移一步，后者向左移一步。最值差至少为二，因为平均为整数，故两次移动分别是互不相交的 $XY\to YX$ 和 $YX\to XY$。这正是第二类替换。每步使 $\sum_i(a_i-s/2)^2$ 严格下降。反复换到常数表，说明任意两份同长水平纯词都由第二类替换相连，尤其可换成 $(XYYX)^{s/2}$。再用第一类换成 $D^{s/2}$。每步的 $J$ 差除单独计算外，也可在相邻的其它水平路径旁计算，差值不变。分别处理 $p,q$ 即得 (1)。

记 $\bar p$ 为把 $X,Y$ 交换所得的词。按 [Ising 补齐](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Extension/Padding.lean#L29)，令
$$
                 B(p)=p\bar p\bar p p.
$$
由四段的净高度及相对高度积分相消，四段起点的高度之和也为零，$B(p)$ 水平。原词同时是其前缀和后缀。因此 $d(p,q)\le d(B(p),B(q))$。若对所有水平纯词有
$$
                 |I(w)|\le C_h(1+|w|)\log(2+|w|),                   \tag{2}
$$
则由 (1) 得 $d(p,q)\le C'_h(1+|p|+|q|)\log(2+|p|+|q|)$。将任意纯词反复平分至单步，按 $C$ 与 $d$ 的定义在每个节点相加，一层节点的总长度不超过原长，层数至多 $1+\log_2(2+|w|)$，故
$$
                  C(w)\le C''_h(1+|w|)\log^2(2+|w|).
$$
用[八段公式 (4)](../fixed/pulse.md#两种替换)令偶数 $m\to\infty$，$J(X^mY^{2m}X^m)/m^3\to0$，于是
$$
                     J(X^2Y^4X^2)-J((XYYX)^2)=0 .                   \tag{3}
$$
这里用的是固定步长的任意长路径，上盖常数可任意依赖步长。只有表的有限性、两类替换和续臂不等式时还不能略去 (2)。

## 一张宽度下的剖面条件

以下给 (2) 的一个充分条件。令 $a=2R$，$L=h|w|$。采用 [Ising 的两侧剖面](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Short/Track.lean#L52)，写 $i=(g,k)$，两端外为 $(0,a)$，在两端各静止至少 $m>0$。上侧用 $g$，下侧用 $a-k$，各自朝外降低时称为退让。剖面 $i'\le i$ 意为 $g'\le g,\ k'\ge k$。取 $\epsilon>0$ 固定。使用以下几何数据。

* 对 $g$ 及 $a-k$ 中的任一 $f$，每个 $x$ 有一实数 $B$，使得
  $$
          |f(y)-f(x)-2B(y-x)|\le2(y-x)^2/(a\epsilon)
                            \qquad (y\in\mathbb R).
  $$
* 对所有 $x,y$ 有
  $$
                     k(y)-g(x)+(x-y)^2/a\ge a .
  $$

这两项对静止肩部的严格速度脉冲成立，$1-R\|\dot b\|_\infty\ge\epsilon$，其中 $\dot b$ 为速度。具体地，$b(0)=0,\ c(0)=0,\ c'=2b$，水平时两者末值为零。两条边分别满足
$$
 \begin{aligned}
 x_\pm(p)&=p\pm R b(p),\\
 g(x_+(p))&=c(p)+R b(p)^2,\qquad k(x_-(p))=a+c(p)-R b(p)^2.
 \end{aligned}
$$
因此 $dg/dx=2b$、$dk/dx=2b$，以各自反函数换回 $p$。反函数 Lipschitz 常数至多 $1/\epsilon$，证明首项。对第二项若 $p\ge q$，置 $l=p-q$、$z(t)=R(b(p)-b(p-t))$。代入得
$$
 a\big[k(x_-(q))-g(x_+(p))-a\big]+(x_+(p)-x_-(q))^2
       = l^2-2lz(l)-z(l)^2+4\int_0^l z(t)\,dt .
$$
由 $z(t)\ge\max(-t,z(l)-l+t)$ 即得非负。$p<q$ 时把 $b,c$ 同时换成相反数并交换两侧。

记 $d_L(x)=\min(x,L-x)$。采用 [Room 的定义](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/Short/Room.lean#L15)，在上侧 $x$ 有宽 $\rho$、高 $s$ 的余量，意为 $0<\rho,\ 0<s,\ \rho^2\le as$，且有同时满足以下条件的 $B$。在此 $C_*=128$。对 $k$ 的改变交换上下角色，公式照用 $(a-k,a-g)$。

* 对所有 $y$，
  $$
    |g(y)-g(x)-2B(y-x)|\le C_*s\left(|y-x|/\rho+((y-x)/\rho)^2\right).
  $$
* 对 $|y-x|\le\rho/C_*$，上面第二个几何不等式的右端可以由 $a$ 改为 $s/C_*$，其中 $g$ 取 $g(y)$，$k$ 的横坐标仍任意。还要求对两端平面尾部中每个 $(z,q)$，
  $$
                    q-g(y)+(z-y)^2/q\ge s/C_* .
  $$
  尾部指 $0<q<a$ 且 $z\le-\sqrt{q(a-q)}$ 或 $z\ge L+\sqrt{q(a-q)}$。
* 对同一尾部中 $q\le\rho^2/(C_*s)$ 的点，
  $$
    |z-x+Bq|\ge \rho/C_*,\qquad
    q-g(x)-2B(z-x)-B^2 q\le C_*s\left(1+((z-x+Bq)/\rho)^2\right).
  $$

对这些剖面给出非负、有序相加的费用 $N(i',i)$，若 $z$ 同时不大于平直剖面 $i_0$ 和实际剖面 $i$，要求
$$
                  I(w)=N(z,i)-N(z,i_0).
$$
对给定的宽度 $\rho$，若整个退让的各侧支撑在较大的剖面 $i$ 上具有上述余量，则要求
$$
        N(i',i)\le \frac{G(\rho)}{s\rho}
                  \int_{\mathbb R}\big[g-g'+k'-k\big]\,dx .         \tag{4}
$$
这只取 [Ising 局部费用](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Short/Budget.lean#L19)的最后一行，允许在单个足够小的 $\rho$ 上给出。沿用其剖面域时，各项只在有肩部的有限 Lipschitz 改动中使用。下节会在实际变化中说明所需的几何余量，并不假定这些费用可以不经传递直接在原格定义。

## 固定横宽，逐档提高纵向尺度

取 $m\le a$，置 $K\ge 16/\epsilon$。只用一枚满足下式的宽度，
$$
                0<\rho\le\min(a\sqrt\epsilon,\ m/(32K)).
$$
取 $s_j=4^j a$，在水平词及平直剖面上作相同幅度的共同退让。第 $j$ 次将两侧各降
$$
       K s_j \eta_j(x),\qquad
       \eta_j=0\ \ (d_L\le 3m2^j/4),\qquad
       \eta_j=1\ \ (d_L\ge m2^j)
$$
并作线性插值。每次只需退到 $i$ 与 $i_0$ 的逐点共同较小值，不需退过该值。为避免截断后的斜率问题，先对每一边完整累积上列所有退让，再按序单调性比较。事实上从原有静止端点估计，
$$
              |g(x)|,\ |k(x)-a|\le 2 d_L(x)^2/(a\epsilon)
                              \qquad (0<x<L).
$$
在 $d_L\ge m$ 处选 $m2^j\le d_L<2m2^j$，则 $K s_j$ 足以盖住此处两个改变量。更靠端点处没有改动。

考察第 $j$ 次的支撑，之前的累计退让 $F$ 的 Lipschitz 常数至多
$$
             \sum_{\nu<j}\frac{4K s_\nu}{m2^\nu}\le s_j/\rho .
$$
在 $x$ 处采用原剖面的同一 $B$，切向条件立即成立。在 $|y-x|\le\rho/128$ 内，$j\ge1$ 时 $F(y)\ge K s_{j-1}$，故对面和尾部间隔均足够。$j=0$ 时用原间隔。对尾部而言，若 $z$ 在左侧则 $(z-y)^2/q\ge y^2/a+a-q$，并且 $k(0)=a$；右侧用 $k(L)=a$。所以原尾部间隔也至少 $a$。

最后 $z$ 在 $[0,L]$ 外，$|z-x|\ge\rho$。原导数的 Lipschitz 界及其在两端为零给出 $|B|\le 2d_L(x)/(a\epsilon)$。当 $q\le\rho^2/(128s_j)$ 时，$|B|q\le |z-x|/64$。此外 $F(z)=0$，故
$$
 \begin{aligned}
   q-(g(x)-F(x))-2B(z-x)-B^2q
     &\le q+ 2|z-x|^2/(a\epsilon) +(s_j/\rho)|z-x|\\
     &\le 128s_j\big(1+((z-x+Bq)/\rho)^2\big).
 \end{aligned}
$$
这就核完了 (4) 的余量。左右改动都有正端部留白，退让只增大间隔。

每次费用不超过 $2 K G(\rho)L/\rho$，非空次数至多 $C\log(2+L/m)$。对两张表各取一条这样的退让链，终点各自低于逐点共同较小值。取这份共同较小值作 $z$，两份 $N$ 都不超过各自的整链费用。由 $L=h|w|$ 得 (2)，进而有 (3)。在此没有使用长段的带符号下界。要以 (3) 推出[平静时的末端消失](../fixed/pulse.md#取等)，仍须控制实际局部替换、短步及长段的条带率。
