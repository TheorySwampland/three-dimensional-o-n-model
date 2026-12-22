# 五个颜色使复圆周上的余图因子非负

**研究推导，待复核。** 沿用[经验时间](empirical.md)的量，允许 $t\ge0$ 固定，先取格距极限。若 $N\ge5$，则对每个 $1\le p<\infty$，存在 $r_p>0$ 使
$$
 \boxed{\quad
 \sup_{|z|\le r_p}
 \left\| k^{-1}\sum_{i=1}^k e^{z L_i}-B(z)\right\|_p
                       \le C_p/\sqrt k,\qquad z\in\mathbb C .
 \quad}                                                             \tag{1}
$$
常数与 $k,t$ 和极限选择无关。特别地对所有 $n\ge1$，
$$
     \left\| k^{-1}\sum_{i=1}^k L_i^n-B^{(n)}(0)\right\|_p
                        \le C_p n! r_p^{-n}/\sqrt k .               \tag{2}
$$
这里只用一个纵向颜色，其余四个横色分别给复数、其共轭和两个实数。无需把末图的张量矩换成各条桥的独立权。

## 共轭一对及实轴补偿

给定 $z=x+iy$，取 $b=8|z|$ 及
$$
        T=\operatorname{diag}(0,z,\bar z,-x+b,-x-b,0,\ldots).
$$
对所有实 $\ell$，
$$
                   N^{-1}\operatorname{tr}e^{\ell T}\ge1.           \tag{3}
$$
确实只需 $e^{x\ell}\cos(y\ell)+e^{-x\ell}\cosh(b\ell)\ge2$。写 $s=|z\ell|$，有
$$
   2(\cosh(8s)-1)=4\sinh^2(4s)\ge64 s^2\cosh^2(2s)
                                             \ge 16s^2 e^{4s}.
$$
这足以支付 $2 e^{2x\ell}(1-\cos(y\ell))$，余下用 $2\cosh(x\ell)\ge2$。

在有限图，给定全部普通桥后，末图带同一纵场。先按[纵源开链](../longitudinal/cloud.md#含场的试验)另读出末图上的纵源开链。$T$ 在纵轴为零，不给这些链加权。最后的零场图中，在尚未给圈分配颜色时，
$$
       \left\langle e^{\widetilde D_T(v)}\right\rangle_{\rm last}
           =\mathbb E^\circ \prod_{\gamma}
                    \left(N^{-1}\operatorname{tr} e^{\ell_\gamma T}\right),
                    \qquad \ell_\gamma=v^\# T^\gamma .               \tag{4}
$$
这包含全部零步圈。可由[圈的独立染色](../amplitude/sparse.md#给定无色圈的独立染色)得到，或在足够大的半径 Laplace 参数上，把每根轴的行列式中 $C$ 改成 $C-T_{ii}\operatorname{diag}v^\#$，对数比展开恰为单圈因子减一乘未染色强度。固定总半径时 $\sum_\gamma|\ell_\gamma|\le\sum_i |v_i^\#|q_i$，故小复数处的等式延至所有复参数。由 (3)，(4) 是不小于一的实数。

## 在极限内取消所有互异编号

对两个无交编号集 $I,J$，有
$$
  \mathbb E_{k,t}\!\left[e^{\widetilde D_T(v)}
          \prod_{i\in I}e^{zL_i}\prod_{j\in J}e^{\bar z L_j}\right]
               = M_v(T) B(z)^{|I|}B(\bar z)^{|J|}.                 \tag{5}
$$
这里 $M_v(T)$ 为[连续余场](residual.md)所在的原图张量矩母函数。先取固定阶系数。[同窗乘积 (1)](../polar/batch.md#逐项恒等式)中将 $I,J$ 分置第二、第三色，实轴磁窗幂次分别为 $2|I|,2|J|$，各自除以相应双阶乘，其余编号由对纵源平方求导提出。全色磁链只在同一根轴上缩并，$T$ 在第一轴为零，两根横轴的磁协方差分别为 $B(z),B(\bar z)$，即得逐阶公式。

再在极限概率律内求和。固定 $T$ 的横向平方差分解用不到纵轴，故在极限中每个实平方差都是原图零场的同名读数。这一点也由 (5) 的空编号逐阶版和[指数矩](residual.md#阶乘增长)得到。总时间用[经验时间式 (3)](empirical.md#独立掷币的比较)的求和论证。只需 $|z|$ 在某个共同小邻域，Hölder 即给 (5)，上界允许随 $k$ 增大。

此外，在极限内仍有
$$
           W=\mathbb E_{k,t}[e^{\widetilde D_T(v)}
                                  \mid (L_i)_{i=1}^k]\ge1 .
$$
为避免实指数与格距极限交换，给 (4) 先乘任意有界非负连续时间筛选。把 $T$ 换成 $sT$，$s$ 为实数。**每一圈**的 Taylor 系数未必全非负，故只用逐项总矩收敛还不直接给此不等式。以下给一个可保留筛选的传递。

在有限图另抽出 (4) 的圈表，令 $J=\sum_\gamma\ell_\gamma^2$。给定圈表后，将每圈独立均匀染色。固定两横色的有号时间差 $U$ 正是末图上这两轴平方差的分布，而 $\mathbb E[U^2\mid\text{圈表}]=2J/N$。由 Jensen 和固定阶张量上界，$J$ 的每个固定阶矩一致有界。对每个有限圈表及其可数延拓，令
$$
      A(s)=\prod_\gamma N^{-1}\operatorname{tr}e^{s\ell_\gamma T}.
$$
在 $J\le M$ 上，$|A(s)|\le\exp(C_N |s|^2\|T\|^2 M)$，因为单圈有界、色平均为零，对实部用中心有界变量的指数界即可。且 $A(1)\ge1$。保留 $J$ 和有号时间各色差的联合极限，取 $M$ 为 $J$ 极限律的连续点。在 $J\le M$ 时可先将 $A(1)$ 截成 Taylor 多项式，余项由上式在 $|s|=2$ 的界统一控制。每个系数的积分等于相同截断及筛选下实际余图张量的相应矩积分，因为 $J$ 在染色前已给定。故在极限律内得到
$$
   \mathbb E_{k,t}[F(L)e^{\widetilde D_T(v)}\mathbf1_{\{J\le M\}}]
                  \ge\mathbb E_{k,t}[F(L)\mathbf1_{\{J\le M\}}]
$$
对每个有界非负连续 $F$ 成立，且左边实。送 $M\to\infty$ 时极限律的小指数矩足够。这里可以在取联合极限时直接以圈的各色总时差实现对角张量，它与原有时间及对角张量的联合边缘完全相同。故所称 $W\ge1$ 成立，而 $\|W\|_2$ 也在共同小圆盘内有界。

最后取 $2m\ge p$，在[互异编号的乘积消去](empirical.md#经验时间矩的速率)中，前 $m$ 份取 $Z_i=e^{zL_i}-B(z)$，后 $m$ 份取共轭。由 (5) 可同样消去全部互异指标项，容斥后单点块取绝对值只付经验差，非单点块仍付 $\sum|Z_i|^{2m}/k$。因 $W\ge1$，同一移项证明 (1)。最后在复圆周用 Cauchy 公式和 Minkowski 即得 (2)。
