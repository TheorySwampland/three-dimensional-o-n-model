# 差方向若有有限多条双向无穷轨道

取[两种合并方向](sum-line.md)的两份独立 $\mathcal Q_0$，令 $k_\delta$ 为差方向的双向无穷轨道数，$D$ 为这些轨道访问的全部顶点。$k_\delta$ 是确定的常数。记
$$
         X_R=\sum_{Q_R}G(x),\qquad B_R=\sum_{Q_R}G(x)^2 .
$$
在 $B_R=o(R)$ 时成立
$$
                   \boxed{\qquad k_\delta\in\{0,1,\infty\}.\qquad}   \tag{1}
$$
若进一步有 $B_R\le C R^{1-\epsilon}$ 在某列半径成立，其中 $\epsilon>0$，则
$$
                             k_\delta=\mathbf1_{\{\kappa>0\}} .
$$
第二条中 $B_R=o(R)$ 也可从该子列条件推出。否则由[红外滑动](../../infrared/scale.md)及逐点上界和 Cauchy，$X_R\asymp R^2$，$B_R\asymp R$ 贯穿全部大半径。

## 同时命中的上界

有
$$
   \Pr(x,y\in D)
       \le C_\beta [G(x)+G(x-y)][G(y)+G(x-y)] .                      \tag{2}
$$
这适用于两处可能在不同轨道上的情形。为证，取两份有限端点流，散度 $0-u,0-v$，按各自总质量归一。这里 $0$ 表示原点的一枚单位正荷。记 $I$ 为差方向从 $v$ 到 $u$ 的开迹访问点集。先作自由盒穷竭。由[有限圈的 Gram 表示](difference-line.md#差方向有限圈的-gram-表示)，对任意固定有限集 $W$，
$$
           \Pr(D\cap W=\varnothing)
                 =\lim_{|u|\to\infty}\lim_{|v|\to\infty}
                         \Pr(I\cap W=\varnothing).
$$
确实只须在该处 (3) 以整个 $W$ 替代单点，披露所有触及 $W$ 的差方向闭圈，在 $W$ 上把剩余削弱取为零。该处关于有限模式、弱极限及范数平方的论证逐字适用。对 $\{x\},\{y\},\{x,y\}$ 三个集合取容斥，得到同时命中的迭代极限。

在有限端点的同时命中事件中，按两种顺序反转两点间的一段差方向开迹。两份荷表成为
$$
                 0-u\pm(x-y),\qquad 0-v\mp(x-y).
$$
切口的重数矩代价一致有界，见[有限段计数](sum-line.md#一段及多段反向)。将两个端点送远，所得乘积上界为 $C_\beta a_{0+x-y}a_{0+y-x}$，即 (2)。点重合时由概率至多一即可。

## 适于平方泡图的权重

假设 $\kappa>0$，否则已知 $k_\delta=0$。令 $r_n=2^n$，取 $0<\alpha<3/2$，当 $r_n^{-\alpha}X_{r_n}$ 不小于此前所有值时称 $n$ 为纪录。写
$$
          d_n=r_n^{-3} X_{r_n}^2,\qquad
          b_n=B_{r_n},\qquad
          U_n=\frac{\#\big(D\cap(Q_{r_n}\setminus Q_{r_n/2})\big)}
                       {X_{r_n}} .
$$
用[正融合的纪录壳](../../xy-threshold/fusion.md#全尺度的平方泡图)，$b_n\asymp\sum_{j\le n,\ j\ {\rm 纪录}}d_j$，且在纪录壳上 $G(x)\asymp X_{r_n}/r_n^3$。第一项也可直接把两个纪录之间的 $d_j$ 由此前最后纪录控制，衰减因子为 $2^{-(3-2\alpha)}$ 的相应次幂。因 $b_n\to\infty$，必有
$$
                      \sum_{n\ {\rm 纪录}}\frac{d_n}{b_n}=\infty .
$$
事实上若收敛，则各非零增量与当前累积和的比趋零且可和，从某点起可用两倍该比控制累积和对数的增量，矛盾。取某个固定奇偶类的纪录使这级数仍发散，下文只用这一列，略去有限个小半径。

由[单点下界](difference-line.md#结论)及 (2)，在这些纪录上有
$$
           \mathbb EU_n\ge c_\kappa>0,\qquad
           \mathbb EU_n^2\le C b_n/d_n,\qquad
           \mathbb E(U_n U_l)\le C\quad(n\ne l).                      \tag{3}
$$
第二式中两个相距很近的点留下 $G(x-y)^2$，所以放大到 $C r_n^3 B_{2r_n}/X_{r_n}^2$ 即足够。若 $l\ge n+2$，分别在两壳上的点 $x,y$ 满足 $G(x-y)\le C G(y)\le C' G(x)$，由固定倍率的纪录估计及坐标单调性得到。这就给第三式。

置 $\omega_n=d_n/b_n$，并对所选的纪录取
$$
               V_N=\frac{\sum_{n\le N}\omega_n U_n}
                            {\sum_{n\le N}\omega_n}.
$$
由 (3) 有 $\liminf_N\mathbb E V_N>0$、$\sup_N\mathbb E V_N^2<\infty$，后式的对角项仅付 $C/\sum_{n\le N}\omega_n$。特别是这些归一量一致可积。

## 两条以上与有限覆盖不能同时成立

若 $2\le k_\delta<\infty$，令 $E_W$ 为每条双向无穷轨道均触及固定有限窗 $W$ 的事件。则 $E_W$ 的概率沿任一穷竭趋一。对任意 $x\in D\cap(Q_R\setminus Q_{R/2})$，在 $E_W$ 上可以从所在的双向无穷轨道选一段连至 $W$。再在另一条双向无穷轨道上选一段，端点一处在 $W$ 内，另一处 $y$ 有 $R$ 种选择，沿第一段的同一方向向外数 $R$ 步即可。具体说，若第一段顺向自 $W$ 至 $x$，第二段亦从 $W$ 向前；若第一段顺向自 $x$ 至 $W$，就在第二条线逆走 $R$ 步取切口。每一步确定不同的配对切口，允许顶点重复。

按[两段反向](sum-line.md#一段及多段反向)，固定两枚内点、外端 $x,y$ 及共同方向时，上述段组的期望数至多为
$$
                         C_W G(x)G(y)[G(x)+G(y)] .
$$
对 $x$ 在给定壳、$y$ 在 $W+Q_R$ 内求和，便有
$$
          \mathbb E[\mathbf1_{E_W} U_n]
                        \le C_W B_{r_n}/r_n\longrightarrow0 .
$$
有限加权初段在 $V_N$ 中的权重趋零，所以 $\mathbb E[\mathbf1_{E_W} V_N]\to0$。但由一致可积性，$\sup_N\mathbb E[\mathbf1_{E_W^c} V_N]$ 可随 $W$ 增大而任意小，与 (3) 矛盾。这给出 (1)。在所述子列幂界下，[多段计数 (2)](sum-line.md#结论)另已排除 $k_\delta=\infty$，故得加强结论。
