# 同一平面的联合压强与有场横向核

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，$\beta>0$。在第一格轴的时间键上给 $X,Y$ 平面加化学势 $\mu$，另加齐次实场 $hX$，$h>0$。令 $\mathcal P(\mu,h)$ 为相对无场无偏移的体增压，$g(\mu)=\mathcal P(\mu,0)$，$P(h)=\mathcal P(0,h)$。记
$$
         T_h(x)=\langle Y_0Y_x\rangle_{hX},\qquad
         \rho(h)=\tfrac12 h^2\sum_x x_1^2 T_h(x),\qquad
         \tau_h=\sup\{a\ge0:\sum_x e^{a|x_1|}T_h(x)<\infty\}.
$$

## 结论

任意实数 $\mu$ 有
$$
 \boxed{\quad
    \tfrac12\mu^2\rho(h)
       \le \mathcal P(\mu,h)-P(h)
       \le \tfrac12 h^2\sum_x T_h(x)[\cosh(\mu x_1)-1].
       \quad}                                                       \tag{1}
$$
右端容许无穷。特别对 $|\mu|<\tau_h$ 有
$$
 \boxed{\quad
     \mathcal P(\mu,h)-P(h)
        \le \frac{\mu^2\rho(h)}2
                  \frac{[\sinh(\mu/2)/(\mu/2)]^2}
                          {1-\sinh^2(\mu/2)/\sinh^2(\tau_h/2)}
        \le \frac{hM(h)}2
                  \frac{\sinh^2(\mu/2)}
                           {\sinh^2(\tau_h/2)-\sinh^2(\mu/2)} .
       \quad}                                                       \tag{2}
$$
在 $\mu=0$ 用连续延拓。此处的磁场在化学势平面内，和[正交场零压区](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)不同。由 (1) 还得
$$
      \partial_\mu^2\mathcal P(0,h)=\rho(h),\qquad
          g(\mu)\le P(h)+\tfrac12 h^2
                           \sum_x T_h(x)[\cosh(\mu x_1)-1] .
$$
第一式仅需把二阶导数理解为零点对称二阶差的极限，下面也说明通常一阶导数的差商。第二式用联合凸性及场反号。对于 XY 的单独 $g$，已有[不带 $P(h)$ 的上界](../../../ising-to-o-n/work/lee/screen.md#转为体压强)。(1) 的下界已有[体能量与联合压强 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)，此处给出另一侧。没有假定任意周期横截面下的横向核在整个 $|\mu|<\tau_h$ 一致可积。

## 定宽截面的两个方向

取边长为偶数 $L$ 的周期横截面，面积 $A=L^2$，一步层转移为
$$
                   S_\xi=e^{h X_{\rm 层}/2}
                              K_\xi e^{h X_{\rm 层}/2},
                     \qquad \lambda_\xi=\|S_\xi\|.
$$
$K_\xi$ 是无场转移在整数荷 $q$ 上乘 $e^{\xi q}$，层内作用分在两端。各 $S_\xi$ 均正自伴，$\lambda_\mu=\lambda_{-\mu}$。按[同一平面联合极限](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)，有
$$
        \lim_{L\to\infty}\frac1A\log(\lambda_\mu/\lambda_0)
                         =\mathcal P(\mu,h)-P(h).
$$
在每点将 $X+\mathrm iY=r e^{\mathrm i\theta}$ 的角作 Fourier 变换，保留其余实坐标 $y$ 及由之决定的 $r$。单层空间用指标 $m\in\mathbb Z^A$ 的计数测度和 $y$ 的乘积先验。各 $S_\xi$ 的核逐项非负，因所有平面边和场腿的 Fourier 展开非负，平面外因子为正。$h>0$ 使核几乎处处严格正，故可取非负单位首向量 $v_\xi$。

取 $\xi=0,\pm\mu$，固定 $h,\beta,\mu$，以下常数只需不依赖 $A$。存在 $C<\infty$ 使所有整数 $d\ge1$ 满足
$$
        \langle v_0,S_\mu^d S_0^2 S_{-\mu}^d v_0\rangle
                 \ge e^{-C A}\lambda_0^2\lambda_\mu^{2d}.
                                                                    \tag{3}
$$
这一步允许先送横截面趋于无穷，再送折线路径长度趋于无穷。只知道每个定宽柱的首向量间有非零内积不足以交换次序。

## 转折处只付面积

为证 (3)，置
$$
         w(m,y)=\sum_i |m_i|\log\frac{1+|m_i|}{r_i}.
$$
零指标的项为零，$r_i=0$ 为可略的零测集。对转移核有
$$
 \begin{aligned}
   \| S_\xi((m,y),\cdot)\|_2
                       &\le e^{C A-c w(m,y)},\\
   S_\xi((m,y),(0,y')) &\ge e^{-C A-C w(m,y)} .
 \end{aligned}                                                       \tag{4}
$$
先证第一行。对第一层的每个角变量 $\zeta_i=e^{\mathrm i\theta_i}$ 在复圆上取 Laurent 系数，半径选 $(1+|m_i|)^{1/2}/r_i$ 或其倒数，方向使系数取得衰减。第二层角保持实。第一层每个 $r_i\zeta_i^{\pm1}$ 的模都至多为 $(1+|m_i|)^{1/2}$。层内每条边的乘积用两端平方和，格点度有界，故指数实部至多 $C(A+\sum |m_i|)$。取系数的半径因子至多为
$$
       \prod_i r_i^{|m_i|}(1+|m_i|)^{-|m_i|/2}.
$$
合并后把 $C|m_i|$ 吸收到 $\tfrac14 |m_i|\log(1+|m_i|)+C'$，再对另一层用 Parseval，得到 (4) 第一行。第二行只留第一层场腿上实现指标的最低次单项式，其余全部平面因子取常数项中的一。每点至少贡献 $(h r_i/4)^{|m_i|}/|m_i|!$，平面外的有界作用给 $e^{-C A}$，得证。

由 (4) 可得 $e^{-C A}\le\lambda_\xi\le e^{C A}$，下界用零指标常量函数，上界用 Hilbert–Schmidt 范数及 $\int e^{-cw}\le e^{C_c A}$，积分包含指标求和。因此 $v_\xi(m,y)\le e^{C A-cw(m,y)}$。取足够大的固定 $B$，令 $U=\{w\le BA\}$，则对上述三个 $\xi$ 有
$$
  \int_U v_\xi^2\ge\tfrac12,\qquad
  \int_U v_\xi\ge e^{-C A},\qquad
        \langle \mathbf1_U,S_\xi^d\mathbf1_U\rangle
                           \ge e^{-C A}\lambda_\xi^d .
$$
末式只用正自伴性。由 (4) 第二行，在 $S_0^2$ 的中间层取零指标，故其核在 $U\times U$ 上至少 $e^{-C A}$。再用 $v_0=S_0^2v_0/\lambda_0^2$ 得 $v_0\ge e^{-C A}\mathbf1_U$。将这两个下界放入 (3) 的左端，用逐项非负性恰有 (3)。

## 先送横宽的折线

在外侧均为齐次实场的无限时间柱上，取有限支撑的层表 $a_j$，其时间差依次为 $d$ 个 $\mu$、两个零、$d$ 个 $-\mu$，其余为零。按逐点转角，$X$ 场得到虚角 $-\mathrm i a_j$ 的配分比正是
$$
     \frac{\langle v_0,S_\mu^d S_0^2 S_{-\mu}^d v_0\rangle}
                                      {\lambda_0^{2d+2}}
$$
或将两处 $\mu$ 反号，结果相同。可先在有限时间周期带上移动实角，再解析延拓并送时间周期趋于无穷。由[任意场腿的虚角上界](phasefield.md#结论)，结合 (3) 有
$$
      \frac{2d}A\log(\lambda_\mu/\lambda_0)-C
         \le \frac{h^2}2\sum_x T_{h,L}(x)
                   \sum_j[\cosh(a_j-a_{j+x_1})-1].
$$
$T_{h,L}$ 为周期横截面、时间无限的真实场横核。固定 $d$ 时内和一致有界，因为至多 $4d+6$ 个非零项，每项至多 $\cosh(d\mu)-1$。故[正场一致指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)及局部极限允许先送 $L\to\infty$。再对任意 $b=|x_1|>0$ 把差写成 $b$ 个相邻差之和，按 $\cosh-1$ 的凸性有
$$
       \sum_j[\cosh(a_j-a_{j+x_1})-1]
                    \le 2d[\cosh(\mu b)-1].
$$
除以 $2d$ 后送 $d\to\infty$ 即得 (1)。

## 平面谱

由时间层的反射正性，
$$
        \sum_{x_2,x_3}T_h(j,x_2,x_3)=\int r^{|j|}\,d\omega(r)
$$
其中 $\omega$ 为非负测度，支撑于 $[0,e^{-\tau_h}]$。可在定宽柱上以层和除以 $\sqrt A$ 得到正转移的谱，再按指数尾取极限。支撑上界由 $\tau_h$ 的定义。每个 $r=e^{-m}\in(0,1)$ 上有
$$
   \frac{\sum_j r^{|j|}[\cosh(\mu j)-1]}{\sum_j r^{|j|}}
             =\frac{\sinh^2(\mu/2)}{\sinh^2(m/2)-\sinh^2(\mu/2)}.
$$
除以 $\mu^2$ 的零点极限为 $1/(4\sinh^2(m/2))$。分别用 $m\ge\tau_h$ 控制剩余因子或全部比值，积分后用 Ward 行和 $M(h)/h$，即得 (2)。当 $r=0$ 两边的分子贡献为零。

最后 (1) 的右端展开为 $\tfrac12\mu^2\rho(h)+O_h(\mu^4)$，因为 $\tau_h>0$。由凸性在 $\mu$ 的任一单侧导数均夹在步长 $\mu^2$ 的左右割线之间，所以这些导数均为 $\mu\rho(h)+O_h(\mu^2)$。这说明零点曲率的读法不依赖邻近点是否先验处处可微。
