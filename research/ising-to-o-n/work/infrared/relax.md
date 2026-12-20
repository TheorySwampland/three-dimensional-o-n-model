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

## 配平点的角响应

回复任意有限连通图。允许各原正、负荷各自有多个标号，假设两种总强度都正，所有补荷强度都是同一 $h>0$。在极小点置
$$
       B_i=\frac{e^{\lambda_i}z_i-e^{-\lambda_i}\bar z_i}{2},
       \quad A_i=\frac{e^{\lambda_i}z_i+e^{-\lambda_i}\bar z_i}{2},
       \quad C_{ij}=-\operatorname{Cov}(B_i,B_j).
$$
于是 $\langle B_i\rangle=0,\ \langle A_i\rangle=m_i$。对 $N\ge3$，在其余轴上任取单位方向 $Y$，令 $K_{ij}=\langle Y_iY_j\rangle$。有
$$
 \boxed{\quad
    C_{ij}\ge K_{ij}\ge0,\qquad
    C_{ij}\ge
       \max\big\{|\operatorname{Cov}(A_i,A_j)|,
                      |\operatorname{Cov}(A_i,B_j)|\big\},\qquad
    \sum_j C_{ij}\le\frac{m_i}{2h}.
 \quad}                                                              \tag{6a}
$$
前两项事实上可将 $A_i,A_j$ 分别换为 $A$ 与其余实坐标的任意实单位方向。因为 $B_i$ 加减这样的读数都在[协方差锥](probe.md#任意两点的上界)里，分别对两个正负号求和及做差即得上界。$Y$ 符号给出 $K_{ij}\ge0$。最后一项用
$$
                   H_{ij}=2h m_i\delta_{ij}-4h^2 C_{ij}
$$
及其行和非负，见 (2) 前的图 Laplace 表示。由 (6a) 及
$\operatorname{Cov}(A_i,A_i)+m_i^2+C_{ii}+(N-2)K_{ii}=1$
还可得 $m_i^2+N m_i/(2h)\ge1$，给出大 $h$ 下与所有原荷无关的一致下界。

给原有标号 $\alpha$ 记强度 $v_\alpha>0$，配号 $\epsilon_\alpha=1$ 表示正荷，$\epsilon_\alpha=-1$ 表示负荷。令 $t_\alpha=\epsilon_\alpha\log v_\alpha$。以 (2) 所用的全部标号 Laplace 矩阵为准，把同一点的两种补荷标号合并为一点。记补荷点与原标号之间的边权为 $w_{i\alpha}$。则
$$
 \begin{aligned}
     U_{i\alpha}:=\partial_{t_\alpha}\lambda_i
        &=(H^{-1}w)_{i\alpha}\ge0,\qquad
                       \sum_\alpha U_{i\alpha}=1,\\
     |\partial_{t_\alpha}\log m_i|&\le U_{i\alpha}.                    \tag{7}
 \end{aligned}
$$
第一行是极小点方程的微分和全部行和为零。第二行用沿此变化的全部正荷不减、负荷不增。由同号和异号导数的符号，$M_i$ 不增、$N_i$ 不减。对 $m_i=e^{\lambda_i}M_i=e^{-\lambda_i}N_i$ 求对数导数即得。特别地，若同时变动多个原荷，取 $\delta=\max_\alpha|\log(v_\alpha'/v_\alpha)|$，则
$$
       |\log(m_i'/m_i)|\le\delta,\qquad
       |\lambda_i'-\lambda_i|\le\delta .
$$
这里固定所有补荷强度。

在原图的未受场方向，另有一个带权的行和约束。在 (1) 中将 $M_i,N_i$ 各用[实横核的整体转动](null.md#单侧转动)写出，取算术平均，得
$$
 m_i=\sum_j K_{ij}\left[
            e^{\lambda_i}p_j+e^{-\lambda_i}q_j+
                2h\cosh(\lambda_i-\lambda_j)\right] .                 \tag{8}
$$
因此不仅 $2h\sum_j K_{ij}\le m_i$，介于两点的伸缩差大时也保留了相应的指数权。这些约束控制配平处的一阶响应，尚未给出 (4) 所需的混合差方向。

## 只在中段加补荷

对上面的柱，可以把 (4) 的积分严格限制在 $B$ 内，仍在 (5) 的尺度上控制大补荷极限。令
$$
   \widehat G_h(q,p)=
       \inf_{\lambda\in\mathbb R^B}
          P(q+h\mathbf1_B e^\lambda,p+h\mathbf1_B e^{-\lambda}),
       \qquad q=\mathbf1_B .
$$
取 $\widehat I_h$ 为上面 $I_h$ 的相同组合。$h=0$ 时仍有 $\widehat I_0=I_0$。记 $\widehat m_i^A$ 为相应极小点上的配平磁化。无原负荷时，如前只用真实中段场 $2hT$ 的磁化。则
$$
 \boxed{\quad
 \begin{aligned}
 I_0&=\widehat I_\infty+2\lim_{H\to\infty}\int_0^H
      \sum_{i\in B}
          (\widehat m_i^{LR}+\widehat m_i^\varnothing-
                    \widehat m_i^L-\widehat m_i^R)\,dh ,\\
               0&\le\widehat I_\infty\le C_{\beta,K} S/n
                         \qquad (\log(2+a+b)\le n^K).
 \end{aligned}
 \quad}                                                               \tag{9}
$$
常数不依赖两端延伸。因 $0\le\widehat m\le1$，$0\le h\le n^{-2}$ 的整段贡献至多 $C S/n$。下面给出大补荷极限及其上界。极小点、(1)、(2) 的证明原样适用，只把补荷点限制到 $B$。

### 两个外部配分

设 $B$ 由 $m$ 层组成，暂把层号改为 $1,\ldots,m$。左边剩余柱上的对数配分记为 $\Lambda_a(\lambda_1)$。其中保留原荷 $a\bar z$，在紧邻第一层的外点加上该层同编号点传出的场
$$
                     \frac{\beta}{2}
                      (e^{\lambda_i} z+e^{-\lambda_i}\bar z).
$$
$\lambda_1$ 在这里表示一整层的数组。右边记为 $\Lambda_b(\lambda_m)$，定义相同。这些对数配分关于传出场的对数伸缩凸，边界点之间不必同值。

对固定 $\lambda$，只在 $B$ 平移积分线。这时 $\widehat G_h$ 对应的变分目标，减去
$|B|\log A_N(2h)$ 和 $B$ 内所有边强之和，在紧集上一致趋于
$$
 \mathcal E_{ab}(\lambda)=
     \sum_{i\in B}e^{-\lambda_i}
    +\sum_{\{i,j\}\subset B}\beta[\cosh(\lambda_i-\lambda_j)-1]
    +\Lambda_a(\lambda_1)+\Lambda_b(\lambda_m).                         \tag{10}
$$
边和取中段内的最近邻边。新边界场的两个系数由
$z_i=e^{-\lambda_i}$、$\bar z_i=e^{\lambda_i}$ 代入原跨界指数给出。至少一个原负荷非零时，(10) 的子水平集有界。确实每个外部配分不小于其无源配分，第一项和边项控制 $\lambda$ 的负部和振幅。若各点共同趋于正无穷，则在有原负荷的一侧，仅从边界取一支正荷、原端面取一支负荷的项就使配分趋于无穷。故极小与极限可按 (3) 交换。

两端原负荷都为零时，两个外部配分各自在常数数组上取极小，且不依赖该常数。因为此时对数配分在取负下不变，凸性给出零处的极小，再用两荷平衡。故 (10) 的下确界为 $\Lambda_0(0)+\Lambda_0(0)$，两项分别取左右外部图的值。实际大补荷极限也给这个值，因为此时可按第一节先去掉原正荷，再对 $B$ 的真实强场取极限。这样得到 $\widehat I_\infty$，即 (10) 的四个极小值组合。

### 中央势的下界

设 $a+b>0$，取 (10) 的极小点。先减去两外部图的无源对数配分。在全零试验势上，两个外部改动的代价各至多 $C S(1+a+b)$。例如保留真实的边界场，对另一端的复荷指数取模上界 $e^{aS}$；两个外部图的体积项已经减去。故
$$
                  \sum_{i\in B} e^{-\lambda_i}
                      \le C S(n+a+b).                                 \tag{11}
$$
写 $u_k=\min_{i\in k}\lambda_i$。在严格内部的一层，取达到最小值的点写极小方程。同层的双曲正弦项非正，将两侧的纵向邻点换成各层最小值只会使左边增加。因此
$$
      \beta\sinh(u_k-u_{k-1})+\beta\sinh(u_k-u_{k+1})
                                                     \ge e^{-u_k}.
$$
固定距两边均至少 $c n$ 的中央一层，沿使某个双曲正弦项至少为右边一半的方向往外推进。将沿途各层从零开始编号，记
$b_l=e^{-u_{k\pm l}}$。若 $\mathcal J_l$ 为第 $l$ 步下降的势差的双曲正弦乘 $\beta$，就有 $\mathcal J_1\ge b_0/2$，且
$$
        \mathcal J_{l+1}\ge\mathcal J_l+b_l,\qquad
        b_{l+1}\ge b_l(1+\mathcal J_{l+1}/\beta).
$$
所以若在当前一层已有 $b_l\ge v>0$，则沿此方向至多再走
$\lceil\sqrt{4\beta/v}\rceil+1$ 步就翻倍，除非已到外端。达到固定阈值 $B_*>\max(4\beta,2)$ 之前，所需总步数至多 $C_\beta/\sqrt{b_0}$。达到后每步都有 $b_{l+1}\ge b_l^2/(2\beta)$。由 (11) 和 $\log(2+a+b)\le n^K$，这种增长只能持续 $O_{\beta,K}(\log n)$ 步。因此在中央层必有 $b_0\le C_{\beta,K}/n^2$。

### 截顶和分离

取正中相邻的两层，选
$c_n=2\log n-C_{\beta,K}'$
使这两层各点的极小势都不低于 $c_n$。令 $\lambda'_i=\min(\lambda_i,c_n)$。内部边的代价不增，第一项增加至多 $|B|e^{-c_n}\le C S/n$。两个外部配分也不增。以左侧为例，连续降低当前最大值 $s$。把该外部图全部正荷乘 $e^{-s}$，负荷乘 $e^s$，不改变配分或关于边界伸缩参数的偏导。此时各点总正荷强度不超过负荷强度，而在被降低的边界点，两种传出场强度相等。于是 $\langle z_i\rangle\ge\langle\bar z_i\rangle$，由正负荷交换对称和同号、异号偏导的符号即可；也可直接用未受场方向的整体转动。因此该点原伸缩参数的偏导非负。沿截顶过程分段积分即得结论。

在正中两层间分开。左单源图 $(a,0)$ 在左半取 $\lambda'$，右半全取 $c_n$，右单源图 $(0,b)$ 对称取值。将两图的试验代价相加，正好等于 $\mathcal E_{ab}(\lambda')$、$(0,0)$ 的下确界以及 $|B|e^{-c_n}$ 三者之和。中央交界边都无代价。故
$$
            0\le\widehat I_\infty\le 2|B|e^{-c_n}\le C S/n .
$$
这里非负性也可直接从 (2) 取极限。于是 (9) 成立。
