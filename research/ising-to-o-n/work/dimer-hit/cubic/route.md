# 沿置换圈消去与阶数无关的加权判据

## 结论

沿用[秩一方向检验](minor.md)的 $p,M,Q_A$。此处用正对角合同将 $A$ 的对角元全置一，$n$ 是矩阵阶数。任取 $\alpha>0$，$U,V$ 满足 $A^{-1}U,A^{-1}V\ge0$。有
$$
 \boxed{\quad
       V^{\mathsf T} Q_A(U)V\ \ge\
              (1+1/\alpha)\sum_i U_i^2 V_i^2 .
 \quad}                                                               \tag{1}
$$
以下给出三种足以保证 (1) 的条件，不主张无条件成立。

1. $\alpha\ge 3(n-1)$。
2. $A$ 的所有元素及 $U,V$ 严格正，并且
$$
     x=\max_{L\in\{U,V\}}\ \max_i\frac1\alpha
                        \sum_{j\ne i} A_{ij}\frac{L_j}{L_i}
                  \ \le\ \frac8{25}.                                  \tag{2}
$$
3. 更一般地，在同样的严格正条件下满足下文的 (9)。

第一条可通过下文的有限和略微改善。第二条允许固定 $\alpha$ 与任意大的 $n$，但取决于实际两个方向。例如 $U=V=\mathbf1$，$A$ 为 $(I-W)^{-1}$ 的对角归一化，$W$ 非负对称、行和恒为 $\epsilon<1$，且 $W$ 在顶点上传递的对称群下不变。此时两方向超调和，行和判据只须 $\epsilon/(\alpha(1-\epsilon))\le 8/25$。也可用相同的非对角小行和和两个方向各自的全局最大最小比控制 (2)，允许彼此不成比例的两个超调和方向。

证明将[两根置换圈的相接链](../../longitudinal-zero/bridge.md)用于不同的量。除两次微分的配对外，关键是先按每个圈减去一项各圈之和恒定的量。这样两个单圈之间的作用及一端是单圈的作用都不必估计。余项沿圈用一个望远镜和，估计时不需再乘圈长。

## 两种有向插入

先设 $A,U,V$ 各元素严格正。第一条中的退化情形最后把精度矩阵的非对角元小幅减小，再用正的方向系数逼近，作对角归一后取极限。对置换取概率 $\alpha^{\#\mathrm{cyc}(\pi)}\prod_i A_{i,\pi(i)}/p(A)$，记期望为 $\mathbb E$。对有向圈 $C$ 和 $L,H\in\{U,V\}$ 记
$$
  P_C=\prod_{i\to j\in C} A_{ij},\qquad
  F_{LH}(C)=\sum_{i\to j\in C}\frac{L_i H_j}{A_{ij}},
      \qquad b_{LH}(C)=\sum_{i\in C} L_i H_i,\qquad
      R_{LH}=F_{LH}-b_{LH}.
$$
对任意两种这样的 $F,G$，定义
$$
 D(F,G)=
   \left(\mathbb E\sum_C F(C)\right)\!
   \left(\mathbb E\sum_D G(D)\right)
      -\mathbb E\sum_{C\ne D}F(C)G(D).
$$
后一个和在同一置换内，按有序圈对取和。则有恒等式
$$
 V^{\mathsf T}Q_A(U)V
       =D(F_{UU},F_{VV})+\alpha^{-1} D(F_{UV},F_{UV}).                 \tag{3}
$$

事实上 $\mathbb E\sum_C F_{LH}(C)=L^{\mathsf T} M H$。求 $D^2 p[UU^{\mathsf T},VV^{\mathsf T}]$ 时，若两次微分作用在不同圈，除以 $p$ 后得到 $\mathbb E\sum_{C\ne D}F_{UU}(C)F_{VV}(D)$。若作用在同圈的 $i\to j$ 和 $k\to l$，把这两弧换成 $i\to l,\ k\to j$，恰将该圈拆成两个有序的圈，新增一个圈，原系数因而要除以 $\alpha$。两个新圈各有一条标记弧，插入分别是 $U_i V_l$ 与 $V_k U_j$，原弧及原圈可唯一恢复。对第二个圈反向，因 $A$ 对称，求和中可把 $F_{VU}$ 改成 $F_{UV}$。因此同圈部分除以 $p$ 后为 $\alpha^{-1}\mathbb E\sum_{C\ne D}F_{UV}(C)F_{UV}(D)$。代入 $\log p$ 的二阶导数得 (3)。

## 每个圈的余项

超调和条件及 $A_{ii}=1$ 给出 $A_{ij}L_j\le L_i$ 和 $A_{ij}H_j\le H_i$，故 $R_{LH}\ge0$，单点圈上恰为零。对任意 $y\in C$ 有
$$
                \boxed{\quad
      0\le P_C R_{LH}(C)\le (1-P_C)L_y H_y .
                 \quad}                                               \tag{4}
$$
沿圈写 $y=d_0,d_1,\ldots,d_m=y$，令
$$
 u_i=\frac{L_{d_i}}{L_y}\prod_{a<i} A_{d_a d_{a+1}},\qquad
 v_i=\frac{H_{d_i}}{H_y}\prod_{i\le a<m} A_{d_a d_{a+1}},
                  \qquad 0\le i\le m.
$$
则 $u_i$ 从一不增，$v_i$ 从 $P_C$ 不减到一，且左端除以 $L_yH_y$ 恰为
$$
              \sum_{i=0}^{m-1} u_i(v_{i+1}-v_i)\le1-P_C .
$$

## 两份置换中的颜色交换

取两份独立置换，第一份红色，第二份蓝色。每个圈作为节点，若两个圈使用了同一指标，在它们之间连线。设 $\sigma_C=1$ 于红圈，$-1$ 于蓝圈。每个连通分量可独自交换颜色，仍覆盖每个指标的红、蓝位置恰各一次，权重不变。记连通分量为 $K$。先对两份置换作差，然后分别交换每个分量，得到
$$
  D(F,G)=\mathbb E\sum_{C\ \mathrm{红}} F(C)G(C)
   -\tfrac12\mathbb E\sum_K
       \Big(\sum_{C\in K}\sigma_C R_F(C)\Big)
       \Big(\sum_{D\in K}\sigma_D R_G(D)\Big).                        \tag{5}
$$
这里 $R_F,b_F$ 表示 $F$ 相应的余项及被减项。由于每个分量内的红、蓝指标集相同，两种 $b$ 的有符号和都为零。展开第二项，同圈的余项乘积恰好消去，异色圈贡献非负。记
$$
 B(F,G)=\mathbb E
       \sum_{\substack{C\ne D\ \mathrm{红}\\C,D\ \text{在同一分量}}}
                  R_F(C)R_G(D).
$$
于是
$$
 D(F,G)\ge
   \mathbb E\sum_{C\ \mathrm{红}}
        (b_F b_G+R_F b_G+b_F R_G)(C)-B(F,G).                          \tag{6}
$$

## 只改动相接链

对 $G=F_{LH}$ 令 $d_i=L_i H_i$，并定义非负矩阵 $T^G$、向量 $e^G$，
$$
 \begin{aligned}
      T^G_{ij}&=\frac{d_j}{d_i}\sum_{B\ni i,j}\alpha^{1-|B|}P_B
                                      &&(i\ne j),\qquad T^G_{ii}=0,\\
      e_i^G&=\frac1{d_i}\sum_{D\ni i}\alpha^{1-|D|} P_D R_G(D).
 \end{aligned}                                                        \tag{7}
$$
每个和在整张指标集内的简单有向圈上进行，同一循环次序只数一次。写
$$
              k_G=\left\|\sum_{\substack{1\le l\le n-1\\l\text{ 奇}}}
                              (T^G)^l e^G\right\|_\infty.
$$
则
$$
               B(F,G)\le k_G\ \mathbb E\sum_{C\ \mathrm{红}}
                                                 R_F(C)b_G(C).        \tag{8}
$$

在 $B$ 的每项上选 $C$ 到 $D$ 的一条最短相接链 $C,B_1,\ldots,B_l,D$。$l$ 必为正奇数。在相邻圈上各选一个公共指标 $x_0,\ldots,x_l$；这些指标两两不同，每个指标只在两圈中出现。遇并列时任取固定次序。保留红圈 $C$，将 $B_1,\ldots,B_l,D$ 使用的所有相应颜色的位置分别改成单点圈，其它圈不动。给定新的一对置换、$C,x_0$、中间圈列表及末圈，原置换可恢复。

旧权除以新权为
$$
           \alpha^{1-|D|}P_D\prod_{j=1}^{l}\alpha^{1-|B_j|}P_{B_j}.
$$
计入末圈的余项 $R_G(D)$ 后，对给定的 $x_0$，把圈间的不交性、最短性及所需单点圈是否在新置换中等限制全部放开。对 $B_1,\ldots,B_l,D$ 与 $x_1,\ldots,x_l$ 求和，恰不超过 $d_{x_0}((T^G)^l e^G)_{x_0}$，因为 $d$ 的比在途中相消。最后只须在 $C$ 上求和 $d_{x_0}$，给 $b_G(C)$，证得 (8)。

与交换 $F,G$ 后的同一估计取平均，得到充分条件
$$
       \boxed{\quad
       k_{F_{UU}},\ k_{F_{VV}},\ k_{F_{UV}}\ \le2 .
       \quad}                                                        \tag{9}
$$
确实，在 (6) 中只须保留 $b_F b_G$，它对 (3) 中两种选取分别至少为 $\sum_{i\in C}U_i^2V_i^2$。这就给出 (1)。

## 两种行和上界

先取 $x=(n-1)/\alpha$。对 $i,j\in B$，由沿圈从 $i$ 到 $j$ 的两条弧分别传递 $L,H$，有 $P_B d_j/d_i\le1$。含给定指标的 $m$ 点有向圈至多 $(n-1)^{\underline{m-1}}$ 个，右上记号为下降阶乘。$e^G$ 用 (4)，$T^G$ 须多选一个交点，得到
$$
 \begin{aligned}
 \|e^G\|_\infty&\le\sum_{m=2}^n
                 \frac{(n-1)^{\underline{m-1}}}{\alpha^{m-1}}
                    \le\frac{x}{1-x},\\
 \|T^G\|_\infty&\le\sum_{m=2}^n
                  \frac{(m-1)(n-1)^{\underline{m-1}}}{\alpha^{m-1}}
                    \le\frac{x}{(1-x)^2}=h
 \end{aligned}
$$
其中几何级数上界要求 $x<1$。当 $x\le1/3$ 时 $h\le3/4$，
$k_G\le h\|e^G\|_\infty/(1-h^2)\le6/7$。第一条得证。

接着让 $x$ 取 (2) 中的加权行和。对 $T^G$ 中一个 $m$ 点圈和指定的另一个交点 $j$，仍从 $i$ 沿两条弧走到 $j$。一条弧的每步 $a\to b$ 权为 $A_{ab}L_b/L_a$，另一条用 $H$，两者连乘正是 $P_B d_j/d_i$。第二条弧的最后一步权至多一，去掉后，其余 $m-1$ 步各除以 $\alpha$，放开点之间的互异限制但不允许一步自环。逐步按行和估计，总和至多 $x^{m-1}$。有 $m-1$ 种长度分配，故仍有 $\|T^G\|_\infty\le h$。

对 $e_i^G$ 不用 (4) 而用 $R_G\le G$。每项删去标记弧，从 $i$ 出发，分别沿两条不含标记弧的弧段走向被删弧的起点和终点，按 $L,H$ 分配同一权。总步数 $m-1$，长度分配有 $m$ 种，允许某段长零。因此
$$
     \|e^G\|_\infty\le\sum_{m\ge2}m x^{m-1}
                        =\frac1{(1-x)^2}-1 .
$$
当 $x\le8/25$ 时，
$$
               k_G\le\frac{h}{1-h^2}
                          \left(\frac1{(1-x)^2}-1\right)<2.
$$
这证明第二条。行和条件对固定分量数与任意多重标记并不自动成立，尤其不能将此结果直接代入[固定半径极限](minor.md#固定半径极限)。
