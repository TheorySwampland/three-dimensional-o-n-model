# 只在两个端面的同一格点色上读取传输

在[齐次中间场的显著样本](../ising-ii/prism/uniform.md)中可以让一根端场轴只作用于偶格点。除开写场的选择，关键是同一端面两相邻点对另一端的横向二点可比，常数不依赖端场强度。下文沿用三维最近邻柱、$N\ge5$、$m_*=0$ 的条件。

## 强场的单步比较

先取任意有限简单图，单位球面自旋 $s_i\in S^{N-1}$，$N\ge2$，最大度和铁磁耦合强度都有固定上界。给每点任意向量场 $H_i$，有共同垂直的单位轴 $U$。令 $K_{ij}=\langle U_i U_j\rangle$，以轴名表示坐标。则对 $i\ne j$，
$$
 \boxed{\qquad K_{ij}\asymp
               \frac{\sum_{k\sim i}J_{ik} K_{kj}}{1+|H_i|}.
       \qquad}                                                        \tag{1}
$$
常数只依赖度、耦合上界及 $N$。允许 $k=j$。

给定全部 $U$ 轴外坐标，写 $r_i=|U_i|$。符号是耦合为 $J_{ik}r_i r_k$ 的无场 Ising，条件二点记 $C_{ij}$。有
$$
             C_{ij}\asymp\sum_{k\sim i} J_{ik} r_i r_k C_{kj}.
$$
下界逐邻点由 $C_{ij}\ge C_{ik}C_{kj}$ 和 $C_{ik}\ge\tanh(J_{ik}r_ir_k)$ 得到，再用度的上界。上界在高温偶图展开中，源为 $i,j$ 时从 $i$ 处删一条在用的边，所得源为 $k,j$，即可逐边求和。于是只须证明
$$
           \mathbb E[r_i^2 r_k r_j C_{kj}]
                 \asymp \frac{\mathbb E[r_k r_j C_{kj}]}{1+|H_i|}.
                                                                    \tag{2}
$$

固定除 $i$ 以外各点的 $U$ 外投影。对 $C_{kj}$ 连同符号配分求和，因 $k,j\ne i$，将入射边的高温展开写出，得到
$$
       \prod_{a\sim i}\cosh(J_{ia} r_i r_a)
       \sum_{\substack{S\subset\{a:a\sim i\}\\ |S|\text{ 偶}}}
                         d_S\prod_{a\in S}\tanh(J_{ia} r_i r_a),
$$
其中 $d_S\ge0$ 与 $i$ 的自旋无关，是去点图的带符号插入配分乘固定常数。此式双向可比于一个非负系数的 $r_i$ 多项式，次数至多为该点度。其它非场的入射边因子有一致正上下界。因此 (2) 归结为单点积分，若 $a$ 是非负有界整数、$H\perp U$，则
$$
      \frac{\int |U|^{a+2}e^{H\cdot s}\,d\sigma}
           {\int |U|^{a}e^{H\cdot s}\,d\sigma}\asymp (1+|H|)^{-1}.
$$
把 $s$ 在 $H$ 方向的坐标记为 $t$，分母为常数乘
$\int_{-1}^1 e^{|H|t}(1-t^2)^{(N-3+a)/2}\,dt$。在 $[0,1]$ 上用 $1-t^2\asymp1-t$，负半段不大于正半段，直接积分得所需估计。零场亦然，故 (1) 成立。

## 端面内的比较

回到三维矩形柱，竖直和横向边强度都是 $\beta>0$。给端面 $S$ 各点的场模都取 $t$，其两侧紧邻的现有层场模有固定上界，允许一侧没有延伸。若 $i,i'$ 为 $S$ 内相邻点，$j$ 到 $S$ 至少隔三层，则
$$
                       K_{ij}\asymp K_{i'j}.                          \tag{3}
$$
确实选 $S$ 内侧紧邻层，记 $x$ 对应的点为 $x^+$，外侧若有层也记 $x^-$。令 $a_x=K_{x^+ j}+K_{x^-j}$，缺失项取零。相邻的 $a_x$ 由 (1) 双向可比。对于面内的相邻点，直接用 (1) 也能比较 $K_{xj}$，代价为 $C(1+t)$。故只需处理充分大的 $t$。写
$$
         B=\max_{x\in S} (1+t)K_{xj}/a_x .
$$
这里正耦合图连通时二点严格正。由 (1) 及 $a_x$ 的邻点比较，
$B\le C+C B/(1+t)$，故有常数上界；下界直接在 (1) 中保留竖边。这就证明 (3)。

## 取样

按全柱自然二分，取同一个格点色 $\mathcal B$，记左、右原端面的本色部分为 $S_0,V_0$。在 $S,V$ 的本色上分别加场 $t(aX+bT)$、$s(aX+bT)$，在另一色上分别加 $t X,s X$，其中 $a,b>0$，$a^2+b^2=1$。两端场的方向固定，支撑以外的场不随 $t,s$ 变化。在中间三分之一 $B$ 仍加 $w_n X$。写
$$
       l=bt\mathbf1_{S_0},\qquad r=bs\mathbf1_{V_0},
                 \quad h=l+r,\quad \Gamma=l^\top K r .
$$
若固定中心沿柱方向有不平移不变的聚点，则沿异常列可选到[四图](../ising-ii/prism/obstacle.md)中的实际样本使得
$$
 \boxed{\quad c\frac{A}{n\log(2n)}\le\Gamma\le C\frac A n,\qquad
           \sum_{i\in B}\mathbb E T_i
                  =\sum_{i\in B}(K h)_i\le C n^2\Gamma/b_n .
       \quad}                                                         \tag{4}
$$
$A$ 为横截面积，$n$ 为原端面间距，$w_n=b_n\log(2n)/n^2$，$b_n\to\infty$ 沿用[齐次代价](../ising-ii/prism/uniform.md#齐次场的代价)。

具体地，零端场代价不变。强端场锁定使用同一端面预先指定的单位方向表，单点锁定模长未变，锁定后的延伸因子仍只依赖本侧。故[两面加场](../ising-ii/center.md#两面加场和自由端的交比)中的交替和及截断代价可照用。任意一对端场的对数混合导数绝对值由[实场协方差比较](../continuity/real-wick.md#被标记的一条路)至多为 $ts\sum_{i\in S,j\in V}K_{ij}$。整体 $X,U$ 旋转给 $K$ 乘全部 $X$ 源就是 $X$ 磁化，故该上界也至多 $A\min(t,s)/a$。再在 $X,U$ 平面沿中段作空间变角，$T$ 场不动，[分离面的容量估计](../ising-ii/prism/obstacle.md#同一个内场用于全部端场)给
$$
       a^2 ts\sum_{i\in S,j\in V}K_{ij}\le C A/n,\qquad
       w_n\sum_{i\in B}(K h)_i\le C A/n .
$$
于是[中心取样](../ising-ii/prism/sampling.md#临界常数)仍能选到一张图和一对强度使 $ts\sum_{i\in S,j\in V}K_{ij}\ge c A/(n\log(2n))$。最后由 (3)，在两端各把另一色点移到同层一位本色邻点，每个点的重数有界，便把显著传输保留到 $S_0,V_0$，得到 (4)。这里两端必须选同一个**全柱格点色**，两层上横坐标的奇偶性则可以不同。
