# 若角测量不把单磁态带走

**条件推导，待复核。** 取[一磁腿方向读数](collider.md)所用的共形 XY 磁场与双锥时间片，$1/2<\Delta<1$。本页临时加一个前提
$$
       \mathcal E(f)\big(\mathcal H_\phi\cap\operatorname{Dom}H\big)
                  \subset\mathcal H_\phi \quad(f\in C(S^1,\mathbb R)).
                                                                    \tag{1}
$$
其中 $\mathcal H_\phi$ 是任一固定磁分量的单腿空间。内部转动与切口模群对易，亦与球反演对易，故 (1) 适用于每个分量。下文证明，在 (1) 下，每个实时间磁矩的动量转移必按同一速度分组守恒。下一页由此[排除非高斯场上的 (1)](leak.md)。

## 两个方向读数的多项式

角测量沿用[正能量及其第一矩](profile.md#物理能量与方向)。令 $k=(E,p_1,p_2)$，$m^2=E^2-|p|^2$，$A=(p_1^2-p_2^2,2p_1p_2)$。取二阶圆谐波 $h=(\cos 2\theta,\sin 2\theta)$。在 (1) 下，$E>|p|$ 的单磁空间上 $\mathcal E(h)$ 作用为乘子
$$
                 d_h(k)=A\,\frac{E+2m}{(E+m)^2}.
$$
确实 $1/(E-p\cdot n)$ 的 $l$ 阶复圆矩为 $m^{-1}((p_1+i p_2)/(E+m))^l$，$l\ge0$，由圆盘 Poisson 核展开。取 $l=2$，对 $E$ 微分再乘 $-m^3$ 即得。于是以 $\omega=d_h(k)$，有下列多项式关系
$$
 \boxed{\begin{aligned}
 A_2\omega_1&=A_1\omega_2,\\
 \left\{|p|^4\omega_j-A_j(E^3-3Em^2)\right\}^2
                   &=4A_j^2(m^2)^3,\qquad j=1,2 .
 \end{aligned}}                                                     \tag{2}
$$
这里使用 $(E-m)^2(E+2m)=E^3-3Em^2+2m^3$。多项式不必在真空上出现每一个根。关键在于 (2) 同时约束**任意两端谱点间的一腿转移**。

## 从真空到任意两端

写 $T_x=e^{i(x_0 H-\mathbf x\cdot\mathbf P)}$，$V_s=\exp(-i s\cdot\mathcal E(h))$。取一枚紧支实 Gevrey 磁窗 $F$，阶数在 $1$ 与 $1/\Delta$ 之间。研究
$$
             B(x,s)=T_x V_s\phi(F)V_s^*T_x^* .
$$
它在光滑能量域 $\mathscr D_\infty$ 上可任意次微分。用[逐能量带磁场界 (3)、(4)](../modular/local.md#两端留白)及 $|\mathcal E(h_j)|,|P_j|\le H$ 即得。以 $e^{i(k\cdot x-\omega\cdot s)}$ 为波，$k\cdot x$ 用 Minkowski 号差。把 (2) 的各式两端相减记为 $p(k,\omega)$。则
$$
                 p(\mathrm D_x,\mathrm D_s) B(x,s)=0                \tag{3}
$$
在 $\mathscr D_\infty$ 上成立。$\mathrm D$ 表按上述波读出相应变量的微分算子。先作用在真空上，由 (1)、(2) 确实为零。

说明提升。先取 $F$ 支在 $(0,1,0)$ 的小邻域，反演像也在该处附近，故与过去尖端 $0$、未来尖端 $(1/a,0)$ 的双锥严格类空，$a$ 取充分大。此处的球反演在类空图内，不经过无穷远，按[模几何的换图](profile.md#物理能量与方向)和共形协变作用。故对充分小的 $x$，$T_x\phi(F)T_x^*$ 从属于 $\mathcal I\mathcal A_a'\mathcal I$。对充分小的 $s$，[连续切口的平移 (1)](profile.md#结论)将此代数送到
$$
          \mathcal I\mathcal A_{a+s\cdot h}'\mathcal I
                      \subset \mathcal I\mathcal A_{a+1}'\mathcal I .
$$
因 $T_x,V_s$ 对易，$B(x,s)$ 遂与 $\mathcal I\mathcal A_{a+1}\mathcal I$ 中一切有界算子强交换。

后一代数中有一列作用真空后在光滑能量域的全部图范数下稠密的测试。取 $\mathcal A_{a+2}$ 的一个严格紧内双锥中有界元，先以 $\mathcal I$ 共轭，再按物理时间作小支撑光滑卷积。球反演内对应小特殊共形变换，故仍属指定代数。稠密性先用内双锥真空循环性，在固定卷积下可从 Hilbert 空间收敛得到任意图范数收敛，再撤去卷积。

对每个上述有界元 $C$，$B(x,s)C\Omega=C B(x,s)\Omega$，在原点取多项式微分，得 (3) 在 $C\Omega$ 上成立。再用图连续性及酉共轭平移所有参数，得整条 (3)。任意紧支 Gevrey 窗可用小窗平移及有限剖分，光滑或 Schwartz 窗可按[磁场的能量带界](../modular/local.md#两端留白)逼近。

令 $\Lambda$ 为任一正时向连通 Lorentz 变换，$\rho(\Lambda)\nu=(\Lambda_*)_*(c_\Lambda\nu)$ 用[静止方向的记号](collider.md#静止方向)。对两端之间的角测量差 $\nu$，(2) 同时约束
$$
                 \big(\Lambda k,\ (\rho(\Lambda)\nu)(h)\big).
                                                                    \tag{4}
$$
事实上将 $h_j$ 换为 $n\mapsto c_\Lambda(n) h_j(\Lambda_*n)$，将微分变量 $k$ 换为 $\Lambda k$。在真空上因单磁乘子协变仍有 (2)，其余提升逐字成立。

## 磁矩的频率

对任一磁 Wightman 矩，按从左至右给各腿配频率 $k_i$，相位 $e^{ik_i\cdot x_i}$。在其 Fourier 支撑的**每一点**有有限份正圆测度 $\mu_0,\ldots,\mu_l$，满足
$$
 \begin{aligned}
       \mu_0&=\mu_l=0,\qquad \nu_i=\mu_{i-1}-\mu_i,\\
       k_i&=\int (1,n)\,d\nu_i(n),\\
       \big(\Lambda k_i,\ (\rho(\Lambda)\nu_i)(h)\big)
        &\text{ 满足 (2)，对全部 }i,\Lambda .
 \end{aligned}                                                       \tag{5}
$$

先取有限张 Lorentz 表。在每个槽给同一张测试表的角能量加独立共轭参数。联合温和分布的 Fourier 支撑在逐槽联合谱之差内。为看清这一点，可先用紧支 Gevrey 窗作各枚磁腿，再在相邻槽间截到有限能带，所有矩阵因子即有界。取各带上平移及角读数的共同谱分解，细分有限小格后将指数替换为每格的一点值，所得支撑结论对有限和显然。格宽趋零，对参数有界集一致收敛，因原指数范数为一且磁因子有界，可按温和分布取极限。去能带截断也如此，只需逐槽用 $\mathscr D_\infty$ 上的连续性，各指数保持全部能量范数。再让磁窗趋于点时，用原磁场分布的逐槽卷积。等价地直接在各点槽间插有限能带，频率支撑论证不变，对参数涂抹后分部积分给任意阶带间衰减，故去截断仍成立。

在相邻槽间的联合谱点上，[正测度表示](profile.md#物理能量与方向)给出 $\mu_i$，其质量是累积的时频 $-\sum_{j\le i}k_{j0}$。在各腿 $k_i$ 的紧集上，测度质量有界，弱极限亦可选取，故支撑的闭包无需另计逃逸谱。由 (3)、(4) 独立用于每个槽，联合支撑还满足所有指定的多项式。在角参数为零处限制，支撑至多投影到各 $k_i$ 上，因为在 $k_i$ 紧集内，所有角频率已有统一有界的支撑。具体可先在这些物理频率上涂抹，再对角参数取近似恒等核，得到原 Wightman 矩。最后取 Lorentz 群的一列可数稠密表，有限子表的正测度选择由弱紧性和连续性给出 (5)。

## 每一腿的有号方向测度

对 (5) 任一 $k_i=k\ne0$，写 $\nu=\nu_i$。则 $k$ 因果，且
$$
      \boxed{\quad \nu=E\,\tau_v,\qquad v=p/E,\qquad
      \tau_v=
       \begin{cases}
           (1-|v|^2)^{3/2}(1-v\cdot n)^{-2}\,d\theta/(2\pi)
                                                & |v|<1,\\
           \delta_v                              & |v|=1.
       \end{cases} \quad}                                           \tag{6}
$$
确实 $m^2<0$ 时 $A$ 至少有一个非零分量，(2) 的右侧严格负，矛盾。$m^2>0$ 时，把 (2) 用到 (4)，下式右端取变换后的 $E,p,A$，
$$
               (\rho(\Lambda)\nu)(h)
                        =\frac{A}{|p|^4}
                              (E^3-3Em^2\pm2m^3),\qquad p\ne0 .
$$
其中符号由两分量的共线关系共同选取。符号只能连续选择，且令 $p\to0$，左端保持有界，故只能是 $\operatorname{sgn}E$。从任一个非静止系，均可沿相应推进径直走到静止而途中不经过静止，因此这也决定了任意系。$m^2=0$ 时两式相同。

所得恰是 (6) 的二阶圆矩在所有 Lorentz 系中的值。类时情形用单磁密度的协变及奇延拓，零向直接用 $\rho(\Lambda)$ 作用于原子。最后，所有 Lorentz 系的二阶圆矩连同仿射矩唯一确定测度。事实上绕圆转动给每一频率的两分量，沿第一轴推进在测试上给无穷小元
$$
            Lg=\cos\theta\,g-\sin\theta\,g',
    \qquad L e^{ij\theta}
       =\tfrac{1-j}{2}e^{i(j+1)\theta}
                        +\tfrac{1+j}{2}e^{i(j-1)\theta}.
$$
故 $j=2$ 的轨道连同仿射函数的闭线性张成含全部三角多项式，证明 (6)。

不同 $v$ 的 $\tau_v$ 在任一有限表上线性无关。先去掉不同的原子。对开圆盘内 $v\ne0$，密度在 $z=e^{i\theta}$ 上是有理函数，在盘内有二阶极点
$$
                  z=(v_1+i v_2)/(1+\sqrt{1-|v|^2}),
$$
位置彼此不同。最后 $v=0$ 只给常数。因 $\sum_i\nu_i=0$，若没有零频率，则每个相同速度组中 $\sum_{i:\,v_i=v}E_i=0$，即各组分别守恒。若有零频率，本页不规定它的角读数。

这条结论也适用于截断矩的 Fourier 支撑。每一分拆项只在各个子表上使用上述约束即可。这里的多项式方法得到的限制比排除类空转移更强。关于后一类条件与广义自由场的经典联系，参见 [Greenberg 关于动量开集上消失的场](https://inspirehep.net/literature/1110716)。下页用分组守恒直接论证。
