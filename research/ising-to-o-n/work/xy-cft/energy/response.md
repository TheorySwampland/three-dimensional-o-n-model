# 两边留白时，角测量的导数有真空向量

**条件推导，待复核。** 三维自由 XY 的共形磁子列，假定双锥时间片和[磁空间的核性 (1)](../equality/phase.md#局部向量的有效维数)。后者可由带权压强上界取得。记 $\alpha\ge0$ 为其中参数，$p=2+\alpha$。用[连续逆高度](horizon.md)的代数及[正角能量](profile.md)。本页把一份角能量在内外两个词之间的读数，写成一枚实局域向量同整个乘积的配对。几何上保留正间隔。

## 读数

对 $a>0$ 令 $\mathfrak A=\mathcal A_a$，即过去顶点为零、未来顶点为 $(1/a,0)$ 的开双锥代数。取 $\mathfrak B=M(V)$，$V$ 为某个有界开集，闭包严格位于 $\mathcal A_{a-\epsilon}$ 对应双锥的类空补，$0<\epsilon<\min(1,a/2)$。允许 $\epsilon$ 变小，但 $V$ 在固定紧集内且同原点的零锥有固定正距。

对每个实连续 $h$ 有一枚向量 $\xi_h$，对 $h$ 实线性，满足
$$
  \begin{gathered}
       \xi_h\in K(\mathfrak A')\cap K(\mathfrak B'),\qquad
       \|\xi_h\|\le C\epsilon^{-(p+1)}\|h\|_\infty,\\
       \boxed{\quad
       \Re\langle i\xi_h,XY\Omega\rangle
              =-i\langle Y\Omega,P_h X\Omega\rangle \quad}
          \qquad (X=X^*\in\mathfrak A,\ Y=Y^*\in\mathfrak B).
                                                                    \tag{1}
  \end{gathered}
$$
$K(M)$ 表自伴作用真空的实闭包，$C$ 可依赖上述紧几何及核性。右端先要求 $X\Omega$ 在 $P_1$ 的定义域中，例如可取共形群卷积得到的光滑局域算子，其余按下述正规态导数解释。实部在整个自伴张量和上使用，故这项估计控制**所有**自伴线性组合的真空范数，而非对每个单张量的算子范数再求和。$i\xi_h$ 可且只可在 $\overline{\{Z\Omega:Z=Z^*\in\mathfrak A\vee\mathfrak B\}}$ 中选取一份最小范数解。

若把上述外层双锥的过去顶点再向过去、未来顶点再向未来各移固定正量，$V$ 也可以取这一新双锥的整个类空补。下文只需它的球反演像有界，因 $|\mathbf x|-|x_0|$ 在这里有固定正下界，该像确实有界。此时真空向量在通常双锥对偶下属于放大的双锥实子空间。它还与 $\mathfrak A$ 辛正交。没有断言这两个实空间的交就是环带代数的实子空间。

## 正态族与统一解析圆

先取 $1\le h\le3$。对代数张量 $Z=\sum_i X_i\otimes Y_i$，令
$$
                F_Z(s)=\sum_i\langle Y_i^*\Omega,
                                  e^{-isP_h}X_i\Omega\rangle .
$$
当 $|s|<\epsilon/4$ 为实数时，$\operatorname{Ad}U(sh)$ 将 $\mathfrak A$ 送进 $\mathcal A_{a-\epsilon}$，因 $a+sh>a-\epsilon$。故 $F_Z(s)$ 是把变换后的左侧与右侧相乘再取真空期望。特别地对代数张量的平方为正，两侧单独的真空期望都不变。

实轴下方，
$$
        |F_Z(s-it)|\le \exp(C t^{-p})\|Z\|_{\min},\qquad 0<t\le1 .
                                                                    \tag{2}
$$
事实上 $P_h\ge P_1$ 强对易，故可在 $Y_i^*\Omega$ 一端提出 $e^{-tP_1}$，余项为收缩。用球反演换成 $e^{-tH}\mathcal I Y_i^*\Omega$。类空位置的反演不穿过无穷，故 $\mathcal I Y_i^*\mathcal I$ 在固定有界区域的代数中。若外部无界，先对所有紧支生成元用同一个有界包络区域，取代数闭包亦成立。由[有限维逼近 (1)](../equality/phase.md#局部向量的有效维数)，该向量映射有正规核分解，核范数至多
$$
          C\sum_{l\ge1}e^{-t(l-1)}
              \left(e^{Cl^\delta}+
                 \sum_{j\ge0}e^{C(2^{j+1}l)^\delta-2^j l}\right)
           \le e^{C't^{-p}},
                      \qquad \delta=p/(p+1).
$$
这里先在 $[l-1,l)$ 能带上用 $u=l,2l,\ldots$ 的有限秩逼近作望远镜，每次在像内选正交基，最外乘此能带的热衰减。原向量的各固定坐标都是正规泛函。第二侧配 $X_i\Omega$ 即给 (2)，并且这些量都是空间张量积上的正规泛函。

在上半平面用 $\overline{F_{Z^*}(\bar z)}$。两边在所给实段粘合。用[菱形的端点乘子](../modular/transport.md#共同复时间)，得到 $|z|<c\epsilon$ 时
$$
                        |F_Z(z)|\le e^{C\epsilon^{-p}}\|Z\|_{\min}.
$$
具体地，横坐标端点为 $\pm b$，$b=\epsilon/8$。菱形的另两顶点取在 $\pm i c_0 b$，$c_0$ 充分小。对任意固定 $q>p$，乘
$\exp(-C b^{q-p}((b-z)^{-q}+(b+z)^{-q}))$
后，边上的指数压过 (2)，用最大模再在中央撤去乘子。每一代数张量在包含两端的邻域内已经全纯，故端点可取零。

由内域的正规性及此界，所得圆内处处都是空间张量积上的正规泛函。一条说明是取范数幂级数，内域在任一小圆上的值都属于范数闭的预对偶，从小圆出发作 Banach 空间的解析延拓即可。等价地，先以有界代数张量网强星逼近，内域值由正规性确定，正常族给出整圆上的唯一极限。实段上因此得到正规态 $\varphi_s$。

对上下半圆分别用实直径上的范数一。若 $|z|<c\epsilon/2$，弧的调和测度至多 $C|\Im z|/\epsilon$，由缩放至单位半圆和在直径上的奇反射即得。两常数定理给
$$
             |\varphi_z(Z)|\le
                \|Z\|_{\min}\exp(C\epsilon^{-p-1}|\Im z|).
$$
故取 $d=c'\epsilon^{p+1}$，在半径 $2d$ 的圆上有常数范数界。

## 在整个联合自伴空间上取导

令 $E_i$ 为联合空间张量积中有限个互补投影，$\sum E_i=1$，记 $p_i(z)=\varphi_z(E_i)$。Cauchy 公式给
$$
       \sum_i\sup_{|s|\le d}|p_i''(s)|\le C d^{-2},
$$
因为可对所有投影用同一条半径 $2d$ 的积分圆，任一圆周点处 $\sum_i|\varphi_z(E_i)|\le\|\varphi_z\|$。对实 $s$ 有 $p_i(s)\ge0$。按[态导数的标量谱表](tangent.md#标量谱表)，
$$
          |p_i'(0)|^2\le C p_i(0)
                       \big(d^{-2}p_i(0)+\sup_{|s|\le d}|p_i''(s)|\big).
$$
这由朝导数反向的二阶 Taylor 上界得到。因此对任一自伴 $Z$，先在谱简单函数上用 Cauchy，再在范数下逼近，
$$
         |\varphi'_0(Z)|\le C d^{-1}\sqrt{\varphi_0(Z^2)} .
$$

对自伴代数张量，根号就是 $\|\sum_i X_iY_i\Omega\|$。取实 Riesz 代表 $i\xi_h$，由有界代数张量像在联合代数内强星稠密，得到 (1) 的最小范数解。因两侧边缘不变，
$$
                   \Im\langle \xi_h,X\Omega\rangle=0,\qquad
                   \Im\langle \xi_h,Y\Omega\rangle=0
$$
对各自全部自伴算子成立。标准代数的实子空间之辛补正是对易代数的实子空间，给出所述两个包含。这里对 $\mathfrak B$ 取开区磁代数；若只问其子代数，可始终用开区的解。

对于一般实 $h$，令 $h/\|h\|_\infty$ 表成 $2+h/\|h\|_\infty$ 与 $2$ 的差。所得解与表示无关。确实，在 $X\Omega\in\operatorname{Dom}P_1$ 的实简单张量上导数逐项按 $P_h$ 线性，且这些向量在求解用的实闭包中稠密。为见后一点，只须将严格内支的左磁算子按共形群的小邻域光滑平均，再用各内支代数的并强星稠密。于是得到 (1) 的实线性及范数界。

## 允许尖端移动

允许过去顶点在紧集 $Q$ 中变化，只要固定的两侧代数始终落在上面的相应区域内，外侧反演像有共同的有界包络。将左代数取固定有余量的双锥代数即可。按真空不变性在每个参数上作普通平移，再压到固定联合真空向量闭包，得到同一范数界。固定区域的最小范数解对参数弱可测，因在光滑简单张量上可直接用平移连续性。

对实 $g\in C_c^\infty(Q^\circ)$ 和实连续 $h$，定义
$$
       D(g,h)=\int g(x)h(n)D(x,n)\,dx\,dn
$$
为[四次零向导数](primary.md#定义域与增长)的涂抹。对 $x$ 分部积分四次，得到一枚向量 $\zeta$，满足
$$
 \begin{aligned}
     \zeta&\in K(\mathfrak A')\cap K(\mathfrak B'),\\
     \|\zeta\|&\le C\epsilon^{-(p+1)}\|h\|_\infty
                           \sum_{|\beta|=4}\|\partial^\beta g\|_1,\\
     \Re\langle i\zeta,XY\Omega\rangle
                     &=-i\langle Y\Omega,D(g,h)X\Omega\rangle .
 \end{aligned}                                                       \tag{3}
$$
末式先用光滑自伴局域测试。具体地，令 $N=(1,n)$，在每个 $x$ 使用 (1) 对 $h(n)(N\cdot\partial_x)^4g(x)$ 的解再积分。对局域无界磁场的两腿检验另需用有界函数及小时间平均逼近共同定义域。这里没有将尖端的涂抹去掉。若把外侧扩大到整个严格双锥外，(3) 的向量只保证落在**含左测试的**大双锥实空间；尚未得到它支在 $Q$ 的任意小邻域。
