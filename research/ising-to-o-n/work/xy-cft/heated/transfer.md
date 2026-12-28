# 齐次升温态中的短距消去

**研究推导，待复核。** 在[同一份聚点的有限阶向量](shell.md#临界有限阶向量)下，记 $U_t$ 为每向升温剂量 $t$ 的齐次态期望，$Y_t$ 为以当温均值中心化的热标，$j_i$ 为当温角流，$Z_t$ 为复磁腿。这些记号只在互离核及明确约定的积分中使用。固定有限个外磁腿的词 $F$，其互距最小值截在一为 $c>0$，没有距离上界。空词也可。以下 $t$ 可在任一非负紧段中取。

## 结论

取中心 $p$，宽度 $\rho$，各外腿到 $p$ 的距离至少 $C_0\rho^{1/4}$，$C_0$ 按腿数取充分大。令 $T$ 作用在宽度上，将它减半。任给 $A>0$ 有以下四种估计，系数只用有限组缩距 $r_j=2^{-j}\rho$。$K_0$ 可依赖固定腿数和临界单位幂的一致上盖，但不依赖 $A$。

1. 对宽度 $\rho$ 的磁团 $X_\rho=\rho^{n_1\Delta}\prod_{i=1}^{n_1}Z_t^{\sigma_i}(p+\rho u_i)$，其中 $|u_i|\le1/8$，$\sigma_i=\pm$ 表示原腿或共轭，形状最小互距截一为 $b>0$，有多项式 $P=(T-1)Q_0$ 满足 $Q_0(1)=1$，$Q_0$ 的根均在 $(0,1)$，且
$$
           |P U_t(X_\rho F)|\le C_A\rho^A(bc)^{-K_0}.              \tag{1}
$$
2. 对投影为 $\varepsilon$ 的旋转不变磁双腿包 $P_r(p)$，即 $r^{2\Delta-e}$ 乘单位盒内两个互离磁窗的实部配对，另乘定标常数，有实系数 $\sum a_j=1$，使
$$
       \left|\operatorname{Cov}_t\left(
            Y_t(p)-\sum_j a_j P_{r_j}(p),F\right)\right|
                     \le C_A\rho^A c^{-K_0}.                       \tag{2}
$$
3. 对[一热一磁的有号窗](../../../../particle-vortex-duality/work/crossover/jet.md#固定有号窗) $f_i(v)$，有实系数 $\sum a_j=1$，使
$$
   \sum_j a_j r_j^{e-1}\int f_i(v)
        U_t\big(Y_t(p+r_jv) Z_t(p) F\big)\,dv
       =\kappa\,\partial_{p_i}U_t(Z_t(p)F)
                     +O_A(\rho^A c^{-K_A}),\qquad \kappa>0.         \tag{3}
$$
   这里 $K_A$ 允许依赖 $A$。对共轭腿亦同。
4. 可选空间极向量、内部反射奇的磁双腿包 $J_{r,i}^{\rm m}(p)$，即 $r^{2\Delta-2}$ 乘两个磁腿的中性虚部在互离小窗中的有号平均。对每个 $A$ 取实系数 $\sum a_j=1$，有
$$
         \left|U_t\left[\left(j_i(p)-\sum_j a_j
                                  J^{\rm m}_{r_j,i}(p)\right)F\right]\right|
                    \le C_A\rho^A c^{-K_0}.                        \tag{4}
$$

其中各份缩距表可各自选择，不共用同一组系数。式 (1) 还适用于 $U_t(X_\rho F)-U_t(X_\rho)U_t(F)$，并给[稳定递推与常数项](../../../../particle-vortex-duality/work/crossover/extrapolation.md#一个稳定的递推)中的 (2)–(3)。确实固定 $b,c$ 后，$X_\rho$ 单独的极限是同一形状的临界值，用齐次尺度律在 $t\rho^y$ 处取极限即可。中性团和中性外词的协方差极限为零，按[跨组 Wick](../../os/cluster.md#结论)至少有两枚跨腿，因此消去真空时 $Q_0$ 作用在协方差上也给 (1) 的右端。其余根的迭代有界，所有误差按二幂求和。

## 恢复实际温度的次序

使用[空壳外边界减项](../../../../particle-vortex-duality/work/crossover/shell.md#外边界上的减项)及其后的实际温度恢复。在本题只需有任意多枚**固定数目**的互离磁腿作外端，无须在结论里再植入热流。说明各类一致性从何处取得。

令 $s_0=2^N\rho\asymp \rho^{1/4}$，球心在原格先取最近格点。以 $s_0$ 为单位，令 $n_0=\lfloor s_0 n\rfloor$。将当温的 $B_{s_0}$ 内起点键先恢复临界。按[换基温](../dose/repeat.md#结论)，内温表变量 $z$ 对应的实际增量按 $T_{n_0}/T_n$ 换算。在 $n\to\infty$ 时此比值为 $s_0^y+o(1)$。

在含内外两带的真空团中，仍要保留与外部接触的团。按所引外边界减项，跨开的项有两个正比例分离的标签，删去空壳两侧的相互减除只改变一个系数有界的多项式。此时可对 $|z|\le c_0 s_0^{-y}$ 用 Cauchy，因 $s_0$ 的每个取值在 $n\to\infty$ 前固定，实分母的下界及复盘上盖按换算后的紧剂量取。$s_0$ 与 $t$ 的小量分开，$t$ 在固定紧段足够。

按[同列八胞比较](../dose/repeat.md#八格比较)及[多胞反射 (2)](../../../../particle-vortex-duality/work/crossover/shell.md#远端不进局部温表的盒)，外腿在自身小壳只付 $(s_0 c)^{-C}$，核心的磁窗、有号位移窗或相位槽只损失 $\rho^{-C}$。幂次 $C$ 按预先固定的腿数和测试光滑范数阶选取，各 Taylor 阶不改变它。磁窗只用上确界时另保留各窗的上确界乘积。故恢复当温的分子在 $k$ 阶截断后余项可取
$$
               C_k \rho^{-C}c^{-C} s_0^{(k+1)y}.
$$
分母在零等于一，实际剂量处可取共同正下界。$k$ 可先取充分大。重要的是这里先沿固定倍率缩放，之后才用 $s_0^{(k+1)y}$ 压余项。

在 $\rho^{1/2}$ 至 $s_0$ 间划 $k+1$ 段空隙候选。每个不高于 $k$ 阶的项必有空段。按[最外的空段](../../../../particle-vortex-duality/work/crossover/buffer.md#在每个系数中找一个空环)汇总空段内全部分配，其内外半径 $r,r'$ 满足 $r/r'\lesssim \rho^{1/(4k+4)}$。所用多变量系数是[连续层共同减除](shell.md#临界有限阶向量)的实际系数。固定 $\rho$ 后所有几何都已固定，按其径向消去和同一反射平方，取 [原格任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)，内系数在小固定倍 $r'$ 壁的自由一阶预测可用
$$
        C_*\left[(r/r')^{D_0}\rho^{-C'}
                            + r^{j y-b_0}(\rho/r)^{D_1}\right]
$$
上盖。这里 $j$ 是内阶，$b_0$ 是该核心的幂权，磁团时 $b_0=0$，取单根差后的界。$D_0,D_1$ 可按目标自由提高，$C'$ 不随它们增长。双份热差按[两份系统的单镜比较](../../../../particle-vortex-duality/work/crossover/extrapolation.md#单热标的磁测试)取两层总阶选择空段。此处只应用在**临界**规格上，不要求实际升温态已经是共形场。

用[实剂量插值](../../../../particle-vortex-duality/work/crossover/buffer.md#外侧系数用实剂量插值)恢复外块所取阶数。实且非正增量时，远处给定的图仍满足临界上盖，空段内壳按同一临界预测计算，外磁腿用其自身齐次小壳。复盘只需前述粗幂。从实轴的任意精度与复盘的粗幂得到所需固定阶的任意精度，$c$ 的幂没有乘 Taylor 阶数。这样可在 $n\to\infty$ 后按 $\rho$ 任取所需精度，整个步骤没有在一个格长上同时使用无穷多个尺度的配对。

## 从窗到点

这时 [磁点式](../../../../particle-vortex-duality/work/crossover/extrapolation.md#归一宽度不带负次幂)、[单热标](../../../../particle-vortex-duality/work/crossover/extrapolation.md#单热标的磁测试)、[一热一磁](../../../../particle-vortex-duality/work/crossover/extrapolation.md#一热一磁的点式)和[原流测试](../../../../particle-vortex-duality/work/crossover/prepared.md#准备实际点流)的回代证明可逐项使用。归一形状中各磁腿先用宽度 $\rho^{A+C_1}b/100$ 的小窗，窗费用按固定腿数支付，足以取 (1)。在 (2)、(4) 的点位移动中，移动核时以当前点位和外腿的投影正隙 $\gtrsim \rho^{1/4}$ 支付每阶导数，$c$ 只在外端反射平方中付固定幂。令宽度多项式在额外的 $2^{-l}$ 上为零，$1\le l\le L$，可消去前 $L$ 阶的位移项。

在 (3) 可按全部互距支付统一的负幂，$\kappa$ 由[临界一热两磁三点](../oddgain/simple.md#两磁点必有严格正耦合)的正系数及有号窗的一阶矩确定。单流的归一在原格为实际相位微分，固定热阶下当温边强与临界边强之比趋一。故 (4) 对应[单位荷的实际角流](../../../../particle-vortex-duality/work/thermal/background.md)，无需另查守恒流比例。
