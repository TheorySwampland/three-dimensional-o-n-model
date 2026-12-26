# 正交硬钉后的保护及真实横向桥的双弱端估计

**研究推导，待复核。** 本页先在有限铁磁 XY 图中计算。各顶点的半径 $p_i\in[0,1]$ 同时进入读数、键和场。用 $X_i=p_i\cos\theta_i$、$Y_i=p_i\sin\theta_i$，非负纵场 $h$ 沿 $X$。$K_h(x,y)=\langle Y_xY_y\rangle_h$，$\mu_{xy,h}$ 是实际横向路，质量 $K_h(x,y)$。以下涉及正场时均使用[真实抽路](../arm/vacuum.md#记号与抽路)。以 $T_i$ 记路在 $i$ 的绝对时间，平方半径按时间相减。

## 完整格块的保护

给定点集 $B$，$\mathcal E_B$ 表示带场配对中全部场腿之间的路均未经过 $B$，首尾同样计入。给 $h$ 和 $v=\lambda\mathbf1_B$ 两组非负场标，令
$$
      T_B(h)=\lim_{\lambda\to\infty} h^{\mathsf T}K_{h+v}v
$$
在未减弱单位半径的图中计算。实际应用可以只取最大允许的半径和耦合，或取每个 $\lambda$ 的共同上界。由[相位曲率单调性](../../lee/phase/rayleigh.md)及[正交场的切线比较](../arm/orthogonal.md#角配分的切线)，在任意进一步削弱后有
$$
     \boxed{\qquad
            \Pr_h(\mathcal E_B)\ge I_0(2T_B(h))^{-1}.
     \qquad}                                                       \tag{1}
$$
$I_0$ 是修正 Bessel 函数。不要求 $B$ 与场的支撑分开。

确实，令 $D_p(v)=\langle e^{Y_v}\rangle_{p,0}$ 用当前半径下的零场测度。按[先抽全部场路](../pole/unmarked.md#先抽场路)，记抽完后的剩余半径为 $p'$。由于 $Y$ 模式不能与 $X$ 场腿直接配对，
$$
       I_0(2 T_B(h))^{-1}
        \le\frac{\langle e^{Y_v}\rangle_{p,h}}{D_p(v)}
        =\mathbb E_{p,h}\frac{D_{p'}(v)}{D_p(v)} .                   \tag{2}
$$
右边比值逐份不超过一，由 Ginibre 或指数的非负 Fourier 系数。在 $\mathcal E_B^c$ 上有 $\sum_{i\in B}p'_i<\sum_{i\in B}p_i$，因为一次真实停留消耗严格正时间。在任一固定有限图，$\lambda^{-1}\log D_p(\lambda\mathbf1_B)\to\sum_{i\in B}p_i$，由连续指数最大值及正密度。故右边比值在 $\mathcal E_B^c$ 上趋零，由有界收敛即得 (1)。保护损失对小曲率至多是二次。以一枚公共自由角 $\star$ 接场时，同一操作也可由[删去全部触及 $\star$ 的圈](../winding/soup.md#硬删除和真正的首次触及)描述，这里不需要先数这些圈的条数。

特别地，用两端各接成公共角后的点积 $\tau(B,h)$ 检查时，由[相对角 (2)](../../lee/phase/angle.md#定理)，只要 $\tau(B,h)$ 一致离开一，(1) 就给正常数。若 $h=h_1+h_2$，还可用
$$
       \delta=\exp\!\left(-\sum_i h_{1,i}m_i(h)\right)
                                I_0(2T_B(h_2))^{-1}                  \tag{3}
$$
作保护常数。只保留无 $h_1$ 腿的表，费用是场配分比，积分一次磁化并用 Ginibre 即得。$m_i(h)$ 可在削弱前取上盖。这样可去掉总期望标签数有界的近处场。

记 $W_h(xu\mid yv)$ 为四枚横向腿中指定 $x$ 与 $u$、$y$ 与 $v$ 配对的贡献，亦即
$$
               W_h(xu\mid yv)
                        =\int K_{p(\gamma),h}(y,v)\,d\mu_{xu,h},
$$
$p(\gamma)$ 是抽掉该路后的半径。记 $L_{p,h}(F)$ 为一条或多条指定配对的实际横向路上，非负函数 $F$ 对其未归一测度的积分，只读步列及各次绝对时间。那么由[交换抽路次序 (2)](../pole/unmarked.md#先抽场路)
$$
   \delta L_{p,h}(F)\le
        \mathbb E_{p,h}\left[\mathbf1_{\mathcal E_B}L_{p',0}(F)\right]
                               \le L_{p,h}(F).                       \tag{4}
$$
这里的 $p'$ 由只带原场的配对产生。左侧用先抽指定配对时，场路所在的图可能已经按全部这些路的时间削弱，但 (3) 统一适用。对任一份已保护的 $p'$，$B$ 中全部半径仍为初值。

## 直接读正场中的一访

回到三维最近邻自由 XY 的 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)。取边长 $s$ 的立方格块 $Q$，$B$ 包含其 $Ls$ 邻域，$L$ 是充分大的固定数。$B$ 中初始普通图完整、单位半径，外部可任意减弱。设 (3) 有统一正常数下界。给定任意非负端 $x,y$，记
$$
 \begin{gathered}
     b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle_\infty,\qquad
     g_s=a_s^2=\langle z_0\bar z_{s e_1}\rangle_\infty,\qquad
     \Gamma_s=s^3b_s,\qquad Z=\sum_{i\in Q}T_i/\Gamma_s,\\
     l_i=\int T_i\,d\mu_{xy,h},\qquad
     H_\perp=\int Z\,d\mu_{xy,h},\qquad
     A_\perp(f,g)=W_h(xf\mid yg)+W_h(xg\mid yf).
 \end{gathered}
$$
$z$ 是单位复自旋，下标 $\infty$ 是撤场的全格自由态。下列各式的常数允许依赖 $\delta$ 的下界。$f,g$ 为任意支在 $Q$ 且逐点至多 $C/s^3$ 的概率，$C$ 固定。则
$$
   \boxed{\qquad A_\perp(f,g)\asymp g_s H_\perp,\quad
           l_i\ge c b_s H_\perp\quad (i\in Q).
   \qquad}                                                         \tag{5}
$$
取 $0<\zeta<1-2D_2/3$，$0<\alpha<D_2-2\Delta$，$\kappa=\alpha\zeta/[3(1+\zeta)+\alpha\zeta]$。对 $E\subseteq Q$，固定 $p>1-\kappa$，有
$$
 \begin{aligned}
    \sum_{i\in E}l_i&\lesssim_\zeta
          (|E|/|Q|)^\zeta\sum_{i\in Q}l_i ,\\
    \int Z^p\,d\mu_{xy,h}&\lesssim_p H_\perp,\qquad
    \mu_{xy,h}\{Z\ge c\}\asymp H_\perp ,\\
    \int Z\mathbf1_{\{Z\le t\}}\,d\mu_{xy,h}
                              &\lesssim t^\kappa H_\perp \quad(0<t\le1).
 \end{aligned}                                                      \tag{6}
$$

事实上，在每张保留 $B$ 的零场图上，将复普通桥改成单色单位只差因子二。对 $A_\perp(f,g)$，零场中有
$$
            C(x+y-f-g)=4[W_0(xf\mid yg)+W_0(xg\mid yf)],
$$
简写 $f,g$ 各自按一枚负标签求和。同号复腿不能相接，每对异号给二，故等式精确。于是[两窗和一访 (1)](loss.md#结论)、[小集及单点 (1)](root.md#结论)、[真实时间的两尾 (1)、(2)](low.md)依次在每份余图上应用。对单路和双路分别使用 (4) 的两侧即可。特别右边没有另计任何从共同自由点回到自身的路。

## 任意弱腿到实际全场

令 $f$ 为 $Q$ 上均匀概率。取第二端 $y=h$。由 (5) 及当前图的 Ward 恒等式，
$$
   \boxed{\qquad
        H_\perp\asymp g_s^{-1}
            \int m^{p(\gamma)}_f\,d\mu_{xf,h}
          \ \lesssim\ g_s^{-1}m_f K_h(x,f).
    \qquad}                                                        \tag{7}
$$
这里 $m^{p(\gamma)}_f=K_{p(\gamma),h}(f,h)$，上界用 Ginibre。若 $m_x>0$，记 $J=K_h(x,f)/(a_s m_x)$。则对每个 $p>1-\kappa$，
$$
           \frac{\int Z^p\,d\mu_{xh,h}}{m_x}
                              \lesssim_p (m_f/a_s)\,J .              \tag{8}
$$
在另有 $\max_Q m_i\le\epsilon a_s$ 且
$\sum_i f_i\langle z_i^2\rangle_h\ge c_0 b_s$ 时，$H_\perp/m_x\gtrsim J$，由[换腿下界 (3)](continuation.md#用真实横向核换一次端)及弱窗内单点下界得到。因此真实归一路在 $Z\ge c$ 上的概率与 $J$ 可比。这里 $\epsilon$ 是固定充分小的数。

两端都取 $h$ 时，$l_i=2\langle z_i^2\rangle_h$ 且 $W_h(hf\mid hg)=\langle z_f z_g\rangle_h$，后一式把两枚同号复腿都接到实际场腿，另一种读法即 (7) 的积分。故正场也有
$$
           \operatorname{Av}_{i\in Q}\langle z_i^2\rangle_h
                 \asymp (b_s/g_s)\,\langle z_f z_g\rangle_h         \tag{9}
$$
对 (5) 的概率窗 $f,g$ 成立。

## 曲率假设的范围

有[标准柱曲率界](../../os/vector/twist.md)时，若 $h$ 在 $B$ 的足够大固定倍内逐点不超过 $C_0/(s^3a_s)$，则 (3) 有仅依赖这些常数的正常数下界。事实上将该固定倍内的场取作 $h_1$，再把其中靠外界的部分划给 $h_2$，使 $h_1$ 各点仍有尺度 $s$ 的弱场邻域。全正单臂上界和盒内线性响应给 $m_i(h)\lesssim a_s$ 在 $h_1$ 支撑成立，见[近场标签及远场](../pole/unmarked.md#未碰过的窗口)。和式因而有界。其余标签与 $B$ 分离，由[固定比例的曲率分片](../../lee/series.md#串联与分片)给 $T_B(h_2)\lesssim1$。不预设柱曲率界时，(5)–(9) 仅在有 (3) 的保护下使用。
