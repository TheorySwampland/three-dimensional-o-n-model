# 正场刚度与零场增压的联合比较

三维最近邻铁磁 XY 取 $0<\beta<\infty$。令 $P(h)$ 为施加沿第一轴均匀实场 $h$ 后的单位体积压强增量，$M(h)=P'(h)$（$h>0$）。沿用[正场传递压强](../lee/stiffness.md)的 $D_\beta(\mu,h)$，即在实场 $h$ 下再加时间方向的均匀化学势 $\mu$ 的增量。令
$$
 \mathcal P(\mu,h)=P(h)+D_\beta(\mu,h),\qquad
 \mathcal P(\mu,0)=g_\beta(\mu),\qquad
 \rho(h)=\frac{h^2}{2}\sum_x x_1^2\langle Y_0Y_x\rangle_h .
$$
取 $h>0$ 时有 $D_\beta(\mu,h)=\rho(h)\mu^2/2+o_h(\mu^2)$。以下不要求此渐近式对 $h$ 一致。

## 联合凸性

**命题。** $\mathcal P$ 关于 $(\mu,h)$ 联合凸。对任意 $0<t<1$，均有
$$
 \boxed{\quad
 \frac{\mu^2}{2}\rho(h)
 \le D_\beta(\mu,h)
 \le t g_\beta(\mu/t)+(1-t)P(h/(1-t))-P(h).
 \quad}
\tag{1}
$$

**证明。** 固定横截面 $B$。以 $K$ 表示无场无偏移的时间传递算子，$Q$ 是整层旋转的电荷算子，$X$ 是整层第一分量的和，作为乘算子。$K$ 正，与 $Q$ 的谱投影交换。带均匀化学势的时间传递为 $K_\mu=K e^{\mu Q}$，见[电荷压强](../lee/potential.md)。加场后主本征值恰是
$$
 \|K_\mu^{1/2}e^{hX/2}\|^2 .
$$
这里不要求 $X$ 与 $Q$ 交换。取两对实参数 $(\mu_i,h_i)$，在复带 $0\le\Re z\le1$ 中作仿射插值。考虑
$$
 A(z)=K^{1/2}e^{\mu(z)Q/2} e^{h(z)X/2}.
$$
在两边界上，化学势的虚部给最左的幺正因子，场的虚部给最右的幺正因子。故边界范数即对应实参数的范数。$Q$ 可先截断到 $|Q|\le m$，将投影放在最左，每个边界范数只会减小。对单位向量的矩阵元用三线定理，再令 $m\to\infty$，用 $K_\mu$ 的有界性，得到 $\log\|A\|$ 的凸性。除以截面积，取热力学极限并减去原点的常数，凸性仍成立。对两个端点 $(\mu/t,0),(0,h/(1-t))$ 使用即得上界。

下界使用[整数电流的二次下界](cumulant.md)。有限时间周期图上的纵场可接在共同标签上，所以对固定 $h$，$D_\beta(2\mu,h)\ge4D_\beta(\mu,h)$ 在取极限前后均成立。反复对半并使用固定 $h>0$ 的小 $\mu$ 展开，给出 (1)。这一步没有将有限体积的二阶导数与极限换序。证毕。

## 两个极限交换

由场单调性 $\rho_*=\lim_{h\downarrow0}\rho(h)$ 存在。则
$$
 \boxed{\displaystyle
 \lim_{\mu\to0}\frac{2g_\beta(\mu)}{\mu^2}=\rho_* .}
\tag{2}
$$
事实上，固定 $h>0$ 时 $g_\beta(\mu)\le D_\beta(\mu,h)$，所以左边的上极限至多 $\rho(h)$。反向对 (1) 左侧先令 $h\downarrow0$，因为 $0\le D_\beta(\mu,h)-g_\beta(\mu)\le h$，得到 $2g_\beta(\mu)\ge\rho_*\mu^2$。两向合用即得。此式不预设零场有热力学极限的二阶导数。特别地，右侧为正是否能推出三维磁化不为零仍需单独证明。

## 从三次增压到相关体积

取 $t=1/2$ 得
$$
 \rho(h)\mu^2\le g_\beta(2\mu)+P(2h)-2P(h).
\tag{3}
$$
若 $g_\beta(\mu)\le C|\mu|^3$ 在零附近成立，则 $\rho_*=0$，且
$$
 \boxed{\displaystyle
 \rho(h)^3\le C'\,[P(2h)-2P(h)]\lesssim h M(h)\qquad(h\downarrow0).
 }
\tag{4}
$$
确实，若 $\rho(h)>0$，在 (3) 取 $\mu=\rho(h)/(16C)$，第一项至多抵消左端的一半。其余情形显然。后一个估计用凸性及 $M(2h)\le2M(h)$。即使不知道 $\rho(h)\to0$，也可在 (3) 取任意小的 $\mu$ 先得到该极限。

因此由[同号双盖](../embedding/cover.md)和[立方零绕数质量](../ising-ii/winding.md)中的任一等价条件，都推出
$$
 Q(h)= h M(h)
 \left(\frac{\sum_x x_1^2\langle Y_0Y_x\rangle_h}
 {2\sum_x\langle Y_0Y_x\rangle_h}\right)^{3/2}\le C''.
$$
这里用正场 Ward 恒等式 $\sum_x\langle Y_0Y_x\rangle_h=M(h)/h$。反向若 $Q(h)$ 无界，则 (3) 迫使 $g_\beta(\mu)/|\mu|^3$ 无界，且能定位在 $\mu$ 为小常数乘 $\rho(h)$ 的尺度上（$\rho_*>0$ 时直接用 (2)）。[正场二阶矩判据](../lee/volume.md)说明 $Q$ 有界已可排除非接触的高斯候选。尚未证明从 $Q$ 有界推出三次压强。

更一般地，若零场有 $g_\beta(\mu)=O(|\mu|^{2+\delta})$，$\delta>0$，则以同一论证取 $\mu=c\,\rho(h)^{1/\delta}$，得 $\rho(h)^{1+2/\delta}\lesssim P(2h)-2P(h)$。整个比较没有使用横向轴质量和二阶矩长度互为倒数。
