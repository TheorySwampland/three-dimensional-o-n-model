# 相反温度扰动与局部双层增压

本页证明一个有限图不等式。真空能量差的全部偶矩受双副本的同点重叠控制。于是可直接用局部重叠的压强，估计改变若干边时带电荷能量的增量。这里允许耦合同时上调或下调，不预设柱体横截面积的上界。

## 逐阶估计

设 $z,w$ 为两份独立的零场铁磁 XY 自旋，取实对称矩阵 $H$，$H_{ii}=0$，令 $d_i=\sum_j |H_{ij}|$。对于任意 $m\ge1$，
$$
 \boxed{\displaystyle
 \mathbb E(z^*Hz-w^*Hw)^{2m}
 \le \mathbb E\big(2\Re(z^* |H| w)\big)^{2m}
 \le \mathbb E\left(2\sum_i d_i\Re(\bar z_i w_i)\right)^{2m}.}
 \tag{1}
$$
第一式中的 $|H|$ 是逐项绝对值。允许 $H$ 带对角，因为在第一项相减时对角恒为零，可在计算 $d_i$ 前删去。

证明取 $X=(z+w)/\sqrt2$、$Y=i(z-w)/\sqrt2$，有
$z^*Hz-w^*Hw=2\Im(X^*HY)$。$X,Y,\bar X,\bar Y$ 的任意单项式期望非负，因为双副本能量在新变量中仍为同色非负耦合，单点先验可写为 $X=a e^{i\alpha}$、$Y=b\sigma e^{i\alpha}$，$a,b\ge0$，公共相角和公平符号独立，详见[条件展开](leaf.md)。因此对 $2m$ 次方展开逐项取绝对值，至多为 $2\Re(X^* |H|Y)$ 的同阶矩。后者恰是 $2\Im(z^*|H|w)$ 的同阶矩，整体旋转 $w$ 得第一式。

写 $D=\operatorname{diag}(d)$。由 $2|u_i u_j|\le u_i^2+u_j^2$，有 $-D\preceq |H|\preceq D$，因而 $D^{-1/2}|H|D^{-1/2}$ 在非零支撑上为自伴收缩。其任意张量幂仍为自伴收缩。把自旋看成二维实向量，相应矩阵再张量二维恒等，由副本独立，双线性式的 $2m$ 阶矩是矩张量在相应矩阵 $2m$ 次张量幂上的二次型。这就证明第二式。

## 真空压强

设有限图边权为 $J_e>0$，用实数 $\tau_e$ 改成 $J_e^\pm=J_e e^{\pm\tau_e}$。写 $Z(J)$ 为真空配分函数，$d_i'=\sum_{e\ni i} J_e |\sinh \tau_e|$。由 (1)，
$$
 \boxed{\displaystyle
 \log\frac{Z(J^+)Z(J^-)}{Z(J)^2}
 \le 2\sum_e J_e(\cosh\tau_e-1)
 +\log\mathbb E_{J,J}\exp\left(\sum_i d_i'\Re(\bar z_i w_i)\right).}
 \tag{2}
$$
事实上两份副本能量的增量分成系数 $J_e(\cosh\tau_e-1)$ 的和与系数 $J_e\sinh\tau_e$ 的差。前者逐项用点积至多一，后者在 (1) 取 $H_{ij}=J_{ij}\sinh\tau_{ij}/2$，再展开指数，奇阶项为零。若改成加性扰动 $J_e\pm t_e$，则真空压强的类似上界可省去第一项，并把 $d_i'$ 换成 $\sum_{e\ni i}|t_e|$。

例如令 $G_{ij}=\mathbb E_J z_i\bar z_j$，$K=\tfrac12\sqrt{D'}G\sqrt{D'}$，$D'=\operatorname{diag}d'$。若 $\|K\|_{\rm op}<1$，(2) 的最后一项由[双层高斯比较](../loop/overlap.md)至多
$$
 -\log\det(I-K^2)\le\frac{\operatorname{tr}K^2}{1-\|K\|_{\rm op}^2}.
$$
只需扰动边端点上的二点矩阵。这个条件对大窗口的固定强度未必成立。

## 电荷能量的用途

取有限图上的整数中性荷 $r$，$Z_r$ 为相应 Fourier 插入，$E_r(J)=-\log(Z_r(J)/Z(J))$，只考虑 $Z_r(J)>0$。则
$$
 E_r(J^+)+E_r(J^-)
 \le 2E_r(J)+\log\frac{Z(J^+)Z(J^-)}{Z(J)^2}.                          \tag{3}
$$
证明只需对 $Z_r$ 的非负有向边次数展开使用 Cauchy–Schwarz，得 $Z_r(J)^2\le Z_r(J^+)Z_r(J^-)$。各 $E_r$ 均非负，故 (2) 与 (3) 联用可只保留下调的一边。对于[柱体](../large-charge/proof.md)上按时间重复的扰动，取两个端点的相反 $p$ 荷，除以柱长再取极限即可得相同的传递能量界，此时右侧真空项用相同长度的上极限。这一论证不需要先固定一个最大电荷，也不需要两种扰动的强度仍在原临界温度以下。

## 对非负增边的另一种读取

在同一点积矩阵 $G$ 下，对任意实对称 $H$ 记 $Q=z^*Hz$、$H_0$ 为去对角矩阵。由独立性与 $m=1$ 的 (1)，
$$
 \operatorname{Var} Q\le
 \operatorname{tr}(|H_0|G|H_0|G).
$$
若 $H_0$ 逐项同号，这与四点符号给出的估计一致。若矩阵是[高通测试](../dimer-hit/highpass.md)，删对角后失去低频抵消，故此处不能直接用于排除高斯性。
