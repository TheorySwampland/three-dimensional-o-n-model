# 任意实化学势下的完整第二能级

任取有限连通自由横截面 $B$，正时间耦合，原格点步长。记 $X=\sum_{x\in B}\cos\theta_x$，$Y=\sum_{x\in B}\sin\theta_x$，$Q_{\rm rot}$ 为整体旋转荷，$K$ 为两层各计半层内权的零场核。给定 $h>0$ 和任意 $v\in\mathbb R$，令
$$
 A=e^{hX/2}e^{vQ_{\rm rot}}K e^{hX/2}.
$$
在 Fourier 基上 $A$ 实对称、矩阵元严格正，它是无核的正紧算子，见[两个传递位置](growth.md)。记首值及次大值为 $\lambda>\lambda'>0$，首向量 $\psi$ 归一且 Fourier 坐标严格正，次大值的正交投影为 $P'$。

对任意逐点严格正的权 $f$，令 $Y_f=\sum_x f_x\sin\theta_x$。则
$$
 \boxed{\quad P'Y_f\psi\ne0,\qquad m_N(v,h)=\log(\lambda/\lambda').\quad} \tag{1}
$$
$m_N$ 为[净荷涨落定理](growth.md)中的可见能隙。因而其积分判据直接适用于完整第二能级。不要求次大值单重。

## 一单位增荷的子式

点 $x$ 也表示整数单位向量，写 $e_a(\omega)=e^{\mathrm i(a,\omega)}$，$C_n(a,b)=\langle e_b,A^n e_a\rangle$。对任意整数配置 $a,b\in\mathbb Z^B$、任意点 $x,y\in B$、$n\ge1$，
$$
 C_n(a+x,b+y) C_n(a,b)
   - C_n(a+x,b) C_n(a,b+y)\ge0 .                                      \tag{2}
$$
不要求两端总荷相同。把 $A^n$ 写成时间 $0,\ldots,n$ 的角积分，两端层内耦合与场都取半强度。时间边 Fourier 权按每根箭头的方向乘 $e^{\pm v}$。场箭头接到无守恒要求的外端。

如[同荷四端切换](gap.md)，合并两份流，对每个副本保留原方向和反转蓝色后的差方向。这两方向唯一确定颜色及物理箭头。固定重数和原方向，编号后的权与差方向无关，尤其偏移也只读原方向。(2) 两项的原方向散度相同。差方向在左端都带 $+x$，在右端第一项带 $-y$，第二项带 $+y$。为这两点各补一条外腿使差方向平衡，在格点均匀配对入出口，场箭头外端不配对。配对分母只依赖补腿后的半度。

第二项中两外腿同号，所以右腿必通向一个场箭头的外端。将这条开迹连同右腿的差方向反转，保持无向配对，保权双射到第一项中右腿通向场箭头的部分。第一项余下的两外腿直接互通，故 (2) 成立。

## 非负内积

取 $r=\lambda'/\lambda$。记
$$
 u_{a,x}=P'\big(\psi(a)e_{a+x}-\psi(a+x)e_a\big),\qquad
 \psi(a)=\langle e_a,\psi\rangle .
$$
把 $A^n/\lambda^n=|\psi\rangle\langle\psi|+r^nP'+o(r^n)$ 代入 (2)。除以 $\lambda^{2n}r^n$ 取极限得到
$$
 \langle u_{b,y},u_{a,x}\rangle\ge0                                      \tag{3}
$$
对所有指标对成立。至少一个 $u_{a,x}$ 非零，否则任何次本征向量与 $\psi$ 的逐坐标比值在配置格上为常数，由正交性只能为零。取一个非零的 $u_{b,y}$ 作次本征向量，(3) 即说其与 $\psi$ 的比值每次增加一个单位时都不减。

以配置立方盒穷竭 $\mathbb Z^B$ 求和。在 Hilbert 空间范数下有
$$
 \sum_{a,x} f_x u_{a,x}
   =P'\sum_x f_x(e^{\mathrm i\theta_x}-e^{-\mathrm i\theta_x})\psi
   =2\mathrm i P'Y_f\psi.
$$
确实每个 $x$ 的两项分别是 $\ell^2$ 向量的移位，故各自收敛。(3) 保证有限和的平方范数只增不减，且包含非零项后就严格为正。取极限得到第一式。又 $Y$ 在此基中为纯虚反对称矩阵，首向量实，故 $\langle\psi,Y\psi\rangle=0$。由[割面与层的矩阵元关系 (5)](growth.md)，总荷可见的非首谱与 $Y$ 的相同，取 $f=1$ 即得 (1)。

此证明在 $h=0$ 不能跨不同荷使用严格正的首向量。零场下应改用[同荷扇区结论](gap.md)。本页没有用临界性，亦未给出第二能级对 $v$ 的一致下界。
