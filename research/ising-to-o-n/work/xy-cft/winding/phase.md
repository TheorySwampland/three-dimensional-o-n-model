# 任意方向的二荷外场及改权极限的正性

**条件推导，待复核。** 用[有限剂量改权](separate.md)的三维最近邻临界自由 XY 及其假设，特别是非零全格距磁场极限和标准柱曲率有界。允许任意复值紧支 Lipschitz 剂量 $h$。本页去掉半平面条件，证明
$$
         \boxed{\qquad
          0<c_h\le e^{-V_h}\langle e^{D_h}\rangle\le C_h .
              \qquad}                                             \tag{1}
$$
因此[有限剂量的极限 (1)](separate.md#结论)在 $P=1$ 时严格为正，实际改权后的磁场依律和全阶矩全列收敛。

证明还给定量的相位界。对 $a_x=|h_x|$，写 $h_x=a_x e^{\mathrm i\phi_x}$，$m=M_R$。设支撑在 $Q_{LR}$ 内，$0\le a_x\le T$，相位可任意。则
$$
    \boxed{\qquad
       0\le \log\frac{\langle e^{D_a}\rangle}
                         {\langle e^{D_h}\rangle}
       \le C_{T,L}+\frac{C_{T,L}}{m^2}
           \sum_{x,y} a_x a_y K(x-y)
                       d_{\mathbb T}(\phi_x,\phi_y).
             \qquad}                                              \tag{2}
$$
这里 $d_{\mathbb T}$ 是最短圆弧长。取 $a_x=0$ 时相位任意。常数不依赖网格及相位。用相位的一次幂可以包含没有全局连续辐角的窗。

## 二倍电荷的净流

先用有限自由图。展开普通边权及 $\exp[(a_x/m)\cos(2\theta_x+\phi_x)]$ 为 Fourier 项。相位全零时这给非负权。给每个二荷项记正负副本数之差为 $I_x$，按总配分归一，则
$$
     C(\phi):=\mathbb E e^{\mathrm i \phi\cdot I}
                 =\frac{\langle e^{D_h}\rangle}{\langle e^{D_a}\rangle}
                           \in(0,1].
$$
任取实数辐角代表 $\phi$，有
$$
                  -\log C(\phi)
                     \le \tfrac12\operatorname{Var}(\phi\cdot I).   \tag{3}
$$
这里[整数流相位比较 (3)](../../continuity/cumulant.md#四阶张量)同样适用。理由是允许每种副本带固定整数向量 $v_e$ 及一枚正负号，普通边取两端差，二荷取 $2\delta_x$。合并两份流并给全部副本编号后，每枚副本原号与第二份反号所得的两套方向，在给定总重数后仍为独立同律的均匀合格方向。两套向量守恒等价于原两份分别守恒，因换元是取和与差。若 $U_u$ 为给定总重数后和方向的外荷特征函数，读的是副本符号之和，则
$$
                \mathbb E[U_u U_v]=C(u+v)C(u-v).
$$
取 $u=(x+y)/2$、$v=(x-y)/2$ 并用 Cauchy，得 $C(x+y)C(x-y)\ge C(x)^2 C(y)^2$。对负对数在 $y=0$ 求二阶得 Hessian 至多为零点协方差，积分得 (3)。这一步不要求二荷项可用普通边替换。

## 沿同一枚圈读交错的相位

先取 $|\phi_x|\le 2\pi$。用[圈上颜色](mass.md#沿圈的颜色)展开外场。每圈在 $2j$ 个有序位置的贡献为各 $a_x$ 的积乘
$$
      \cos\!\left(\phi_{x_1}-\phi_{x_2}
                         +\cdots+\phi_{x_{2j-1}}-\phi_{x_{2j}}\right),
$$
也带相应的时间元与 $m^{-2j}$。奇数项为零。把所有相位乘同一实参数，在参数零处取负二阶导数，各圈的一阶导数皆零。因此方差只需在一枚指定圈上付交错和的平方，其余圈按原正权计算。

令 $\ell=T^\gamma(Q_{LR})/m$。至少四标的指定圈求和后至多按
$C_T\ell^4 e^{C_T\ell}$ 付费，因为相位和的平方至多 $C j^2$。若恰两标，则支付
$$
         \frac1{2m^2}\sum_{x,y}
                 a_x a_y T_x^\gamma T_y^\gamma(\phi_x-\phi_y)^2 .
$$
在条件真空中先读取指定圈。其余的正外场配分比至多为初始图的 $\langle e^{D_a}\rangle$，由余表半径减小的 Ginibre 单调性。除回此配分，用[单圈的超指数尾](tail.md#临界使用)和两标期望 $K(x-y)/2$ 即得
$$
        \operatorname{Var}(\phi\cdot I)
        \le C_{T,L}+\frac1{4m^2}\sum_{x,y}
                  a_x a_y K(x-y)(\phi_x-\phi_y)^2.                 \tag{4}
$$

在 $[-2\pi,0]$ 均匀取左端点，以从它起的一整圈作共同辐角区间。给定最短距离 $d$，两辐角差的平方均值为
$$
                (1-d/(2\pi))d^2+(d/(2\pi))(2\pi-d)^2
                      =d(2\pi-d).
$$
左侧 $C(\phi)$ 不变，因此 (3)、(4) 给 (2)，并可送图穷竭。

## 回到空间外场

若 $h$ 有界 Lipschitz，则
$$
       a_x a_y d_{\mathbb T}(\phi_x,\phi_y)
               \le C \sqrt{a_x a_y}|h_x-h_y|
               \le C_h \|x-y\|_\infty/R.
$$
由 $K(x-y)\le C_L b_R^2[R/(1\vee\|x-y\|_\infty)]^{13/4}$，(2) 的和项有统一上界。[实二荷外场的扣方差界](tilt.md)与 $0\le V_a-V_h\le C_h$ 给 (1)。同样允许其它剂量列，只要 (2) 中的和项一致有界；全格距极限另需满足[分离逼近](separate.md#只留分离的二荷插入)对窗及近对差的条件。
