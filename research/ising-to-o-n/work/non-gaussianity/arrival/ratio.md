# 磁振幅相同而二荷振幅可以不同

**研究推导，待复核。** 取[两远端](together.md)的三维最近邻零场球面、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W，两个可积二荷牛顿尺度 $r\ll s$。保留
$$
                    A_s/A_r=s g_s/(r g_r)\longrightarrow 1 ,
$$
去掉 $c_s/c_r\to1$。这里 $c_d=(\alpha+o(1))b_d/g_d$，$\alpha=1/\sqrt2$，见[一访比](../saturation/dust/metric.md)。任意一端都不要求 $c_d$ 有正下界。记 $w,w'$ 为外环带 $as\le |w|_\infty,|w'|_\infty\le As$ 中的格点，允许重合，$W_w=V(0,w)/\sqrt{g_r}$。用 $\mathbf S=\sqrt2\,s$，磁窗、无迹张量及盒内预测同[点分裂](project.md)。先取偶周期热力学极限。

## 结论

[单远端时间 (1)](hard.md#时间读数)必有 $\ell=1$。特别是其[真实命中式 (2)](hard.md#无零时间时的真实命中)成立，即使 $c_s/c_r\to0$。改用
$$
                  \boxed{\qquad
              \theta=\lim\frac{T_0(w,w')}{c_r}
                =\lim\frac{\langle z_0^2\bar z_w\bar z_{w'}\rangle}
                                {2c_r V(0,w)V(0,w')}\in[0,1].
                   \qquad}                                          \tag{1}
$$
则[常数系数、无迹预测与命中上界](together.md)及[正交拼接、直接外桥与切口](orthogonal.md)全部成立。取使该极限存在的进一步子列。对互距有 $s$ 级正下界的两枚外点，$\theta=\lim c_s/c_r$。两外点重合时 $\theta=\lim c_s^2/c_r$。按 $W_w W_{w'}$ 的正权平均也成立，所以对两枚外尺度的光滑非负磁窗，含同窗，仍取 $\theta=\lim c_s/c_r$。

## 单远腿的系数

用[强预测 (1)](flux.md#两个远端可分别取真实预测)的 $P_r$，取盒 $B$ 的内部包含所有内窗支撑。令 $T=E_{11}-E_{22}$，$D_T(v)=T:D(v)$，$X$ 为第一色。由 $P_r X_w/W_w$ 在二阶范数的内窗逼近，
$$
 \begin{aligned}
 \frac{\langle X_w X_r(f)D_T(v)\rangle}{W_w}
        &\longrightarrow \mathbb E[m_1 X^1(f) Q_T(v)]\\
        &=\alpha\int v(x)(G*f)(x)\,dx .
 \end{aligned}                                                       \tag{2}
$$
确实盒内乘积有一致二阶界，用普通磁四阶矩及[二荷自身的高矩](../../large-charge/tensorhardy.md#结论)，二荷平方核和由可积纪录控制。换成固定光滑磁预测窗以后，用[零余核](../plateau/selector.md)下的 Wick 平方及磁矩收敛。$m_1$ 为容量预测的第一轴，其和盒内磁场的协方差是常数一，故得最后一式。此短证采用牛顿平台上用强预测测试一个磁窗和一枚无迹张量的观察。

由[格点切口](../tensor/cut.md#原格点恒等式)，(2) 左边就是单弱桥一访，因余图的无迹矩阵均值为零。故[时间读数](hard.md#时间读数)中的 $\ell=1$。该页命中论证的 $c_s/c_r\to1$ 只用于确保这一点。单腿的终点和时间极限不会因二荷比趋零而失去质量。

## 双远腿的常数

记 $h(f)=\int f$。仍取[磁源式 (5)](square.md#两枚同号腿的磁源次数)的极限双线性式
$$
      d_*(f,g)=\lim\frac{\langle z_f z_g\bar z_w\bar z_{w'}\rangle}
                                  {2W_w W_{w'}} .
$$
[逐腿上界](remote.md)只需 $b_s/g_s\lesssim b_r/g_r$，已有[普通增长 (1)](../twoplane/regular.md#结论)。[真实预测](flux.md)只需磁振幅匹配，故[小对角公式 (3)](cluster.md#把小对角公式反过来读)仍可用。

说明 $d_*$ 对共同平移不变，即使两外点分居内区两侧。先取 $w/s,w'/s$ 各自收敛。若存在一根坐标使两极限在该坐标上的分量同号且都不为零，可在该方向以 $s$ 级间隙同时隔开两外腿，见[平移不变的缺口](together.md#平移不变的缺口)。否则每根坐标上的两个分量乘积非正。分别取 $w$ 和 $w'$ 极限方向的一个非零坐标，即能把该外腿单独用 $s$ 级间隙隔开。将内窗的共同平移换成两枚外腿分别反向平移。移动 $w$ 时，单侧反射范数 $O(\sqrt{g_s})$，另一侧 $z_f z_g\bar z_{w'}$ 的反射范数为 $O_{f,g}(g_s^{3/2}/g_r)$。事实上在反射平方中同侧内窗同号，所有可相接的正负腿间都有 $s$ 级间隙，按[多标签交换](../../large-charge/labelexchange.md#多标签交换)每份二点至多 $C g_s$，两枚内窗各有质量 $O(1/\sqrt{g_r})$。故由[跨空带微分](../../continuity/prediction.md#跨空带的微分)，移动 $O(r)$ 除以 $W_wW_{w'}$ 后只付 $O(r/s)$。另一外腿相同。这给出平移不变性。

故[零积分窗的逐盒求和](together.md#以零积分磁窗逐盒求和)原样给
$d_*=a_* h\otimes h$，$0\le a_*\le1$。在两枚外腿互距有 $s$ 级下界时，[分离磁链](../tensor/apply.md#结论)给
$$
                \frac{B_i(w,w')}{W_wW_{w'} b_r}
                     =\alpha\frac{c_s}{c_r}+o(1)
                         \qquad (i=O(r)).
$$
其余情形可取互距 $o(s)$ 的子列。以 $s$ 级间隙在 $z_i^2$ 和两个外端之间作反射，按[同处 (3)](together.md#平移不变的缺口)的证明，$i$ 移到零的改变量除以 $W_wW_{w'} b_r$ 至多 $C(r/s)(c_s/c_r)=o(1)$。所以两种情形在小对角公式左边都是 $\alpha\theta\int v$，其中 $\theta$ 按 (1)。得 $a_*=\theta$。重合时 $B_0(w,w)=\langle z_0^2\bar z_w^2\rangle/2$，按外端 $K=G^2$ 得 (1) 后的特殊值。

[无迹预测及协方差正性](together.md#利用条件协方差矩阵的正性)只用 $d_*$ 及磁强预测。因此 $\limsup\|\nu_B\|\le\theta\operatorname{cap}(B)$。接着[正交磁源的取等](orthogonal.md#正交磁源下的取等)的第二行只用一枚外腿对内磁窗高斯插入的极限，与 $\ell$ 无关。没有其它步骤需要 $c_s/c_r\to1$。故余图、直接桥命中和切口均可采用上述 $\theta$。在 $\theta=0$ 时仍只在 $W_wW_{w'}$ 单位内取零极限。
