# 极弱直线报告上的无界变差

采用[二次谐波信号](signal.md#结论)的温度、记号及该文两组充分条件之一。给定全部原自旋，逐点独立地观察 $\phi_x\in[0,2\pi)$，相对于均匀概率的密度为
$$
                 1+\delta_x\cos(2\theta_x-\phi_x),
                         \qquad 0<\delta_x\le1.                     \tag{1}
$$
报告只涉及该点的无向直线。先取 $\delta_x=\delta$ 为任意固定常数。以下推导待复核。

## 结论

令 $\mathcal G_R$ 为 $Q_R$ 外全部报告在共同正交变换下的轨道记录，即允许所有 $\phi_x$ 同时加一个角或同时反号。则
$$
 \boxed{\qquad
  \lim_{|b|\to\infty}
     \frac{\mathbb E\left|\mathbb E[C_{0-b}\mid\mathcal G_R]\right|}
          {G(b)}=\infty \qquad (R<\infty).
 \qquad}                                                            \tag{2}
$$
一个更局部的版本是，对任意给定 $R$ 和 $M<\infty$，可在 $Q_R$ 外只用有限个这种报告，取 $0\le W\le1$ 的连续共同正交不变读数，使 $\lim_b \mathbb E[C_{0-b} W]/G(b)<-M$，也可超过 $M$。允许在已有的[有噪边记录](observation.md)上再读这些报告，(2) 的下界仍适用，因为增大记录域不会减小条件均值的一阶绝对矩。

## 构造

任选一条内部轴，方向角 $\alpha$。在读到 $\phi_x$ 后再独立抽取一个符号 $B_x$，其条件均值为 $\cos(\phi_x-2\alpha)$。在给定原自旋后，$B_x$ 的均值恰为
$$
                        (\delta/2)\cos(2\theta_x-2\alpha).
$$
这就是[二值检测器](signal.md)旋转到相应坐标后、强度 $\epsilon=\delta/2$ 的通道。设 $D_n$ 是逐次移到外部的有限报告检测器，值在 $[-1,1]$，同时对每个固定根分辨两种单源。给定 $\phi$ 后平均这一次额外的抛币，得到连续函数 $D_n^\alpha(\phi)$。令
$$
 Z_n(\phi)=\int_0^{2\pi}
               e^{2{\rm i}\alpha}D_n^\alpha(\phi)\frac{d\alpha}{2\pi}.
$$
按其相位取实部得 $|Z_n|\le2/\pi$。全部 $\phi$ 同时加角 $\xi$ 使其乘 $e^{\mathrm i\xi}$，共同反号使其取共轭。

在给定原自旋后，$D_n^\alpha$ 的均值是只读旋转后单轴振幅平方的连续检测函数。在相应两色单源律下分别趋向 $1,-1$ 于一阶均值。取支撑不交的报告窗，其乘积条件均值是这些均值的乘积。故[单个检测器实现的矩阵](variation.md#单个振幅检测器实现的矩阵)及交替使用的论证逐项成立，仍有
$$
 \lim_{n_1\to\infty}\cdots\lim_{n_{2q}\to\infty}\lim_{|b|\to\infty}
  \frac{\mathbb E[C_{0-b}W]}{G(b)}
                  =\tfrac12(\pi/2)^{2q},
 \qquad
 W=(\pi/2)^{2q}\operatorname{Re}\prod_{j=1}^q
                         Z_{n_{2j-1}}\bar Z_{n_{2j}} .
$$
由 $|W|\le1$，先选任意大的 $q$，再实际选取这有限多个报告窗，取 $(1\pm W)/2$ 即证。

## 可以随距离减弱的强度

若只用[单尺度条件 (1)](signal.md#结论)，还可允许强度趋零。沿满足该条件中比值有正下界的子列 $R_j=2^j$，令
$$
     S_j=(R_j/4)e_1+Q_{\lfloor R_j/64\rfloor},\qquad
     \epsilon_j=\tfrac12\inf_{x\in S_j}\delta_x .
$$
只要在该子列上
$$
                 \inf_j\epsilon_j^2 R_j^3 A(R_j e_1)^2>0,            \tag{3}
$$
结论不变。先逐点独立减弱到 $\epsilon_j$。归一化报告和的二阶矩中，噪声只贡献对角项，至多为 $C/(\epsilon_j^2 R_j^3 A(R_j e_1)^2)$，其余项由该文的 (5) 在约去 $\epsilon_j^2$ 后照旧估计。对任意固定内窗的混合首项也正好约去 $\epsilon_j$，故同一凸组合仍可用。例如 $A(x)\asymp |x|^{-a}$，$K(x)\lesssim |x|^{-2a}$，$a<3/2$ 时，$\delta_x$ 可取任意固定正常数乘 $(1+|x|)^{a-3/2}$ 再截到一。

这个结果没有把 (1) 变成逐边点积的独立噪声。即使最后只保留共同正交群下的轨道，许多单点报告仍有同一个方向参照。
