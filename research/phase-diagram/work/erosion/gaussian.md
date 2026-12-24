# 零场双角的实高斯记录和角流的投影

研究推导，待复核。用[单位流公式](../../../ising-to-o-n/work/infrared/sharpness/flow.md)的两层实角。这里每条边只给一个实数，记录两个余弦之和。与[每边用两个实数的观测](../gauge/channel.md#先取自旋再给记录)相比，给定记录后单层还保留角反号不变性。目标是把两点间的单位通量分成两部分。若三维最近邻 XY 存在两阈值之间的开温区，第一部分对壳上任意缓变测试都会消失。第二部分仍可能传递整个单位通量。

## 有限图

取有限连通正权图，$C_p(\alpha)=\cos(p\cdot\alpha)$，$S_p(\alpha)=\sin(p\cdot\alpha)$，$p=x-y$。有向键 $e=uv$ 也当成荷 $u-v$。单份物理 XY 零场均值记为 $\langle\cdot\rangle$，置
$$
 G=\langle C_p\rangle>0,\quad g_e=\langle C_e\rangle,\quad
 H_e=\operatorname{Cov}(C_p,C_e),\qquad I_e=\langle S_p S_e\rangle .
$$
对每条边取一个标准实高斯，共同参考律为 $\rho$。定义
$$
 U(y)=\int \exp\sum_e[\sqrt{2J_e}\,y_e C_e(\alpha)-J_e C_e(\alpha)^2],d\alpha,
 \qquad d\nu(y)=Z^{-2}U(y)^2\,d\rho(y).
$$
$Z$ 是单份物理配分，$d\alpha$ 为单点 Haar 概率乘积。将 $U$ 中角积分归一化后用 $[\cdot]_y$ 表示。给定 $y$，独立取两角表 $\alpha,\alpha'$。高斯积分后留下指数 $2\sum J_e C_e(\alpha)C_e(\alpha')$，故 $\theta=\alpha-\alpha',\theta'=\alpha+\alpha'$ 是两份独立物理图，这也证明 $\nu$ 的归一。反过来给定两角后，$y_e=\sqrt{2J_e}(C_e(\alpha)+C_e(\alpha'))+W_e$，$W_e$ 为独立标准高斯。

在 $\nu$ 上写
$$
 a=[C_p]_y,\qquad v_e=[C_e]_y,\qquad
 B_e=[C_p C_e]_y,\qquad D_e=[S_p S_e]_y,\qquad
 L_e=B_e-av_e.
$$
注意 $v_e$ 可以有符号。由条件角反号不变性、两份物理图的独立性和三角恒等式，有
$$
 \boxed{\begin{aligned}
 \mathbb E a^2&=G,& \mathbb E v_e^2&=g_e,\\
 \mathbb E D_e^2&=H_e/2,&
 \mathbb E B_e^2&=G g_e+H_e/2,&
 \mathbb E B_e D_e&= I_e/2 .
 \end{aligned}}                                                       \tag{1}
$$
例如两个物理图中的 $C_p$ 之差为 $2 S_p(\alpha)S_p(\alpha')$，和为 $2 C_p(\alpha)C_p(\alpha')$。$S_p(\theta)S_e(\theta)$ 展开后交叉项含单层奇函数，剩下两项各给 $B_e D_e$。

## 扣去条件均值后的梯度

令 $\mathcal N_e=y_e\partial_{y_e}-\partial_{y_e}^2$，$R_e=\mathcal N_e U/U$，给记录换权 $d\pi=(a^2/G)d\nu$。直接微分给出 $\partial_{y_e} a=\sqrt{2J_e} L_e$。对任意有限边集 $D$，
$$
 \boxed{\quad
 \frac1G \sum_{e\in D}2J_e\mathbb E L_e^2
   =\sum_{e\in D} J_e\frac{H_e}{G}
         + (\mathbb E_\nu-\mathbb E_\pi)\sum_{e\in D} R_e .
 \quad}                                                               \tag{2}
$$
事实上高斯分部给
$$
 \int U^2|\partial_e a|^2\,d\rho
   =\int |\partial_e(Ua)|^2\,d\rho-\int a^2 U\mathcal N_e U\,d\rho .
$$
第一项除 $Z^2$ 后是 $2J_e\mathbb E B_e^2$，同理 $\mathbb E_\nu R_e=2J_e g_e$，所以由 (1) 得 (2)。分部中 $a$ 及其导数有界，$U$ 及其导数至多指数增长。

为估计后一项，设 $E_D=\sum_{e\in D}J_e C_e$ 为**单份物理图**上的局部能量。对任意 $t>0$，
$$
 \begin{aligned}
 (\mathbb E_\nu-\mathbb E_\pi)\sum_{e\in D}R_e
 &\le \frac{\log(1/G)}t
     +t\sum_{e\in D}J_e
     +\frac2t\log\langle e^{-t(E_D-\langle E_D\rangle)}\rangle .
 \end{aligned}                                                        \tag{3}
$$
证明先把 $\sum R_e$ 写成给定 $y$ 时
$$
   \sum_{e\in D}\left[\sqrt{2J_e}y_e C_e(\alpha)-2J_e C_e(\alpha)^2\right]
   =E_D(\theta)+E_D(\theta')+\sum_{e\in D}\sqrt{2J_e}W_e C_e(\alpha)
$$
的条件期望。对负指数矩用 Jensen，再给定两角对高斯积分，得到
$$
 \mathbb E_\nu e^{-t\sum_D(R_e-2J_e g_e)}
 \le e^{t^2\sum_D J_e}\langle e^{-t(E_D-\langle E_D\rangle)}\rangle^2.
$$
相对熵 $H(\pi\mid\nu)\le\log(1/G)$，用熵不等式即得 (3)。这里的中心化在记录律下完成，没有把给定 $y$ 的角模型当作铁磁模型。

## 三维壳上的通量

在三维最近邻模型假设 $\beta_\chi<\beta_c$，取 $\beta$ 在中间开区间。$R=2^k$，$x=0,y=4Re_1$，$D_R$ 为接触 $Q_{2R}$ 的普通边。先在固定有限标签下取同心自由盒的上极限。以下上标 $\Lambda$ 在涉及极限时标明盒，式中省略。令
$$
       q_R=1+\sum_{e\in D_R}\beta H_e/G
$$
用全格读数。几乎每个 $\beta$ 上，对所有 $k\ge1$ 有 $q_R\le C_\beta(1+k)^3$。确实在任一候选紧温带对 $\log G$ 作温度积分，保留这些键，靠[二点倒数和的点态下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)得 $\int q_R\,d\beta\lesssim1+k$。除以 $(1+k)^3$ 后求和即可。

在同一个满测集上，
$$
 \boxed{\quad
 \limsup_\Lambda\frac1G\sum_{e\in D_R} 2\beta\mathbb E L_e^2
          \le C_\beta\left[q_R+R^{3/2}\sqrt{1+k}\right] .
 \quad}                                                               \tag{4}
$$
在 (3) 取 $t=R^{-3/2}\sqrt{1+k}$。物理指数矩只用有限窗，先送盒极限。能量负尾在小 $t$ 时至多付 $C_\beta |D_R|t^2$ 的对数代价，见[中性荷双侧估计 (5)](../../../ising-to-o-n/work/xy-threshold/tilt.md#带对数因子的双侧界)，这里模板长度一，三种轴向分开后用 Hölder 即可。也可直接沿普通键降耦合积分，用齐次温度降低后的单边均值作下界，以及 $g_{e_1}(\beta)$ 在几乎处处有有限左导数。结合上述二点下界，得到 (4)。

对 $D_R$ 上任意实边权 $w_e$，$|w_e|\le C/R$，由 Cauchy 和 (1)、(4) 有
$$
 \limsup_\Lambda \sum_{e\in D_R}|w_e|\frac{2\beta}{G}\,
                \mathbb E|L_e D_e|
   \le \frac{C_\beta}{R}\sqrt{q_R(q_R+R^{3/2}\sqrt{1+k})}=o(1).
                                                                    \tag{5}
$$
因此若 $f$ 在 $Q_R$ 上为一，$Q_{2R}$ 外为零，最近邻差至多 $C/R$，并写 $w_{uv}=f_u-f_v$，则
$$
  \boxed{\qquad
   \lim_{k\to\infty}\limsup_\Lambda
         \left|1-\sum_{e\in D_R} w_e\frac{2\beta}G
                        \mathbb E[a v_e D_e]\right|=0 .
  \qquad}                                                            \tag{6}
$$
这里 $\sum_e w_e \beta I_e/G=1$ 是对 $S_p$ 的角分部。实际上 (5) 对绝对值求和，故 (6) 也允许在每个给定的 $R$ 上先选记录再用随机权检验两种流的差，只是单位通量等式只对确定性梯度作了证明。

再写成角变量可看清缺口。给定实高斯记录后独立取三份条件角 $\alpha,\alpha',\alpha''$。则 $\mathbb E[a v_e D_e]$ 正是
$$
 \mathbb E\Big[S_p(\alpha-\alpha')S_e(\alpha-\alpha'')\Big].
$$
一枚带源角差和一枚带键角差只共用一份条件角。(6) 说明这个三份条件角中的配对仍须携带原单位通量的一半。不同于直接对两份物理图充分展开，它保留了条件均值 $v_e$。由 $\mathbb E v_e^2=g_e$，此因子自身不是随两端分离而变小的量。
