# 标量格条件与长波协方差的秩

在三维平移不变态上设 $r_i\in[0,1]$，用 $\bar r_i=r_i-\mathbb E r_i$。下文只用以下三个输入。

* 在任何有限多个位置乘严格正的连续单点权后，$r$ 仍正关联。特别地，有限图上满足 FKG 格条件的局部极限有这个性质。
* 有常数 $C$，对所有实有限支撑权 $b$，
$$
 \mathbb E e^{\sum b_i\bar r_i}\le
 \exp\left(\tfrac C2 \langle b,L^{-1}b\rangle\right).
 \tag{1}
$$
  $L$ 为正格点 Laplace 算子。这里要求任意符号的 $b$，不能只用同号估计。
* 对有界 Lipschitz 函数 $f$，写
$$
 Z_R^f(v)=R^{-5/2}\sum_i v(i/R)(f(r_i)-\mathbb E f(r_i)).
$$
  对所考察的 $f$ 和 $\iota(r)=r$，这些场联合趋向中心高斯场，二阶矩收敛，协方差为 $A_{fg}\langle v,(-\Delta)^{-1}w\rangle$。测试可取有界长方体的指示函数，若已有光滑测试收敛和格林核方差界，由逼近即得。只要使用多项式时，要求也限于多项式。

**结论。** 矩阵 $A$ 的秩至多一。若 $A_{\iota\iota}=0$ 则全部为零。否则每个 $f$ 的场在二阶矩意义下等于 $A_{f\iota}/A_{\iota\iota}$ 倍的 $\iota$ 场加趋零误差。证明中只对 $\iota$ 使用次高斯支配。

## 带噪观测

取 $D=[0,1)^3$，$R=2^n$，$D_R=RD\cap\mathbb Z^3$，下文省略测试 $\mathbf1_D$。若 $A_{\iota\iota}>0$，令
$$
 d=f-\frac{A_{f\iota}}{A_{\iota\iota}}\iota,\qquad
 B_R=Z_R^d .
$$
若 $A_{\iota\iota}=0$，直接令 $d=f$。给定 $t>0$，取独立标准正态 $Z_i$，观测
$$
 X_i=R^{-1}\bar r_i,\qquad Y_i=t X_i+Z_i,\qquad i\in D_R .
$$
固定观测后，似然是严格正的单点因子之积。令 $M\ge\operatorname{Lip}(d)$，对 $M\iota+d$、$M\iota-d$ 的和式用后验正关联，得到
$$
 \mathbb E\operatorname{Var}(B_R\mid Y)
 \le M^2\mathbb E\operatorname{Var}(Z_R^\iota\mid Y)
 \le M^2/t^2.                                                         \tag{2}
$$
最后一步用 $R^{-3/2}\sum_{i\in D_R}Y_i/t$ 作估计。若 $A_{\iota\iota}=0$，无观测时同一正关联已得结论。

下文证明，固定任意有限 $t$，
$$
 \lim_{R\to\infty}\|\mathbb E(B_R\mid Y)\|_2=0.                          \tag{3}
$$
由 (2) 先令 $R\to\infty$，再送 $t\to\infty$，得到 $A_{dd}=0$。虽然任意固定个数的宏观观测由联合高斯极限可直接处理，(3) 还需排除用全部微观观测恢复 $B_R$ 的可能。

## 高频观测的消去

在 $\mathbb R^{D_R}$ 上，$X$ 的次高斯协方差上界为
$$
 K_R(i,j)=C R^{-2}L^{-1}(i,j) .
$$
令 $P_l$ 是到边长 $2^{-l}R$ 的各二进小立方体内常向量空间的正交投影，$Q_l=I-P_l$，取 $0\le l\le n$。有
$$
 \sup_R \|K_R\|_{\rm HS}<\infty,\qquad
 \lim_{l\to\infty}\limsup_{R\to\infty}\|Q_l K_R Q_l\|_{\rm HS}=0.      \tag{4}
$$
把第 $i$ 个单位向量等距映到 $D$ 中相应网格小格上的 $R^{3/2}$ 倍指示函数。积分核为 $C R L^{-1}(i,j)$，按格林核渐近式几乎处处趋向 $C/(4\pi|x-y|)$，由 $C'|x-y|^{-1}$ 支配。这个上界在 $D^2$ 平方可积。再用二进条件期望的强收敛即得 (4)。这里也可不用格林核渐近式。直接按随机游走表示或 Fourier 积分求近对角 $L^2$ 界和远处的一阶差分即可。

对独立副本 $X'$ 和任一正交投影 $P$，记 $K=P K_R P$。给定 $X$ 用 (1)，再用独立高斯变量把二次式线性化，得
$$
 \mathbb E\exp(s\langle PX,PX'\rangle)
 \le\det(I-s^2 K^2)^{-1/2}
 \qquad (|s|\|K\|_{\rm op}<1).
 \tag{5}
$$
并且 $\mathbb E\langle PX,PX'\rangle^2\le\operatorname{tr} K^2$。由 (4) 选定 $l_0$ 使大 $R$ 上 $4t^2\|Q_{l_0} K_R Q_{l_0}\|_{\rm op}<1/2$。因此对 $Q_{l_0}$ 的任意子投影，(5) 都给 $s=\pm4t^2$ 的统一上界。特别地对 $V_l=\langle Q_l X,Q_lX'\rangle$，
$$
 \lim_{l\to\infty}\limsup_{R\to\infty}
 \mathbb E|e^{t^2 V_l}-1|^2=0,                                         \tag{6}
$$
因为 $V_l$ 在此极限中依二阶矩趋零，指数的四阶矩有界。

给定常数 $B$，在计算中先把 $B_R$ 换成
$$
 U_R=\max(-B,\min(B,B_R))\mathbf1_{\{\|P_{l_0}X\|\le B\}} .
$$
二阶矩收敛使 $B_R^2$ 一致可积，$P_{l_0}X$ 的固定个数坐标由 (1) 一致紧，故这一步的 $L^1$ 误差随 $B\to\infty$ 一致消失。以下 $Y^{(l)}=tP_l X+Z$，$l\ge l_0$。以标准高斯律为参考，$Y$ 给定信号时的密度为 $\mathcal L_X(y)=\exp(tX\cdot y-t^2|X|^2/2)$。对任意 $|g|\le1$，
$$
 \begin{aligned}
 |\mathbb E U_R(g(Y)-g(Y^{(l)}))|^2
 &\le \left\|\mathbb E_X[U_R(\mathcal L_X-\mathcal L_{P_l X})]\right\|_{L^2(d\gamma)}^2\\
 &=\mathbb E\left[U_R U_R'
       e^{t^2\langle P_l X,P_l X'\rangle}(e^{t^2V_l}-1)\right].
 \end{aligned}                                                       \tag{7}
$$
$\mathbb E_X$ 表示对整个信号样本取平均。第二行只用 $\int\mathcal L_x\mathcal L_{x'}d\gamma=e^{t^2 x\cdot x'}$。在 $U_R U_R'\ne0$ 时，$P_{l_0}$ 部分的指数至多为 $e^{t^2 B^2}$，其余投影 $P_l-P_{l_0}$ 的指数由 (5) 有统一二阶矩。用 Cauchy–Schwarz 及 (6)，(7) 在先 $R$ 后 $l$ 的上极限中为零，且一致于 $g$。这一固定低频截断使 $t$ 可以任意大。

## 剩余的有限维观测

固定 $l$ 后，$Y^{(l)}$ 的 $Q_l$ 部分是独立噪声。以各小立方体的归一指示为基，$P_lX$ 的每个坐标就是相应的 $Z_R^\iota$ 乘 $2^{3l/2}$。故 $(B_R,P_lX)$ 趋向联合高斯，且首变量与后面的向量独立，首变量均值为零。于是
$$
 \sup_{|g|\le1}|\mathbb E B_R g(Y^{(l)})|\to0 .
$$
确实，先把独立噪声积分，所得关于 $P_lX$ 的函数一致有界且 Lipschitz 常数至多 $Ct$。紧集上用有限网，再由二阶矩界去掉外部即可。结合 (7) 和两边从 $B_R$ 换成 $U_R$ 的误差，(3) 的 $L^1$ 版本成立。由 $B_R^2$ 一致可积及条件 Jensen，升级为 $L^2$。这完成秩结论。

## 适用范围

对 $N=3,4$，取维数分解 $1+2$ 或 $2+2$，$r_i=|P s_i|^2$ 为第一块投影长度平方。允许有限铁磁图上的外场均沿同一方向且强度非负。给定 $r$，两方向系统均为零场或同向非负场的 Ising、XY，各自的耦合为原耦合乘端点半径之积。两方向配分函数的乘积关于 $r$ 满足 [FKG 格条件](../../os/vector/cluster.md#振幅单调差与正链权)，外场视作到一个固定轴鬼点的耦合即可。弱极限故保留带任意有限组正单点权的正关联。对于这类极限中平移遍历的 Gibbs 态，(1) 和单点多项式的联合高斯极限使用[单点多项式红外估计](../polynomial.md)。不能仅凭通常自旋的红外上界略去 (1) 对 $r$ 本身的要求。

若把 $f(r_i)$ 换成固定有限窗内振幅的 Lipschitz 函数 $U_i$，后验 (2) 依然适用，只需把 $M\sum_{D_R}r_i$ 换成对略扩大的盒求和，$M$ 取各变量 Lipschitz 常数之和。观测噪声的估计改动为 $1+o(1)$。在 $Z_R^U$ 与 $Z_R^\iota$ 已知相应联合高斯极限和二阶矩收敛时，后面的论证不变。
