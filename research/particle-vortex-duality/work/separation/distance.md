# 无序端单键两流的距离下界只损失对数幂

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY。只取 $m=m_{\rm ax}(b)>0$ 充分小，写 $R=1/m$，不需要柱、磁标度或流矩输入。用[格点单键正谱](front.md)的法向 $N_b(n)$ 和切向 $U_b(n)$。有绝对常数 $C$，且对每个 $\epsilon>0$ 有 $c_\epsilon>0$，使
$$
    \boxed{\qquad
       m^{-4}\min\{N_b(n),U_b(n)\}
             \ \ge\ c_\epsilon
             \exp\!\left[-(4/\pi+\epsilon)mn\log\log(1/m)\right]
              \quad(1\le n\le C/m).
          \qquad}                                                   \tag{1}
$$
实际上 $C$ 可取任意预给常数，此时 $m$ 的门槛可依赖它。特别在一个固定质量倍率距离，$m^4$ 的原格单位只损失一个对数幂。常数 $4/\pi$ 来自特定的紧时间窗，未证明最优。更靠近阈值的原格能量窗见[下文](#原格窄能窗)。

## 可移动的空间间距

取[有界荷一乘子](bounded.md)与[两片的横向下界](transverse.md)，固定小 $\delta_0$，两片 $A,B$ 边长 $\lfloor\delta_0 R\rfloor$，在时间零沿第一空间方向相隔 $p=\lfloor L R\rfloor$，彼此是平移后的共轭。取 $0<\epsilon_0<1/10$，$d=1/2-\epsilon_0$。对任意固定 $C_0$，当
$$
          L_0\le L\le C_0\log R
$$
时，以 $R'=LR$ 作格距分母应用[单层乘子局部荷 (1)](causality.md#真空交换子)。两片都放在直径小于 $\epsilon_0/10$ 的固定物理方块中，第一只中心为零，第二只中心为 $e_1$。取空间切口在第一片附近为一，第二片附近为零，梯度支在第一坐标 $1/2$ 的 $\epsilon_0/4$ 邻域及远处侧壁。取 $L_0$ 足够大保证同一几何的支撑余量，包含小时间局部荷所需的直径比例。各常数及快速误差可统一。

在此单位下的窄高斯平滑满足
$$
         \Re\langle\Omega,A^\circ B^\circ\Omega\rangle
                     \ge c_{\epsilon_0}\,e^{-(1+\epsilon_0)L}.       \tag{2}
$$
先不作平滑。$w_R(p)=E[A B]$ 是沿第一空间轴的正转移矩。$p$ 减去片宽后是两片的真空间距，因片的中心反射对称，原格矩可以逐步取，且至多一。对固定 $L_0$，已有 $w_R(\lfloor L_0R\rfloor)\ge c e^{-L_0}/L_0$。取 $L_0$ 足够大，按 $\log w_R$ 的凸性从片宽与 $L_0$ 之间的割线向外延长，得 $w_R(p)\ge c_{\epsilon_0}e^{-(1+\epsilon_0)L}$。片宽处的上盖一足够。

此处需要比定性收敛更强的高斯比较。置 $\ell'=\log R',\ a=(\ell')^{-2}$。$W(z)=\langle\Omega,A e^{-z R'H}B\Omega\rangle$ 于 $\Re z>0$ 有界全纯。沿第一空间轴改读转移，仍有归一化后的空带至少 $1/2$。把原欧氏时间改为切向，按主支动量用复位移，在 $|\Im z|\le c$ 有另一份有界全纯函数 $Z(z)$，其中 $c>0$ 用 $|P_{\rm time}|\le C H_{\rm 横}$ 取小。$W=Z$ 于正实格网 $R'z\in\mathbb N$，$Z(0)=w_R(p)$。如[实格样本的延拓](../bound/causal.md#实格样本的全纯延拓误差)，先在固定实短段用 $c' R'$ 个零点，再向虚轴走 $O(1+\log(1/a))$ 步三圆，得到
$$
                 W(a+\mathrm it)-Z(a+\mathrm it)=O(R^{-\infty})
                                      \qquad(|t|\le c/2).
$$
两片实时间高斯合成后是对 $W(\mathrm it)$ 的标准差 $\sqrt2a$ 的一次卷积。移到 $a+\mathrm it$，删去 $|t|>c/2$ 的高斯尾，把 $W$ 换成 $Z$ 再移回。所删尾和竖边均为 $O(R^{-\infty})$。在 $Z(\mathrm it)$ 和 $Z(-\mathrm it)$ 的平均中，切向位移只使横向正谱多乘一个 $\cosh$，故平均至少 $Z(0)$。于是 (2) 的未平滑下界只损失快速误差，调整常数后仍成立。

令 $\sigma_R$ 始终用旧的 $R=1/m$ 单位。对任意实偶概率测度 $g$ 支在 $[-dL,dL]$，按 $u=t/L$ 推到新单位，代入[真空局部荷 (1)](causality.md#真空交换子)，用相同的真空 Cauchy 得
$$
          c_{\epsilon_0}e^{-(1+\epsilon_0)L}
            \le C_{\epsilon_0} L^2
                  \left(\int |\widehat g(E)|^2 d\sigma_R(E)\right)^{1/2}
                      +O(R^{-\infty}).                              \tag{3}
$$
常数与 $g$ 无关，不要求时间窗导数有界。额外的格点能差截止及高斯因子均有界，和[固定宽度的估计 (4)](front.md#取空间分隔的两片)相同。右侧 $L^2$ 来自 $O((LR)^2)$ 枚格点，已抵消 $R^2$。

## 与正时间传播比较的紧支窗

给定 $0<\eta<1/10$。对 $t=n/R\in(0,C]$，设
$$
          a_t=(1+\eta)t/\pi,\quad J=\lceil C_\eta\log R\rceil,\qquad
          \widehat g(E)=\prod_{j=1}^J \operatorname{sinc}(a_t E/j).
$$
这是均匀概率的卷积，半支撑长度至多 $a_t(1+\log J)$。对任意大的固定 $P$，$C_\eta$ 取到还依赖 $P$ 即可使
$$
                  |\widehat g(E)|^2\le C_\eta' e^{-t E}+R^{-P}
                                          \qquad(E\ge0).            \tag{4}
$$
给出常数的由来。记 $H(u)=-\log|\operatorname{sinc}u|$。有
$$
                \int_0^\infty H(u)\frac{du}{u^2}=\frac{\pi}{2}.
$$
确实把 $\log(2|\sin u|)-\log(2|u|)$ 与 $y/(\pi(u^2+y^2))$ 在实轴积分，得 $\log((1-e^{-2y})/(2y))$。首项可先把单位圆 Fourier 级数乘 Abel 因子，再用周期上的一阶收敛及 Poisson 核周期和的有界性；第二项直接伸缩并用 $u\mapsto1/u$。两边除以 $y$，令 $y\downarrow0$，左边用非负的 $H$ 和单调收敛即得。

选一个非负连续紧支函数 $h(x)\le H(1/x)$，支在 $(0,M)$ 内，积分大于 $\pi/(2(1+\eta))$。可先截断奇点及无穷端。设 $u=a_t E$。当 $u$ 充分大且 $u\le J/M$，由步长 $1/u$ 的 Riemann 和得
$$
              \sum_{j=1}^J H(u/j)
                 \ge\sum_{j=1}^J h(j/u)\ge\pi u/(2(1+\eta)).
$$
当 $u>J/M$，每一项至少为 $-\log\sup_{v\ge1/M}|\operatorname{sinc}v|>0$。故选 $J$ 的常数足够大便得 (4)。有界 $u$ 只须调整前因子。

在 (3) 取
$$
             L=L_0+d^{-1} a_t(1+\log J).
$$
它是 $O_{\epsilon_0,\eta,C}(1+t\log\log R)$。由 (4) 和格点总谱质量 $\sigma_R([0,\infty))\le C R^4$，得
$$
     c L^{-4}e^{-2(1+\epsilon_0)L}
                       \le C_\eta' R^4N_b(n)+O(R^{4-P}).
$$
这里 $e^{-tE}\le e^{-(n-1)E/R}$，$P$ 取十已足够。先取 $\epsilon_0,\eta$ 充分小使 $2(1+\epsilon_0)(1+\eta)/(\pi d)<4/\pi+\epsilon/2$，最后用剩余的 $\epsilon/2$ 吸收 $L^4$，即得法向 (1)。切向由[同半径法切向比较](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)取得，若有固定格数的平移也只需放大常数。

## 原格窄能窗

用[对数积分](budget.md#位置读数转到频率)的 $S_R$。对每个固定 $\epsilon>0$，真空单键在窄能窗内满足
$$
          \boxed{\qquad
            \sigma_R([2,2+\epsilon])\ge
                              c_\epsilon e^{-C_\epsilon S_R}.
                   \qquad}                                         \tag{5}
$$
此处无须 $S_R$ 有界。若 $R^4 N_b(\lfloor tR\rfloor)$ 只在某个固定 $t>0$ 有界，则 (5) 至多损失一个对数幂。若在任意固定正距离有界，则
$$
            \liminf_{m\downarrow0}
             \frac{\log\big(m^{-4}\nu_N([2m,(2+\epsilon)m])\big)}
                  {\log\log(1/m)}\ge0
$$
沿这份列成立，不要求无穷端的权紧性。

为证 (5)，取[移动窗](budget.md#一组移动时间窗) $v_R$，半宽 $a_R\le C(1+S_R)$。它的 $\int|\widehat v_R|^2 d\sigma_R$ 一致有界，因为 $[0,1]$ 上没有质量。且 $S_R\le C\log R$ 由原格总质量。置 $D=2+\epsilon$，选 $\epsilon_0>0$ 足够小使 $dD>1+2\epsilon_0$。取
$$
            L=C_\epsilon'(1+S_R),\qquad U=dL-a_R>0,\qquad
        \widehat g(E)=\widehat v_R(E)
                         \frac{\cos(U\sqrt{E^2-D^2})}{\cosh(UD)} .
$$
这仍为实偶概率窗。支撑按[有限传播](front.md#固定时间宽度的余弦)，非负性由一维波方程 $w_{uu}-w_{tt}=D^2 w$ 的 Duhamel 迭代，初位移非负而速度零，初始无源解及每次迭代的右端卷积都非负。于是 (3) 可直接使用。$E\ge D$ 的贡献在根号后至多 $C e^{-UD}$。选 $C_\epsilon'$ 充分大，乘以 $C_{\epsilon_0}L^2$ 后仍不足 (3) 左侧的一半。其余频率用 $|\widehat g(E)|\le1$，合并 $L^2$ 的费用即得 (5)。
