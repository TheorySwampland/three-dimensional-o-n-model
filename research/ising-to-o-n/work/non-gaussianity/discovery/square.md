# 用无序对的二次读数去掉对数

**研究推导，待复核。** 三维零场周期磁化率端点，$N=3,4$。本页不要求 W，在[无序对](gap.md)中使用两枚标记的普通桥估计。允许磁窗和观测点集重合。设 $1<\rho<3/2$ 固定，$R$ 为二进半径，$b_r\lesssim(R/r)^\rho b_R$ 对 $r\le R$。取 $I$ 和非负磁窗 $f$ 都在 $Q_{C_0R}$ 内，按不含 $\sqrt2$ 的实色取 $\langle X_f^2\rangle=1$，$\|f\|_\infty\le C_0/(R^3\sqrt{g_R})$。设
$$
            \sum_I h_i^2\gtrsim Y_R,\qquad Y_R=R^3 b_R^2 ,
$$
符号同[磁四阶亏损](gap.md)。则
$$
               \boxed{\qquad D\gtrsim Y_R/R^{3/2}.\qquad}            \tag{1}
$$
该投影假设可直接用固定大盒磁窗达到。取 $I=Q_R$，$f$ 归一化前等于稍大盒的指示，盒子足以包含每个 $i\in I$ 加上[三点壳平均 (2)](../twoplane/regular.md#结论)所需的两枚磁端。由该页的普通增长，归一化分母平方 $\asymp R^6 g_R$，又由同号三点非负，每个 $h_i\gtrsim b_R$。因而 (1) 包括不加 Wick 假设的大盒磁窗。它仍允许亏损趋零。

## 需要控制的一个中心化乘积

仍记 $\Xi_{ij}=\langle q_iq_j\rangle$，$\bar F,\bar G$ 为减去零场均值的两份递增函数。在[一次重叠 (3)](gap.md#一张非负密度)的同一非负密度 $Z_0$ 下精确有
$$
 \begin{aligned}
  \mathbb E Z_0 W_I^2
    &=D \sum_{i,j}\Xi_{ij}^2+
        \sum_{i,j}\Xi_{ij}\operatorname{Cov}(\bar F\bar G,q_iq_j)\\
    &\hspace{12mm}-\sum_{i,j}
       \operatorname{Cov}(F,q_iq_j)\operatorname{Cov}(G,q_iq_j) .
 \end{aligned}                                                       \tag{2}
$$
在两份原振幅上展开
$\tfrac12(\bar F-\bar F')(\bar G-\bar G')W_I^2$ 即得。$\Xi_{ij}\lesssim (1+|i-j|)^{-2}$，由二荷两点的普通两点平方上界和[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)。下文证明对任意固定小 $\eta>0$，(2) 后两项绝对值之和为
$$
                      O_\eta(R^3 b_R^{1-\eta}).                      \tag{3}
$$
取 $(1+\eta)\rho<3/2$，则 (3) 为 $o(R^{3/2}Y_R)$。

由[无序对恒等式 (3)](gap.md#一张非负密度)、$Z_0\ge0$ 和 Cauchy，
$$
       cY_R^2\le D\,\mathbb E Z_0 W_I^2
                      \le C R^3 D^2+o(R^{3/2}Y_R D).
$$
因此 (1) 成立。先在有限图展开后再取热力学极限，(2) 中 $\bar F\bar G$ 的读数可完全用物理矩处理。

## 磁矩和两访

给定振幅后两块独立，故在同 $q_iq_j$ 的协方差中，$F,G,FG$ 分别可换成
$d X_f^2,-e Y_f^2,-de X_f^2 Y_f^2$。末项用 $(X_f\pm Y_f)^4$ 与两个纯四次幂极化。因此只需控制
$$
             \operatorname{Cov}\big((n\cdot s_f)^{2k},q_iq_j\big)
                       \qquad(|n|=1,\ k=1,2).
$$
用[带场的两枚标记](../symmetric/quadratic.md#带场的两枚标记)的 $D_i=X_i^2-Y_i^2$，第三色为 $Z$。令
$$
       M^{(k)}_{ij}=\langle D_iD_j(X_f^{2k}-Z_f^{2k})\rangle .
$$
这等于 $2k$ 枚同色同窗磁腿的配对中全部开链总时间 $T_i,T_j$ 的乘积积分。两枚标记全在被动圈时相消，只有一枚在被动圈时迹为零。两枚均在开链时取 $X$ 磁端给正的实际时间，$Z$ 磁端给零。用[径向 Laplace 展开](../driven/total.md#余圈权与每份图的正性)允许标记重合。磁腿总质量 $\langle X_f^{2k}\rangle$ 有固定正上下界。

有
$$
       \left|\operatorname{Cov}\big((n\cdot s_f)^{2k},q_iq_j\big)\right|
                               \le C_N M^{(k)}_{ij}.                \tag{4}
$$
被动部分的改变量是固定的迹因子乘
$\operatorname{Cov}(Z_f^{2k},D_iD_j)$，后者非正。因
$\operatorname{Cov}(X_f^{2k},D_iD_j)\ge0$，绝对值不超过 $M^{(k)}_{ij}$，这两条符号见[角平均证明](../symmetric/quadratic.md#带场的两枚标记)。对两个重合标记也成立，条件平面二荷平方的角平均仍非负递增。同链与异链的贡献分别只再乘 $|S n|^2,(n^{\mathsf T}S n)^2$，$S$ 是投影减去其平均迹。两者都不超过一，故 (4) 不需要场向平衡。

## 不用空带的估计

先有 $M^{(k)}_{ij}\le C(1+|i-j|)^{-2}$。因为 $Z_f^{2k}$ 项非负，只要放大到 $\langle D_iD_j X_f^{2k}\rangle$。用[同平面积和式 (1)](charge.md)，两个二荷标签各自的两条同号腿不能自配。每条普通跨端付 $G_{ij}$，二荷到磁窗一条腿付 $G_{if}\lesssim\sqrt{g_R}$，磁窗内部付常数。这里用[普通增长](../twoplane/regular.md#结论)给出的行和及 $\|f\|_\infty$，$G_{ij}$ 是复色两点。故上界至多是常数倍的
$G_{ij}^2+G_{ij}g_R+g_R^2$，给出所述估计。

令 $U$ 是边长 $r$ 的格盒，$1\le r\le R$，$T_U=\sum_{i\in U}T_i$，仍用上述物理磁端测度积分。则
$$
         \int T_U\lesssim r^3 b_R,\qquad
         \int T_U^m\lesssim_m r^{2m}\quad(m\ge2).                   \tag{5}
$$
首式用一访。具体按正场展开，$\langle D_i X_f^{2k}\rangle$ 正是一次标记积分，场取在第一轴。给 $X_f$ 施加单位场，用[平面两腿的实源界](../twoplane/quiet.md#有报告处保留同一枚协方差)中的逐次正实部比，得到
$$
       0\le\frac{\langle z_i^2 e^{X_f}\rangle}{\langle e^{X_f}\rangle}
                      \le \frac18\langle z_i^2\bar z_f^2\rangle
                         \ \lesssim\ b_R .
$$
最后一步用[两根远腿的平均](../twoplane/average.md#结论)，把支撑放大到以 $i$ 为中心的固定倍盒即可。分母有界，$D_i$ 读数等于实部，正系数给 (5) 首式。

次式将全部标记都放在开链上的项放大至
$\langle X_f^{2k}(\sum_U D_i)^m\rangle$。所有其余项非负，因为同一平面差张量的非零迹全在正偶次上。用 Cauchy 和[二荷盒矩 (1)](../../large-charge/tensorhardy.md#结论)，二荷盒和至多 $Cr$，即得 (5)。

在两式间插值得
$\int T_U^2\lesssim_\eta b_R^{1-\eta} r^{5-\eta}$，初取 $\eta=1/(m-1)$，$m$ 任意充分大的固定整数。把 $I$ 分为 $O((R/r)^3)$ 个边长 $r$ 的盒，各自略放大，得
$$
         \sum_{|i-j|\le r}M^{(k)}_{ij}
                      \lesssim_\eta R^3 b_R^{1-\eta} r^{2-\eta}.
$$
$r\asymp R$ 包括全盒，固定倍放大只需有限个盒或直接放大 $U$。另一份因子无论是 $\Xi_{ij}$ 还是 (4) 的同型量，在距离 $\asymp r$ 的壳都至多 $C r^{-2}$。对二进壳求和，对角并在首壳，就得 (3)。
