# 单臂一访和磁盒平方的严格相对幂

**原格推导，待复核。** 三维最近邻自由 XY，固定 $\beta_\chi$ 和零场。取 $g_r=G(re_1)$、$X_r=\sum_{Q_r}G$、$a_r=X_r/r^3$ 及[普通无限臂](../../xy-threshold/arm.md)的一访概率 $P_r=P(re_1)$，按二进半径读数。记
$$
     c_r=r a_r,\qquad t_r=P_r/g_r,\qquad \tau_r=P_r/a_r,\qquad
     T_r=r\tau_r,\qquad I_r=a_r^2/P_r=c_r/T_r .
$$
此处 $T_r$ 只表示比值，和路径停留时间无关。

## 结论

存在固定 $\eta>0$，对每个 $\kappa>0$，
$$
 \boxed{\qquad
           \frac{I_R}{I_s}\lesssim_\kappa (s/R)^\eta
                \qquad(1\le s\le R,\quad g_R\ge\kappa a_R).
       \qquad}                                                      \tag{1}
$$
只要求大端的轴值，不预设普通历史或二荷历史。不假设任何一列磁场为高斯。

写 $b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$，$q_l=b_l/g_l$。特别地，若 $s,R$ 两端在任一固定 $3/2<\rho<3$ 下都是二荷近纪录，即对 $n=s,R$ 有 $b_l\lesssim(n/l)^\rho b_n$ 于 $1\le l\le n$，则
$$
   \boxed{\qquad
         \frac{g_R}{g_s}\frac{q_s}{q_R}
                   =\left(\frac{g_R}{g_s}\right)^2\frac{b_s}{b_R}
                     \lesssim (s/R)^\eta .
       \qquad}                                                      \tag{2}
$$
这是[近纪录上的两类轴值与单臂比较 (3)](../../embedding/association/residence-power.md#结论)和 (1) 的直接推论。隐常数可依赖近纪录参数，指数不依赖它们。

## 无严格幂时的两项单向比较

滑动红外给 $c_R\lesssim c_s$ 于任意 $s\le R$。[不需 Wick 的单臂比较 (3)](../../non-gaussianity/ratio/arm.md#两种端点)给
$$
      T_s\lesssim_\kappa T_R,\qquad
             I_R/I_s\lesssim_\kappa c_R/c_s
                                   \qquad(g_R\ge\kappa a_R).         \tag{3}
$$
这里可将 $s$ 当作首点，$R$ 当作末点，不要求二者之间另有普通纪录。

先固定 $\kappa>0$，证明随 $R/s\to\infty$，在 (3) 的全部端点都有 $I_R/I_s\to0$。否则沿一列有 $I_R/I_s\ge c>0$。两条单向比较同时接近等阶，先有 $c_R\asymp c_s$ 和 $T_R\asymp T_s$，所以 $c_l\asymp c_s$ 于 $s\le l\le R$。固定足够大的二进整数 $L$，则
$$
        X_{l/L}\le X_l/2\qquad (Ls\le l\le R).
$$
由位置比较和轴向对数凸性有 $g_l\asymp a_l$ 于这段。确实外壳先给 $g_{l/L}\gtrsim a_l$，$g_{l/(2L)}\lesssim_L a_l$ 后向外延长割线即可。再由 (3) 对两端各用一次，
$$
         T_l\asymp T_s,\qquad t_l\asymp T_s/l
                          \qquad(Ls\le l\le R).                   \tag{4}
$$
比较常数不随区间长度变化。

## 区间内部的牛顿核

选取离两端的指标差均趋于无穷的母半径 $l$。按盒和单位取一份[磁场律的极限](../../os/field.md)，其位移二点测度在 $Q_u$ 的质量 $M(u)$ 满足
$$
                         M(u)\asymp u^2\qquad(u>0).
$$
在二进数上只需 $c_{ul}\asymp c_l$，再用单调性。故无接触项。由[任意磁二点的质量谱](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)，分离核写成
$$
     G_*(x)=\frac{1}{4\pi |x|}\int e^{-|x|\sqrt\lambda}\,d\mu(\lambda)
$$
时，$\mu$ 有正而有限的总质量。这里取欧氏距离。事实上按 $Q_u$ 积分后除以 $u^2$，令 $u\downarrow0$ 用单调收敛即可。

把上述极限继续按盒单位缩到 $2^{-j}$，$j\to\infty$。所得二点趋于牛顿核的固定正倍，仍无接触，因变换后的核均受 $C/|x|$ 控制。对每个固定 $j$ 再以原来的母半径列实现该换元，按[盒换元及全矩紧性](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)对角选取，得到离区间两端仍有无穷多档的实际二进半径 $n$，使格距 $1/n$ 下磁场律有牛顿二点的聚点。

在该聚点的一枚实磁分量上用[牛顿核四点检验](../../continuity/free.md#条件和结论)。局部测试的矩上界由复 Wick 和盒和比较给出。对任意非零非负光滑窗，原格四阶累积量非正，故聚点的四点是 Wick 值。特别地，用内部转角对称性，复磁窗的四点亏损在盒单位下也趋零。由[复 Wick](../../sector/matching.md)的逐项符号，在任一固定倍率盒中，全部格点四元组的非负亏损和均为 $o(n^6X_n^2)$，只须取在该盒上有正底的光滑窗。

## 固定倍率上的矛盾

对每个固定二进 $m\ge2$，于上述 $n$ 和 $mn$ 之间有
$$
                    \liminf_{n\to\infty} t_{mn}/t_n\ge c_*>0,       \tag{5}
$$
$c_*$ 不依赖 $m$。这正是[固定步长比较 (4)](../../non-gaussianity/ratio/arm.md#两种端点)的单列用法。说明所需 Wick 条件的范围。小壳取 $n/8\le|z|_\infty\le n/4$，两外端 $x,y$ 在 $mn$ 至 $2mn$ 的壳内。若 $t_{mn}$ 不是 $t_n$ 的某个固定小倍数以下，则已足够。否则带背景 $0-y$ 的读数 $D^y_{uv}=C(0+u-v-y)/G(y)$ 在小壳上有 $D^y_{0z}\gtrsim P_n$，且 $D^y_{0x}\lesssim P_{mn}$。这里用小壳和外壳上的 $g\asymp a$，常数由 (4) 前的比较统一给出。对 $z$ 与外端的有向腿，保留一份直配，平移原点后用刚才的四点亏损和，得
$$
              \operatorname{Avg}_{x,y,z}D^y_{zx}\gtrsim g_{mn}.
$$
平移平均只需半径 $O(mn)$，$m$ 固定时 $g_{mn}\asymp_m a_n$，故误差趋零。直配的下界常数独立于 $m$。按[小壳带权二访 (7)](../../embedding/association/peak.md)对同一背景有
$\operatorname{Avg}_z D^y_{zx}\lesssim P_{mn}/\tau_n$，因小壳的普通行和至多 $C X_n$。合并即得 (5)。没有在区间以外使用 Wick 条件。

由 (4) 又有 $t_{mn}/t_n\lesssim1/m$。取一个固定且足够大的 $m$ 矛盾。这就证明 (3) 的右端条件下，$I_R/I_s$ 随倍率增大一致趋零。

## 补成严格幂

取固定 $\kappa_0>0$，小到 $X_l\ge\sqrt2 X_{l/2}$ 时总有 $g_l\ge\kappa_0 a_l$。将满足此轴值下界的半径称为好端。由刚证的结论，存在固定 $k$ 使每个长度至少 $k$ 且终点为好端的二进指标区间都有 $I$ 之比至多 $1/2$。从给定的 $s$ 向后选取，第一个相距至少 $k$ 档的好端为下一点，反复直至不能继续，最后补上 $R$。

对每个选出的完整步，设长度为 $j\ge k$。起始 $k$ 档的 $c$ 增长至多固定常数，之后到终点以前每个非好端都有 $c_l/c_{l/2}<2^{-3/2}$。故由 (3) 此步的 $I$ 之比至多
$$
               \min\{1/2,\ C_{\kappa_0}2^{-3(j-k)/2}\}.
$$
取 $\eta>0$ 充分小，该量对全部 $j\ge k$ 不超过 $2^{-\eta j}$。末尾不完整的一步用 (3) 的 $\kappa$ 版及同一段内的非好端计数，只多一个依赖 $\kappa,k$ 的常数。这证明 (1)。
