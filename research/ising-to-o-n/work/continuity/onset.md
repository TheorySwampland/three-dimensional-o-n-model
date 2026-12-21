# 三维 XY 的自发磁化与零动量刚度

取最近邻铁磁单位圆自旋，$0<\beta<\infty$ 为逆温度。记 $m(\beta)$ 为全零角边界的无限体积磁化，$\rho(\beta)$ 为[零动量刚度](../infrared/stiffness.md)，在零场用无限格自由态的非零动量极限定义。后者亦等于正场刚度随场降到零的极限和化学势增压的二次系数 $\lim_{\mu\to0}2g_\beta(\mu)/\mu^2$。这项研究推导依赖[磁场与两流解耦](decouple.md)及[镜像质量层](../infrared/barrier.md)，尚待复核。

## 定理

$$
 \boxed{\qquad
 \rho(\beta)>0\quad\Longleftrightarrow\quad m(\beta)>0
             \quad\Longleftrightarrow\quad \beta>\beta_m .
 \qquad}                                                    \tag{1}
$$
$\rho$ 单调不减、右连续，特别在 $\beta_m$ 连续。[变温极限](thermal-limit.md)也给出有序区内的左连续性。尚未由此证明 $\beta_\chi=\beta_m$。

在 $\beta\le\beta_m$，有
$$
 \begin{gathered}
 g_\beta(\mu)=o(\mu^2),\qquad
 \mathcal T_R=o(R),\qquad
 K_{ij}(x)=o(|x|^{-3}),\\
 \operatorname{Var}W_n=o(n),\qquad
 \sqrt n\,\Pr(W_n=0)\ \longrightarrow\infty,\qquad
 n^2(p_n-p_\infty)\longrightarrow0 .
 \end{gathered}                                               \tag{2}
$$
$K_{ij}$ 为[整数流协方差](../infrared/stiffness.md)，$W_n$ 为任一方向的周期立方体净绕数，$p_n$ 为周期压强。还可将[平板判据](../large-charge/slab.md)变为单独一个同温度的中性力上界。对于这一区间的每个固定 $\beta$，
$$
 \boxed{\qquad
 \sup_R\mathcal T_R<\infty
 \quad\Longleftrightarrow\quad
 \sup_{n\ge2}n^3\Pi_n<\infty .
 \qquad}                                                     \tag{3}
$$
这里 $d_n$ 是对齐固定端对数配分扣除体积项与两端首态贡献后的单位面积极限，$\Pi_n=d_n-d_{n+1}$。这仍是临界点未决的条件，(2) 只给 $\Pi_n=o(n^{-2})$。

## 零磁化时的红外分支

说明[原归一化磁场二分](../os/vector/infrared.md)对每个固定 $\beta\in[\beta_\chi,\beta_m]$ 的自由态都成立。需要补的只是该页的窄锥夹逼，因为此处不预设存在同一温度的可和近似。由[非可和态的谱](../infrared/sharpness/extension.md#选择离轴代表)，零场点积谱在除坐标平面以外有连续代表 $f$，各频率的绝对值增加时不增，$F(t)=\lim_{\epsilon\downarrow0}f(t,\epsilon,\epsilon)$ 有限且 $t^2 F(t)$ 不减。反射正性在面对角偶子格上给
$$
 f(a,b,c)+f(a+\pi,b+\pi,c)\ \ge\
 f(a+b-\epsilon,\epsilon,c),
 \quad 0<\epsilon<\min(a,b),\quad a+b+c<\pi/2
$$
（$a,b,c>0$）。这里保留了非负移频项的加法代价，利用 $f(a+\pi,b+\pi,c)\le F(\pi/2)$。合并两次，第三个坐标与第二个各留 $\epsilon$，再用单调性并送 $\epsilon\downarrow0$，得
$$
 F(|p|_1)-2F(\pi/2)\le f(p)\le F(|p|_\infty).
$$
因 $X_R\asymp F(1/R)$，若 $\rho>0$，[平面和界](../infrared/plane.md#对零动量刚度的后果)给 $X_R\gtrsim R^2$，故 $\lim_{t\downarrow0}t^2 F(t)>0$。现在可直接应用[窄锥后的旋转和调和性论证](../os/vector/infrared.md)。它只需[该温度的磁场紧性、旋转和聚簇](../os/field.md)与刚得出的夹逼，给出原归一化 $R^{-5/2}\sum_x f_0(x/R)s_x$ 的非零高斯自由场极限。

于是[镜像质量层](../infrared/barrier.md)的三个输入全都成立。磁点积的点态界与逐颜色 Wick 界见上述磁场文献，角流空间主项见[零动量刚度](../infrared/stiffness.md)，两流解耦正是[无接触二点的结论](decouple.md)。由该推导得 $\rho=0$，矛盾。这证明了闭区间上的零刚度。$\beta<\beta_\chi$ 时从指数衰减或[化学势零压区](../lee/potential.md#零压区与一个温度判据)即得零刚度。

## 正磁化与右连续

若 $m(\beta)>0$，正场极限 $M(0+)$ 等于它。可直接对齐次场分别在正边界和自由边界下取压强割线。正边界零场的每点平均磁化趋向 $m(\beta)$，所以无限体积零处右导数至少为它。反向对任意固定半径把每个内点附近该半径外全钉零角，得到 $M(h)$ 上界，先送 $h\downarrow0$，再送半径到无穷。由[正场核的红外估计](../lee/goldstone.md#纵向下界的系数)，$\rho_\beta(h)\gtrsim_\beta M(h)^2$，故 $\rho(\beta)>0$。再用[磁化连续性](state.md#三维的连续性与余项)得 (1)。

固定实 $\mu$，$p_\infty(\beta)+g_\beta(\mu)$ 关于 $\log\beta$ 是有限凸函数。确实在时间周期、自由横截面的有限图，指数按有向边次数展开得到 $\sum_k c_k(\mu)\beta^k$，所有 $c_k(\mu)$ 非负。以 Hölder 比较，按[无限柱的极限次序](../lee/potential.md#无限柱和横向平铺)取极限即可。$\mu=0$ 同理，故 $g_\beta(\mu)$ 关于 $\beta$ 连续。由[超二次界](pressure.md#两个极限交换)，
$$
 \rho(\beta)=\inf_{\mu>0}\frac{2g_\beta(\mu)}{\mu^2}.
$$
这是上半连续函数，又因[纯虚偏移单调性](../lee/potential.md#纯虚偏移的单调性)而单调不减，故右连续。

## 有限体积后果

由 (1)、[角流主项](../infrared/stiffness.md)、[电荷压强的跨尺度估计 (7)](../large-charge/proof.md#临界尺度与压强)，得 (2) 第一行。对周期长方体，时间长度为 $n$、横边在 $[n,2n]$，由[锁一层和分片](winding.md#全部指数矩与固定端曲率)有
$$
 \log\mathbb E e^{sW}\le C\mathcal T_{\lfloor n/32\rfloor}(\cosh s-1).
$$
比较二阶项得 $\operatorname{Var}W=o(n)$。在三个方向依次加倍，每步由[双盖与实相位二次界](winding.md#热迹和压强)给出压强变化 $o(n^{-2})$，几何求和即得 (2) 最后一式。这一论证对奇数时间长度亦成立，双盖的角变换和锁层分片不依赖时长奇偶。因为实扭角配分比为正，绕数分布的零原子支配任意一个原子。由 Chebyshev 不等式，因而有
$$
 \Pr(W=0)\ge \frac{c}{1+\sqrt{\operatorname{Var}W}} .
$$
这给 (2) 余下部分。最后[平板刚度定理 (1)–(2)](../large-charge/slab.md#结论)给出 (3)，且 $0\le d_n\le 2\log(2)s_n=o(1/n)$。由 $\Pi_n$ 非负递减，$\Pi_n\le C d_{\lfloor n/2\rfloor}/n=o(n^{-2})$。
