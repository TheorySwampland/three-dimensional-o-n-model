# 磁腿对非线性读数的正测度分部积分

**研究稿，待复核。** 在零场有限 XY 铁磁图上用 $s_i=(X_i,Y_i)$，$G_{ij}=\langle s_i\cdot s_j\rangle$。各点取 $0\le p_i\le1$ 时用 $\langle\cdot\rangle_p$ 表示键强 $J_{ij}p_ip_j$ 的单位圆周模型，单位自旋记为 $\sigma$。物理坐标为 $p_i\sigma_i$。记 $\mu_{ij}$ 为总质量 $G_{ij}$ 的[普通链测度](../competition/stop.md#连续时间与改换终点)，$p_i^2$ 为沿链耗时以后的剩余量，包括首尾点的耗时。

## 读数的导数

任取单位闭圆盘乘积邻域上 $C^1$ 的 $F$，有
$$
 \boxed{\qquad
 \langle X_i F(s)\rangle
     =\frac12\sum_j\int d\mu_{ij}(\gamma)\,
               \langle \partial_{j,1} F(p\sigma)\rangle_p .
 \qquad}                                                            \tag{1}
$$
$\partial_{j,1}$ 是环境实坐标偏导。左侧只看圆周上的值，右侧要用整个圆盘上的延拓，但总和与延拓无关。两个分量互换也成立。

事实上对单项式按[保留实场的单腿抽取](../../large-charge/fieldpair.md#实场下的单腿抽取)展开。在 $i$ 新添的第一色外腿沿配对必止于单项式中一枚第一色标签，按标签选择终点恰给偏导。每个已用的顶点配对收取 $1/2$，若在某点共用 $k\ge1$ 对，余图有 $d$ 对，该点余图另乘
$$
                  \int_0^1 t^d(1-t)^{k-1}\,dt/(k-1)! .
$$
这正是先对已耗时作单纯形积分再取 $p^2=t$，余图每条半边及外腿各乘一次 $p$。两端颜色收缩为一，点积核测度的颜色因子是二，故有 (1) 的系数。包括零步配对与其它外腿同点的情形。一般函数可先光滑化，再在紧长方体上一致逼近函数及一阶导数，例如用多项式的 Bernstein 逼近。

若 $F$ 只依赖第一坐标，还可逐个 $j$ 识别该正测度。对任意连续 $B$ 有
$$
 \frac12 \int d\mu_{ij}(\gamma)\,\langle B((p\sigma)^1)\rangle_p
                  =\langle Y_iY_j B(X)\rangle .                     \tag{2}
$$
对单项式用同一抽取，因两枚第二色外腿必须互连。右侧非负性也可由给定 $X$ 以后第二色是变振幅铁磁 Ising 得到，这里指 $B\ge0$。

## 双分量高斯报告

设 $U=\sum f_i X_i$，$f_i\ge0$。在有限集合 $D$ 取每个实分量精度 $b$ 的报告
$$
  W=\sqrt b\,s_D+Z,\qquad
  P_b=\mathcal L(W),\qquad g_j=\langle U X_j\rangle=\tfrac12 G_{fj}.
$$
$Z$ 各坐标为独立标准高斯。$g_j>0$ 时定义概率 $Q_{j,b}$ 为先按 $\sum_i f_i\mu_{ij}/(2g_j)$ 取链，再按 $\langle\cdot\rangle_p$ 取余图，输出 $W'=\sqrt b\,(p\sigma)_D+Z$ 的律。$g_j=0$ 的项可弃去。令 $r_{j,b}=dQ_{j,b}/dP_b$。对光滑有界、导数有界的报告函数，
$$
 \boxed{\quad
     \mathbb E[U F(W)]=\sqrt b\sum_{j\in D}g_j
                    \mathbb E_{P_b}[r_{j,b}(W)\partial_{j,1}F(W)] .
       \quad}                                                       \tag{3}
$$
这是对光滑化的函数应用 (1)。同式适用于仅观测第一坐标，此时由 (2) 得到
$g_j r_{j,b}(W)=\mathbb E[Y_fY_j\mid W]$，$Y_f=\sum f_iY_i$。

双分量情形写 $h=\sqrt b\,W$ 在 $D$ 外延零，$L_D(\gamma)=\sum_{x\in D}(1-p_x^2)$。则
$$
 \begin{aligned}
 r_{j,b}(W)
    &=\frac{1}{2g_j}\sum_i f_i\int d\mu_{ij}(\gamma)\,
       e^{bL_D(\gamma)/2}
       \frac{\langle e^{h\cdot(p\sigma)}\rangle_p}
            {\langle e^{h\cdot s}\rangle},\\
 \frac{K^\circ_{fj}(h)}{g_j}
    &= \mathbb E_{Q_{j,b}}\!\left[
          e^{-bL_D(\gamma)/2}\mid W'=W\right]\,r_{j,b}(W).
 \end{aligned}                                                      \tag{4}
$$
第二行的条件期望保留了生成报告的整条链，$K^\circ$ 按[一个分量的标记路](../../continuity/real-wick.md)计。第一行是高斯噪声的密度比，因余图信号范数平方少了 $L_D$。第二行用同一开路公式，仅把第一行的显式指数去掉。所以在 (3) 中**没有**普通链的存活折扣。直接用协方差上界 $K^\circ$ 替代对导数的转移会漏掉这项差别。

## 取自由极限

固定 $f$ 和 $D$ 有限支撑时，先取自由盒穷竭。只需把 $Q_{j,b}$ 光滑化前的余图信号边缘同时取弱收敛子列，因其在闭圆盘乘积上，(1)–(3) 均保留。也可同时取有界变量 $L_D$。无需假设整条无限体积路径已定义。下页的[低精度密度](density.md)和[必要的二阶矩](cost.md)对所有这样取得的边缘成立。
