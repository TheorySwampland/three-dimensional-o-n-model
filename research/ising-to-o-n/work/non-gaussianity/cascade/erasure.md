# 对角标记与顺时擦环的互换

**研究推导，待复核。** 把[自由 XY 上的无序删除](../row/erase.md)和[对角标记](../arrival/hole.md)合用。给定普通桥擦环后的一条自避路，单点系数比给出擦环前的真实避开概率。多条桥顺次避开前面各自的擦环路时，擦环后的路径表有排列对称性。将多条同窗桥直接串接成一条，还可从这份表计算擦环后保留的串接边数。

## 一份标记表

取任意有限铁磁单位球面图，$N\ge2$，$\kappa=N/2$。用[割点页](join.md#用原图的度数和圈计数)的 $P(h)$ 和 $p_S$。若各点平方半径为 $q$，记
$$
   P_q(h)=\mathcal P_{J^{q}}(\operatorname{diag}(q_i h_i)),
          \qquad J^q_{ij}=J_{ij}\sqrt{q_i q_j}.
$$
$p_I(q)$ 是 $P_q$ 中 $\prod_{i\in I}h_i$ 的系数，故 $p_I(\mathbf1)=p_I$。记 $\partial_S=\prod_{i\in S}\partial_{h_i}$，$V$ 表顶点集。按普通桥的[实际时间规范](../arrival/puncture.md#有限图的正表示)，实轴取 $s^1$，端点 $a,b$ 的普通桥总质量为 $\mathbb E s_a^1s_b^1$，记 $\Pi_{ab}$，多桥指定配对只除一次真空配分。磁窗为非负窗，可以代替任一端，逐点加权。所有结论都允许零步路径。

对实际步列 $\omega$，记 $V(\omega)$ 为经过的顶点集，含两端。顺时擦环 $\operatorname{LE}(\omega)$ 从起点开始，每次取当前点的最后离开边，遇到终点即停。令 $\gamma$ 为一条从 $a$ 到 $b$ 的自避路，$S=V(\gamma)$，$J(\gamma)$ 是所有格步边权之积，则
$$
                \Pi_{ab}(\operatorname{LE}(\omega)=\gamma)
                                      = J(\gamma)p_S .              \tag{1}
$$
对非零质量的 $\gamma$，在此事件上取条件概率，写 $U=V(\omega)$，$q=\mathbf1-T^\omega$ 为扣除整条原桥实际时间后的剩余平方半径。则
$$
 \boxed{\begin{aligned}
     \frac{\partial_S P(h)}{p_S}
         &=\mathbb E\left[P_q(h\,\mathbf1_{V\setminus U})
                                      \mid\operatorname{LE}=\gamma\right],\\
    \frac{p_{S\cup I}}{p_S}
         &=\mathbb E\left[\mathbf1_{\{U\cap I=\varnothing\}}p_I(q)
                       \mid\operatorname{LE}=\gamma\right],
                                      \qquad I\cap S=\varnothing .
 \end{aligned}}                                                      \tag{2}
$$
第一行对任意实 $h$ 成立，第二行为其中的系数。特别地，令 $a_i=\mathbf1_{\{i\notin U\}}$，用 $K^q$ 表剩余球面图上[单位方向的真二荷相关](../arrival/hole.md#剩余半径)，$K^q_{ii}=1$。则在 $h=0$ 处
$$
 \begin{aligned}
       N\partial_i\log(\partial_S P)&=\mathbb E[a_i\mid\gamma],\\
       N^2\partial_i\partial_j\log(\partial_S P)
             &=\operatorname{Cov}(a_i,a_j\mid\gamma)
                   -\mathbb E[a_i a_j K^q_{ij}\mid\gamma].
 \end{aligned}                                                       \tag{3}
$$
确实避开的点上 $q_i=1$，分别用一、二阶系数即可。$i=j$ 直接用多仿射性。把这里的 $U$ 换成擦环路的 $S$ 不再给出这些公式。

## 避开硬点的擦环

沿用[径向配分的变换](../arrival/wedge.md#全阶的恒等式)，变换核为 $e^{-m\cdot q/2}$，记
$$
        L=\operatorname{diag}(m)-J,\quad
         \Delta_I=\det L_{V\setminus I,V\setminus I},
        \qquad K^I=(L_{V\setminus I,V\setminus I})^{-1}.
$$
$K^I$ 向 $I$ 上补零，与 (3) 的 $K^q$ 区分。取 $m_i$ 充分大。在变换以后，配分为 $\Delta_\varnothing^{-\kappa}$，一条裸桥的每次停留给 $1/m_i$，一步给 $J_{ij}$，故避开 $I$ 的桥和为 $K^I$。这些乘子是实际时间卷积的 Laplace 变换，未扣的平方半径上依旧放径向配分。若此份配分带 $p_I(q)$，其变换则为
$$
                         \Delta_I\Delta_\varnothing^{-\kappa-1}.
$$

设 $S\cap I=\varnothing$。将 $\gamma=(x_0,\ldots,x_l)$ 按顺时擦环展开，置 $S_j=\{x_0,\ldots,x_{j-1}\}$。在离开 $x_j$ 前可以先走 $x_j\to x_j$ 的任意闭步，避开 $I\cup S_j$。终点也保留这一闭步。由主子式公式
$$
 \sum_{\substack{\operatorname{LE}(\omega)=\gamma\\V(\omega)\cap I=\varnothing}}
                \mathrm{wt}_m(\omega)
       =J(\gamma)\prod_{j=0}^l K^{I\cup S_j}(x_j,x_j)
       =J(\gamma)\frac{\Delta_{I\cup S}}{\Delta_I}.                \tag{4}
$$
这里 $\mathrm{wt}_m$ 为变换后的裸桥权。乘上带 $p_I(q)$ 的剩余配分，分母消去，得到 $J(\gamma)$ 乘带 $p_{I\cup S}$ 的配分。取回平方半径 $\mathbf1$ 并除去原真空配分，得 (1)、(2)。和[标记表 (1)](../arrival/hole.md#真空标记)相同，给定标记的变换可按非负圈级数展开。在半径紧盒上，给定有限条路径和每点转移次数的权有实际时间单纯形分母，固定图的级数一致收敛，故逆变换在正正交域内逐点成立。

对任意 $a,b$ 定义 $B_{ab}(h)$ 为[一枚端窗标记](join.md#一枚端窗标记)的系数矩阵元，$B_f(h)=\sum_{ab}f_a f_b B_{ab}(h)$。由 (1)、(2) 还有
$$
     B_{ab}(h)
            =\sum_{\gamma:a\to b\ {\rm 自避}}J(\gamma)
                                       \partial_{V(\gamma)} P(h)
            =\Pi_{ab}\left[P_q(h\,\mathbf1_{V\setminus U})\right].
                                                                    \tag{5}
$$
确实在伴随元上沿简单路展开即可得第一式，亦可在 (4) 对所有 $\gamma$ 求和，用带一个 $K^I(a,b)$ 的变换。这时 $U$ 仍为擦环前的整条步列的足迹。

## 依次避开及任意标记的真实避开

取 $r$ 条指定配对桥，记作 $\omega_1,\ldots,\omega_r$。记事件
$$
              E_r=\bigcap_{i<j\le r}
                  \{V(\omega_j)\cap V(\operatorname{LE}(\omega_i))
                                        =\varnothing\}.
$$
在 $E_r$ 上指定各自的擦环为 $\gamma_1,\ldots,\gamma_r$，这些自避路的顶点集 $S_1,\ldots,S_r$ 两两不交。其未归一质量精确为
$$
          \boxed{\qquad
            p_{S_1\cup\cdots\cup S_r}\prod_{i=1}^r J(\gamma_i).
                     \qquad}                                       \tag{6}
$$
确实逐条用 (4)，其中 $I$ 为先前各 $S_i$ 的并，所有主子式相消。对任意非零的 (6)，在这一事件上取条件概率，(2)、(3) 同样成立，其中 $S=\bigcup_i S_i$，$U=\bigcup_i V(\omega_i)$，$q$ 扣除全部实际时间。证明只须在每次的禁集里再加入外部表 $I$。因此 (6) 及 (2) 的读数在交换桥及其端点时不变，虽然 $E_r$ 本身有先后要求。

还有一份不需要连线路径的解释。在 $S$ 的每点各取一条从它到自身的真实普通桥，用共同真空及指定配对。此时每条擦环都退化到该点，$E_{|S|}$ 只要求每条路避开已列出的根。总质量恰为 $p_S$，且对 $i\notin S$，
$$
     \boxed{\qquad \frac{N p_{S\cup\{i\}}}{p_S}
                  =\Pr\{\text{所有这些根闭步都未经过 }i\mid E_{|S|}\}.
                    \qquad}                                        \tag{7}
$$
特别是[剩余半径均值](../arrival/hole.md#剩余半径)也可在这里用硬避开概率来读。对两点则必须保留 (3) 中的真二荷项。

## 串接边数的尾概率

取 $n\ge1$ 条同窗 $f\to f$ 的指定配对桥，$f\ge0$，共同测度记 $\Pi_n$。在每条的终点和下一条的起点间放一条带记号的跳边，端点相同也仍放入，得到一条从首起点到末终点的步列。跳边只是连接原有的两次停留，不新增时间。对整条步列作顺时擦环，记保留下来的跳边数为 $K$。令 $E_1$ 为全事件。则
$$
      \boxed{\qquad
              \Pi_n\{K\ge k\}=\Pi_n(E_{k+1}),\qquad
                               0\le k<n .
            \qquad}                                                 \tag{8}
$$
这两件事一般不是同一事件。还可在两边同时保留所有桥合计的时间表。

先在任意正定参数使下述级数收敛的变换内计算。写 $D=f^{\mathsf T} L^{-1} f$，$D_S=f^{\mathsf T} K^S f$。记 $M_l$ 为 $l$ 条同窗裸桥在 $E_l$ 上的变换后总质量，**不含真空**。由 (4) 乘积求和，
$$
            M_l=\sum_{\boldsymbol\gamma}
                   J_f(\boldsymbol\gamma)
                                \Delta_S/\Delta_\varnothing ,
$$
其中 $\boldsymbol\gamma$ 遍历有编号的 $l$ 条互不交自避路，$S$ 为全部自避路顶点的并，$J_f$ 为各边权和各端窗值的乘积。右侧乘子在求和内再乘 $D_S$ 即得 $M_{l+1}$，因为最后一条原路只须避开 $S$。

给每枚跳边配变量 $z$，对跳边总数作生成式，则带记号的边阵为 $z f f^{\mathsf T}$。这是因为在那些边处断开，得到的每枚新端恰带一枚 $f$。两种边即使同位也保留记号。若顺时擦环后还剩恰好 $l-1$ 枚跳边，自避路已经被分成上面的一份 $\boldsymbol\gamma$。在所有被擦去的闭步里仍可走任意多枚跳边。将 (4) 的 $L$ 换成 $L-zff^{\mathsf T}$，用秩一行列式公式，生成式为
$$
          z^{l-1}\sum_{\boldsymbol\gamma}J_f(\boldsymbol\gamma)
            \frac{\Delta_S}{\Delta_\varnothing}
                        \frac{1-zD_S}{1-zD}
           =\frac{z^{l-1}}{1-zD}(M_l-z M_{l+1}).
$$
对 $l\ge k+1$ 求和恰为 $z^k M_{k+1}/(1-zD)$。取 $z^{n-1}$ 项就是 $M_{k+1}D^{n-k-1}$，即只要求头 $k+1$ 条满足 $E_{k+1}$ 的质量。再乘原来的真空积分并取逆变换即得 (8)。整个计算还可以只将裸路径里的 $m_i$ 替换成 $m_i+2v_i$，$v_i\ge0$，便在两边同时测试合计实际时间的 Laplace 变换。

在三维最近邻、[周期磁化率端点](../../continuity/endpoint.md)、W 下，取非负光滑紧支磁窗，按单色方差一确定 $f$，固定 $k<n$。以下先取偶周期热力学极限，再沿共同的磁高斯子列取格距极限。由[给出全部路径后的磁场集中](../saturation/center.md#结论)，给出前 $k+1$ 条以后，再开 $n-k-1$ 条同窗桥的条件质量在一次平均趋一，且 $\|\Pi_n\|\to1$。所以
$$
               \frac{\Pi_n\{K\ge k\}}{\|\Pi_n\|}
                          =\frac{\Pi_{k+1}(E_{k+1})}{\|\Pi_{k+1}\|}
                                        +o(1).
$$
这里允许先在足够大有限图上选对角列，不要求存在擦环路径的全序列极限。这个尾概率的独立性只针对固定 $n,k$ 的取限，尚未控制随格距增长的 $n$，也没有把硬避开改成两份独立连续轨迹间的事件。
