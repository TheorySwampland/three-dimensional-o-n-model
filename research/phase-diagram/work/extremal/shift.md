# 给一份整流独立追加一条路

研究推导，待复核。使用[带升维余核的流和](current.md)的记号。固定有限图和 $d\ge3$，各边时间 $t_e\ge T\ge1$，没有上界，也不限制时间比。以下常数可依赖图和 $d$，不依赖时间及荷数 $n\ge1$。记
$$
    l=d-1,\quad D_n=\lambda_{n+1}-\lambda_n=2n+l,\qquad
    \nu_n=D_n/\lambda_n,\quad
    U_n=\log h_{n+1}-(1+\nu_n)\log h_n .
$$
本页中 $D_n$ 只指谱隙，$\nu_n$ 只指上述比值。令
$$
    A(f)=\frac{B_n\prod_e B_{|f_e|}}
                    {\prod_v B_{m_v}}\Psi(f),\qquad
    \Pr(F=f)=\frac{e^{-\mathcal E(f)} A(f)}{Z h_n}
                     \quad(\partial f=n b).
$$
$A(f)$ 的荷数由散度决定。若 $f_*$ 是 $\mathcal E$ 的一个整数极小流，称它分流是指它不是一条简单路的 $n$ 倍。这里是代价最小，未把 $A$ 包进代价。

## 结论

有 $T_0,c>0$，凡 $T\ge T_0$ 且存在分流的极小流，
$$
                 \boxed{\qquad U_n\ge c/n .\qquad}                 \tag{1}
$$
另外任取 $n,T$ 都趋于无穷且有上述分流的列，有 $n U_n\to\infty$。没有分流时同一严格余量一般不成立，另见[一条路的改道](bypass.md)。

## 极小流附近的集中

有
$$
        \mathcal E(f)-\mathcal E(f_*)\ge
            \sum_e t_e |f_e-f_{*e}|\big(|f_e-f_{*e}|-1\big).
                                                                    \tag{2}
$$
确实 $f-f_*$ 拆成不反向的单位有向圈。把每一个单独加到 $f_*$ 后费用都不下降，合起来在同一边多出的交项由平方给出所写的量，绝对值项只使费用增加。$f_*$ 自身没有有向圈，因删圈严格降低费用。它是 $n$ 条同向使用各边的简单路之和。

由 $B_j\asymp (1+j)^{(d-2)/2}$ 及余核界，
$A(f)/A(f_*)$ 介于 $(1+|f-f_*|)$ 的固定正负幂乘常数之间。故 $F-f_*$ 有统一高斯尾，$\Pr(F=f_*)\ge c$，离散熵 $\mathsf H(F)$ 和各边方差之和均有界。特别若后者沿某列趋零，则 $\Pr(F=f_*)\to1$，因为各坐标为整数且上述原子有正底。

## 一条独立路

在实流 $\bar f=E F$ 中消去有向圈，剩下 $nI$，令 $P$ 为独立于 $F$ 的同向简单路，平均为 $I$。特别各边 $I_e$ 与 $\bar f_e$ 同号或为零，$u_e=|I_e|\le\min(1,|\bar f_e|/n)$。写
$$
       K=n\sum_e u_e(1-u_e),\qquad
                 V=\sum_e \operatorname{Var} F_e .
$$
有与时间比及荷数无关的常数使
$$
 \boxed{\quad n U_n\ \ge\
       n\,\mathsf I(P;F+P)+ c T V-C\log(2+K).\quad}                \tag{3}
$$
$\mathsf I$ 为互信息，在 $F+P$ 中每条边的有号流量相加。独立性使
$\mathsf H(F+P)-\mathsf H(F)=\mathsf I(P;F+P)$。把 $F+P$ 的分布用于 $(n+1)$ 荷配分的熵下界，减去 $F$ 自己在 $n$ 荷的等式，得
$$
 \begin{aligned}
 U_n\ge{}&\mathsf I(P;F+P)
          +\nu_n E\mathcal E(F)-E[\mathcal E(F+P)-\mathcal E(F)]\\
       &+E\log\frac{A(F+P)}{A(F)}
          -\nu_n\big(\mathsf H(F)+E\log A(F)-\log Z\big).
 \end{aligned}                                                       \tag{4}
$$

**代价差。** 一条边上令 $s=|\bar f_e|$。去掉 $t_e$ 以后，费用增量期望至多 $(2s+l)u_e$。原期望至少 $s(s+l-1)+\operatorname{Var} F_e$。对 $0\le s\le n$，直接有
$$
 \nu_n s(s+l-1)-(2s+l)s/n
                   =\frac{(l-2)s(n-s)}{n(n+l-1)}\ge0 .
$$
对 $s>n$ 用 $u_e\le1$ 及 $(2s+l)/(s(s+l-1))$ 递减。故第二项减第三项至少为 $\nu_n T V$。三分量在小 $s$ 必须保留熵或方差，因为这里 $l-2=0$。

**前因子的改变。** 对给定的 $f,P$，
$$
   \left|\log\frac{A(f+P)}{A(f)}\right|
         \le C\left[\frac1n+\sum_{e\in P}\frac1{1+|f_e|}\right].
                                                                    \tag{5}
$$
对 $B$ 因子只用相邻比 $B_{j+1}/B_j=1+a/(j+1)$。各访问顶点的 $m_v$ 至多改变一，且不小于任一相接边绝对流的一半。在 $\Psi$ 中换掉的每个 $L_{j,t}$ 差至多为 $C/(1+j)$，用[升维估计 (3)](current.md#读单边的平面角次数)。每个 $\nu_j$ 此处临时指原来升维坐标的概率，
其相邻两份的总变差也至多为 $C/(1+j)$，因密度比 $r^2(1+a/(j+1))$ 有相应上界。这些估计及 $\Psi$ 的正底给 (5)。由 (2) 的集中，
$$
     u_e E[(1+|F_e|)^{-1}]\le
           C u_e/(1+|\bar f_e|)\le C/n.
$$
故 (5) 在平均后至多为 $C/n$。

还有 $E\log A(F)\le C\log(2+K)$。取 $I$ 的一条分路 $P_0$，使 $n|P_0-I|_1\le2K$，其存在由直接取平均。消去的圈总长度带流量之和有统一常数界，因为 $|\bar f-f_*|_1\le C$，每个消去的有向简单圈至少从 $f_*$ 的支撑外或反向边上去掉相应流量。因此 $|f_*-nP_0|_1\le C+2K$。在 $nP_0$ 上全部 $B$ 因子恰相消，用 (2) 后的比值比较与集中即得。最后 $Z\ge1$，逐条加入边时，将原图两端权与该边核的球谐系数作内积，零次以外各项非负。这里用[角核的正性](../fieldpower/cable.md#球面热核边上的端点移动与两条出线)，不需多边同时给球谐系数定号。这样证明 (3)。

## 荷数趋于无穷

每一边都是上述互信息的一个下界来源。在 $P$ 中该边的使用指标为参数 $u_e$ 的 Bernoulli 变量，已知使用和不使用时，$F+P$ 在这条边上的两份边缘相差一个单位平移。
这两律的总变差至少是 $F_e$ 最大原子的质量，在该原子处比较分布函数即可，故至少为 $c>0$。对两份边缘相对混合律分别用 Pinsker，得
$$
               \mathsf I(P;F+P)\ge c u_e(1-u_e)
                  \quad\Longrightarrow\quad
               n\,\mathsf I(P;F+P)\ge c'K .
$$
反设 $n,T\to\infty$，$n U_n$ 有上界。选分流的 $f_*$。由 (3) 知 $K$ 有界且 $V\to0$。于是 $|\bar f-f_*|_1=o(1)$，消去的圈总量也只能为 $o(1)$，$|nI-f_*|_1=o(1)$。分流要求至少一条边上 $1\le |f_{*e}|\le n-1$。选这样一条边，令 $p=\min(u_e,1-u_e)$，则
$$
                       (1-o(1))/n\le p\le C/n.
$$
给定此边发生较稀有的那一支，$F+P$ 在相应的平移后原子上的概率趋于一。另一支在该原子质量趋零，故混合律的该原子概率也趋零。较稀有一支相对混合律的熵趋于无穷，已由这一个原子看出。再乘 $np$，得到 $n\,\mathsf I(P;F+P)\to\infty$，矛盾。

## 固定荷数

只须对固定 $n$ 排除 $T\to\infty$、$\limsup U_n\le0$ 的分流列。由 (3)，$V\to0$，可再取子列使 $f_*$ 不变。因此
$$
       h_n=(1+o(1))\,e^{-\mathcal E(f_*)}\,A_*(f_*),
        \qquad A_*(f)= B_n\prod_e B_{|f_e|}/\prod_v B_{m_v}.
$$
这里 $Z\to1$ 且 $\Psi\to1$，由所有热核趋于常数及[一致升维界](current.md#读单边的平面角次数)可见。把各边按 $f_*$ 的方向写成非负数。在 $f_*$ 的有向支撑上从 $x$ 走到 $y$，在每个访问点按各出边流量的比例选择，所得简单路 $P$ 具有 $E P=f_*/n$。现只在 $(n+1)$ 荷的流和中保留 $f_*+P$，不同路得到不同流。因此
$$
 U_n\ \ge\ \mathsf H(P)-\nu_n\log A_*(f_*)
     + E\log\frac{A_*(f_*+P)}{A_*(f_*)}
     +\nu_n\mathcal E(f_*)-E[\mathcal E(f_*+P)-\mathcal E(f_*)]+o(1).
                                                                    \tag{6}
$$
末两代价项合起来如上非负，$d>3$ 则至少为 $c_n T$，故只须处理 $d=3$。

此时 $a=1/2,\ \nu_n=2/n$。把 $A_*$ 写成每个 $v\ne y$ 上出边的 $\prod B_{f_e}$ 除以总出流量 $m_v$ 对应的 $B_{m_v}$ 的积。终点的 $B_n$ 抵消掉了。因 $B_{j+1}/B_j$ 递减，沿任一路增一使这个积不减。另有
$$
     \left(\frac{\prod_{e:v\to} B_{f_e}}{B_{m_v}}\right)^2
          \le\frac{m_v!}{\prod_{e:v\to} f_e!}
          \le\exp\!\left(m_v\,\mathsf H((f_e/m_v)_{e:v\to})\right).
$$
这里 $f=f_*$，未访问点贡献一。第一式由 $B_j^2 j!$ 的相邻比 $(j+1/2)^2/j$ 在 $j\ge1$ 上递增，
第二式用多项分布的一项不超过一。若有两条正出边，第二式严格。路 $P$ 到达 $v$ 的概率为 $m_v/n$，所以对所有点相加取路熵恰得
$$
                      (2/n)\log A_*(f_*)<\mathsf H(P).
$$
严格性来自分流。代回 (6) 即矛盾。固定次数和次数趋于无穷两种情形穷尽所有可能的违例列，证明 (1)。
