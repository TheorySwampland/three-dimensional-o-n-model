# 带反项的幂次窗口与任意荷量的配分

**研究推导，待复核。** 结合[幂次质量余量](shrink.md#结论和量词)、[单圈逼近](pinch.md#结论)、[任意倾斜的局部均值和磁通协方差](pulse.md#结论)。这里 $g$ 为原格电荷，$c=g^2/(4\pi^2)$，$\lambda=\kappa g^2$，$\kappa>0$ 固定。仍以定层热力学极限为先，保留全部整数面和周期。所有量按[实磁源配分的记法](magnitude.md#结论)，记 $u=v_q+B$，$q$ 有限中性整数，$B\in\ell^2$ 实无散，
$$
                    K(u)=\sup_{s>0}s\,\#\{e:|u_e|>s\}^{2/3}.
$$
本文 $K(u)$ 只表示弱范数，短叶长度不再出现。

## 结论

存在 $\delta>\epsilon_0>0$，对充分小的 $g$，若
$$
          \sigma_x=\nu_x+(8\kappa+1)G_* g^2\ \ge\ g^{2+\epsilon_0},
                                                                    \tag{1}
$$
则对任意上述实源和荷量有
$$
 \boxed{\qquad
     |-\log H_m(q;B)-\mathcal D_\sigma[u]|
                                \le C g^\delta K(u)^{3/2}.\qquad}    \tag{2}
$$
可取 $m=\sigma-g^{2+\epsilon_0}$，定义 $H_m$ 时用同一真实质量表的无荷真空作分母。这里 $C$ 与总荷量、位置、实源和质量上界都无关。$K(u)=\infty$ 时 (2) 不给估计，[逐站与 Hessian 的结论](pulse.md#结论)仍然成立。固定层的 $\eta>0$ 现在只需不小于 $g^{\epsilon_0}$，后文还会把最终使用的幂次取小，以容许固定倍数的质量变化。

## 对数移位和单圈代换

记 $\eta=g^{\epsilon_0}$，$C_\eta$ 至多为 $\eta^{-1}$ 的固定多项式，$d,\omega$ 同[主树估计](shrink.md#结论和量词)。在[实面移位 (2)](magnitude.md#先移剩余实面)中用无荷辅助真空 $Y$。按[移位集中 (1)–(2)](recoil.md#移位后的对数比)，
$$
     -\log H_m(q;B)
         =\lim_n E[V_n(Y+u)-V_n(Y)]
                      +O\big(C_\eta g^{1/2-3\omega} K(u)^{3/2}\big).
                                                                    \tag{3}
$$
确实力的逐点上界为 $C_\eta$，力的导数绝对行列和至多 $C_\eta g^{-1-2\omega}$，用[弱范数分割 (4)](magnitude.md#裁掉大坐标或小坐标)第一式得到移位作用的梯度平方界 $C_\eta g^{-3/2-3\omega}K(u)^{3/2}$，再乘强凸方差系数 $C c$ 即得。在右侧可用 $u$ 的坐标截断保持弱范数，因 (3) 已在辅助作用上延拓到实移位。

利用反号，期望改为对称差。在 $V_n$ 的[逐根质量积分](canopy.md#曲率导数和局部性)内，将实际根读数 $u_x^n$ 以[单圈 (1)](pinch.md#结论)的 $u_x^*$ 替代。余项在 $m+t\mathbf1$ 的前两阶行列和分别至多 $C_\eta g^d M_1(t), C_\eta g^d M_2(t)$。对称差按[同一分割 (4)](magnitude.md#裁掉大坐标或小坐标)第二式，取阈值 $\sqrt\Delta$，$\Delta=\eta g^2+\min(t,1)$。根的绝对和再沿 $t$ 积分，至多
$$
       C_\eta g^d K(u)^{3/2}\int_0^\infty
                         (1+t)^{-2}\Delta^{-1-\omega}\,dt
                      \le C_\eta g^{d-2\omega}K(u)^{3/2}.           \tag{4}
$$
这里先在每个 $t$ 分割，才积质量。若先积两阶导数再插值会损失半个 $g$ 的幂。

无步项与移位无关，余下单圈项在对称差及 $t$ 积分后有因子
$$
             \frac{s_0}{T}\,[1-\cos\Phi_\gamma(u)]\,
                                E\cos\Phi_\gamma(Y).
$$
其余正权是[主圈原式](pinch.md#结论)中去掉 $s_0$ 和余弦的权，$t$ 已回零。先用[中心化高斯替换 (7)](pulse.md#高斯替换和均值位置)，这里 $Y$ 的均值为零。再用[逐长度的自能替换 (9)](pulse.md#逐个长度合并)，不需要其中的均值移动项。对根平移求和只须
$$
          \sum_x[1-\cos\Phi_{\gamma+x}(u)]
                       \le C K(u)^{3/2}\mathfrak a^{3/2},
$$
$\mathfrak a$ 是绝对填面面积，用[相位的弱范数界 (5)](magnitude.md#直接相位的两个估计)。取路径上界前可去掉 $e^{-(m,L)}\le1$，其它项均有共同的平移无关上界。体积极限在固定 $g$ 下先取有限长度，根点尾用 $u$ 的二范数截断和普通卷积平方和，长度尾用[绝对权 (7)](pinch.md#去掉原相位后的模估计)。因此两次代换的合计损失至多
$$
  C_\eta K(u)^{3/2}\sum_{l\ge2} l^{-1+2\omega}\log^2(2+l)
       e^{-c'\eta g^2 l}
          \left[g^{1-2\omega}g^2 l+g^2 l^{1-1/120}\right]
       \le C_\eta g^{1/60-8\omega} K(u)^{3/2}.
$$
对实际 $u$，$1-\cos\Phi_\gamma(u)$ 沿闭圈循环平移不变，时间权 $e^{-(\sigma,L)}$ 同样如此，所以 $s_0/T$ 平均成 $1/l$，恢复 $\mathcal D_\sigma[u]$。合并 (3)–(4) 后取 $\delta=d/10$，减小 $\epsilon_0$ 使各多项式损失均被吸收，即得 (2)。

## 全频、刚度与物理参数

取齐次 $\sigma$，真空 $\Sigma=\operatorname{Cov}X/c$。若 (1) 成立且 $\mu=\sqrt{2\sigma}\to0$，则
$$
    \operatorname*{ess\,sup}_{p\ne0}
     \left\|\frac{\mu}{g^2}(P(p)-\Sigma(p))
        -P(p)\frac{\Pi_1(|p|^2/\mu^2)}{|p|^2/\mu^2}\right\|\to0,
 \qquad
     \Pi_1(s)=\frac1{2\pi}\int_0^1(\sqrt{1+x(1-x)s}-1)\,dx .         \tag{5}
$$
用第一基本胞及键中点的 Fourier 相位。确实 $\mu/g$ 有界时，[实际均值处 (1)](pulse.md#结论)在真空的 $\bar X=0$ 处给
$$
        \left\|\frac{\mu}{g^2}(P-\Sigma)
                  -\frac{\mu}{4\pi^2}\mathcal D_\sigma''[0]\right\|
                         \le C\mu g^{-1+\delta}\to0 .
$$
沿 $R_{\rm b}v$ 微分两次，后项的自由二次型由 $\oint v$ 的平方给出，$4\pi^2$ 与实面相位的两份 $2\pi$ 相消。故[自由格点 Hessian (3)–(5)](polarization.md#自由标量的格步计算)给 (5)。若 $\mu/g\to\infty$，则 $\nu=\sigma-(8\kappa+1)G_*g^2>0$ 且 $\nu/\sigma\to1$，直接用[正裸质量全频极化](polarization.md#结论)。任意子列可再抽成上述一种。由[定层零频和单极平台](shrink.md#结论和量词)，真空的动能单位零频系数 $w$ 满足
$$
           1-w\sim\frac{g^2}{24\pi\mu},\qquad
           z_j(x)=m_j\left(1+\frac{j^2}{4\pi c w|x|}
                                       +o(|x|^{-1})\right).         \tag{6}
$$
$j\ne0$ 为任一固定整数，$m_j>0$。第二式始终先在每层送端距，余量不要求随 $g$ 共同。全频横向下确界也有第一式的渐近，由 $\Pi_1(s)/s$ 的最大值在零端即得。

在冻结 GG 中取 $\epsilon=d_0 5^{-N},\ g=e\sqrt\epsilon$，固定 $d_0,e,\kappa>0$，额外物理质量平方为 $t_N$。用[反项首阶](counterterm.md)，
$$
          \sigma=\tfrac12 t_N\epsilon^2+O((N+1)g^4).
$$
因此存在 $\epsilon_1>0$，在
$$
             \liminf_N \frac{t_N\epsilon}{e^2 g^{\epsilon_1}}>0      \tag{7}
$$
时全部充分细的层都满足 (1)，例如取 $\epsilon_1=\epsilon_0/2$。若还有 $t_N\epsilon^2\to0$，可在 (5)–(6) 换成 $\mu=\epsilon\sqrt{t_N}$，$1-w\sim e^2/(24\pi\sqrt{t_N})$。对真空全频首项已有[任意缓慢增长](slow.md#结论)和[全动量相对比较](broad.md#结论)，定层刚度等式另有[显式幂次余量](budget.md#结论)。本页所加的是在同一幂次窗口上同时控制任意荷量的行列式、实磁倾斜和热源。没有将这里未优化的幂次认作上述显式指数。固定物理 $t_N$ 仍不在 (7) 内。

## 两种热磁尺度

将上述 $\epsilon_1$ 必要时再取小。把 $0<\gamma\le V_{\rm lat}\le C$ 的质量轮廓乘以 $\mu^2/2$ 得到 $\sigma$，只要求
$$
           \mu\to0,\qquad \liminf \mu^2/g^{2+\epsilon_1}>0 .
$$
相同条件下仍可使用以下结论，每层先取热力学极限。

1. [质量单位的任意多个整数荷热磁律](torch.md#结论)保持有界总荷量及任意相对位置。事实上[有限剂量改权](dose.md#比较)只用真空站均值、两份扣 Maxwell 的实配分及有界窗磁通。前两项由[均值 (1)](pulse.md#结论)和 (2) 给出，格上 $\|w_{\rm 热}\|_1=O(1/\mu)$ 的代价至多 $O(g^{1+\delta}/\mu)=o(1)$。磁通均值与 $v_q$ 的二范数差除 $\sqrt c$ 也趋零。可用[移位密度的二次矩](recoil.md#移位后的对数比)按 (3) 的新余量，或直接用 $J\ge0$、$J(0)\le C_M\log(2/\mu)$ 和[曲率界 (1)–(2)](pulse.md#结论)优化一次方向差商。这时平方误差至多 $C_M g^2\mu^{-1}\log(2/\mu)$，在 $\mu>C_1 g$ 一侧用同页末段的一侧界。$J(0)$ 的上界由 (2) 及[根点和 (2)](cloudline.md#全步长的根点和)取正质量折扣。中心磁通指数矩则按同页的协方差界，故该处的联合极限及固定阶矩都成立。
2. [宏观整数荷](giant.md#参数和结论)、[任意面积阶点阵的局部源差](cloudline.md#点表和结论)及[联合热磁响应](macroheat.md#共同的压强差)允许 $L\to\infty$ 任意联动，因 (2) 的误差除 $L^3$ 后仍统一为 $O(g^\delta)$。纯热量的格点一范数现在是 $O(L^3/\mu)$，与上一条同样支付。磁源实方向的[J 曲率与均值](macroheat.md#热体积速度的联合指数)在这里用 $J''\le C/\mu$、中心协方差相对误差 $o(1)$ 即可。前者在 $\mu\le C_1g$ 时由 (1)–(2) 所引用的[任意倾斜估计](pulse.md#结论)给出，在另一侧同上一条。宏观大荷的一次响应及[慢速度的磁涨落](massfield.md#原磁通的响应与涨落)因而保持。
3. [热场与磁通的联合大偏差](steam.md#宏观荷测度为零)也保持原范围。说明[规范反项的抵消](seed.md#两份反项的抵消)中两个可能的非一致项。现在 $g^2/\mu^2$ 可以增长，(5) 的协方差相对误差用 $C g^{3/4}$ 仍足够，乘 $g^2/\mu^2$ 后趋零。四次项中的均值误差要用实际测试 $\psi^2\chi^2$，由[振荡窗的共同上界](seed.md#在场的本性下确界为零的点集中热量)得 $O(g^2/\mu)=o(1)$，不要在精确抵消前丢弃截断 $\chi^2$。该振荡窗界仍由本页第一、二条的实源代价证明。余下 $D^2 c/\mu$ 可同样先固定 $D$，再取对角列。由此无须 $g^2/\mu^2$ 有界。

在 (7) 且 $t_N\epsilon^2\to0$ 时，上述轮廓可用实际物理质量平方增量 $t_N V_{\rm lat}$，原反项余量吸收入趋零的轮廓误差。以[真实热场共同中心](../lattice/center.md#结论)换掉 $2G_*$ 所付的 $O((N+1)g^2/\mu)$ 仍趋零。
