# 正质量时任一运动壳窗都保留多项式单磁谱权

**研究定理，推导待复核。** 在[无柱低能色散支撑](dispersion.md)的假设下再取 $\mu>0$。令 $\nu_R$ 是未归一单点 $Z_0=e^{\mathrm i\theta_0}$ 的平面转移正谱，以 $R E,R\mathbf p$ 作物理单位。取任意固定 $\mathbf v\in\mathbb R^2$，$O$ 为 $(\sqrt{\mu^2+|\mathbf v|^2},\mathbf v)$ 的任一开邻域。则有固定的 $C<\infty$ 使
$$
                         \boxed{\quad
                            \nu_R(O)\ge R^{-C}
                               \quad(R\text{ 充分大}).
                                \quad}                             \tag{1}
$$
常数依赖 $\mu,\mathbf v,O$，一荷任一符号均可。它给格距依赖的谱滤波留出余量。没有给通常磁归一后非零的下界，不必假设临界柱有界。

## 实平面片与小窗之间的指数比较

本节 $\nu_R$ 已按物理单位推前，写 $(E,p_x,p_y)$ 为其变量。以 $Q$ 表另一动量 $p_y$ 在固定 Borel 集中，也可无限制。给 $\kappa>0$、$a\in\mathbb R$ 及固定开集 $O$。设对充分大的 $R$，在足够小而固定的原格能量截止 $E\le b_* R$ 内，
$$
      (E,\mathbf p)\in Q\setminus O
       \quad\Longrightarrow\quad
                   E\cosh a-p_x\sinh a\ge\kappa+\eta               \tag{2}
$$
对某个固定 $\eta>0$ 成立。另设
$$
         \nu_R(Q\cap\{E\le\kappa+\eta/16\})\ge R^{-C_0}.           \tag{3}
$$
则 $\nu_R(Q\cap O)\ge R^{-C_1}$，常数充分大即可。

采用[复快度的大盘拼接](../../../ising-to-o-n/work/xy-cft/modular/vector.md#复快度的任意大固定圆盘)，在 $a$ 附近及零点均用原轴读。固定局部函数为 $Z_0$，范数至多一，所以全纯函数 $G_N$ 的上界及指数相合常数均与格距无关。第三轴指标在固定格距用 $P_y\in Q/R$。按[实快度逆向传递](dispersion.md#第三动量带上的最低能量)，先取 $a$ 的小圆盘，再让外半径足够大，最后缩小 $b_*$。设 $N=\lceil B R\log R\rceil$，若在小圆盘上写 $\zeta$ 为复快度，则
$$
    G_N(\zeta)=
       \int_{Q,\ E\le b_*R}
             e^{-(N/R)(E\cosh\zeta-p_x\sinh\zeta)}d\nu_R
                               +O(e^{-cN}).
$$
因低能轴向谱锥，实部代价始终非负，在 $Q\setminus O$ 内至少为 $\kappa+\eta/2$。所以若 $\nu_R(Q\cap O)<R^{-C_1}$ 且 $C_1>B(\kappa+\eta)+1$，小圆盘内 $|G_N|\le C R^{-B(\kappa+\eta/2)}$。使三圆估计在原点的小圆权重足够接近一，得
$$
                  |G_N(0)|\le C' R^{-B(\kappa+\eta/4)} .
$$
但原点低能积分非负，由 (3) 至少为 $c R^{-C_0-B(\kappa+\eta/16)}$。在所有复盘和能量截止选好以后再取 $B$ 充分大，使 $3B\eta/16>C_0+1$，矛盾。这里不对由局部函数定义的谱测度作连续 Lorentz 变换。

## 静止点和两次选择

先证明对任意 $\epsilon>0$，
$$
               \nu_R\{E\le\mu+\epsilon\}\ge R^{-C_\epsilon}.
$$
取 $N=\lceil B R\log R\rceil$，由[层和及轴向下界 (1)](../mass/annulus.md#下限和可用的上界)，
$$
       \int e^{-N E/R}d\nu_R=g_{b_R}(N)
                             \ge c N^{-2}e^{-N m_{\rm ax}(b_R)} .
$$
$\mu>0$ 确保 $N$ 至少为实际相关长度的固定倍数。积分在所求窗外至多 $R^{-B(\mu+\epsilon)}$，因为原向量范数为一。取 $B$ 足够大，得到所需下界。由[带质量联合谱锥](cone.md)，能量窗可取至使两个物理动量都落入任一给定零邻域。

先取 $\mathbf v=(p,0)$，$p=\mu\sinh a$，$Q$ 无限制，$\kappa=\mu$。对 $\mathcal B_\mu$ 上的 $(E,\mathbf p)$，$E\cosh a-p_x\sinh a$ 的最小值恰为 $\mu$，等号只有目标点。因此对每个给定 $O$ 都有某个 $\eta>0$ 使 (2) 成立。若失败，由轴向低能谱锥可从代价有界的坏点取物理能量和动量有界的子列，极限必须落在 $\mathcal B_\mu$ 内且在 $O$ 外，矛盾。小截止可先取至使代价至少 $c_a E$，其后再缩小不妨。(3) 由静止点给出，故取得第一轴的 (1)。

现取 $\mathbf v=(p,q)$，$\kappa=\sqrt{\mu^2+p^2}$，$q=\kappa\sinh a$，交换两轴，以 $Q$ 限制第一物理动量在 $p$ 附近。在第一动量**等于** $p$ 的 $\mathcal B_\mu$ 截面上，第二轴的快度代价最小值为 $\kappa$，等号只有当前目标。故存在一个充分小的固定第一动量开窗及固定 $\eta>0$，使 (2) 成立，否则再由紧性和质量锥取极限。第一轴已经给 $(\kappa,p,0)$ 任一小邻域多项式谱权，应用于 $Q\cap\{E<\kappa+\eta/16\}$ 即得 (3)。第二次应用前节，完成 (1)。

若所给原列 $\mu=0$，[无柱色散支撑](dispersion.md#零质量时先做很小的有向运动)用多份荷的原格相加仍给全部支撑点。该做法本身不保留单磁腿的多项式谱权。
