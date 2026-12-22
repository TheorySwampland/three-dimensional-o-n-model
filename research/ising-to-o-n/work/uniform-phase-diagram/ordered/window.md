# 纵向磁窗的任意阶矩与局部二次逼近

沿用[有序相纵向系数](coefficient.md)的三维最近邻模型、有限整数 $N\ge2$、固定 $m>0$ 和齐次场 $h\ge0$。$h=0$ 用磁化沿 $T$ 的纯态。写 $z$ 为横向向量，$[U]$ 为 $U$ 减去本态均值。以下为研究推导，待复核。

取 $R\ge1$，实表 $|f_i|\le1$ 支在边长至多 $R$ 的立方体内。记
$$
        T(f)=\sum_i f_i T_i,\quad z_f(B)=\sum_{i\in B} f_i z_i,
                      \quad z(B)=\sum_{i\in B}z_i .
$$
在任一对齐格轴的边长 $n$ 立方体铺砌上，置
$$
     G_n(f)=-\frac1m\sum_B
             \left(\frac{z_f(B)\cdot z(B)}{|B|}
                      -\frac{\overline f_B |z(B)|^2}{2|B|}\right).
$$
若 $f$ 在每个块内常值，这就是[用过的负平方](coefficient.md#一在每个小块扣掉横向平方)乘该常值。第二项保证即使 $f$ 在每个块内振荡，分部后仍消掉正确的块和。

## 结论

对任意固定 $1\le p<\infty$，一致有
$$
                \|[T(f)]\|_p\le C_p R^2                              \tag{1}
$$
于所有充分小的 $h\ge0$。若 $h R^2\le C_0$，$1\le n\le R$ 为二次幂，另有
$$
  \boxed{\quad
        R^{-2}\|[T(f)-G_n(f)]\|_p
              \le C_{p,C_0}\left(\sqrt{n/R}+\frac{\sqrt R}{n}\right).
       \quad}                                                        \tag{2}
$$
特别 $n\asymp R^{2/3}$ 给 $O(R^{-1/6})$。两个结论都先在固定 $R,h>0$ 取体极限。零场由固定 $R$ 后 $h\downarrow0$ 得到，无须在 $h=0$ 的有限环面选择方向。

## 一　任意源的块和

先在充分大的二次幂环面计算，取 $hV\ge L$。写
$$
   F_f=\sum_i f_i m_i,\qquad b_i(f)=m_i\partial_{z_i}F_f,\qquad
      a_i(f)=\sum_j f_j\operatorname{Cov}(T_i,T_j\mid z).
$$
[纵向导数的估计](force.md)对任意这样的 $f$ 有如下读法。以下每个固定阶 $q$ 的常数都可依赖 $q$。用 $D$ 表示支撑立方体，有某个 $\kappa>0$ 使
$$
 \begin{aligned}
   \|b_i(f)/m_i\|_q+\|a_i(f)/r_i\|_q
                              &\le C_q e^{-c_q\,\mathrm{dist}(i,D)^\kappa},\\
   \|r_i\partial_{z_i}b_j(f)\|_q&\le C_q e^{-c_q\,\mathrm{dist}(i,j)^\kappa}.
 \end{aligned}                                                       \tag{3}
$$
事实上在该文第一节将显式局部项乘 $f_i$，其余逐个协方差乘 $f_j$，第一行即来自求和前的距离尾。第二节的各项也只多一个模至多一的系数。

将该文 (6) 的完整自旋测试取成 $T(f)$，有
$$
      \mu\sum_i (b_i(f)+f_i z_i)\cdot w_i=\mu\sum_i a_i(f)g_i(w).
$$
因此对各边至多为 $l$ 的长方体 $C$，仍有
$$
    \left\|\sum_{i\in C} (b_i(f)+f_i z_i)\right\|_q
                   \le C_q l^2,\qquad
    \left\|\sum_{i\in C} b_i(f)\right\|_q\le C_q l^{5/2}.              \tag{4}
$$
首式在该文的 $2k$ 次矩估计中仍只计体积和边界。次式用 $\|z_f(C)\|_q\le C_q l^{5/2}$。后者可以把测试放到同边长的立方体上，对每个横轴给定其余坐标及本轴绝对值后，所有符号单项式均值非负，故有界表的偶次矩不超过整块和的偶次矩。整块用[周期位移与全图旋转](force.md#三对完整自旋和投影分别分部)，边长与 $L$ 可比时也可在各轴分成有界个较短区间。

还可先把 $T(f)$ 换成 $F_f$，有
$$
                           \|T(f)-F_f\|_q\le C_q R^{3/2}.            \tag{5}
$$
给定 $z$，作偶阶中心矩的累积量分拆。任一固定阶数 $k\ge2$ 的条件累积量，其各固定阶范数至多 $C e^{-c d^\kappa}$，$d$ 是这些点的直径。将点按距离小于 $d/(2k)$ 连边，必可分为两组相隔至少 $d/(2k)$。将累积量展开中跨组的每个矩换为两组矩的乘积，结果为零。逐项误差用符号正关联与[截断二点尾 (4)](force.md#一在一个点先求和)，因为支撑大小固定。$d=0$ 直接用有界性。对乘积用 Hölder，所以每个分拆块的位置求和只需 $C|D|$。中心化后无单点块，给出 (5)。

## 二　求和到全图

用[任意阶分部 (1)](weighted.md#结论)于 $F_f$，其中 $q=2p$，先取 $p\ge2$。按 (3)，第一项至多 $C_p R^{3/2}$。写 $b(C)=\sum_C b_i(f)$。对 $l\le R$，
$$
                 \sum_{C\in\mathcal B_l}\|b(C)\|_q^2
                               \le C_q R^3 l^2 .
$$
与 $D$ 的距离不超过 $l$ 的块至多 $C(R/l)^3$ 个，用 (4)。其余块用 (3) 和块内 Cauchy，贡献至多 $C l^3 R^2$，因为 $D$ 外的距离尾总和至多 $CR^2$。对 $l>R$，与 $D$ 相交的有界个块只在 $C\cap D$ 用 (4) 的 $R^{5/2}$ 界，交集如跨缝可分成有界个长方体。所有块在 $D$ 外的部分合计仍至多 $C_q R^2$，故
$$
                \sum_{C\in\mathcal B_l}\|b(C)\|_q^2\le C_q R^5 .
$$
于是两侧的级数分别按 $R^{3/2}l^{1/2}$ 和 $R^{5/2}l^{-1/2}$ 求和，合计至多 $C_p R^2$。全图余项在 $L\to\infty$ 时趋零。加上 (5) 以及固定支撑的正场极限即得 (1)。

## 三　小块上的扣除

现在取 $U=F_f-G_n(f)$，在所用层级中选定 $\mathcal B_n$。它的分部系数在每块 $B\in\mathcal B_n$ 内为
$$
          b_i^*=b_i(f)+\frac{m_i}m
                  \left((f_i-\overline f_B)\overline z_B
                                      +z_f(B)/|B|\right) .           \tag{6}
$$
新增项只在与 $D$ 相交的块内出现，除去 $m_i$ 后有 $C_q n^{-1/2}$ 的各阶范数界。故在 $l\le n$ 的子块中，(4) 次式仍成立，因为 $l^3 n^{-1/2}\le l^{5/2}$。这一级以下连同 (3) 的起点移动项，总共只付 $C_p R^{3/2}\sqrt n$。

在每个 $n$ 块上，(6) 的和是
$$
   \sum_{i\in B}(b_i(f)+f_i z_i)
       +\frac{\overline z_B}m\sum_{i\in B}(f_i-\overline f_B)m_i
       +\left(\frac{\sum_B m_i}{m|B|}-1\right)z_f(B).
$$
首项的 $q$ 阶范数至多 $C_q n^2$，后两项也有此界，按固定 $h$ 的环面上极限计。确实，对 $|g_i|\le2$，
$$
       \limsup_L\left\|\sum_{i\in B}g_i(m_i-m)\right\|_{2q}
                  \le C_q(n^{5/2}+n^3\sqrt h)\le C_{q,C_0} n^{5/2}.
$$
先用条件 Jensen 换成 $T_i$，去掉全图均值后用[高斯支配 (5)](torus.md#二块与全图之差)，带有符号表的 Green 能量用该文第三节的逐点上界求和；全图均值极限及[磁化增量](goldstone.md)控制余项。这样与横向的矩界合用即得。

故从 $n$ 到 $R$，每个 $l$ 块的和在包含 $D$ 的 $n$ 块覆盖内至多付 $C_q(l/n)^3 n^2$，这样的非空大块至多 $C(R/l)^3$ 个。代入[各级费用](weighted.md)给 $C_p R^{3/2}l/n$，按二次幂相加至多 $C_p R^{5/2}/n$。超过 $R$ 后，只须用总代价 $C_q R^3/n$ 乘 $l^{-1/2}$ 求和，也至多为 $C_p R^{5/2}/n$。覆盖外用 (3) 的 $O_q(R^2)$ 总尾，乘 $l^{-1/2}$ 从 $n$ 起求和，不超过同一上界。顶项仍由 $hV\to\infty$ 消失。所有取上极限的块估计只用于接触支撑的有限个 $n$ 块，在固定 $R,n$ 后可统一使用。补回 (5) 得 (2)。
