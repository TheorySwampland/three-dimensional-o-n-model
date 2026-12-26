# 指定不同开路触及一族集合的阶乘矩

**研究推导，待复核。** [接线点的计数](wire.md)给的是一阶量。其上界在任意一次抽路留下的余图上仍成立。因此可以逐条取样，得到指定不同开路的全部阶乘矩上界。本页用单份 XY 的实色配对表。

## 有限图

取非负纵场 $h=u+v$。用 $\mathscr P$ 表示全部场腿间的开路，用 $\mathscr C$ 表示一端属于 $u$、一端属于 $v$ 的开路。对任意非空顶点集 $A$，将其缩成一点。用[接线触及 (1)](wire.md#记号与结论)的记号，令 $\tau_A$ 为该点固定角与原纵场的相对角曲率，$M_A$ 为该点仍自由时的二倍荷磁化。定义
$$
 \begin{split}
     b_{\mathscr P}(A)
       &=\min\{\tau_A/2,\ \tau_A^2,\ (2+\tau_A^2)M_A\},\\
     b_{\mathscr C}(A)
       &=\min\{\tau_A/4,\ \tau_A^2,\ (2+\tau_A^2)M_A\}.
 \end{split}
$$
取任意 $k\ge1$，每个位置给一枚目标 $A_j$ 及类型 $\mathscr F_j\in\{\mathscr P,\mathscr C\}$，集合允许重叠或重复。则
$$
 \boxed{\qquad
     \mathbb E
       \sum_{\substack{\gamma_j\in\mathscr F_j\\
                         \gamma_1,\ldots,\gamma_k\ {\rm 互异}}}
          \prod_{j=1}^k\mathbf1_{\gamma_j\cap A_j\ne\varnothing}
                \le\prod_{j=1}^k b_{\mathscr F_j}(A_j).
 \qquad}                                                            \tag{1}
$$
交集指访问的顶点集，包含端点。选出的不同路径可以共用格点和几何边，但使用的配对段来自不同开路。

先对顶点乘任意 $p_i\in[0,1]$，把它们吸入边和非负场，仍使用单位圆上的积分。两条标签的场腿都保留标签，仅强度按本点振幅改变。在此图上使用[接线计数](wire.md#记号与结论)及其 (2)。缩点以后各条剩余边的强度和每个场强都不大于原图缩点后的值，常数内边可消去。由[相位单调性](../../lee/phase/rayleigh.md#标签相位与重定向)和普通 Ginibre，$\tau_A$ 及 $M_A$ 都不会增加。故在所有这种削弱图上，各类开路触及 $A$ 的条数期望都以原表的 $b$ 为上界。

现标出第一条路，在其两枚端头把选定的场腿改成显式横向腿，路的颜色从第一色改成第二色。类型 $\mathscr P$ 时从 $h$ 选有序两腿再除以二，类型 $\mathscr C$ 时从 $u$ 到 $v$ 选，不除以二。若要求还要标出其它不同的开路，先不动它们的颜色。按[实色抽路](vacuum.md#记号与抽路)抽去首路，余配对项的每一点额外积分权恰由余振幅给出。特别在保留余下路径事件时，同样能使用这个分解，因为 Beta 积分逐项还原局部配对系数，首路占用的边与场腿副本已经由其标号取出。固定首路和余振幅，余下指定各路的和就是削弱图中的同型期望。对 $k$ 归纳，费用乘上首路的期望上界，即得 (1)。

## 计数与分配

固定类型 $\mathscr F$，记 $N_A$ 是此类开路中触及 $A$ 的条数，$b=b_{\mathscr F}(A)$。对首路可用其真正的均值，所以有
$$
          \mathbb E(N_A)_k\le \mathbb E N_A\, b^{k-1},
          \qquad \mathbb E e^{t N_A}\le\exp[b(e^t-1)]\quad(t\ge0).
$$
这里 $(x)_k$ 是下降阶乘。更一般地对非负数 $w_j$，置 $W_\gamma=\sum_j w_j\mathbf1_{\gamma\cap A_j\ne\varnothing}$。展开乘积，用 (1) 得
$$
       \mathbb E\prod_{\gamma\in\mathscr F}(1+t W_\gamma)
         \le \exp\left(t\sum_j w_j b_{\mathscr F}(A_j)\right)
                                       \qquad(t\ge0).                \tag{2}
$$
这对每条入选路径只用一次 $W_\gamma$，并非同一路反复访问的指数矩。

例如 $A_1,\ldots,A_m$ 覆盖一张分离 $u,v$ 的割面，给每条贯穿任意选一枚它实际触及的集合，可依赖整张配对表。令 $N_j'$ 是选中 $A_j$ 的条数。于是对任意预定非负速度 $t_j$，
$$
       \mathbb E\exp\sum_j t_j N_j'
           \le\exp\sum_j b_{\mathscr C}(A_j)(e^{t_j}-1).             \tag{3}
$$
这是在 (2) 中取 $t=1,w_j=e^{t_j}-1$。若 $b_{\mathscr C}(A_j)\le b$，$N$ 是全体贯穿数，则对任意 $k\ge1$ 有
$$
     \mathbb E\sum_j N'_j\mathbf1_{N'_j\ge k}
                         \le \frac{m b^k}{(k-1)!}.
$$
实际上 $N$ 的概率母函数为相对角配分 $F_{uv}(c)/F_{uv}(1)$，因为把两类场腿各指向一个固定角时，每条贯穿给余弦 $c$，同端路仍给一。由[相对角乘积](../../lee/phase/angle.md#相对转角的零点)，$\mathbb E N=T$ 且 $\operatorname{Var}N\le T$。因此若 $T\to\infty$ 且 $m b^2=o(T)$，任何上述分配均有 $1-o(1)$ 比例的贯穿独占所选集合，依概率成立。当前仍需控制临界尺度上整片目标的 $b$，以及同一条贯穿在不同割面上的分配。
