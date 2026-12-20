# 任意电导比的鞍点响应与接地电流

取一张有限连通图，$n\ge2$ 个点、$m$ 条正边。令 $G$ 是正定相关矩阵，
$$
    G^{-1}=\operatorname{diag}(D)-J,\qquad J_{ij}\ge0,\quad J_{ii}=0.
$$
记号同[大分量两键比较](saddle-path.md)，特别是
$$
          m_{ab}=(G^{\circ2})^{-1}(G_{\bullet a}\circ G_{\bullet b}),
 \quad L_{cd,ab}=\partial_{J_{ab}}G_{cd}
      =G_{ca}G_{db}+G_{cb}G_{da}-2\sum_i m_{ab}(i) G_{ic} G_{id}.
$$
按 $G$ 的对角全一调整精度对角。此处 $m$ 单独出现时表示边数。

## 公式

固定不同点 $a,b$，允许所测边不存在。以 $a$ 接地，记
$$
  r_i=G_{ia},\quad k_{ij}=J_{ij}r_i r_j,\quad
       G_{ij}=r_i r_j(1+S_{ij}),\qquad R_i=1+S_{ii}=r_i^{-2}.
$$
$S$ 恰为电导 $k$ 的接地 Green 矩阵，$a$ 行列置零。对 $i,j\ne a$ 置
$$
 \begin{aligned}
      H_{ij}&=\sum_{u} k_{iu}(S_{ij}-S_{uj})^2,\qquad
      P_{ij}=\frac{H_{ij}}{2R_j},\\
      y&=(I-P)^{-1}\mathbf e_b,\qquad q_i=y_i/R_i .
 \end{aligned}
$$
$H_{ij}$ 是从 $j$ 向 $a$ 通单位电流时，所有接触 $i$ 的边耗散之和。则
$$
 \boxed{\qquad
             q_i=\frac{2r_i^2 m_{ab}(i)}{r_b},\qquad
             L_{cd,ab}=\frac{r_b r_c r_d}2
                           \sum_{i\ne a}q_i(S_{ci}-S_{di})^2 .
       \qquad}                                                        \tag{1}
$$

$P$ 为列次随机矩阵。在任意电导下均有
$$
        \|P^{n-1}\|_1\le 1-(2m^2 n)^{-(n-1)},                         \tag{2}
$$
矩阵范数为最大列和。因此 (1) 的各项可用长度有界的路径控制。具体地，
$$
 y_i\asymp_n\sum_{\gamma:b\to i\text{ 简单}}\prod_{j\to l\in\gamma}P_{lj}.
                                                                         \tag{3}
$$
取 $m\le n(n-1)/2$，重边先合并。特别 $L_{cd,ab}$ 与把 (3) 的路径和代入 (1) 所得量之比有只依赖顶点数的上下界。这里没有对正电导的最大值或最小值作限制。

## 接地和平方

由 $\operatorname{diag}(r) G^{-1}\operatorname{diag}(r)$ 的行和为 $\mathbf e_a$、非对角元为 $-k_{ij}$，它就是全图 Laplace 矩阵加 $\mathbf e_a\mathbf e_a^{\mathsf T}$。取逆可知
$\mathbf1\mathbf1^{\mathsf T}+S$ 中的 $S$ 正是上述接地矩阵。令 $L_*$ 是去掉 $a$ 后的接地 Laplace 矩阵，故 $L_* S=I$，此式省去根行列。

先将 $q_i=2r_i^2 m_{ab}(i)/r_b$ 作为定义，暂时包括 $i=a$。由 $m_{ab}$ 的定义，
$$
           \sum_i q_i (1+S_{ji})^2=2(1+S_{jb}) .
$$
取 $j=a$ 得 $\sum_i q_i=2$。相减并左乘 $L_*$，
$$
                    (2I+L_* S^{\circ2})q=2\mathbf e_b .
$$
离散乘积公式给 $L_* S^{\circ2}=2\operatorname{diag}(S_{ii})-H$，故 $y=\operatorname{diag}(R)q$ 满足 $(I-P)y=\mathbf e_b$。另一方面
$$
 \frac{L_{cd,ab}}{r_b r_c r_d}
  =2+S_{cb}+S_{db}-\sum_i q_i(1+S_{ci})(1+S_{di})
  =\frac12\sum_i q_i (S_{ci}-S_{di})^2.
$$
这就给出 (1)。公式同样适用于 $c$ 或 $d$ 为 $a$。

## 不随电导退化的损耗

记 $s_j=S_{jj}$。全图的总耗散为 $s_j$，故
$$
      1-\sum_{i\ne a}P_{ij}
             =\frac1{R_j}+\frac{1}{2R_j}\sum_u k_{au}S_{uj}^2.
$$
特别是 $P$ 列次随机，按列到行看作带吸收的链。

对任意非空 $B\subset V\setminus\{a\}$，取 $j\in B$ 使 $s_j$ 在 $B$ 中最小。从 $j$ 向 $a$ 的单位电流按电势严格下降方向分解为至多 $m$ 条正权路径。这可沿任一正流路径减掉该路上最小流量，每次至少消去一条正流边。于是存在一条每条边电流都至少为 $1/m$ 的路径。设 $i$ 是该路最后一个 $B$ 内的点。从 $i$ 开始的路径尾段电阻之和至少为 $s_i\ge s_j$，因为沿此尾段送单位流是一种从 $i$ 至 $a$ 的可行流。故原单位电流在尾段上的耗散至少为 $s_j/m^2$。尾段每条边都有至少一个端点在 $B$ 外，计入离开 $B$ 或在根吸收的质量。因此
$$
                1-\sum_{l\in B}P_{lj}
                    \ge \frac{1+s_j/(2m^2)}{1+s_j}
                    \ge \frac1{2m^2}.                                \tag{4}
$$
先对全体非根点作此操作，移除选中的 $j$，再对剩余点反复操作。每次选中的点都有一条概率至少 $1/(2m^2 n)$ 的转移到先前移除的点或吸收状态。故从任一点开始，都有一条至多 $n-1$ 步的吸收路径，得到 (2)。

最后对 $(I-P)^{-1}_{ib}$ 作[简单路径展开](saddle-path.md#逆矩阵中经过指定点的路径)。每次取主子矩阵后，其逆的对角元至少为一，由 Neumann 级数即见。上界由 (2) 对全矩阵的 Neumann 和控制，主子矩阵对应的非负级数逐项至多为全矩阵的。展开系数由至多 $n-1$ 个这样的对角元相乘，证明 (3)。
