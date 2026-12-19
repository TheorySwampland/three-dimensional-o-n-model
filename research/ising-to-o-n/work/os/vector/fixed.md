# 固定温度的周期磁化率与自由盒

三维最近邻球面铁磁模型，分量数 $2\le N<\infty$，单位自旋，固定逆温度 $0<\beta<\infty$。用[周期端点](../../continuity/endpoint.md)的可逼近性，即原点附近越来越大的邻域是原最近邻图，耦合趋于 $\beta$，远处允许任意有限零场铁磁图，取局部弱极限。内区的各边耦合也可分别趋于 $\beta$。记
$$
 g_\mu(x,y)=\mu(s_x\cdot s_y),\qquad G_\mu=g_\mu/N .
$$
可逼近态的两点非负，态对内部 $O(N)$ 不变且满足原格的 Gibbs 条件律。记 $X_i$ 为某个固定轴的自旋坐标。

## 可和二点核的压力比较

**命题。** 若 $\mu$ 可逼近、平移不变且 $\sum_x g_\mu(0,x)<\infty$，则任意同温度平移不变 Gibbs 态 $\nu$ 对任意有限支撑的实向量权 $f$ 满足
$$
 \boxed{\qquad
 \nu(e^{\sum_i f_i\cdot s_i})
 \le\exp\left(\tfrac12\sum_{ij}|f_i|G_\mu(i,j)|f_j|\right).
 \qquad}                                                               \tag{1}
$$
特别是
$$
 \nu(s_0)=0,\qquad \nu(s_x\cdot s_y)\le g_\mu(x,y) .                       \tag{2}
$$
$\nu$ 不必可逼近，也不必内部不变。

**证明。** 对 $\mu$，(1) 是[任意扰动的半圆插值 (6)](../../ising-ii/semicircle.md)的零场情形。以下用[周期高斯支配的传递方法](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，改为从 $\mu$ 传递并保留相隔很远的平移之间的误差。置 $D=\exp(\sum f_i\cdot s_i)$，$b=\tfrac12\sum|f_i|G_\mu(i,j)|f_j|$，取步长 $q$ 大于支撑的直径。记 $D_a$ 为平移 $a$ 的拷贝。对任意有限 $S\subset q\mathbb Z^3$ 有
$$
 \mu\left(\prod_{a\in S}D_a\right)\le e^{|S|(b+\delta_q)},\qquad
 \delta_q=\tfrac12\sum_{ij}|f_i||f_j|
   \sum_{0\ne z\in q\mathbb Z^3}G_\mu(i,j+z)\longrightarrow0 .
$$
这里只需可和性及逐点非负。取大立方体 $\Lambda$，令 $A$ 是其中支撑仍完全落在 $\Lambda$ 的所有上述平移。对任意 $t>0$，逐子集展开给
$$
 \mu\left(\prod_{a\in A}(1+tD_a)\right)
       \le(1+t e^{b+\delta_q})^{|A|}.
$$
由 Gibbs 条件律，$\nu|_\Lambda$ 对 $\mu|_\Lambda$ 的密度至多 $e^{C_\beta|\partial\Lambda|}$。事实上不同外部自旋只改变跨界边，每一项对数权改变量至多 $2\beta$，对配分函数再付同一代价即可。换成 $\nu$ 后用 Jensen 及平移不变性，
$$
 |A|\,\nu(\log(1+tD))
 \le C_\beta|\partial\Lambda|+|A|\log(1+t e^{b+\delta_q}).
$$
先固定 $q,t$ 令 $\Lambda$ 增大，再令 $t\downarrow0$、$q\to\infty$，得到 (1)。

取单点极小的正负源，得到均值为零。对每个单位向量 $e$，取 $f_i=t e(\mathbf1_{i=x}+\mathbf1_{i=y})$，比较二阶项，再对一组正交基求和。因单点自旋长度为一，对角项恰好消去，得到 (2)。

## 固定端点温度

令 $\beta_*=\inf\{\beta>0:\sup_{L\ {\rm 偶}}\chi_L(\beta)=\infty\}$，$\chi_L$ 为边长 $L\ge4$ 周期格的点积磁化率。由[周期盒穿越](../../continuity/endpoint.md#周期盒的穿越)，在 $\beta_*$ 存在平移不变 Gibbs 态 $\nu$，其非负点积二点不可和。这里仅需穿越构造的混合态，不需远处试验边选择。若在该温度有可和的平移不变可逼近态 $\mu$，则 (2) 与此矛盾。因此
$$
 \boxed{\quad
 \sum_x g_\mu(0,x)=\infty
 \quad\text{对每个平移不变的可逼近态 }\mu,\qquad
 \lim_{L\to\infty,\ L\ {\rm 偶}}\chi_L(\beta_*)=\infty .
 \quad}                                                                \tag{3}
$$
周期格若有有界磁化率子列，紧致性及 Fatou 即给可和的平移不变可逼近态。相同理由表明对任何趋向 $\beta_*$ 的温度列，沿任意趋于无穷的偶周期盒，磁化率也趋于无穷。[切面判据](../../continuity/cut.md#切面)现在给所有这些平移不变可逼近态的 $X_R\ge cR$，常数只依赖 $N,\beta_*$。反方向，在任意 $\beta<\beta_*$，取任一周期格极限即为可和的 $\mu$，故 (1)–(2) 在该温度适用。任意两个可和平移不变可逼近态相互比较即有相同二点核。

## 远处固定与补偿

下一个论证不要求平移不变。给定一个可逼近态 $\eta$，设 $D$ 是固定有限区域，$B(D)$ 为跨界边两端的并集，$S(D)$ 为其外端集。取固定局部窗 $F\subset D$，假设 $B(D)$ 与 $F$ 不相交。取 $V=\sum_{i,j\in F,\ i<j}v_{ij}s_i\cdot s_j$，$v_{ij}\ge0$，下标 $V$ 表示乘 $e^V$ 后归一化。用 $\gamma_D^0$ 表示固定 $\beta$ 的普通自由盒。对 $i,j\in F$、$0<t\le1$、$H\ge1$，有
$$
 \left| \eta_V(X_i X_j)-(\gamma_D^0)_V(X_i X_j)\right|
 \le C\left[t+\frac1t\left(
 H\sum_{y\in B(D)}\sqrt{\sum_{x\in F}g_\eta(x,y)}
       +\frac{|S(D)|}{\sqrt H}\right)\right] .                             \tag{4}
$$
常数只依赖 $\beta,N,F$ 和 $\sum v_{ij}$ 的上界。这个比较的代价只用原态在跨界边附近的二点。

**局部变更。** 在逼近的有限图中先加上 $V$ 及 $tX_j$。取另一轴坐标 $Y$，记 $K(i,y)=\langle Y_iY_y\rangle_{V,t}$。对图上 $y\notin F$，
$$
 0\le K(i,y)\le C\sum_{x\in F}\langle Y_xY_y\rangle_0.                      \tag{5}
$$
事实上，给定除 $Y$ 轴以外的投影，写 $a_x=|Y_x|$。符号是零场铁磁 Ising。局部权 $e^{V+t X_j}$ 对所有构形在两个正常数之间，故投影分布的密度比也一致有界。给定投影后，先在原符号 Ising 模型中取 FK 边配置。用连接概率表示符号二点，记 $p$ 为从 $y$ 接到 $F$ 中任一点的概率。加上 $F$ 内边 $v_{kl}a_k a_l$ 后该概率至多为 $C p$。为见此，把新增边作为平行边，给定原边际开闭配置，对所有新增边求和。原 FK 权中的簇因子之比介于 $2^{-|E_{\rm new}|}$ 与一，因为每条新边至多合并一个簇；新边的 Bernoulli 权和为一。事件从 $y$ 接到 $F$ 不受 $F$ 内任意补边影响。故
$$
 K(i,y)\le C\,\mathbb E_0[a_i a_y p] .
$$
右侧还须把 $a_i$ 换为实际连接端的幅度。对给定的 $x\in F$ 以 $p_x$ 记原 FK 从 $y$ 接到 $x$ 的条件概率，即原符号二点。由 $a_i\le1$ 及并集界，上式至多为 $C\sum_{x\in F}\mathbb E_0[a_y p_x]$。固定 $x$ 外的投影，$a_y p_x$ 随 $a_x$ 递增，因为 Ising 符号耦合随之递增。原有限图在 $F$ 附近的耦合度一致有界，故给定其余自旋时 $a_x$ 的均值至少为一个正常数，给定其余投影亦然。一维正关联即给 $\mathbb E_0[a_y p_x]\le C\mathbb E_0[a_xa_y p_x]=C\langle Y_xY_y\rangle_0$，证明 (5)。若只用原始 $v_{ij}$ 所在有限集合，常数完全与大图的其余部分无关。

**固定外邻点。** 在同一有限图的 $S(D)$ 各点加场 $H X_y$，同时在内端 $x\in D$ 加
$$
 -\sum_{y\notin D}J_{xy}X_x.
$$
两个改动合记为 $h$。由[不同实场的比较 (4)](../../ising-ii/semicircle.md#两个不同背景的点态比较)，保留 $V$ 和小测试场 $tX_j$，
$$
 \big|\langle X_i\rangle_{V,t,h}-\langle X_i\rangle_{V,t}\big|
 \le\sum_{y\in B(D)}|h_y|\sqrt{K(i,y)K_h(i,y)}
 \le C H\!\sum_{y\in B(D)}\sqrt{\sum_{x\in F}g_0(x,y)}.
$$
末步用 (5) 及 $0\le K_h\le1$。这里 $g_0$ 为原有限图点积二点。允许补偿场为负是这个论证的关键。

记 $e$ 为 $X$ 轴的正方向。外邻点的其余耦合度在充分好的有限图中一致有界，给定全图其余自旋后，$s_y$ 相对 $e^{H X_y}$ 归一化单点律的密度比有界。因此
$\langle |s_y-e|\rangle_{V,t,h}\le C H^{-1/2}$。这也可由 $1-X_y$ 的先验密度正比 $[u(2-u)]^{(N-3)/2}$ 在 $0<u<2$ 上直接积分。给定外部构形后，内区残余边界指数是
$\sum_{x\in D,y\notin D}J_{xy}s_x\cdot(s_y-e)$。
在此项与零之间线性插值，任一绝对值不超过一的局部观测的均值改变量至多为该指数上确界的两倍，平均后至多 $C|S(D)|/\sqrt H$。删除它正得到加 $V+tX_j$ 的自由盒。此时固定 $D,H,t$ 先过有限图极限，内区耦合回到 $\beta$。

两端在 $t=0$ 都对内部旋转不变，$\langle X_i\rangle$ 在 $t=0$ 的导数是相应的 $\langle X_i X_j\rangle$。因自旋有界，二阶导数一致有界，故用差商即得 (4)。

## 固定温度自由盒的后果

若 $\eta$ 为可逼近态，且某一原点满足
$$
 g_\eta(0,y)\le C e^{-c|y|},
$$
则沿任意固定中心的大立方体，普通固定温度自由盒极限存在并等于 $\eta$。事实上，[邻点移动](../../continuity/cut.md#邻点移动)沿一条固定路径给 $g_\eta(x,y)\le C_x g_\eta(0,y)$。在 (4) 取 $D$ 为半径 $R$ 的盒，$H=R^6$，先固定 $t$ 令 $R\to\infty$ 再令 $t\downarrow0$。由内部对称性得到两端在每个 $V$ 下的全部点积均值之差趋零。沿 $sV$ 从 $s=0$ 积到一，得到
$$
 \lim_{R\to\infty}\gamma_D^0(e^V)=\eta(e^V).
$$
正系数的这种指数对有限 Gram 矩阵的紧值域构成分点代数的生成族，乘法封闭且含常量；其线性张成由 Stone–Weierstrass 稠密。有限 Gram 矩阵确定 $O(N)$ 轨道，故所有局部连续观测收敛。对各个固定中心得到同一极限，平移协变性又迫使 $\eta$ 平移不变。

此论证还适用任意穷竭，只须沿所取的 $D$ 有
$$
 |S(D)|^2\sum_{y\in B(D)}\sqrt{g_\eta(0,y)}\longrightarrow0 .
$$
的确，此时可取 $H/|S(D)|^2\to\infty$ 且 $H\sum_{B(D)}\sqrt{g_\eta(0,y)}\to0$。若该条件只沿部分盒成立，结论也只沿那些盒给出，须另检查固定平移后的盒。

由此，在每个 $0<\beta<\beta_*$，取周期格任一极限，二点可和，由[固定半径收缩](../../continuity/cut.md#切面)即指数衰减。所以任意固定中心的自由立方体及偶周期立方体都有同一局部极限。任一平移不变可逼近态均等于此态，因为 (2) 使其二点也指数衰减。该态尾平凡，具体证明见下段。周期格的磁化率也收敛到该态的磁化率，因为一个严格收缩的固定半径传回充分大周期格后，给出一致指数尾。这里没有将任意非平移不变外边界的 Gibbs 态纳入唯一性结论。

尾平凡性可从[远处试验的选择](../../continuity/endpoint.md#在远处选择一组读数)得到。共同极限的盒平均磁化二阶矩趋零，因而同文的[各分量内部对称性](../../continuity/endpoint.md#各分量的内部对称性)适用。对任一固定 $V$，在远处放一份 $e^V$，让它趋向无穷，则重加权后的遍历混合仍可逼近且平移不变，因而等于原态。测试近处的 $e^V$ 可见遍历分量上 $\nu(e^V)$ 的方差为零。对可数个有理系数的 $V$ 同时成立，由 Gram 值域及内部对称性知分解为单点。[平移遍历与尾平凡](../../continuity/glue.md)即给所述结论。

在 $\beta_*$，(3) 和上述固定中心论证一起排除了任何可逼近态从某个点开始的指数衰减，无需预先假设该态平移不变。它们单独并不保证普通自由盒极限存在，也不排除出现正的整体磁化。

## 从高温侧直接选取临界纯态

令 $\beta_j\uparrow\beta_*$，每个 $\beta_j<\beta_*$ 先取上述共同的自由盒与周期格热力学极限 $\mu_j$。则 $\mu_j$ 的任意局部弱极限 $\eta$ 都是平移不变、尾平凡、内部 $O(N)$ 不变的 $\beta_*$ Gibbs 态。确实，每个 $\mu_j$ 都平移遍历，故[任意块最大相关](../../continuity/maximal.md)给固定半径的两个块间统一的 $O(1/D)$ 混合率。对固定局部连续测试先过局部弱极限，随后用 $L^2$ 稠密性即知极限仍平移混合，故遍历且尾平凡。局部 Gibbs 核连续，给出端点条件律。

此 $\eta$ 可直接从普通自由立方体和偶周期立方体沿同一个温度列逼近。对趋向 $\eta$ 的温度子列逐项选择充分大的同一偶边长，使两种有限图在越来越大的原点窗内都接近相应 $\mu_j$ 即可。无需在远处增设特殊边。由 (3)，每个这样的 $\eta$ 的磁化率都无穷。因此[周期端点的尺度及场论结论](../../continuity/endpoint.md#方差单位和场)对 $\eta$ 全部成立，特别是 $X_R\ge cR$，任一格距序列可提取非零欧氏场极限，至少一条子列的 Wightman 重构非零。这个选择仍然先在较小的逆温度上作热力学极限。结合[平移不变态分类](../../continuity/sphere.md)，它等于固定 $\beta_*$ 的偶周期极限及普通自由盒的所有平移不变聚点；$N\le4$ 时还适用于任意深内点。
