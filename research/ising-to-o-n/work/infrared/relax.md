# 配平补荷的连续变分与经典极限

取有限连通图，边强 $J_{ij}>0$，单位 $N$ 分量自旋，$N\ge2$。记 $z=T+\mathrm i Z$，以 $P(q,p)$ 表示加源 $q\cdot z+p\cdot\bar z$ 后的对数配分。两组源都非负，边指数为普通点积作用。不加其它场。以下把两个负荷端面间的竞争压强分成一个确定性的极小值和一个只涉及配平磁化的积分。对三维柱，确定性项有无对数上界，尚需控制积分。

## 变分

$h>0$ 时，定义
$$
 \begin{aligned}
   F_h(\lambda;q,p)&=P(q+h e^\lambda,p+h e^{-\lambda}),\\
   G_h(q,p)&=\inf_{\lambda\in\mathbb R^V} F_h(\lambda;q,p),
        \qquad G_0=P .
 \end{aligned}
$$
指数逐点取。若 $q,p$ 各至少有一个正分量，极小点唯一且光滑依赖 $h$。确实 $F_h$ 是正权指数和的对数。只取无补荷项和取单个补充正荷或负荷的项，系数均严格正，因为补荷可沿任一路径连到反向原荷。因此 $F_h$ 强制有界子水平集，Hessian 正定。极小点上记
$$
 M_i=\langle z_i\rangle,\quad N_i=\langle\bar z_i\rangle,\quad
    m_i(h;q,p)=\sqrt{M_i N_i}.
$$
这里均值包含补荷。由极小与[两种荷的协方差符号](../center-plane/charge.md#全图的二阶符号)，
$$
        e^{\lambda_i}M_i=e^{-\lambda_i}N_i=m_i(h;q,p)\le1 ,
        \qquad
       \partial_h G_h=2\sum_i m_i(h;q,p).                              \tag{1}
$$
当 $p=0$ 或 $q=0$ 时，$G_h=P(h\mathbf1,h\mathbf1)$。事实上去掉全部原荷仅使配分降低，补荷单独存在时由凸性和交换两种荷的对称性，$\lambda=0$ 取极小。对单侧原荷，让常数 $\lambda$ 沿合适方向趋于无穷，再用两荷的相对伸缩把补荷恢复为 $h,h$，使仅存的一侧原荷强度趋于零，即得反向不等式。这时在 (1) 取普通的均匀实场磁化 $m_i$。又 $P(q,p)\le G_h(q,p)\le P(q+h,p+h)$，故 (1) 可积至 $h=0$。

若各组都有正原荷，置 $H=(F_h)_{\lambda\lambda}$，下标表示偏导。由同一计数协方差的图 Laplace 公式，$H$ 是相应补充荷标记的主子矩阵将同位两种标记合并所得，故非对角元非正。其逆逐项非负，例如可用 $H^{-1}=\int_0^\infty e^{-tH}\,dt$。取两个非负负荷增量方向 $a,b$，对数配分关于 $\lambda$ 和任一负荷增量的混合偏导非负。由 Schur 补，
$$
  (G_h)_{ab}
      =(F_h)_{ab}-(F_h)_{a\lambda}H^{-1}(F_h)_{\lambda b}
      \le (F_h)_{ab}\le0 .                                             \tag{2}
$$
这里两个 $F_h$ 偏导都在极小点上计算，但固定 $\lambda$ 求导。式 (2) 没有把这个偏导与原荷处的 $(G_0)_{ab}$ 作比较。

## 大补荷极限

记 $A_N(t)=\int e^{tT}\,d\sigma$ 为单点配分，$\sigma$ 是单位球面概率。定义
$$
 \Phi(q,p)=\inf_{\lambda\in\mathbb R^V}
 \left\{\sum_{\{i,j\}}J_{ij}[\cosh(\lambda_i-\lambda_j)-1]
                  +\sum_i(q_i e^{-\lambda_i}+p_i e^{\lambda_i})\right\}.
$$
对固定图和原荷，
$$
 \boxed{\qquad
 G_h(q,p)-|V|\log A_N(2h)-\sum_{\{i,j\}}J_{ij}
                           \longrightarrow\Phi(q,p)
           \qquad(h\to\infty).
 \qquad}                                                              \tag{3}
$$
事实上先固定 $\lambda$，在各点 $z_i$ 的圆周角上平移积分线，将 $z_i,\bar z_i$ 分别换成 $e^{-\lambda_i}z_i,e^{\lambda_i}\bar z_i$。原被积函数在角变量上整且周期，给定半径后可以作这种变换。现在补荷是实场 $2hT$。以单点配分归一后，在这份乘积律下所有自旋收敛到正 $T$ 轴。余项指数在固定 $\lambda$ 紧集上连续且一致有界。极限中每条边读出 $J_{ij}\cosh(\lambda_i-\lambda_j)$，原荷项读出 $q_i e^{-\lambda_i}+p_i e^{\lambda_i}$，故被极小化的凸函数在紧集上一致收敛。两侧原荷都有时，极限函数在无穷远趋于无穷。取充分大的球，使球面值均高于原点，再用凸性可将大 $h$ 的极小点限制在球内。单侧原荷时 $\Phi=0$，前节证明已能在 $\lambda=0$ 计算无原荷的极小值。由此得 (3)。

## 裸端荷的竞争

现在取最近邻自由柱，边强 $\beta>0$，两个端面 $L,R$ 相距 $n$，横截面积 $S$，允许任意有限的两端延伸。令 $B$ 是中间三分之一，取
$$
          q=\mathbf1_B,\qquad
      p_L=a\mathbf1_L,\qquad p_R=b\mathbf1_R,\qquad a,b\ge0 .
$$
这里没有端面实场。定义
$$
 I_h=G_h(q,p_L)+G_h(q,p_R)-G_h(q,p_L+p_R)-G_h(q,0),
$$
并令 $I_\infty$ 为用 $\Phi$ 取代 $G_h$ 的同式。由 (2) 及边界连续性，$I_h\ge0$。在 $p=0$ 的连续性可直接由下界 $P(h\mathbf1,h\mathbf1)$ 和固定任意接近极小值的有限 $\lambda$ 作上界得到。$h=0$ 则直接用两种荷的协方差符号。由 (1)、(3)，以 $m_i^A=m_i(h;q,\sum_{\alpha\in A}p_\alpha)$ 记号，
$$
 \boxed{\qquad
 I_0=I_\infty+
       2\lim_{H\to\infty}\int_0^H
          \sum_{i\in V}(m_i^{LR}+m_i^\varnothing-m_i^L-m_i^R)\,dh .
 \qquad}                                                              \tag{4}
$$
右侧只断言截断积分的极限存在。这里 $I_\infty$ 与柱的两端延伸无关。事实上在 $\Phi$ 里逐层取平均，由凸性可令各层内势恒定，而延伸段取常数即可。下节还证明对任意固定 $K>0$，
$$
       \log(2+a+b)\le n^K\quad\Longrightarrow\quad
                        0\le I_\infty\le C_{\beta,K} S/n .           \tag{5}
$$
因此若只看四张延伸柱上 (4) 的交替差，确定性项严格相消。对单图上界而言，剩余问题是控制四个磁化之差的积分。

## 确定性上界

以下除去共同乘数 $S$。在 $B$ 的正中删去一条层间边。对 $p_L+p_R$，删边后的极小值等于左半只带 $p_L$ 和右半只带 $p_R$ 的极小值之和，且不大于原值。对 $p_L$ 单独的图，可将左半的极小势按断面值常数延伸到右侧。若最后一个左半中段点的势为 $\lambda_m$，这样增加的代价至多 $C n e^{-\lambda_m}$。右侧同理。因 $\Phi(q,0)=0$，只要证明 $e^{-\lambda_m}\le C n^{-2}$ 即得 (5)。

取 $a>0$，否则相应图的代价为零。把左半中段从左向右编号为 $1,\ldots,m$，$m\asymp n$。令 $b_j=e^{-\lambda_j}$。极小点方程从断面反推，得到
$$
        \beta\sinh(\lambda_j-\lambda_{j-1})=\sum_{k=j}^m b_k ,
        \qquad
        b_{j-1}\ge b_j\left(1+\frac1\beta\sum_{k=j}^m b_k\right).
                                                                        \tag{6}
$$
中段之前到原端面 $L$ 的流恒定且向左为正，故 $b_1\le e^{-\lambda_L}$；原端点方程给 $a e^{\lambda_L}=\sum_{j=1}^m b_j$。因而 $b_1\le\sqrt a$。由 $b_j^2\le\beta b_{j-1}$，在前 $O_K(\log n)$ 个点之后就有 $b_j\le C_\beta$。这一步只用 (5) 对 $\log a$ 的限制。

从 $m$ 往左，若当前值至少为 $v$，则在其后可向左走的 $l$ 步内，由 (6) 各步至少增加 $v^2/\beta$ 乘已走步数，含当前步。所以至多走 $\lceil\sqrt{2\beta/v}\rceil$ 步即可达到 $2v$，除非已经走出区间。从 $b_m$ 开始取这些二进目标，直到超过 $C_\beta$，总步数至多 $C'_\beta/\sqrt{b_m}$。这里每一步数的向上取整都可吸入常数，因为所用 $v\le C_\beta$。在已知有界的后段内不能达到最终目标，而该段长度至少 $c n$。这就给出 $b_m\le C n^{-2}$。
