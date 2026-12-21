# 普通二点上纪录处的非线性预测秩

**研究稿，待复核。** 三维零场铁磁 XY 在 $\beta=\beta_\chi$ 的自由态，采用[荷比传递](transfer.md)的 $G,g,X_R,K,b$ 以及 Wick 反设 W。以第一坐标为时间，$\vartheta$ 在时间零反射，$H=\{x_1>0\}$。令
$$
       Z_R(w)=(R^3 X_R)^{-1/2}\sum_x w(x/R) z_x .
$$
$P$ 是给定时间非正的自旋的条件期望，$L$ 是向时间非正的 $z_x,\bar z_x$ 的复闭线性张成空间的正交投影。两者均在原格点概率空间上。以下考察正时间测试形成的空间。

## 结论

假设 W，并且没有纯接触协方差子列。存在**同一列**二进半径 $R\to\infty$ 满足
$$
 \begin{gathered}
       X_s/X_R \le C(s/R)^{3/2}\quad(1\le s\le R),\\
       \boxed{\quad
       \liminf_R\ \min_{\|\gamma\|_2=1}
          \left\|(P-L) Z_R\!\left(\sum_{j=1}^m\gamma_j w_j\right)
                      \right\|_2^2>0
              \quad}                                                 \tag{1}
 \end{gathered}
$$
对每个固定 $m$、每组线性无关的 $w_1,\ldots,w_m\in C_c^\infty(H;\mathbb C)$ 都成立。下界可依赖该组测试。特别地，同一列半径能用于[消去最近配对的平方估计](../mirror/pair.md)以及任意多路的非线性预测检验。这里不要求相邻放大比恰落在[单正源判据 (2)](../../large-charge/positiveobstacle.md)的窗口内。允许一般变号源依赖于时空全部坐标。

在这列上任取磁场收敛子列，二点除去归一后记为位移测度 $C$，即 $X_R^{-1}\sum_xG(x)\delta_{x/R}\to C$。必有
$$
          C(Q_t^{\mathbb R})\le C_1 t^{3/2}\quad(t>0),\qquad
          C(Q_t^{\mathbb R})\ge c_1 t^\rho\quad(t\ge1),                \tag{2}
$$
$Q_t^{\mathbb R}=[-t,t]^3$，$\rho>0$。因此 $C$ 无接触项，且其质量谱有趋于零的无穷多个不同正质量，没有无质量原子。其分离点密度至多为 $C_2 |x|_2^{-3/2}$，其中 $|\,\cdot\,|_2$ 表示欧氏长度。用[荷比传递 (8)](transfer.md)再抽取后，荷二轴值的归一极限也至多为 $C_3 t^{-3}$。两种上界同时用于 $t$ 接近零及趋向无穷。

## 选同一列

由[无纯接触的等价条件](../../os/field.md)得 $X_s/X_R\le C(s/R)^\rho$ 对所有 $s\le R$ 成立。由[远端传递 (2)](../../large-charge/outerleg.md)得 $X_R=R^{3/2+o(1)}$。另一方面[严格端点](../../large-charge/strictendpoint.md)给 $A_i=2^{-3i/2}X_{2^i}$ 无界。取 $\epsilon\downarrow0$，每次取使 $2^{-\epsilon i}A_i$ 达到**全体**非负整数指标中最大值的 $i$。最大值必能取到并趋于无穷，故 $R=2^i\to\infty$。于是对每个二进 $s\ge1$，
$$
                 X_s/X_R\le (s/R)^{3/2+\epsilon}.
$$
向上取整得 (1) 首行，并且在位移测度极限中给 (2) 的上界，下界来自 $\rho$。这里用[二点收敛](../../os/field.md)，盒边界在极限的测度为零。由立方位置比较即可得密度上界，且 $g(R)\asymp X_R/R^3$。轴值定标后的收敛也可由固定正倍率处的轴向凸性及分离点连续密度得到，具体可在正八分体用小盒平均及单调性夹逼，再用[相对梯度 (1)](../../large-charge/relativegradient.md)延到坐标轴。该处 $h_R$ 在每个固定倍率上有界。荷二上界随即由 (8) 得到。

## 从格点轴谱到质量谱

以下表示对任意磁二点收敛子列都适用。采用[轴谱比较 (3)](../../large-charge/exponent.md#轴向谱的单步降幅)中固定的亚临界逼近轴谱 $F$。有
$$
 \widehat C(p)=\phi(|p|_2^2),\qquad
 \phi(x)=c_0+\int_{[0,\infty)}\frac{d\mu(\lambda)}{x+\lambda},
 \quad c_0\ge0,\quad \int\frac{d\mu(\lambda)}{1+\lambda}<\infty .       \tag{3}
$$
$\mu$ 为正测度，$\lambda$ 是质量平方。以下列出极限和可能的常数项，以便区分接触项与无质量极点。

在可和的亚临界点，按[转移谱公式](../../infrared/scale.md#频率比较)，轴谱是
$$
             \frac{1-u^2}{(1-u)^2+2u(1-\cos\omega)}
$$
对 $0\le u<1$ 的正混合。故它除以 $X_R$ 后是 $x=2R^2(1-\cos\omega)$ 的 Stieltjes 函数。可等价地写成核 $(1+\lambda)/(x+\lambda)$ 对紧区间 $[0,\infty]$ 上有限正测度的积分，在 $\infty$ 处核取一。对 $F$ 也成立，因 $x=1$ 的值就是总质量，可先在每个固定 $R$ 取亚临界极限。再沿 $R\to\infty$，这个值由轴谱比较和 $F(1/R)\asymp X_R$ 一致有界。因此可再抽取使 $F(t/R)/X_R$ 对 $t>0$ 在紧集上一致收敛到 (3) 的 $\phi(t^2)$。坐标上界与面对角下界给极限谱密度
$$
         \phi(|p|_1^2)\le\widehat C(p)\le\phi(|p|_\infty^2)
                      \quad\text{几乎处处}.
$$
这里用[频率极限 (5)–(6)](../../large-charge/positiveobstacle.md#取尺度极限)，下界的有界加法误差除以 $X_R\to\infty$ 后消失。由[空间旋转](../../os/field.md)沿球面趋近坐标轴，即得 (3) 的等式。于是
$$
        C(dx)=c_0\delta_0(dx)+
        \frac{1}{4\pi |x|_2}\int e^{-\sqrt\lambda|x|_2}
                                  d\mu(\lambda)\,dx .                \tag{4}
$$
可先对有限质量区间用三维 Yukawa 核，再对非负空间测试用单调收敛。令 $M(t)=C(Q_t^{\mathbb R})$，由 (4) 知 $M(t)$ 不减而 $M(t)/t^2$ 不增，且 $M(1)=1$。

由 (2)，$c_0=0$，$\mu(\{0\})=0$，且 $\phi(0+)=\infty$。最后一项因 $M(t)\to\infty$，而质量 $\sqrt\lambda>0$ 的 Yukawa 核全空间积分为 $1/\lambda$。特别是 $\mu$ 的支撑在零处聚集。以下对 (1) 的证明只需要
$$
                \phi(0+)=\infty,\qquad x\phi(x)\longrightarrow0
                          \quad (x\downarrow0).                      \tag{5}
$$
第二项由无质量原子消失及支配收敛得到。于是只在某个二点子列上知道 (5) 时，沿该子列也有 (1) 的预测结论。

## 逆核的正质量

对任一满足 (5) 的极限，写
$$
            \frac1{\phi(x)}
              =\alpha x+\int_{(0,\infty)}
                           \frac{x}{x+\lambda}\,d\sigma(\lambda),
 \qquad \alpha\ge0,\quad
                   \int\frac{d\sigma(\lambda)}{1+\lambda}<\infty .    \tag{6}
$$
说明正测度 $\sigma$ 的来源。先以正离散测度逼近 (3) 中的紧化表示。此时每对相邻负极点之间有且仅有一个零点，导数严格为负，有正常数项时最左极点左侧还多一个。由次数已包括全部零点。因此倒数在负半轴的单极点留数为负，分解为常数、一次项和正系数的 $x/(x+\lambda)$。一次系数由无穷远极限非负，常数是倒数在零的右极限，亦非负。若仅有常数项则直接成立。用 $x(1+\lambda)/(x+\lambda)$ 在 $[0,\infty]$ 上取弱极限，其两端分别为一和 $x$，总质量由 $x=1$ 控制。(5) 第一项去掉常数项，得到 (6)。$\sigma$ 的支撑必有不同的正点趋零，否则右边在零附近至多为 $O(x)$，与 (5) 第二项矛盾。

记 $\mathcal C$ 为全空间协方差算子，$\mathcal E$ 为乘子 $1/\phi(|p|_2^2)$ 的逆能量双线性型，复函数时第一项取共轭。对 $u\in H^1(\mathbb R^3)$，支撑在闭正半空间，写 $\widetilde u(t,k)$ 为横向 Fourier 变换。则
$$
 \boxed{\quad
 -\mathcal E(u,\vartheta u)=
 \int_{(0,\infty)} d\sigma(\lambda)
 \int_{\mathbb R^2}\frac{dk}{(2\pi)^2}
       \frac{\lambda}{2s}
       \left|\int_0^\infty e^{-st}\widetilde u(t,k)\,dt\right|^2,
 \quad s=\sqrt{|k|_2^2+\lambda} .
 \quad}                                                               \tag{7}
$$
一次项对应梯度内积，两边支撑相离到零测集，贡献为零。其余用 $x/(x+\lambda)=1-\lambda/(x+\lambda)$，法向核即 $e^{-s|t|}/(2s)$。截断 $\sigma$ 后先计算再去截断，左边由 $1/\phi(|p|_2^2)\lesssim1+|p|_2^2$ 及 Cauchy–Schwarz 支配，右边单调。

(7) 对任意非零 $u$ **严格为正**。否则对几乎每个 $k\ne0$，该法向 Laplace 变换在 $\sigma$ 几乎处处的 $\lambda$ 对应的 $s$ 上为零。零点有一列聚到 $|k|_2>0$，Laplace 变换在右半平面解析，故恒为零。对任何固定正实部再作 Fourier 反演，得 $\widetilde u(\cdot,k)=0$，矛盾。这一步需要逆核质量在零处聚集。仅有一个正质量时，变号源可以恰好消去相应的 Laplace 值。

## 任意有限维测试空间

取非零 $w\in C_c^\infty(H;\mathbb C)$，置
$$
                 V=\mathcal C(w-\vartheta w),\qquad
                 u=\mathbf1_H V .
$$
由[固定正源判据 (5)](../../large-charge/positiveobstacle.md#取尺度极限)的谱界，$V\in H^1$，因为原点附近的反射差变换是 $O(|p|_2)$，高频有任意幂衰减。$V$ 为奇函数，镜面迹为零，所以 $u\in H^1$，且 $\phi>0$ 使其非零。取 $v\in C_c^\infty(H;\mathbb C)$。在该二点收敛列上有
$$
 \liminf_R\|(P-L)Z_R(w)\|_2^2
 \ \ge\
 2\operatorname{Re}\langle w,v\rangle-
   \mathcal E(v,v)-\langle w,\mathcal C(w-\vartheta w)\rangle .       \tag{8}
$$
这使用[镜面预测的逆能量构造 (5)](../../large-charge/predictgap.md#由逆能量构造)，该步只用 $v$ 支在未来使对应格点读数与过去正交，以及整层 Markov 性。无需 $w,v$ 非负或可分离。实、虚部也可分别计算，因为整体旋转使 $z,\bar z$ 两个线性空间正交，复共轭对称使实系数测试的内积为实数。

在 $H^1$ 中用上述 $v$ 逼近 $u$。因
$$
        \langle w,u\rangle
        =\tfrac12\mathcal E(V,V)
        =\mathcal E(u,u)-\mathcal E(u,\vartheta u),
$$
(8) 的右边趋于 $-\mathcal E(u,\vartheta u)>0$。若 (1) 的最小值下极限为零，可在反例列再取磁二点收敛子列及收敛的单位系数向量。各固定磁窗二阶矩一致有界，故可换成极限系数。线性无关性保证所得 $w\ne0$，与 (8) 矛盾。

(1) 同时要求无纯接触列与 W。若失去前一条，在相对上纪录处还可能出现有限总质量的局域协方差。此时 (5) 的第一项不能直接从原格点的磁化率发散推出。另见[坏尺度上的平稳选择](stationary.md)。
