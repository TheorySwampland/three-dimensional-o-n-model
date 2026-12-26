# 秩二贡献对应的定向连通事件

研究推导，待复核。用[外图分解](basin.md)的有限图及其记号，本页辨认式 (1) 中的 $k=2$ 部分。这里的路径是实球面高温展开中的配对路径，允许重复访问。被动坐标可为空。

## 同一份带标签的配对图

取 $X,Y$ 为活动块的前两根轴，$X_i,Y_i$ 读的是原自旋分量，$Y_T=\sum_x Y_x$。依次展开
$$
                   \mathcal A_{ij}=\langle X_i X_jY_T^2\rangle .
$$
先留住[添行](row.md#一阶样本和加行规则)中的余坐标 $y$，活动方向 $u$ 在 $S^{m-1}$ 上。把活动指数按普通点积展开，边副本多重图记为 $F$。在各点取实球面偶矩配对。共有两条带标签的开迹
$$
             \sigma:i\longleftrightarrow j,\qquad
             \eta:p\longleftrightarrow q ,
$$
其中 $p,q$ 按有序对求和，对应 $Y_T^2$。因为两轴正交，端点次序被强制。同址的标签按编号区分。每个闭圈给 $m$，每点 $b$ 次配对给 $1/\prod_{l=0}^{b-1}(m+2l)$，外腿各带该点的 $h$。全部非负质量包括原配分的逆因子，记作 $\mathcal A_{ij}[\cdot]$，不再除以 $\mathcal A_{ij}$。

将 $F$ 每条边都视为双向可走。另外在每条原边 $xy$ 上，给 $x\to y$ 及 $y\to x$ 分别添独立 Poisson 箭，均值都是 $J_{xy}h_x h_y/2$。给定 $y$ 后这些箭独立于 $F$ 和配对。记 $\eta\rightsquigarrow\sigma$ 为从 $\eta$ 到 $\sigma$ 的有向可达，包括两路径本身有公共点。则
$$
 \boxed{\qquad
      \Omega_2(Q_{ij})=\mathcal A_{ij},\qquad
      \Omega_2[Q_{ij}\mathbf1_{\{k=2\}}]
                  =\mathcal A_{ij}[\eta\rightsquigarrow\sigma].
             \qquad}                                               \tag{1}
$$
可达性允许用所有闭圈及附加箭，不能将此事件缩成两条开迹直接相交。

## 从矩阵到边数和行数

第一式还可在取定投影长度、固定每边的列数、固定各处行数后逐项看出。先用[行分布 (1)](collision.md#一份随机矩阵)，把 $z=X+\mathrm iY$。令
$$
      L=\langle z_i z(\mathbf1)\bar z_j\bar z(\mathbf1)\rangle,\qquad
      n_{ij}=\langle z_i z_j\bar z(\mathbf1)^2\rangle .
$$
四阶张量的三种缩并给
$$
            L=4\mathcal A_{ij}+n_{ij}/2,\qquad
            n_{ij}=8\langle X_i Y_j X_TY_T\rangle .
$$
这些式子只须活动块的转动对称。矩阵侧有 $Q_{ij}=2a_i a_j(1+\xi_i\cdot\xi_j)$，故
$\Omega_2(Q_{ij})=L/4-n_{ij}/8$，归一常数见[两阶质量 (3)](row.md#两阶的质量和核)。这一步也可用任意非负端窗代替全一表，只须两侧都用同一表。

为保留行数，固定[逐边一列 (1)](../inequality/incidence.md#每条边给一列)中原边的各副本数，给每个点一个正参数 $t_x$。把活动单位方向换成 $\sqrt{t_x}u_x$，包括每个外腿，单份副本因子改为
$$
        \frac{t_x+t_y}{2}+\sqrt{t_x t_y}\,u_x\cdot u_y .
$$
该推导中的高斯场及端窗均逐点乘 $\sqrt{t_x}$。所以矩阵侧每项只多出 $\prod_x t_x^{d_x}$，公共的原配分逆因子始终不变。对这个张量用上段等式并逐系数读取。在自旋侧，选择点积的副本给 $F$，选择 $t_x/2$ 的副本给一支指向 $x$ 的箭。恢复原指数求和时，这些单端副本恰为前述两向 Poisson 表，指数中的 $-J_{xy}h_xh_y$ 提供归一化。总副本图 $n$ 就是 $F$ 和这些单端副本的并。行数则为
$$
                d_x=\frac{\deg_F(x)+b_x}{2}+\#\{\text{指向 }x
                                                 \text{ 的附加箭}\},
$$
$b_x$ 是在 $x$ 处四个标签中的个数。这里只断言这些离散记录在两种正测度下的分布相同，不给定一份具体高斯表读取实配对。

对任何 $A\supseteq\{i,j\}$ 因而有
$$
       d(A)-n(A)=1+\frac{|\partial_F A|
                       +\mathbf1_{p\in A}+\mathbf1_{q\in A}}2
                  +\#\{\text{从外面指入 }A\text{ 的附加箭}\}.          \tag{2}
$$
若有一个这样的 $A$ 使右侧为一，它包含 $\sigma$、不含 $\eta$ 且无入边。反之若 $\eta$ 不可达 $\sigma$，取所有能到达 $\sigma$ 的点正有以上性质。用[最小余量 (2)](basin.md#行数的最小余量)，二阶下最小值为一或二，证明 (1)。

## 另选附加箭时的精确式

若只问[外图分解 (1)](basin.md#结论)中的差，可以不受 Poisson 分布约束。以下也适用于 $N=2$，甚至可取任意整数 $2\le m\le N$，不需要关联矩阵存在。

给定余坐标后任选一份与配对图独立的有向图 $D$，也可以取空图。用 $D$ 替换上面的附加箭，定义可达事件 $\mathcal R_D$。另以 $\mathcal B_{ij}$ 表示仅插 $X_i X_j$ 并同样抽 $D$ 的未再归一配对测度，总质量 $G_{ij}/N$。在后一张图用 $O$ 表示不能沿 $F$ 和 $D$ 到达 $i$ 或 $j$ 的点。则
$$
 \boxed{\quad
   \Gamma(G^\star_{ij}-G_{ij})
        =\tfrac N4 n_{ij}+N^2\mathcal A_{ij}[\mathcal R_D]
            -N\,\mathcal B_{ij}\!\left[
                               \Gamma-\tfrac Nm\gamma_O(h)\right] .
       \quad}                                                       \tag{3}
$$
确实固定 $D,y$ 后枚举 $V\setminus O$。这一集合中各点能在内部到达 $i$ 或 $j$，$D$ 没有跨入的边，$F$ 没有任何跨边。只要 $\eta$ 不可达，$\eta$ 必须完全在 $O$，余下的 $O$ 内配对无约束。故与同一集合下的 $\mathcal B_{ij}$ 比，恰增加 $\gamma_O(h)/m$。用 $N^2\mathcal A_{ij}=\Gamma G^\star_{ij}-N n_{ij}/4$ 得到 (3)。特别 $D$ 取空时，$\mathcal R_D$ 只问两条开迹在普通无向 $F$ 中是否属于同一连通分量，不再需要人为增加的箭。任意增添箭时，连通项的增长被外图项精确抵消。

## 两个不花额外距离的接触

有
$$
 \boxed{\qquad
     \mathcal A_{ij}[\eta\text{ 到达 }i]\le n_{ij}/8,\qquad
     \mathcal A_{ij}[\eta\text{ 到达 }j]\le n_{ij}/8 .
         \qquad}                                                    \tag{4}
$$
这里只沿 $\eta$ 自身行走。在 $\eta$ 从 $p$ 出发第一次访问 $i$ 的位置，将通往 $q$ 的尾段与从 $i$ 的第一枚标签到 $j$ 的整条 $\sigma$ 互换。于是 $p$ 连 $j$，$i$ 连 $q$，只需改两对配对，闭圈数和全部访问数保持。把 $i,q$ 的标签取为 $X$，$p,j$ 的取为 $Y$。在新图中从 $p$ 到 $j$ 的第一次访问 $i$ 正是换接点，故单射。求和后用上面的 $n_{ij}$ 等式。另一端相同，遇零步也按标签编号操作。

所以在三维周期中对任一近邻键，(3) 中这两种直接接触给出的贡献已是 $O(\chi_L^2)$。余下的连通可能只经过闭圈，也可能在两条开迹的内段发生。这里不把一次未指定位置的换接当成单射。
