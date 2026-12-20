# 删边后的独立转速和集合上的平方逼近

取任意有限球面图。选正交坐标 $T,Y$，$Y$ 无场，$T$ 场为 $h_i\ge0$，其余坐标允许真实外场。边是铁磁点积，系数 $J_e\ge0$。把 $h_i$ 写成通向固定 $T=1$ 的鬼点 $o$ 的边。令 $s_i$ 是单位自旋，$r_i^2=T_i^2+Y_i^2$。以下给定所有点平面外坐标后作计算，对该记录的平均记为 $\mathbf E$。写
$$
       T_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i},
       \quad \theta_o=0,\quad r_o=1,\qquad
       b_{ij}=J_{ij}r_i r_j,\quad b_{io}=h_i r_i .
$$
在圆周条件图上，令
$$
    U_e=b_e\cos(\theta_i-\theta_j),\quad U=\sum_{e\in E}U_e,\qquad
    Z(b)=\int e^U\prod_{i\ne o}\frac{d\theta_i}{2\pi}
$$
并记条件期望为 $\langle\cdot\rangle$。零半径可略去。给定待测集 $B$，以下的转速只在 $B$ 支付二次代价，但构造作用在全图。

## 独立分量

对任意删边集 $S\subset E$ 置
$$
      w_S=\exp\left(-\sum_{e\in S}U_e\right).
$$
对 $G\setminus S$ 的每个不含鬼点的连通分量 $C$，任选实数 $a_{S,C}$。这些数允许依赖全部平面外坐标。令
$$
          v_i=1-\sum_{S,C} a_{S,C}\mathbf1_{i\in C}\, w_S .
$$
则对任意光滑测试 $\varphi$ 有
$$
 \boxed{\quad
     \left\langle \sum_i h_iY_i\,\varphi\right\rangle
             =\sum_i\left\langle v_i\partial_{\theta_i}\varphi\right\rangle .
 \quad}                                                                 \tag{1}
$$
事实上 $w_S e^U$ 正是删边后的密度，分量 $C$ 共同旋转不动此密度。故每一份带 $a_{S,C}$ 的求和为零。未修正的共同转速一给出左侧，见[边缘上的旋转方程](../infrared/hodge.md#两个不同平面的整体旋转)。

以下记
$$
        \mathfrak e_B(b,r)
          =\inf_{a}\sum_{i\in B} r_i^2\langle v_i^2\rangle .
$$
它是一个有限实二次型的极小值。其 Gram 矩阵完全不需微分带源期望，
$$
 \begin{aligned}
       \langle w_S w_T\rangle&=\frac{Z(b^{S,T})}{Z(b)},\\
       b^{S,T}_e&=
           \begin{cases}
                b_e,& e\notin S\cup T,\\
                0,& e\in S\triangle T,\\
               -b_e,& e\in S\cap T.
           \end{cases}
 \end{aligned}                                                         \tag{2}
$$
特别允许删去的边中有些并不穿过分量 $C$ 的边界。只需配分中的**真实**二体作用，负边也按实指数积分。使用该式只是对固定图构造速度，不主张带负边图本身具有铁磁比较。

## 只取完整割集

若只用 $S=\partial A$，$A$ 为任意普通点子集，且在整个 $A$ 上用同一数 $a_A$，其外用零，则 (2) 里还可去掉全部负号。事实上把 $A$ 上各角转过 $\pi$，恰将所有保留的负边换回正边。因此
$$
      \langle w_{\partial A}w_{\partial D}\rangle
             =\langle w_{\partial(A\triangle D)}\rangle .
$$
为此子类记代价为 $\mathfrak e_B^{\rm cut}$。有如下精确二值表达。先在圆周条件图取通常角流，展开各
$$
               e^{U_e}=\exp\left[
                    \tfrac{b_e}2(e^{\mathrm i(\theta_i-\theta_j)}
                                 +e^{\mathrm i(\theta_j-\theta_i)})\right]
$$
且在每点保持整数平衡。把鬼点也保留。每支有向箭的副本独立以概率 $1/2$ 取入，取入图中奇度的**普通点**集合记为 $\tau$，其律记为 $P$。则
$$
 \boxed{\quad
   \mathfrak e_B(b,r)\le \mathfrak e_B^{\rm cut}(b,r)
        =\inf_f\sum_{i\in B} r_i^2\,
                   \mathbb E_P\!\left[(1-f(\tau)+f(\tau\triangle\{i\}))^2\right] .
 \quad}                                                               \tag{3}
$$
这里期望取平方后的平均，$f$ 为所有普通点子集上的任意实函数。

写 $\chi_A(\tau)=(-1)^{|A\cap\tau|}$，则 $\mathbb E_P\chi_A$ 等于原角流没有任何副本穿过 $\partial A$ 的概率，因为只要有一支穿过，就有一个独立公平奇偶。该概率正是 $\langle w_{\partial A}\rangle$。所以全体 $w_{\partial A}$ 与全体 $\chi_A$ 的 Gram 矩阵相同。令 $f=\tfrac12\sum_A a_A\chi_A$，则 $f(\tau)-f(\tau\triangle\{i\})$ 正好对应被减去的全部速度。Walsh 展开给 (3)。

还有一个半密度表达。把 $e^{U/2}/\sqrt{Z(b)}$ 在所有普通点圆周上作 Fourier 展开，系数记为 $\psi_k$。它们为非负实数，平方和为一。因为平移 $\theta\mapsto\theta+\pi\mathbf1_A$ 后的半密度与原者内积正是 $\langle w_{\partial A}\rangle$，有
$$
    P(\tau)=\sum_{k:\,k\bmod 2=\tau}\psi_k^2,\qquad
    \langle\cos\theta_i\rangle
       =\sum_k\psi_k\psi_{k+\mathbf e_i}
          \le \sum_\tau\sqrt{P(\tau)P(\tau\triangle\{i\})}.              \tag{4}
$$
这里的余向量 $\tau$ 已按坐标对应零一表。最后仅用了每个奇偶类内的 Cauchy。这个方向没有给出以磁化为上界的结论。

## 一个位和一条链

单独只计 $i$ 点且 $r_i=1$ 时，(3) 的下确界逐对可求。令 $P_i(\tau)=P(\tau\triangle\{i\})$，则
$$
     \mathfrak e_{\{i\}}^{\rm cut}
        =\sum_\tau\frac{2 P(\tau)P_i(\tau)}{P(\tau)+P_i(\tau)}
        \ \ge\ \sum_\tau\min(P(\tau),P_i(\tau)).                       \tag{5}
$$
零分母项取零。两点处的差分互为负数，最优差分为 $(P-P_i)/(P+P_i)$。

在一棵以 $o$ 为根的树上，用每条边的下游子树所含 $\tau$ 点数的奇偶作新坐标。新坐标独立，边 $e$ 的奇数概率为
$$
        p_e=\tfrac12(1-1/I_0(b_e)),\qquad
        I_\nu(b)=\int e^{b\cos x}\cos(\nu x)\,\frac{dx}{2\pi}
$$
积分取一周。事实上树上的角差独立，删去任意边集的配分倍数是相应 $1/I_0$ 的乘积。以这些子树的对称差取特征即得所述独立性。翻转 $\tau$ 上的第 $i$ 位，在新坐标中同时翻转整条根路。

于是取长 $l$ 的等强链，仅计末点代价，所有半径一，固定 $b>0$，便有
$$
 \begin{aligned}
    \mathfrak e_{\{i\}}^{\rm cut}
        &\asymp_b l^{-1/2}\big(1-I_0(b)^{-2}\big)^{l/2},\\
       m_i:=\langle T_i\rangle
        &=\big(I_1(b)/I_0(b)\big)^l .
 \end{aligned}                                                        \tag{6}
$$
第一式由 (5) 及其右端两倍的上界，求偏置二项分布同其反向的重叠。每一端的尾项比至多为 $p/(1-p)<1$，故只须半点附近的首项，用中心二项系数量级即得。第二式用独立角差。事实上
$$
           I_0(b)^2-I_1(b)^2>1\qquad (b>0)
$$
因为在零点取一，而由 $I_0'=I_1,\ I_1'=I_0-I_1/b$，导数为 $2I_1^2/b>0$。故 (6) 第一行与第二行的比随链长指数增长。**只用一个 Walsh 函数的方案不能在一般图逐点达到磁化的量级**。这尚不排除整带代价的上界。

## 树上独立分量带来的改进

仍取以 $o$ 为根的任意树。记 $[o,i]$ 为根路。令
$$
       v_i=\prod_{e\in[o,i]}
                 \left(1-\frac{e^{-U_e}}{I_0(b_e)}\right).
$$
这是 (1) 的一组容许转速。对任意非空删边集 $S$，乘积展开中的 $w_S$ 系数只在 $S\subset[o,i]$ 时非零，且这时只取决于 $S$。对每个 $G\setminus S$ 的分量，根路径所含 $S$ 的边相同，含鬼点的分量为空。因此可对各分量赋上述系数。由角差独立，
$$
       \boxed{\qquad
       \langle v_i^2\rangle
           =\prod_{e\in[o,i]} (1-I_0(b_e)^{-2}) .
       \qquad}                                                        \tag{7}
$$
每个因子的常数 $1/I_0$ 单独使相应二次矩最小。(6) 中的指数在此翻倍。对于 $0\le b_e\le1/2$，有
$$
          1-I_0(b_e)^{-2}\le I_1(b_e)/I_0(b_e).
$$
确实，$I_0(b)\le e^{b^2/4}$ 故左侧至多 $b^2/2$，而 $I_1(b)\ge b/2$ 故右侧至少 $b e^{-b^2/4}/2$。在该范围内 (7) 立即给 $\sum_{i\in B}r_i^2\langle v_i^2\rangle\le\sum_{i\in B}\langle T_i\rangle$，用了 $r_i\le1$。这里要求**含鬼点**的图是树，不能只要求内部没有圈。

## 代回真实柱

若测试 $\varphi$ 只读 $B$，则 $|\partial_{\theta_i}\varphi|\le r_i|\nabla_i\varphi|$。用 (1) 及两次 Cauchy，条件图内先取最优再平均，便有
$$
          \left|\mathbb E\big[(h\cdot Y)\varphi\big]\right|^2
             \le \big(\mathbf E\,\mathfrak e_B\big)
                            \sum_{i\in B}\mathbb E|\nabla_i\varphi|^2 .
                                                                         \tag{8}
$$
最小代价可按有理系数可数取下确界，故可测。这里不要求不同条件图取相同的分量系数。

采用[中段球面输运 (4)–(7)](../infrared/hodge.md#两个不同平面的整体旋转)中的 $N\ge5$、零磁化与显著传输样本。取中段为 $B$，在 $T,Y$ 两轴用左场 $h=bL$，另在 $U,Y$ 两轴用右场 $h=bR$。本段的 $b$ 是外场方向的分量，勿与条件边强表混用。相应的条件代价分别记为 $\mathfrak e_B^T,\mathfrak e_B^U$。若普通居中自由立方柱有平移异常，则由 (8) 和所引输运下界，在同一列样本上有
$$
     \boxed{\quad
       \mathbf E_T\,\mathfrak e_B^T+\mathbf E_U\,\mathfrak e_B^U
          \ge c n^2\gamma
          \ge c' b_n\sum_{i\in B}\mathbb E(T_i+U_i),
                      \qquad b_n\longrightarrow\infty .
      \quad}                                                          \tag{9}
$$
其中 $\gamma=L^{\mathsf T}K R$ 为实际横向传输量，$b_n$ 来自中段齐次场。第一步先对两种方差分别用 (8)，再用几何平均不大于算术平均。第二步用同页 (6)。各自的平面外数据不同，未将两张圆周图当作同一个角试验。

因此证明 (2) 给出的两个有限二次型的最小代价之和在该情形至多为中段两磁化总和的常数倍即可。即使不求最优，只找这样一批转速也足够。对一般真实柱尚未得到该步。
