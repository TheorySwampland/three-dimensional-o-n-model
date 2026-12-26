# 一片弱白场对任意远磁腿的实际折扣

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$，只设[非零全格距磁极限](../normalization.md)，不设柱曲率或共形。用 $V_{ij}=\langle s_i^1s_j^1\rangle$，$X_r=\sum_{|i|_\infty\le r}2V_{0i}$，$g_r=X_r/r^3$。在一片白噪声中考察两端自适应方向的后验协方差算子范数。

## 不要求两色同点观测

在原格 $Q_{Kr}$ 内按[两方向报告](small.md)读取
$$
      y_i=\sqrt{t/X_r}\, B_i s_i+\xi_i,\qquad
      0\preceq Q_i=B_i^{\mathsf T}B_i\preceq I_2,\qquad
                     r^{-3}\sum_i Q_i\succeq \delta I_2 .           \tag{1}
$$
这里 $K,\delta>0$ 固定。给定 $k>0$，端点 $a\in Q_{Kr}$，$|a-b|\ge kr$，允许 $|b|/r\to\infty$。有 $\epsilon>0$，对每个固定 $1\le p<\infty$ 存在 $t_0>0$ 使充分大 $r$ 时
$$
 \boxed{\quad
       \left(E\|\operatorname{Cov}(s_a,s_b\mid y)\|_{\rm op}^p\right)^{1/p}
             \le (1-\epsilon t)V_{ab},\qquad 0\le t\le t_0 .
       \quad}                                                       \tag{2}
$$
端点、各处的方向和观测位置均可依赖格距，在报告前选定。常数 $\epsilon$ 可依赖 $K,\delta,k$ 及模型。每个位置只读一维也可，允许设计成互补两组位置，甚至各自取任意正体积比例的交错点。在任一位置同时给两色相同精度时，后验即通常 XY 加随位置变化的线性实场。

可用纯噪声输入，亦可用任意独立有限零场自由子图样本在 (1) 生成数据。还可择取两份独立样本按任意预定点表接成一份输入，推断仍用全格模型、同一精度及设计。所有结论只在这片观测上使用，不在其余点另给任意背景。

## 两点比的级集

由[全格距二点和局部平方收敛](../normalization.md#全列给出的严格改进)，$q=2\Delta\in(1,3/2)$，对 $u\ne0$ 有
$$
              V_{0,\lfloor r u\rfloor}/g_r\longrightarrow A|u|^{-q},
                        \qquad A>0
$$
在分离紧集一致。在固定有界区域上左侧平方积分一致有界。对 $|b|\le 3(K+k+1)r$，$V_{ab}\asymp g_r$，且 $\sum_{i\in Q_{Kr}}V_{xi}^2\lesssim r^3g_r^2$，$x=a,b$。当 $|b|>3(K+k+1)r$，则 $V_{bi}\asymp V_{ab}$ 一致，若 $|b|/r\to\infty$，该比一致趋一。后者以 $|b|$ 的整数部作大半径，用分离紧集收敛即可。因此取 $w_i=X_r^{-1/2}$，只在 $Q_{Kr}$ 使用，得[有限图上界 (1)](small.md#试验与界)中统一的 $H$。对有限自由子图生成的输入，$V$ 逐点只小。由同文 (7) 输入密度和一之差的二阶范数为 $O(t)$，两份样本接合时是两个密度之积，仍有同一界。

以 $R_i=V_{ai}/V_{bi}$。在去掉 $a,b$ 的 $\rho r$ 邻域后，$V_{ai}V_{bi}/(V_{ab}X_r)\gtrsim r^{-3}$，常数可依赖 $\rho>0$。给任意反例列，取子列使 $a/r\to a_*$，$b/r\to b_*$ 或 $|b|/r\to\infty$。则 $R_i$ 乘与 $i$ 无关的因子后，在所留点上一致趋于下列关于 $x=i/r$ 的函数，
$$
        \left(\frac{|b_*-x|}{|a_*-x|}\right)^q,
        \qquad\text{或}\qquad |a_*-x|^{-q} .
$$
各个等值面是球面或平面，三维体积为零。因此
$$
   \lim_{\eta\downarrow0}\limsup_{r\to\infty}
       r^{-6}\#\{i,j\text{ 留下}:|\log R_i-\log R_j|<\eta\}=0.      \tag{3}
$$
确实在任意相应子列上，对两个自变量套用格点计数向 Lebesgue 的弱收敛及闭邻域上界即可。子列论证给全部允许端点的一致性。

取 $\rho$ 充分小使所留的 $r^{-3}\sum_i Q_i\succeq(\delta/2)I_2$，用同文 $[Q_i,Q_j]$ 的记号，则
$$
      r^{-6}\sum_{i,j\text{ 留下}}[Q_i,Q_j]
             =2\det(r^{-3}\sum_{i\text{ 留下}}Q_i)\ge\delta^2/2 .
$$
每项至多二。取 $\eta$ 充分小，(3) 的坏对至多用去一半。由[非退化折扣 (4)](small.md#化为两点比和方向的夹角)即得 $\kappa$ 的共同正下界，再用二阶余项得 (2)。

## 只算标记路均值会看不见这一项

取 $B_i=I_2$ 或零，令 $U$ 为非零位置集，保留 (1)，再令 $a,b,U$ 互距至少 $kr$，$|b|\le K' r$。在给定报告后的实场中，[两枚腿只与对方相连的标记路](../../continuity/real-wick.md#被标记的一条路) $K^\circ_{ab}$ 支配 (2) 的随机算子范数。对真实输入及一切 $t\ge0$，
$$
     0\le 1-E K^\circ_{ab}/V_{ab}
               \le t\,r^{-(D_2-q)+o(1)},\qquad D_2>q.              \tag{4}
$$
这里取有限自由耗尽图上平均的任意聚值。事实上由[真实标记路的高斯消元 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)，$E K^\circ_{ab}$ 是起始质量 $V_{ab}$ 的非负指数混合，故损失不超过 $t$ 乘该损失在零点的右导数，即
$$
            V_{ab}-E K^\circ_{ab}\le \frac{t}{X_r}
                                      \sum_{i\in U} W_{ai|bi}.
$$
求零点导数时，用两个第一色标号读取 $K^\circ_{ab}$，高斯积分的一次项在 $i$ 增两条同色腿。旧标号必须相连，故加腿权为 $W_{ab|ii}$ 乘两个颜色选择，抵消指数的二分之一。噪声补偿扣去 $V_{ab}/2$，净值为 $-W_{ai|bi}$。逐个有限体积微分后只传递上述不等式。$8 W_{ai|bi}=E[x_i^2\bar x_a\bar x_b]$，其中 $x_i=X_i+\mathrm i Y_i$。由[分离双荷 (1)](../../large-charge/dipole.md)及[真二荷指数](../pole/exponent.md)至多为 $g_r r^{-D_2+o(1)}$，即得 (4)。

所以 (2) 取得了一项只由两方向后验响应保留的严格小量，不能从 (4) 的路径寿命直接读出。这里也尚未把 (2) 迭代到已有大量其它观测的情形。
