# 穿过一列体窗的普通桥在沿路和外邻点上几乎没有余图响应

**研究推导，待复核。** 取[开边增量](join.md#在命中下同时看多列窗)的临界长段、命中事件及支撑 $S$。本页把同一原图簇穿过多个体窗的事实用于[外邻响应集的覆盖](../amplitude/content.md)。这一用法无需全列尺度律，也无需段首四阶亏损下界或窗内剪裁。所用磁维数上界只须严格小于一。

## 逐窗约束

令 $f$ 是[多列窗 (4)](join.md#在命中下同时看多列窗)中的任意合格窗，即 $Q_r(v)$ 上的均匀概率，$n\asymp 2^k$。给定记录 $\omega$，令 $q=1-T$，$U$ 为 $S$ 外的格邻点集。固定
$$
   1-\alpha/2<d<1,\quad 0<\xi<1,\qquad
   B_d(\lambda)=\sup_{w,\ 1\le l\le r}
       (r/l)^d\,\lambda(Q_l(w)).
$$
$\alpha$ 取[超一次增长](after.md)中的指数。对任意支于 $S\cup U$、直径 $O(r)$ 的非负测度 $\lambda$，有
$$
   \boxed{\quad
      G_q(f,\lambda)\lesssim_{d,\xi}
                        a_r\, B_d(\lambda)\, n^{-\xi/4}.
   \quad}                                                           \tag{1}
$$
允许每窗依实际全程和时间挑不同的探针，外邻边须在初图中保留原格强度。特别地，在 $Q_{2r}(v)$ 内满足 $G_q(f,i)\ge t a_r$ 的已走点及外邻点能被格盒 $D_j$ 覆盖，使
$$
          \sum_j(\operatorname{side}(D_j)/r)^d
                          \lesssim_{d,\xi} t^{-1} n^{-\xi/4}.        \tag{2}
$$
故每个坐标方向上它们只占 $O_{d,\xi}(t^{-1}n^{-\xi/4})$ 比例的层。

令余图 FK 簇 $C$ 的两种质量分别为 $F_C=\sum_{i\in C} f_i r'_i$ 和 $W_C=\sum_{i\in C}\lambda_i r'_i$。设 $A$ 为原图中含整条桥的簇，$F_A=\sum_{i\in A} f_i r_i$ 使用原绝对值。先有
$$
     \tfrac12 G_q(f,\lambda)
       =\mathbb E_\omega\sum_C F_C W_C
       \lesssim \mathbb E_\omega\sum_{C\subset A}F_C W_C
       \le\mathbb E_\omega F_A\max_C W_C .                          \tag{3}
$$
对 $S$ 上的权，第二式直接成立。对 $j\in U$ 的权，仿[接合 (6)](../amplitude/entrance.md#接到原路只剩一个截断)但没有簇大小门槛。取 $x\in S$ 邻接 $j$，$C_j$ 为 $j$ 所在余图簇。若 $q_x\ge1/4$，余图 $jx$ 边有固定正开率，用正关联可给 $F_{C_j}r'_j$ 附加此开边条件。否则 $r_x-r'_x\gtrsim1$，且 $r_j=r'_j$。用相同正关联限制 $r'_j\ge1/2$，再以独立补开机会接入 $A$，同样只损失固定常数。这证明 (3)。

按[分散权的单簇高矩 (3)](../amplitude/content.md#测度型的单簇高矩)，任意充分大的偶数 $m$ 满足
$$
           \mathbb E_\omega\max_C W_C^m\lesssim_{m,d}
                                a_r^{m/2} B_d(\lambda)^m .
$$
这里仅用该证明的多层分盒。在每一层，余图互离多腿由横向 Wick 和未削弱图的二点放大，代入 $\sqrt{a_l/a_r}\lesssim (r/l)^{1-\alpha/2}$，取 $m(d-1+\alpha/2)>d$ 即可几何求和。单点层用 $\sqrt{a_r}\gtrsim r^{-1+\alpha/2}$。由[开边增量 (2)](join.md#在命中下同时看多列窗)，$\mathbb E_\omega F_A^2\lesssim a_r$，由该文 (4) 还有 $\mathbb E_\omega F_A\le n^{-1/4}\sqrt{a_r}$。取 $1-2/m\ge\xi$，在 (3) 作 Hölder 和一、二阶插值，得到 (1)。用[格盒树的分配](../amplitude/content.md#回到接合事件)，即在高响应点上放一份 $B_d$ 有界且总量至少为常数倍最小覆盖成本的测度，得到 (2)。

## 横移以后有高响应

由[开边增量 (2)](join.md#在命中下同时看多列窗)的删时项还能看见高响应位置如何接近这些坏层。每个合格窗内从 $S$ 各取一点 $z_j$，占据某一坐标方向连续 $r$ 层。令
$$
            h=\lceil r 2^{-\sigma N/4}\rceil .
$$
对每层将 $z_j$ 在层面内平移距离至多 $h$。存在固定 $c>0$，使除去 $O(n^{-1/2})$ 比例的层，每层至少一半平移点满足
$$
                           G_q(f,z_j+w)\ge c a_r .                  \tag{4}
$$
这是对给定记录的确定性陈述，容许所有线及方向。确实，$|z_j+w-v|\le 2r$，原图自由极限上 $G(f,z_j+w)\gtrsim a_r$。各层与各平移的点互异，平均损失至多
$$
    \frac{C}{r^4 h^2}\!
          \sum_{i,j\in Q_{2r}(v)}(G-G_q)(i,j)
         \lesssim (r/h)^2 2^{-\sigma N}a_r\lesssim n^{-1/2}a_r ,
$$
此处 $Q_{2r}(v)\subset D$。必要时先在充分大自由盒逼近这些固定的初图读数。两次 Markov 给 (4)。

因 $d<1$，(2) 对 $t=c$ 的投影控制与 (4) 同时适用在大多数层。特别是 $h=1$ 而沿轴平移到四枚格邻点及原点时，五个位置仍互异，平均损失也满足上式，由此排除 $h=1$ 的长段。一般 $r$ 相对于 $n$ 可以任意大，(4) 只把响应从外邻点推到相对厚度趋零的管内，尚缺把这些高响应簇接回原路的代价估计。
