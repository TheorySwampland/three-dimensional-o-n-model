# 正融合迫使平方泡图的对数指数为一

取三维最近邻铁磁 XY，自由盒热力学极限，固定 $\beta_\chi\le\beta\le\beta_m$。$\beta_m$ 为体磁化起点。记
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H(x,y)=\langle z_0^2\bar z_x\bar z_y\rangle,\quad g(n)=G(ne_1),\\
 X_R=\sum_{Q_R}G,\qquad Y_R=\sum_{Q_R}K,\qquad
 B_R=\sum_{Q_R}G^2,\qquad a_R=X_R/R^3 .
 \end{gathered}
$$
用[普通单臂访问极限](fusion.md)的 $\kappa=\lim_{|x|\to\infty}A(x)/G(x)$，$A(x)$ 为从零发出的普通无穷单臂访问 $x$ 的概率。以下为研究推导，待复核。

**结论。** 若 $\kappa>0$，则
$$
 \boxed{\qquad
         B_R=R^{1+o(1)},\qquad X_R=R^{2+o(1)},\qquad
         Y_R=R^{1+o(1)} .
 \qquad}                                                               \tag{1}
$$
特别在 $\beta_\chi$，只要 $\limsup K(x)/G(x)^2>0$，便存在非高斯磁场标度子列，其 Wightman 四点违反 Wick 分解。这里不再需要给 $X_R$ 另加增长假设。本页的正融合是反证假设。[无向配对切开](../embedding/association/undirected-cut.md)与下文 (6) 现已合用证明[整个温带上该假设不成立](zero.md)。保留这里的分步推导以区分各处对无穷轨道的要求。

## 二荷沿轴下界

假设 $\kappa>0$。取满足
$$
             X_l\le C(l/R)^\alpha X_R\qquad(1\le l\le R)              \tag{2}
$$
的一列 $R\to\infty$，$\alpha>0$ 和 $C$ 固定。则
$$
            \liminf_R\frac{K(Re_1)}{g(R)^2}\ge\frac{\kappa^2}{2}.         \tag{3}
$$
事实上由[有序的两次停留](../embedding/association/ordered-time.md)的全盒饱和，
$$
           \sum_{x,y\in Q_{2R}} |H(x,y)-\kappa G(x)G(y)|
                                                  =o(X_R^2),         \tag{4}
$$
这里用了 $X_{2R}\lesssim X_R$。令 $0<\epsilon<1/16$，取
$A=Re_1+Q_{\lfloor\epsilon R\rfloor}$，$U=|A|^{-1}\sum_{x\in A}z_x$。按[固定倍率比较](record.md#纪录上的固定倍率)，$g(\lfloor cR\rfloor)\asymp_c a_R$ 于固定正倍率成立。轴向 $g$ 不增且凸，因此在 $[R/2,2R]$ 的每格差至多 $C' a_R/R$，可用从 $\lfloor R/4\rfloor$ 开始的割线。于是 $A$ 上 $G(x)=g(R)+O(\epsilon a_R)$，由 $g(|x|_1)\le G(x)\le g(|x|_\infty)$。先固定 $\epsilon$，用 (4) 得
$$
        \langle z_0^2\bar U^2\rangle
                    =\kappa g(R)^2+O(\epsilon a_R^2)+o_\epsilon(a_R^2).
$$

令 $\theta$ 是 $x_1=R/2$ 的反射，$U^\theta$ 仅反射位置。对 $z_0^2$ 和 $(U^\theta)^2$ 用[反射正性](../infrared/scale.md#自由态与两个方向的反射)，有
$$
       \langle z_0^2\bar U^2\rangle^2
               \le K(Re_1)\,\langle U^2\overline{U^\theta}^{\,2}\rangle.
$$
[复 Wick 上界](../loop/overlap.md)的两种配对给
$\langle U^2\overline{U^\theta}^{\,2}\rangle\le 2\langle U\overline{U^\theta}\rangle^2$，每对跨面的距离使二点都等于 $g(R)+O(\epsilon a_R)$，误差常数不依赖 $\epsilon$。先送 $R$ 后送 $\epsilon$ 即得 (3)。这里只使用上界，未假设磁场有高斯极限。

## 不能只在稀疏尺度上比较两个常数

以 $k(r)=K(re_1)$ 记轴上二荷。它也满足 $K(x)\ge k(|x|_1)$，$k$ 不增。确切地，在[同侧比较](../infrared/scale.md#自由态与两个方向的反射)中把差读数换为 $2\cos(2a_u-2a_v)\sin(2b_u)\sin(2b_v)$。展开镜像边的余弦乘积权，$a$ 积分按 Fourier 系数非负。因为 $\sin(2b_u)=2\sin b_u\cos b_u$，把所有 $\cos(b_i-b_j)$ 都按正弦余弦展开后，$b$ 单点积分仍然是零或非负的偶次矩，含自镜像边权 $e^{\beta\cos(2b_i)}$ 亦然。故同侧比较仍成立，再用相同的镜面推移即可。这里仅对一次、二次谐波使用这个论证。

对 (2) 中的充分大 $R$，取
$$
 E_R=\big\{x:(1-\delta)R\le x_1\le (1-\delta/2)R,\quad
                                  |x_2|,|x_3|\le\delta R/8\big\}.
$$
其中 $0<\delta<1/8$ 独立于 $R$。在 $E_R$ 上有 $K(x)\ge k(R)$、$G(x)\le g(\lceil(1-\delta)R\rceil)\le(1+C'\delta)g(R)$，常数由 (2) 一致。先取足够小的 $\delta$，用 (3) 得
$$
 \sum_{x\in E_R}\left(K(x)-\frac{\kappa^2}{3}G(x)^2\right)_+
                \ge c_{\kappa,\delta} R^3 a_R^2 .                     \tag{5}
$$

固定 $0<\alpha<3/2$。取 $X_{2^j}/2^{\alpha j}$ 的全部向上纪录，包含首项，允许取等。这些半径以 $C=2^\alpha$ 满足 (2)。由[全尺度的平方泡图](fusion.md#全尺度的平方泡图)所用的几何求和，
$$
              B_{2^m}\le C_\alpha\sum_{j\le m:\ {\rm 纪录}}
                                  2^{-3j}X_{2^j}^2 .
$$
直接看相邻纪录之间，$2^{-3j}X_{2^j}^2$ 至多按 $2^{-(3-2\alpha)}$ 的幂次从前一纪录下降，再用每壳 $G\lesssim a_{2^j}$ 即得。由[反射下界](../os/reflection.md#易感率和平方泡图)，$B_R\to\infty$。各二进 $E_R$ 两两不交，故 (5) 给
$$
       \liminf_{m\to\infty}\frac{1}{B_{2^m}}
          \sum_{Q_{2^m}}\left(K(x)-\frac{\kappa^2}{3}G(x)^2\right)_+
                                                    >0 .             \tag{6}
$$

## 排除慢于线性幂的子列

在[两份独立单源](../embedding/association/sum-line.md)的和、差方向上，令 $k_\alpha$ 为两条向外射线之外的双向无穷轨道数，$k_\delta$ 为差方向全部双向无穷轨道数。这两个下标与 (2) 的参数无关。若有 $B_R\le C R^{1-\epsilon}$ 沿某列成立，$\epsilon>0$，则由[差方向计数](../embedding/association/difference-count.md)有 $k_\alpha=0$、$k_\delta=1$。在这两个条件下，[四荷消失](../embedding/association/four-charge.md)与[三分之一上界 (2)](../embedding/association/three-mode.md)表明 (6) 中的极限是零，矛盾。特别，正融合时这两个轨道数不能同时取上述值。

由 $G(x)\le C/(1+|x|)$ 有 $B_R\le CR$，于是已有 $B_R=R^{1+o(1)}$。在半径 $r$ 内按此逐点上界、外部对 $G^2$ 的一个因子取上界，有 $B_R\le C(r+X_R/r)$。取 $r\asymp\sqrt{X_R}$，再用 $X_R\le C R^2$，得第二项。最后 $Y_R\asymp B_R$ 由[正融合比较](fusion.md#全尺度的平方泡图)给出，证明 (1)。由 (1) 还得 $G(x)=|x|^{-1+o(1)}$、$K(x)=|x|^{-2+o(1)}$。事实上，任取 $\epsilon>0$，在 $Q_{\lfloor R^{1+\epsilon}\rfloor}$ 删去 $Q_{3R}$ 后剩下的一荷、二荷总量分别仍为 $R^{2+2\epsilon+o(1)},R^{1+\epsilon+o(1)}$。对 $|x|_\infty=R$，两种位置比较均使 $x$ 处读数至少为相应剩余总量除以大盒体积。送 $\epsilon$ 到零，再用红外上界及 $K\le G^2$ 即可。在 $\beta_\chi$，由[二荷增长判据](../large-charge/chargecriterion.md)得到非高斯子列。

## 反向使用

在 $\beta_\chi$，若每个方差归一的磁场标度子列极限的四点都满足 Wick 分解，则必有 $\kappa=0$。于是独立两份普通单源在差方向的全部轨道几乎必然都有限，见[无穷线判据](../embedding/association/difference-line.md#结论)。每个给定的固定二荷读数对两枚同号远端的归一矩一致趋零，见[联合零分支](coherence.md)。这仍允许同号端点距离随观察尺度增大时产生不同的读数。
