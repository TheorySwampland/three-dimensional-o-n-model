# 对整条路径的所有子区间作递推

研究推导，待复核。取[场腿路径](bridge.md)和其中的弱场同阶序列，$u=M^{1/5}$，$h\asymp u^{11}$。以下把两种方向放在同一个非负矩阵里。矩阵中的点是**访问编号**，同一物理点的多次访问各占一行。即使丢掉近处所有增量，剩余矩阵的平方和仍须以正概率至少是对数阶。

## 端点读数

给 $0\le p,q\le n$，记 $I(p,q)$ 为两个编号间的闭区间，允许 $p>q$。以下两张表可任取其一，
$$
        Z_{pq}=m_{x_p}(a^{I(p,q)})^2
            \qquad\text{或}\qquad
        Z_{pq}=\sqrt{Q_{x_p}(a^{I(p,q)})}.
$$
只释放区间内的额外平方长度。令 $S_p=\max\{Z_{p,0},Z_{p,n}\}$，并在 $p\ne q$ 时写
$$
        e=\operatorname{sign}(q-p),\qquad
        d_{pq}=Z_{pq}-Z_{p,q-e}\ge0 .
$$
两张表均满足
$$
 \begin{aligned}
    \mathbb E_\sigma\sum_p Z_{pp}^2 &\le C u^4,\\
    \mathbb E_\sigma\sum_p S_p^2 &\le C,\qquad
               \Pr_\sigma\left(\sum_p S_p^2\ge c\right)\ge c,\\
    \mathbb E_\sigma\sum_p\left(
           \sum_{\substack{q\ne p\\x_q-x_p\in B}}d_{pq}\right)^2
       &\le C u^4 |B|
 \end{aligned}                                                       \tag{1}
$$
对任意确定的位移集合 $B$ 成立。

设 $\mathscr E$ 是任意选定的保留项，可依赖路径和全部半径。定义
$$
  D_p=Z_{pp}+\sum_{q:\,(p,q)\notin\mathscr E,\ q\ne p}d_{pq},
    \qquad
  J_{pq}=\begin{cases}
    d_{pq}/Z_{q,p+e}, &(p,q)\in\mathscr E,\\
    0,&\text{其它}.
  \end{cases}
$$
只保留 $p\ne q$，$Z_{q,p+e}$ 是从对端 $q$ 看**少了 $p$** 的区间。正场下分母几乎处处为正。逐路径有
$$
        \boxed{\qquad
          \sum_p S_p^2\ \le\
              4\exp\left(2\sum_{p,q}J_{pq}^2\right)
                          \sum_p D_p^2 .
              \qquad}                                              \tag{2}
$$
因此取 $B=\{z:|z|_\infty\le u^{-1}\}$，只保留 $x_q-x_p\notin B$ 的项，则
$$
       \boxed{\qquad
          \Pr_\sigma\left(\sum_{p,q}J_{pq}^2
                                  \ge c\log(1/u)\right)\ge c .
             \qquad}                                               \tag{3}
$$
半径还可换成 $u^{-\alpha}$，固定 $0<\alpha<4/3$，常数允许改变。两张表在同一正概率事件上都可满足 (3)。

## 起点与总量

由圆周的 $m_i^4\le Q_i$，上界只需处理 $Q_i$。两端 $S_p^2$ 的总量上界是[两个方向的总量 (2)](bridge.md#两个方向上的总量)及反向不变性。对下界，按该文 (6) 在以 $\kappa_p$ 加权的概率中取固定正质量的访问。在这些访问上 $m_{x_p}(a^{[p,n]})\ge cu$，$\kappa_p\le C u^4$，故 $S_p^2\ge c'\kappa_p$。合格访问的 $\kappa_p$ 之和期望有正下界，二阶矩由 $H_+$ 控制，故它超过一个固定正数的概率有正下界。这同时适用于两张表。

先看完全没有释放的 $Q_{x_p}(a^0)$。由[桥式 (3)](bridge.md#两个方向上的总量)和平移，
$$
     \mathbb E_\sigma\sum_p Q_{x_p}(a^0)
                =\frac{P_i^\circ(w_i Q_i)}{hM}
                \le \frac{C M^4}{hM}\le C'u^4 .                     \tag{4}
$$
中间的估计也允许 $w_i$ 换成任意 $w_j$，更一般地
$$
             P_i^\circ(r_j^{-1} w_j Q_i)\le C M^4,\qquad
                        r_j=\sqrt{a_j}.                            \tag{5}
$$
确实把 $Q_i$ 恢复成 $A_i$，连同 $r_j^{-1}$ 的代价按[半径和度数](volume.md#半径和度数)吸收，允许 $i=j$。接回前缀后是三枚 $i$ 处同号腿和一条正交补路径，后者到场端。普通度数矩处理后对正交补末端求和，由复转动或直接把这条路也赋予同号标签，上界为 $C M^4$。

只释放第 $p$ 对时，在 (1) 的路径律内固定该点活动平方半径和 $b_p$ 的和，并给定其它块的长度。这个和在两对坐标间按均匀比例分配，积分掉方向后密度比仍在统一正界之间，因为局部作用有界。保留至少一半在原有活动平面的事件上，$Q_{x_p}(a^0)$ 至少为 $Q_{x_p}(a^{\{p\}})$ 的固定正倍。事实上沿单点半径放大至多 $\sqrt2$ 倍，角荷二分子按[固定余荷的占用矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)至多改变固定倍，配分也一样。用在 (4) 即得初值上界。

## 附近的全部释放

对固定 $p$ 的任一方向和任意一组所选增量，因 $Z$ 非负不减，
$$
         \left(\sum_{q\text{ 选中}}d_{pq}\right)^2
              \le \sum_{q\text{ 选中}}
                          (Z_{pq}^2-Z_{p,q-e}^2).
$$
先按 $q>p$ 求和，右端用[释放顺序 (5)](bridge.md#相反的释放顺序)处理，取测试 $F=Q_i$ 或 $m_i^4$。两者均有
$$
                0\le a_j\partial_j F\le C Q_i .
$$
这是对点 $j$ 接触的角边和场取齐次导数，角荷一或二分子的局部次数均值有界。$i=j$ 时还包括显式半径的幂。由 $T_{ij}\le r_j$，单个位移在 (1) 末行的费用至多是 (5) 除以 $hM$ 再乘固定常数。另一方向把整条路径反向即可。

## 严格缩短区间

令 $R_p=\sum_q J_{pq}^2$。从 $p$ 沿指定方向到 $b$，逐项累加 $d_{pq}$，Cauchy 给
$$
       Z_{p,b}^2
           \le 2D_p^2+
                  2 R_p\sum_{q\in I(p,b)\setminus\{p\}}
                              Z_{q,p+\operatorname{sign}(b-p)}^2 .
$$
每个余项都落在严格短的区间里。在起始方向 $p\to n$ 的展开中，第一次取的是全部选中编号中的最小者，第二次取剩余中的最大者，第三次再取剩余的最小者，如此交替。故给定选中的编号集合和最后用于 $D$ 的编号，次序唯一。起始方向 $p\to0$ 同样成立。所以对起点和两个方向求和，至多为
$$
                  4\sum_p D_p^2\prod_l(1+2R_l),
$$
证明 (2)。用 (1) 控制舍去项，所述半径 $u^{-1}$ 时 $\mathbb E_\sigma\sum_p D_p^2\le Cu$，于是在原正概率事件的大部分上可取 $\sum D_p^2\le u^{1/2}$。这给 (3)。

## 用什么估计核

在 $i=x_p$、$j=x_q$ 不同的情形，沿加入第 $q$ 对的连续参数 $v$，写 $X,Y,U,W,B$ 为[反号比较](../pressure/cross.md#两处的反号比较)中的单位角读数，$V_{ij}=C(2,-2)$。由双角 Gram 有 $X^2 W^2\le V_{ij} B$。按[径向导数](volume.md#条件角上的四个读数)可得
$$
     \partial_j m_i^2
                      \le C\,r_i^2 r_j^{-2}\sqrt{V_{ij} B}.
$$
这里 $B=Q_j(a)$ 至多为反向加入整个区间 $I(q,p)$ 后的 $Q_j$。若用此界代入第一张表，须留意 (2) 的分母取在少了一次访问的区间，且是 $m_j^2$。第二张表的分母能读到二次谐波，但其分子也变成了二次谐波的增量。以上论证没有把两张表的分子、分母任意拼接。还缺一个与同一张表或耦合递推相容的平方和上界。
