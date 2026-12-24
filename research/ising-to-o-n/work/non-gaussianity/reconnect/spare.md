# 固定普通桥表的余图平方误差可按路径筛选

**研究推导，待复核。** 取[牛顿平台](../plateau/selector.md)的 W 和可积二荷纪录，固定有限整数 $N\ge3$，三维最近邻零场单位球面在周期磁化率端点 $\beta_*$，先送偶周期热力学极限。以下均用[整条轨迹](../saturation/zero.md#牛顿平台)的磁窗、时间及桥质量单位。所有普通端窗非负、光滑、紧支，允许不相同或重合。每一结论先固定窗口和桥数。

给定编号配对的普通桥表 $\Gamma$，记其未归一测度为 $\Pi_\Gamma$。读完后剩余平方半径 $q=1-\sum_\gamma T^\gamma$，在余图中用 $X,Z$ 两根正交实轴，均含实际半径及 $\sqrt2$。对固定非负光滑紧支 $v$ 及光滑对称非负近似单位 $\eta_\epsilon$，写
$$
 \begin{aligned}
    D_q&=\frac1{2m_R}\sum_i v(i/R)(X_i^2-Z_i^2),\\
    Q_{q,\epsilon}&=\frac\alpha2\int v(y)
                \big[X_R(\eta_{\epsilon,y})^2-Z_R(\eta_{\epsilon,y})^2\big]dy,
         \qquad m_R=R^3 b_R .
 \end{aligned}
$$
以 $D_*,Q_{*,\epsilon}$ 表连续高斯读数，即 $D_*=\frac\alpha2\int v({:}\Phi_X^2{:}-{:}\Phi_Z^2{:})$，$Q_{*,\epsilon}$ 换成平滑高斯磁窗。记
$$
           e_\epsilon^2=\mathbb E(D_*-Q_{*,\epsilon})^2
                                      \longrightarrow0 .
$$

## 余图中的二次投影

有
$$
 \boxed{\qquad
   \int\left|
      \left\langle(D_q-Q_{q,\epsilon})^2\right\rangle_q
                  -e_\epsilon^2\right|\,d\Pi_\Gamma
                   \longrightarrow0 \qquad(\epsilon>0\ \text{固定}).
       \qquad}                                                      \tag{1}
$$
任意固定次的紧支时间窗多项式也可乘在绝对值以外。特别，若 $A$ 为可随格距改变的非负路径权，受这类固定多项式上控，在余图的任意条件资料下取
$S_*=\widehat{D_q-Q_{q,\epsilon}}$，则
$$
    \int A\,\mathbb E_q|S_*|\,d\Pi_\Gamma
                      \le e_\epsilon\int A\,d\Pi_\Gamma+o(1).      \tag{2}
$$
这里 $A$ 只看全部已读路径与时间，不可再依赖新抽的余图。

先处理 (1) 中 $\langle Q_{q,\epsilon}^2\rangle_q$ 和 $\langle D_q Q_{q,\epsilon}\rangle_q$。它们各自按同一绝对误差趋于高斯值。前者按实配对展开，增加两条普通桥，逐条用[零场余图 (1)](../saturation/zero.md#宽纪录)；后者按[一枚无迹标记](../tensor/cut.md)只增加一条带一次时间的普通桥，真空中的单个无迹项为零，用同处的一访矩。可先在各个中心 $y$ 做再积分，固定 $\epsilon$ 时把所有窗放大到固定正包络，普通磁窗与时间的高矩给支配。三项相同的计算也适用于两个任意固定的平滑度。

令 $v_q=\langle D_q^2\rangle_q$，$v_*=\mathbb E D_*^2$。由 $\langle(D_q-Q_{q,\eta})^2\rangle_q\ge0$ 和刚才两项，取任意独立的平滑度 $\eta>0$，有
$$
          \limsup_R\int (v_*-v_q)_+\,d\Pi_\Gamma
                        \le e_\eta^2\limsup_R\|\Pi_\Gamma\| .
$$
送 $\eta$ 到零。对全部给定外端，令它们均带第三根实轴 $Y$，在整图插入 $D^2$。按实配对，$Y$ 与 $X,Z$ 正交，故恰得
$$
           \left\langle D^2\prod_j Y_R(f_j)\right\rangle
                  =\sum_\Gamma\int v_q\,d\Pi_\Gamma ,
$$
右边求和遍历这些外端的全部配对。由[磁窗及 Wick 投影](../frequency/residual.md#等式)和 $K_0=0$，左侧趋于 $v_*$ 乘全部磁桥质量极限之和。每种配对的负误差已经消失，故逐一有 $\int|v_q-v_*|\,d\Pi_\Gamma\to0$。展开平方即得 (1)。

同一第三轴法把余图中 $D_q$ 与 $Q_{q,\epsilon}$ 的每个固定偶次矩按 $\Pi_\Gamma$ 的积分，上控为整图的相应偶次读数乘全部 $Y$ 外端之积的期望。由整图高矩及固定 $\epsilon$ 时磁窗的共同包络得统一上界。结合[真实时间的高阶界](../offdiagonal/separate.md#真实时间的高阶界)，截去多项式权的大值即得加权版本，由条件 Jensen 和 Cauchy 得 (2)。

若以联合路径收敛给出 $\int A\,d\Pi_\Gamma$ 的极限，(2) 右边第一项只付真实筛选质量乘 $e_\epsilon$。这里只在**格距取限以后**改变外端、支撑和 $\epsilon$。尤其没有将一次绝对误差直接除以趋零的质量。
