# 不同键强的两块条件二点之间的精确恒等式

研究推导，待复核。任意固定有限 $N=k+l$，$k,l\ge1$，有限无自环铁磁图，零场。固定原图的键强表 $J$。$q_i$ 为第一块平方长度，$\mu$ 为这张表在原图的律。给定 $q$ 后，两张单位角图独立，第一张的边强取 $A_{ij}\sqrt{q_iq_j}$，第二张取 $B_{ij}\sqrt{(1-q_i)(1-q_j)}$。$A,B$ 可以分别离开 $J$，不改 $\mu$。用 $K^A,H^B$ 表示两张图内一根轴的实际二点，即已带两端半径。记
$$
 \begin{aligned}
    d_i(A)&=\frac{k}{q_i}\sum_j A_{ij}K^A_{ij},&
          e_i(B)&=\frac{l}{1-q_i}\sum_j B_{ij}H^B_{ij},\\
    D_i&=d_i(A)-d_i(J),& E_i&=e_i(B)-e_i(J).
 \end{aligned}
$$
按对称矩阵记键强，每条无向键在作用中仍只计一次。$D_i,E_i$ 的定义按根点的邻边求和，无因子二。

## 两个温度

有逐项的矩阵等式
$$
 \boxed{\qquad
     \mu[K^A-H^B]=\mu\!\left[
          K^A\big(A-B-\operatorname{diag}(D-E)\big) H^B
                          \right] .
       \qquad}                                                       \tag{1}
$$
右边用矩阵乘积。选择 $A=J$ 或 $B=J$ 不要求另一块的原角模型满足 Ginibre。各处的 $D,E$ 会读取整张相应角图，因此即使只改变一条边，一般仍有全图项。

取 $k\le2,\ B=J$，令 $A-J$ 逐项同号。设 $L$ 为 $A-J$ 的逐项绝对值，$\Delta K$ 为 $K^A-K^J$ 的逐项绝对值，$T_i=|D_i|$。对任一光滑非负递减表函数 $F(q)$，有
$$
 \boxed{\quad
   \mu[F\Delta K]
    +\mu[F K^A\operatorname{diag}(T) H^J]
    +2\mu[\Delta K\,\operatorname{diag}(-\nabla F)H^J]
                      =\mu[F K^A L H^J] .
          \quad}                                                     \tag{2}
$$
左边三项均逐项非负。特别地，额外倾向小活动振幅时，仍可用改动边两端的交叉项控制全部位置的 $T_i$。

## 一个定位推论

假设图的度数有上界，各原边强和新边强均在给定正紧区间内。对任意两端 $a,b$，有
$$
 \boxed{\qquad
  \mu\sum_i K^A_{ai} T_i H^J_{ib}
      \asymp
   \sum_{\{i,j\}} L_{ij}
          \,\mu\big[K^A_{ai} H^J_{ib}+K^A_{aj} H^J_{jb}\big].
      \qquad}                                                        \tag{3}
$$
常数与两端、图大小及各边增量无关。取一条边 $e=xy$，令 $A\to J$ 仅沿这条边改动，得到
$$
    \mu\sum_i K^J_{ai} H^J_{ib}\,
                  \partial_{J_e}d_i(J)
       \asymp \mu\big[K^J_{ax}H^J_{xb}+K^J_{ay}H^J_{yb}\big] .
                                                                    \tag{4}
$$
左边只对本张条件角图求导。等式也可在两个端点上乘任意非负权，再同时求和。这里的全分量断言只要求被改动的那一块至多二维。

## 单点微分

写 $Z_A,Z_B$ 为两块的条件角配分。第一块有
$$
  \left(2\partial_i+\frac{k-2}{q_i}\right)
                  (Z_A K^A_{ai})
       =Z_A\left[(K^A A)_{ai}+\mathbf1_{i=a}\right],                \tag{5}
$$
$\partial_i$ 是对 $q_i$ 的导数。事实上给定其余角，本点在半径 $r$ 上受场 $u$，均值的分子为
$r^2\Phi_{k+2}(r|u|)u/k$，其中 $\Phi_k$ 是球面单轴指数矩。对 $r^2$ 求两倍导数再加 $(k-2)/r^2$ 倍本身，恰得 $\Phi_k(r|u|)u$，逐个幂级数项即可。重合端点用 $K^A_{ii}=q_i/k$ 直接计算。第二块有相同公式，对应微分算子为 $-2\partial_i+(l-2)/(1-q_i)$，它作用于 $Z_B H^B_{ib}$。又
$$
       2\partial_i\log Z_A=d_i(A),\qquad
       2\partial_i\log Z_B=-e_i(B).
$$

原表密度 $p$ 正比于原两配分之积乘
$\prod_i q_i^{k/2-1}(1-q_i)^{l/2-1}$。代入 (5) 化简得
$$
 \begin{aligned}
    2p^{-1}\partial_i(p K^A_{ai}H^B_{ib})={}&
        (K^A A)_{ai}H^B_{ib}-K^A_{ai}(B H^B)_{ib}\\
     &+\mathbf1_{i=a}H^B_{ib}-\mathbf1_{i=b}K^A_{ai}
                          -(D_i-E_i)K^A_{ai}H^B_{ib}.
 \end{aligned}
$$
因两处二点各在相应零振幅端点按平方长度消失，乘回 $p$ 后端点为零。求和积分得 (1)。若先乘任意光滑 $F$，则 (1) 右侧在括号内乘 $F$ 后还要加上 $2K^A\operatorname{diag}(\nabla F) H^B$，左侧也乘 $F$。将此式的 $B=J$ 版本减去 $A=B=J$ 的版本，按改动方向统一符号。由 Griffiths 或 Ginibre，$K^A-K^J$ 及 $D$ 与 $A-J$ 同号，故得到 (2)。

## 交叉项的局部比较

对只改一处 $q_j$ 的任一块实际二点，若改后 $q_j\in[1/4,3/4]$，则新值至少是原值的固定倍数。说明任意块维数时的理由。两端不同的单位方向点积乘配分后，关于本点星形强度的同尺度变量有非负幂级数，其对数微分为插入两枚外腿后的本点平均入射副本数。由[单条标签路的星占用 (1)](../doubling/occupancy.md#无场多荷)，这个数有一致上界。实际带振幅的二点至多再多使用两枚端点因子。将该处半径缩小到原值的固定倍数，分子因此只损失固定倍数；若增大则不损失。分母的改变只在本点一颗星上。符号块可直接用奇偶展开，重合点直接用对角公式。这证明了所需的单点比较。原表单点落于中央区间的条件概率有一致正下界，因此在 $K^A_{ai}H^J_{ib}$ 及其它端点搭配的平均中，要求任一给定点 $q_j\in[1/4,3/4]$ 都只损失固定倍数。

当 $i,j$ 相邻且 $q_i,q_j$ 在中央区间时，$K^A_{ai}$ 与 $K^A_{aj}$ 互为固定倍数，由[邻点移动 (3)](../../../ising-to-o-n/work/continuity/cut.md#邻点移动)或 Ising 的 Griffiths 即得。对 $H^J$ 同理。因此 (2) 右边在 $F=1$ 时逐项等价于 (3) 右边，给出上界。反向对任一条改变边 $ij$，由 $k\le2$ 的角矩单调性，$T_i$ 中来自该邻点的一项至少为
$$
       \frac{k L_{ij}}{q_i}\min(K^A_{ij},K^J_{ij})
                         \ge c L_{ij} q_j .
$$
最后用单边磁矩的线性下界。逐边求和再按中央区间的比较去掉 $q_j$，即得 (3)。式 (4) 在有限图上直接取导数即可。

(1)–(4) 分别将两侧变温、单侧变温写成读同一原始振幅律的恒等式和估计。若还改变原始振幅律，新的对数密度会同时读两块的配分增量，(2) 中非负的额外导数项只处理递减的倾斜。
