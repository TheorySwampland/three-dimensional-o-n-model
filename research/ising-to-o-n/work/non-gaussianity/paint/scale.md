# 从实际时钟恢复访问点和相遇点

**研究推导，待复核。** 三维最近邻零场单位球面模型，固定有限 $N\ge3$，在[偶周期磁化率阈值](../../continuity/endpoint.md) $\beta_*$ 先取热力学极限。用[两点消去](contact.md)的 $X,z,G,K,\kappa$，$g_R=G_{0,Re_1}$，$b_R=\sqrt{K_{0,Re_1}}$。固定
$$
       1<\rho<3,\quad b_l\le C_0 (R/l)^\rho b_R\quad(1\le l\le R),
       \qquad m_R=R^3 b_R,\quad Y_R=R^3 b_R^2 .
$$
空间窗均在固定倍数盒 $Q_{CR}$ 内。下列误差按绝对单位计，**不需要磁高斯反设 W**。函数可以随 $R$ 和格点任意改变。

## 一条普通桥

给非负实窗 $w,f$，按质量 $V(w,f)=\langle X_w X_f\rangle>0$ 将桥归一成概率。记 $T_i$ 为实际时间，$I_i=\mathbf1_{\{T_i>0\}}$ 含两端。$D\subset Q_{CR}$。若 $\mathbb E\sum_D T_i\lesssim m_R$，任取 $|h_i|\le1$，写 $\bar h_i$ 为 $h_i(t)$ 按 $\operatorname{Beta}(1,\kappa)$ 的平均，则
$$
 \boxed{\quad
    \mathbb E\left|\frac1{m_R}\sum_{i\in D}
                  [I_i h_i(T_i)-(\kappa+1)\bar h_i T_i]\right|^2
        \lesssim_c R^{-c},\qquad 0<c<\min(1,3-\rho).
       \quad}                                                         \tag{1}
$$
只需有界可测。$h_i=1$ 给出真实经过的不同点数。若各固定阶 $p$ 均有 $\|\sum_D T_i\|_p\lesssim_p m_R$，则 (1) 左边括号在每个固定有限阶范数中仍有正幂衰减。适用的例子有

* $f$ 是固定非零非负光滑紧支窗的采样乘任意正常数，$D/R$ 在 $\{f>0\}$ 对应的固定紧区内。$w$ 可以是任意弱外端，在有限周期图上甚至允许依赖周期。用[单弱端 (4)](../twoplane/weak.md#第二端放到固定倍数的大胞)覆盖内区，右侧的 $h(D)$ 乘窗的振幅由 $V(w,f)$ 控制。
* 两端均取同一个窗 $f$，$\langle X_f^2\rangle=1$，$\|f\|_\infty\lesssim(R^3\sqrt{g_R})^{-1}$，支在固定倍数盒中。此时 $D$ 任意，用大盒指示支配两端，再用[单弱端 (1)](../twoplane/weak.md)和[普通盒和](../twoplane/regular.md#结论)。两端由这种窗支配且自身的 $V$ 有正下界时也一样。

引用要求 $\rho'>3/2$ 的盒估计时取 $\max(\rho,3/2)<\rho'<3$，则相应包络在 $R$ 仍至多 $C b_R$，在固定倍数半径也有同一上界。

证明 (1)。由[单点时间律](../reconnect/pin.md#真实时间在钉点的分配)，$\mathbb E I_i=(\kappa+1)\mathbb E T_i$。方括号是单点中心化函数，按[两点消去 (1)](contact.md#有限图结论)，左侧至多
$$
          C m_R^{-2}\sum_{i\in D}\mathbb E I_i\sum_{j\in D}K_{ij}.
$$
用轴值支配、$b_l\lesssim g_l\lesssim l^{-1}$ 和纪录条件，按二进距离 $l$ 分壳含对角，
$$
       \sum_{j\in D}K_{ij}
          \lesssim\sum_{l\le C'R} l^3 b_l^2
          \lesssim m_R\sum_{l\le C'R}(l/R)^{3-\rho}l^{-1}
          \lesssim_c m_R R^{-c} .
$$
其中大于 $R$ 的固定倍数用轴向不增，$l=1$ 可调固定常数。轴值估计见[分离多点](../twoplane/envelope.md#分离多点)，二荷与普通的比较也可用[钉点 (2)](../reconnect/pin.md#钉点后的同号源)。得到 (1)。单桥此项及高阶推广也允许 $N=2$。

## 两条普通桥

现在 $1<\rho<3/2$。用上述第二类窗，取两条同窗桥，在两种抽样下分别记积分为 $\int dP$。

* 独立时为两份概率测度之积，$\nu$ 为两份 $\operatorname{Beta}(1,\kappa)$ 之积，$c_\nu=(\kappa+1)^2$。
* 同图时用指定配对的 $\Pi_2$，$\nu=D_2$ 即余量参数为 $\kappa$ 的 $\operatorname{Dirichlet}(1,1,\kappa)$，$c_\nu=(\kappa+2)(\kappa+3)$。按[同图 (3)](../symmetric/shared.md#共同预算下的高阶上界)，质量在 $[1/3,1]$，也可另归一成概率。

写 $J_i=I_i^1 I_i^2$，$S_i=T_i^1 T_i^2$，$h_i$ 为任意模至多一的二元 Borel 函数，$\bar h_i=\nu(h_i)$。存在 $\epsilon>0$ 使
$$
  \boxed{\quad
      \int\left|\frac1{Y_R}\sum_{i\in D}
                    [J_i h_i(T_i^1,T_i^2)-c_\nu\bar h_i S_i]\right|^2
                                                dP\lesssim R^{-\epsilon}.
       \quad}                                                        \tag{2}
$$
不需空带。两种取样都允许各根外腿改成由 $C f$ 支配的窗，使用未归一质量。确实误差的平方是同一个非负函数，外端积分逐项支配。若对这两条桥以外还要保留固定条其他桥，可在读完这两条后用[余图磁矩支配](../symmetric/compact.md#同一张图上的任意固定条桥)，要求满足该处的共同端窗条件。 该支配的密度有全部固定阶矩。用括号的确定上界 $C/b_R^2\lesssim R^{2\rho}$，先把二阶幂节省插值到略大于二的一阶，再对密度用 Hölder，幂指数可相应缩小。

证明。方括号记作 $Z_i$，满足 $\nu(Z_i)=0$，因为 $\nu(t_1t_2)=1/c_\nu$。写 $b=b_R,\ g=g_R,\ n=R^3$。由[一访盒上界 (2)](../twoplane/average.md#结论)和[普通增长](../twoplane/regular.md#结论)，同窗单桥逐点 $\mathbb E I_i\lesssim b$，$G_{if}\lesssim\sqrt g$。用[钉点 (1)](../reconnect/pin.md)及[两点消去 (1)、(2)](contact.md#有限图结论)，同图时
$$
       \left|\int Z_i\overline{Z_j}\,dP\right|
                         \lesssim \min\{ b^2 K_{ij},\ g^2 G_{ij}^4\}.    \tag{3}
$$
独立时也可用这两项估计平方和。把 $Z_i$ 在第一坐标取 Beta 平均，记所得为 $A_i(t_2)$。分成
$$
         Z_i(t_1,t_2)-\mathbf1_{\{t_1>0\}}A_i(t_2),
                  \qquad \mathbf1_{\{t_1>0\}}A_i(t_2).
$$
前者在每个固定的第二坐标下对第一坐标中心化，后者在每个固定的第一坐标下对第二坐标中心化。对两项的和分别估二阶矩。固定另一条桥，中心化的桥按单桥两点消去付 $\min(b K_{ij},g G_{ij}^3)$，另一条须同时访问 $i,j$，付 $\min(b,g G_{ij})$，用该文 (2) 的未中心化版本。相乘得 (3) 的右侧。

对 $|i-j|_\infty\le\delta R$，$1/R\le\delta\le1$，用第一项及 $2\rho<3$，总费用
$$
                \lesssim n b^2 Y_R\,\delta^{3-2\rho}.
$$
对其余点用第二项及红外上界 $g\lesssim R^{-1},G_{ij}\lesssim(\delta R)^{-1}$，总费用至多 $C n^2 R^{-6}\delta^{-4}$，除以 $Y_R^2$ 后至多 $C R^{-6+4\rho}\delta^{-4}$，因为 $b\gtrsim R^{-\rho}$。取 $\delta=R^{-\eta}$，$0<4\eta<6-4\rho$，即得 (2)。

## 高阶范数与热力学极限

若 $\sum_D S_i/Y_R$ 的每个固定阶矩有界，(2) 括号在每个固定有限阶范数有正幂衰减。这包括

* $b_R\gtrsim g_R$ 时的两种取样，用[独立](../symmetric/exponential.md)和[同图](../symmetric/shared.md)的平方根指数矩。所需普通向内上界见[普通增长的可积范围](../discovery/tilt/leg.md#普通点的高阶预测和差分)。
* 空带下 $1<\rho<6/5$ 的独立相遇，用[按簇求和](../symmetric/tree.md)。

统一说明 (1)、(2) 的高阶断言。在带实色外端的有限周期图上，给定外端位置、各实分量绝对值及每边每色的副本奇偶，各边色重数为参数一致有界的独立 Poisson 变量条件于自身奇偶，见[实标签移动](../twoplane/current.md#移动单个实标签)。这里先对所有外端配对求和。单桥只有一种配对，同窗双桥指定配对的概率为 $1/3$。故各点接合总数有一致指数矩。在 $D$ 上以任意 $1-O(R^{-A})$ 的概率，最大数至多 $C_A\log(2R)$。独立双桥分别取此事件。

给定全配对图，每个到访的实际时间的条件均值至少为 $c/\log(2R)$，两个均到访的时间乘积条件均值至少为 $c/\log^2(2R)$，由局部 Dirichlet 参数直接可见。这里仅在上述次数良好事件使用。条件 Jensen 给出 $\sum I_i/m_R$ 或 $\sum J_i/Y_R$ 的各固定有限阶范数至多多付对数一次或两次，坏事件只用 $|D|\lesssim R^3$ 并选 $A$。再用 (1)、(2) 的二阶幂节省插值即可。也可仅要求对应时间和的各阶范数至多是对数的固定次幂，次数可依赖阶数。

以上各式先在有限图作估计，再以固定 $R$ 取热力学上极限。固定位置集上可同时保留访问指示和时间。单点混合律在 $(0,\delta)$ 中的质量为 $O_{N,r}(\delta)$，故正访问不会在极限变成零时间。先对每个访问型用连续函数传递估计，再依固定单点的 Beta 或 Dirichlet 律作有界函数的 $L^2$ 逼近，即得任意 Borel 版本。无需给无限步列的端点事件另作连续性假设。
