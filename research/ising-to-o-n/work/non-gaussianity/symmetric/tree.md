# 在同一批二荷纪录上控制全部固定阶相遇矩

**研究推导，待复核。** 取[孤立近对](fusion.md)的临界全格模型、同窗普通桥和有空带的测量盒 $I$，任意固定 $N\ge3$。$R$ 满足
$$
     1<\rho<6/5,\qquad b_l\le C_0 (R/l)^\rho b_R,\qquad
                         b=b_R,\quad Y_R=R^3 b^2 .
$$
这页把[逐阶选纪录](moment.md)中的尺度条件改成**与阶数无关**的这一条。两条独立桥各自的时间记作 $T_i,T_i'$，可以在有限周期图先取任意热力学聚点，不要求 W。对每个固定 $p\ge1$，
$$
         \boxed{\qquad
            \mathbb E\left(\sum_{i\in I}
                        \frac{T_i T_i'}{Y_R}\right)^p\lesssim_p1 .
         \qquad}                                                    \tag{1}
$$
还有一个 $\alpha>0$ 只须依赖 $\rho$，使任意固定整数 $m\ge2$ 都有
$$
 \boxed{\qquad
       \sum_{\substack{x_1,\ldots,x_m\in I\\
                       \min_{a<c}|x_a-x_c|_\infty\le l}}
            \frac{(\mathbb E\prod_a T_{x_a})^2}{Y_R^m}
                       \lesssim_m(l/R)^\alpha ,
                                     \qquad 1\le l\le R .           \qquad} \tag{2}
$$
常数可另依赖固定模型和窗口。这里不主张 $p$ 增长时有指数矩。

## 用第二条桥的体积上界

固定整数 $m$，只需估 (1) 的整数阶。按[普通桥的局部时间 (4)](intersection.md#一访和高次时间)，任取 $s<3-\rho$，有
$$
      \nu_i=T_i'/(R^3 b),\qquad
      \nu(I)\le A,\qquad
      \nu(i+Q_r)\le A(r/R)^s,\qquad \mathbb E A^m\lesssim_m1.
                                                                    \tag{3}
$$
这里 $1\le r\le C R$，$A$ 允许依赖第二条桥。证明用[全部二进盒的并界](moment.md#只在相互分开的插入上付一个小幂)，该处的局部时间矩仅需 $\rho<3/2$。给定 $\nu$，对互异位置的部分只须求和
$$
               \sum_{\mathbf x\ {\rm 互异}}
                 \frac{\mathbb E\prod_a T_{x_a}}{b^m}
                                         \prod_a\nu_{x_a}.
$$
选择
$$
                     3\rho/2<s<3-\rho ,
$$
这恰在 $\rho<6/5$ 时有余量。用[每枚孤立近对的估计 (1)](fusion.md#结论)于第一份时间矩。

## 分层的费用

对固定位置组，在第 $j$ 层把距离不超过 $2^{-j}R$ 的标记相连取连通分量，$j\ge0$，再在顶部加一个包含全部标记的根。分量随层数增加而细分。记 $n_j$ 为分量数。若在该层有大小 $k\ge2$ 的分量，最近点因子要收 $k\rho$ 个二的幂次。若 $k=2$，可改成只收 $\rho$。确实在分量首次恰为这一对至最后一次仍为这一对的连续各层，两点的内部距离为 $r$，到其余标记的最小距离上截至 $R$ 为 $D$，层数至多 $1+\log_2(D/r)$。若 $r\le c_m D$，由 (1) 中的近对增益可扣除 $\rho\log_2(D/r)$。否则这样的层数本来就有固定上界。所有对总计只余依赖 $m$ 的常数。由此，若最后仍有非单点分量的层号为 $J$，第一份的上界至多
$$
       C_{m,\epsilon} 2^{\epsilon(J+1)}
        \prod_{j=0}^J\ \prod_{B\text{ 为第 }j\text{ 层分量}}
                           2^{a(|B|)},\qquad
         a(1)=0,\quad a(2)=\rho,\quad a(k)=k\rho\ (k\ge3).
$$
没有非单点分量时取 $J=-1$。

固定分层的组合类型及分裂层号，其 $\nu^{\otimes m}$ 质量至多
$$
              C_m A^m\prod_{j=0}^J 2^{-s(m-n_j)} .                   \tag{4}
$$
具体在每个分量保留最小编号为代表。若一分量在第 $j$ 层到第 $j+1$ 层分成 $k$ 份，从其代表向其它 $k-1$ 个新代表连边，每条边长度至多 $m 2^{-j}R$。第零层前根的分裂只付全盒质量。这样形成一棵树，按叶到根用 (3) 积分。每次分裂的 $k-1$ 条边各省 $sj$ 个幂次。按层重数，累计与 $\sum_{j=0}^J s(m-n_j)$ 相差至多 $s(m-1)$，即得 (4)。最小半径只需到一，$m 2^{-j}$ 超过固定盒径的几层并入常数。

对 $k\ge2$ 有 $s(k-1)-a(k)\ge c_\rho>0$，可用 $c_\rho=\min\{s-\rho,2s-3\rho\}$。因此每个非空层净省至少 $c_\rho$ 个幂次。严格分裂至多 $m-1$ 次，所以 $J$ 固定时组合和至多多付 $C_m(J+2)^m$。取 $\epsilon<c_\rho/4$，几何求和得所需的 $C_m A^m$。若指定某一对距离至多 $l$，则 $J\ge\lfloor\log_2(R/l)\rfloor$，仍可保留 $(l/R)^{c_\rho/2}$。最后平均第二条桥。

若有重复点，把相同点合并。用 $0\le T_i,T_i'\le1$，每少一个标记再付 $1/Y_R\lesssim R^{-(3-2\rho)}$，对余下互异点用刚才的全和估计即可。一个标记用一访上界，故 (1)、(2) 成立，可取 $\alpha=\min\{3-2\rho,c_\rho/2\}$。
