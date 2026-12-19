# 正场纵向响应与横向平方泡图

本页给出条件性的非高斯判据。它要求对[两层配对终点](../../lee/partner.md)的 Cauchy 不等式作**求和后**的部分反向控制。先写所需命题的精确量词，再给出它与有限图独立小场扰动的关系。尚未证明该命题。

## 正场假设

固定三维铁磁 XY 模型的磁化阈值，齐次正场 $h$ 的纵向磁化为 $M(h)$，横向核为 $K_h(x)$，纵向中心化核为 $C_h(x)$。有 $M(0+)=0$，且
$$
 \chi_L=M'(h)=\sum_x C_h(x),\qquad
 \chi_T=M(h)/h=\sum_x K_h(x).
$$
这些事实分别用[临界连续性](../../continuity/current.md)与[正场的求和公式](../../lee/partner.md#全空间读数)。本页考虑下列假设，常数 $A$ 与 $0<h\le1$ 无关，
$$
 M(h)^2\chi_L(h)\le A\sum_x K_h(x)^2 .                            \tag{1}
$$
不要求各个位移有同一方向的比较。

记零场自由点积核为 $G$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，并设
$$
 X_R=\sum_{Q_R}G,\qquad B_R=\sum_{Q_R}G^2,\qquad
 b_R=\frac{R^3B_R}{X_R^2},\qquad h_R=\frac1{\sqrt{R^3 X_R}}.
$$
由 Cauchy，$b_R\gtrsim1$。令 $F_R=\sum_{x\in Q_R}X_x$，$X_x$ 是自旋第一分量。若 (1) 成立，则
$$
 \boxed{\qquad
 \frac{-\kappa_4(F_R)}{\langle F_R^2\rangle_0^2}
 \gtrsim_A \frac1{b_R}.
 \qquad}                                                         \tag{2}
$$
特别地，在 $X_R$ 与 $R^2$ 双边可比的情形，(2) 排除高斯自由场。对任意有 $b_R$ 一致有界的半径序列也有同一结论，四阶缺口可传给包住方块的固定非负光滑测试，条件是采用相应的方差归一，见末段。

## 从响应到四阶缺口

由正场单调性 $K_h\le G/2$ 及[滑动红外上界](../../infrared/sharpness/extension.md)，在 $|x|_\infty=s\ge R$ 时 $G(x)\lesssim X_R/(R^2s)$。故对实 $L\ge R$，
$$
 \sum_x K_h(x)^2\lesssim
 B_R+\frac{X_R^2 L}{R^4}
      +\frac{X_R}{R^2 L}\frac{M(h)}h .
$$
选 $L=R\max\{1,\sqrt{M(h)/(h X_R)}\}$。利用 $b_R\gtrsim1$ 得
$$
 \sum_x K_h(x)^2\lesssim
 B_R+\frac{X_R^{3/2}}{R^3}\sqrt{\frac{M(h)}h}.
$$
在 (1) 中从零积分到 $h$，用 $M(0+)=0$ 及单调性，
$$
 M(h)^3\lesssim_A h B_R+\frac{X_R^{3/2}}{R^3}\sqrt{h M(h)} .
$$
令 $h=t h_R\le1$、$y=M(h)/(h_R X_R)$，整理为
$$
 y^3\lesssim_A b_R t+\sqrt{ty},
 \qquad
 y\lesssim_A (b_R t)^{1/3}+t^{1/5}.                              \tag{3}
$$
平方根截断使积分在 $h=0$ 没有对数损失。

对 $V=\langle F_R^2\rangle_0\asymp R^3X_R$，$D=-\kappa_4(F_R)$，由[单方向 Lee–Yang 界](../../os/vector/twist.md#两源四阶界)及局域场小于齐次场，
$$
 h^2 V/2-h^4D/24
 \le \log\langle e^{h F_R}\rangle_0
 \le h |Q_R| M(h)\lesssim t y .
$$
取 $t=C_A\sqrt{b_R}$ 且 $C_A$ 足够大，则由 (3) 末项至多 $h^2V/4$。此时 $t h_R=C_A\sqrt{B_R}/X_R^{3/2}\le C_A/X_R$，故 $X_R$ 足够大即合法。得到 $D/V^2\gtrsim_A 1/b_R$。有限个其余半径可由重复格点的严格四阶缺口及逐项非负性吸收进常数。若 $X_R$ 一直有界，直接将各点单点缺口相加，同样得到 (2)。

将 $F_R$ 换成大于方块指标、支撑于固定倍方块的非负光滑测试，四点缺口不减，方差至多增大一个只依赖测试的倍数，由正四点缺口的逐元界及 $X_R$ 的粗倍增得到。沿 $b_R$ 有界的半径，方差归一分离二点也不会全消失。事实上 $X_{\epsilon R}\lesssim \epsilon^{3/2}\sqrt{b_R}X_R$ 对固定 $\epsilon>0$ 和充分大 $R$ 成立。取 $\epsilon$ 足够小就保留了一定比例的外壳质量。

## 有限图的扰动表述

考虑任意有限图、纵场 $h_i\ge0$，令 $\mathbf m_i(H)$ 表示一般二维场 $H=(H_i)_{i\in V}$ 的二维自旋期望，$H_i^0=h_i e_1$。取每点独立标准二维高斯 $\eta_i$，有精确恒等式
$$
 \left.\frac{d}{ds}\right|_{s=0+}
 \mathbb E_\eta\sum_i|\mathbf m_i(H^0+\sqrt{s}\eta)|^2
 =
 \sum_{ij}(K_{ij}^2+C_{ij}^2)-2\sum_{ij}m_i m_j C_{ij}.           \tag{4}
$$
这里 $m_i=\langle X_i\rangle_{H^0}$。证明写 $P=\log Z$，全体实场坐标上的 $\nabla P=\mathbf m$。单位长度给出
$\Delta P=|V|-|\nabla P|^2$。对 $|\nabla P|^2$ 取半个 Laplace 算子便是
$\|\nabla^2P\|_{\rm HS}^2-2(\nabla P)^{\mathsf T}(\nabla^2P)\nabla P$。由 $Y$ 反射对称性，在 $H^0$ 处两分量协方差块为零，故为 (4)。有限图的固定阶实场导数由有界自旋统一控制，允许在零处作高斯平均微分。

因为 $0\le C_{ij}\le K_{ij}$，(4) 的左侧若有下界 $-A'\sum K_{ij}^2$，则有对应的有限图 (1) 求和版。取齐次场自由盒、除以体积再送至热力学极限即可。等价地，可考察两个副本的重叠和 $Q=\sum_i s_i\cdot s_i'$，有
$$
 \operatorname{Var}(Q)=\sum_{ij}(K_{ij}^2+C_{ij}^2)+2\sum_{ij}m_i m_j C_{ij}.
$$
故要求的是重叠方差由横向平方泡图控制。式 (4) 本身没有给出所需下界，不能据此假定独立小场总使磁化平方增加。
