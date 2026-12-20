# 二分四分量图的全纯梯度

给出一个[球面负一次范数](../infrared/hodge.md)的变体。试验只用两个复坐标的全纯多项式。虽然全纯投影不是微分算子，各点梯度与伴随的交换子最多越过两条边，而且对分开的两个端点，投影前后的交量完全相同。

## 波函数和端点投影

取二分有限图 $\mathcal A\sqcup\mathcal B$，球面自旋 $(T,Y,U,Z)\in S^3$，每边 $J_{ij}s_i\cdot s_j$，单点场 $h_i T_i$，$h_i\ge0$。令
$$
 x_i=U_i+\mathrm i Z_i,\qquad y_i=T_i+\mathrm iY_i
                       \qquad (i\in\mathcal B)
$$
在 $\mathcal A$ 上改用两个共轭。记 $b_{ij}=J_{ij}/2$，在所有复坐标上取整函数
$$
    E=\exp\bigg(\sum_{\{i,j\}} b_{ij}(x_i x_j+y_i y_j)
                             +\tfrac12\sum_i h_i y_i\bigg).
$$
以 $\sigma$ 表示各点独立的均匀球面概率，实际律为
$d\mu=|E|^2 d\sigma/\mathcal Z$，$\mathcal Z=\int |E|^2\,d\sigma$。

在 $L^2(\sigma)$ 中取全纯多项式的闭包 $\mathscr H$，投影记 $\Pi$。这是各点全纯空间的张量积。点 $i$ 的单项式 $x_i^p y_i^q$ 互相正交，模方为 $p!\,q!/(p+q+1)!$，因 $|x_i|^2$ 均匀于 $[0,1]$。记 $M_{i,a}$ 为乘以坐标 $a=x,y$，$\partial_{i,a}$ 为全纯偏导，$N_i$ 为该点总次数算子。于是
$$
   M_{i,a}^*=(N_i+2)^{-1}\partial_{i,a},\qquad
   \partial_{i,a}^*=M_{i,a}(N_i+2).
$$
此处的 $M$ 是乘法算子，与[二分图角频率](bipartite.md)中的二阶矩无关。

设两端实权 $l,r$ 不交支撑，记
$$
  P=\Pi[(l\cdot U)E],\qquad Q=\Pi[(r\cdot U)E],
         \qquad K_{ij}=\mathbb E_\mu U_i U_j .
$$
则
$$
  \langle E,P\rangle=\langle E,Q\rangle=0,\qquad
  \boxed{\qquad\langle P,Q\rangle/\mathcal Z=l^\top K r.\qquad}       \tag{1}
$$
第一式用 $U$ 反射。对 $i\ne j$，$(1-\Pi)U_i E$ 只在 $i$ 的因子上垂直于全纯函数，其余各点仍全纯，故与 $(1-\Pi)U_j E$ 正交。这给出 (1)，不要求两个端点处于同一侧颜色。

## 梯度和至多两步的交换子

取速率 $\lambda_i>0$，定义
$$
 \begin{aligned}
 D_{i,a}&=\partial_{i,a}-\sum_j b_{ij}M_{j,a}
                                 -\tfrac12 h_i\mathbf1_{\{a=y\}},\\
 d_{i,a}&=\sqrt{\lambda_i}D_{i,a}.
 \end{aligned}
$$
所有 $D$ 两两对易，且 $D_{i,a}(E F)=E\partial_{i,a}F$。对 $i\ne j$ 有
$$
 \begin{aligned}
 [D_{i,a},D_{j,c}^*]
  = b_{ij}(M_{i,a}^*M_{i,c}^*+M_{j,a}M_{j,c})
        +\sum_k b_{ik}b_{jk}[M_{k,a},M_{k,c}^*].
 \end{aligned}                                                       \tag{2}
$$
因为同一点 $[\partial_a,M_c^*]=-M_a^* M_c^*$，
$[M_a,\partial_c^*]=-M_a M_c$，可由单项式逐个验证。因乘法范数至多一，(2) 右侧范数至多 $2b_{ij}+2\sum_k b_{ik}b_{jk}$。可见不同点间只在距离一、二有耦合。另有
$$
           P=\tfrac12\sum_i l_i (M_{i,x}+M_{i,x}^*)E .
$$
用 $[D_{j,a},M_{i,x}]=\delta_{ij}\delta_{ax}$，
$[D_{j,a},M_{i,x}^*]=-\delta_{ij} M_{i,a}^*M_{i,x}^*
                     -b_{ji}[M_{i,a},M_{i,x}^*]$，
知 $dP$ 只在左端及其一步邻域非零。$dQ$ 同理。

取 $\mathcal L=d^*d$ 为函数上的算子，记其在 $E^\perp$ 的逆仍为 $\mathcal L^{-1}$。对一阶形式 $\alpha=(\alpha_{i,a})$ 取二次型
$$
       \mathcal H[\alpha]=\|d^*\alpha\|^2+
        \tfrac12\sum_{i,j,a,c}\|d_{i,a}\alpha_{j,c}-d_{j,c}\alpha_{i,a}\|^2 .
$$
其形式算子的块为 $\mathcal L\,\delta_{ij}\delta_{ac}+[d_{i,a},d_{j,c}^*]$，且
$\mathcal H dF=d\mathcal L F$。

这里的算子等式可在总次数任意幂的共同定义域上使用。具体地，$\sum_{i,a}\lambda_i\partial_{i,a}^*\partial_{i,a}=\sum_i\lambda_i N_i(N_i+1)$，其余项至多一次增长且只把总次数改变有界步数。故 $\mathcal L$ 的闭二次型定义域为总次数一次的定义域，向 $\mathscr H$ 的嵌入紧。核为 $\mathbb C E$，因为乘 $E$ 及 $E^{-1}$ 都有界且保持一次定义域，$D$ 经该共轭变为全纯偏导。乘子的定义域性质由对多项式先求导再闭包得到。由此 $\mathcal L^{-1}$ 在 $E^\perp$ 上有界。若右侧在各次定义域，解也如此。确实将一次项移到右侧，先得二次定义域，按总次数分块逐次提升即可。$P,Q,E$ 都在各次定义域，可由指数级数的阶乘尾直接验证。因此下文各步也可先对次数截断作多项式运算，再在各次定义域的范数传极限。

## 两个全纯测试的必要代价

定义
$$
       \mathcal V_l=\sup_F
          \frac{|\mathbb E_\mu[(l\cdot U)F]|^2}
               {\sum_i\lambda_i\mathbb E_\mu(
                          |\partial_{i,x}F|^2+|\partial_{i,y}F|^2)} ,
$$
上确界只取非常数全纯多项式，$\mathcal V_r$ 同理。由 $E$ 乘法及其有界逆同样保持一次定义域，
$$
      \mathcal V_l=\mathcal Z^{-1}\|d\mathcal L^{-1}P\|^2,\qquad
      \mathcal V_r=\mathcal Z^{-1}\|d\mathcal L^{-1}Q\|^2 .
$$

设图按层排列，每条边只在同层或相邻层，$\max_i\sum_j J_{ij}\le J_*$。左右源之间有中段 $B$，由连续 $n\ge32$ 层组成，取 $\lambda_i=1$ 于 $B$，其余点任意。则
$$
          \boxed{\qquad n^2|l^\top K r|
                        \le C(J_*)\sqrt{\mathcal V_l\mathcal V_r}.\qquad}
                                                                     \tag{3}
$$
证明选 $\alpha=d\mathcal L^{-1}P,\ \delta=d\mathcal L^{-1}Q$，使
$\mathcal H\alpha=dP,\ \mathcal H\delta=dQ$。选两个逐层线性截断 $f,g$，分别从零到一、从一到零。$f$ 的变化在 $B$ 中的第 $1/8$ 到 $3/8$ 处，$g$ 的变化在 $5/8$ 到 $7/8$ 处，分别向中间取整，斜率至多 $C/n$。它们作一阶形式点标号的乘法算子。由上述支撑和传播距离，
$$
 \begin{aligned}
   \langle P,Q\rangle
      &=\langle f\alpha,\mathcal H\delta\rangle
         =\langle\mathcal H f\alpha,g\delta\rangle ,\\
   \mathcal H[f\alpha]
      &=-\tfrac12\sum_{i,j,a,c}(f_i-f_j)^2
                  \langle\alpha_{i,a},[d_{i,a},d_{j,c}^*]\alpha_{j,c}\rangle
              \le C(J_*)n^{-2}\|\alpha\|^2 .
 \end{aligned}
$$
第一行因为 $\mathcal H f\alpha=[\mathcal H,f]\alpha$ 支在第一条变化带的两步内，第二行从二次型减去 $\langle f^2\alpha,\mathcal H\alpha\rangle=0$ 后对称化。所用不同点的速率都是一，(2) 的范数上界有有界行和。对 $g\delta$ 同理，在第一行用二次型的 Cauchy 及 (1) 即得 (3)。

## 只读总次数的速度

对任一非负 $l$，以下给 $P$ 一个显式散度解。令 $n$ 记录全部单项式次数，$n_{i,x},n_{i,y}$ 是在 $i$ 的两种次数，$\nu_i=n_{i,x}+n_{i,y}$。写 $e(n)$ 为 $E$ 的相应系数，含负次数时取零。按正交平方抽取
$$
  \mathbb P(n)=\frac{e(n)^2}{\mathcal Z}
                  \prod_i\frac{n_{i,x}! n_{i,y}!}{(\nu_i+1)!}.
$$
用 $e_i$ 表示总次数表上的单点单位向量，用 $e_{i,x}$ 表示全次数表上的单个 $x$ 坐标。

对每个非负整数表 $\nu$ 定义非负数 $\phi_i^l(\nu)$，取下式从零开始迭代的极限，
$$
       (\nu_i+2)\phi_i^l(\nu)
          =l_i+\sum_j b_{ij}\phi_j^l(\nu+e_i).
                                                                    \tag{4}
$$
固定图上全部有限且关于 $\nu$ 逐项不增。事实上沿游走展开，每到一点就付相应分母的倒数，该处已经访问的次数使以后每次的分母再增一。长度 $k$ 的游走至少有一点被访问 $\lceil(k+1)/|V|\rceil$ 次，故总分母压过任意指数增长。

定义 $\mathscr H$ 中的向量 $\xi^l_i$，其系数为
$$
                 \xi_i^l(n)=\tfrac12 e(n)\phi_i^l(\nu) .
$$
则
$$
 \boxed{\qquad
    \sum_i D_{i,x}^*\xi_i^l=P,\qquad
    \mathbb E_{\mathbb P}\phi_i^l=2(K l)_i,\qquad
    \mathcal V_l\le\tfrac14\sum_i\lambda_i^{-1}
                               \mathbb E_{\mathbb P}(\phi_i^l)^2 .
    \qquad}                                                         \tag{5}
$$

第一式是逐项恒等式。由指数式
$$
      (n_{j,x}+1)e(n+e_{j,x})=\sum_i b_{ji}e(n-e_{i,x}).
$$
所以 $2\sum_i D_{i,x}^*\xi_i^l$ 在 $n$ 的系数为
$$
 \sum_i e(n-e_{i,x})\left[
       (\nu_i+1)\phi_i^l(\nu-e_i)
          -\sum_{j,k}\frac{b_{ij} b_{jk}}{\nu_j+2}\phi_k^l(\nu+e_j)
                    \right].
$$
负次数前的零系数可直接丢掉。用两次 (4)，方括号等于
$l_i+\sum_j b_{ij} l_j/(\nu_j+2)$，这正是 $2P$ 的系数中
$M_{i,x}$ 与各个 $M_{j,x}^*$ 给出的两项。第二式取内积测试 $x_i E$，用 $D_{j,x}(x_i E)=\delta_{ij}E$，而 $\mathbb E_\mu[(l\cdot U)x_i]=(Kl)_i$。第三式用 Cauchy 即得。

这个递推对应于[反向游走的次数势](../infrared/orientation.md#局部递推)。这里的背景是两份全纯幂级数对上同一组次数后的平方权，(5) 中的散度解只代表全纯测试，未给一般光滑球面测试的散度解。对于 $l=h$ 另有有界速度
$$
     \mathbb E_\mu[(h\cdot U)F]
            =\mathbb E_\mu\sum_i
                       (y_i \partial_{i,x}F-x_i\partial_{i,y}F).
                                                                    \tag{6}
$$
对所有点同时按实正交矩阵混合两个复坐标，转动生成元满足 $\mathcal R x_i=y_i,\ \mathcal R y_i=-x_i$。因实旋转和两色定义中的共轭交换，它保持实际边作用，场项导数为 $-h\cdot U$。分部积分即得。该式允许两个分量的导数，(5) 只用一个。

## 原柱上的判据

当 $J_{ij}=\rho_i\rho_j J_{ij}^0$，$0<\rho_i\le1$，原始耦合度一致有界时，(2) 的范数上界按行求和至多为 $C\rho_i$。取 $\lambda_i=\rho_i^{-1}$ 于 $B$，两步内截断仍只用 $B$ 中的速度，改用带权 Schur 界，(3) 保持成立。具体地，令 $C_{ij}=2b_{ij}+2\sum_k b_{ik}b_{jk}$，则
$$
    \sum_{i,j\in B}C_{ij}\frac{u_i u_j}{\sqrt{\rho_i\rho_j}}
    \le\sum_{i\in B}\frac{u_i^2}{\rho_i}\sum_j C_{ij}
    \le C\sum_{i\in B} u_i^2 .
$$
在外部速率趋于无穷后，由 (3)、(5) 得
$$
       n^2 |l^\top K r|\le
       C\left[\sum_{i\in B}\rho_i\mathbb E_{\mathbb P}(\phi_i^l)^2
              \sum_{i\in B}\rho_i\mathbb E_{\mathbb P}(\phi_i^r)^2\right]^{1/2}.
                                                                    \tag{7}
$$

现在在[显著传输的实际柱](../infrared/hodge.md#两个不同平面的整体旋转)上用同向端场 $aX+bT$，中段为 $X$ 场。$N\ge5$，给定 $T,Y,U,Z$ 以外的分量后，剩余半径即 $\rho_i$，归一到单位四分量图时取
$l_i=b\rho_i L_i,\ r_i=b\rho_i R_i,\ h=l+r$。记 $\overline{\,\cdot\,}$ 为对剩余半径环境的平均，$K^0$ 是实际柱上的 $U$ 二点，$\gamma=L^\top K^0 R$。中段长度与两端距离 $n$ 同阶，故 (5)、(7) 给出
$$
 \begin{aligned}
 \overline{\sum_{i\in B}\rho_i\mathbb E_{\mathbb P}\phi_i^h}
    &=2b\sum_{i\in B}[K^0(L+R)]_i,\\
 \overline{\sum_{i\in B}\rho_i\mathbb E_{\mathbb P}(\phi_i^h)^2}
    &\ge c b^2 n^2\gamma .
 \end{aligned}
$$
因而若固定中心异常，左侧第二行至少是第一行的 $c' b_n$ 倍，$b_n\to\infty$。还可直接用 $\mathcal V_l,\mathcal V_r$ 的最优值，上面的必要条件不要求 (5) 是最优速度。当前缺少统一的二次矩界或其它势的改进。
