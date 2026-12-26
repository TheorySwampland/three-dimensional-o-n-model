# 只要求二荷合格的变长尺度列

**研究推导，待复核。** 在[嵌套盒的二访下尾](branch.md)中，两种长度要求可以分开。放在前一级内部的中间半径只需一个固定空间间隙。其余级间的对数荷比可以按级取不同值。三维最近邻自由 XY 取 $\beta_\chi$，不加全格距假设。

## 输入

固定 $3/2<\rho<3$、$C_*>1$，采用[单弱腿上包络](inherit.md#传递上界)的 $\mathcal A_s,\mathcal B_s$，以
$$
            \mathcal B_s\le C_* b_s
$$
定义合格的二进半径。$g_s=s^{-3}\sum_{z\in Q_s}G_\infty(0,z)$，$d_s=b_s/g_s$。$s_0,s_j,r_j,t_j$ 均取合格且充分大的半径。按[原列的尺度条件](branch.md#结论与尺度条件)，先取足够小的 $\epsilon_*$，再给定 $\lambda_*>0$，要求
$$
          t_j/s_j\in[\lambda_*,1/100],\qquad
                              d_{s_j}/d_{t_j}\le\epsilon_*.
$$
取 $0<\eta<1$、$1\le M<\infty$ 固定。存在 $G_0,L_0$，使在以下各项成立时，仍有[二访指数下尾 (2)](branch.md#结论与尺度条件)，其常数与 $L$ 一致，
$$
 \begin{aligned}
   &100D s_j\le r_j\le e^{-G_0}s_{j-1},\\
   &L\ge L_0,\qquad L\le L_j\le M L,\qquad
                d_{r_j}/d_{s_j}\le e^{-L_j},\\
   &\log(d_{s_n}/d_{s_0})\le(2-\eta)\sum_{j=1}^n L_j .              \tag{1}
 \end{aligned}
$$
这里 $D$ 为原文的固定常数。特别在 $M=1$ 时 $r_j/s_{j-1}$ 的门槛不随 $L$ 改变。

## 合格性所给的局部估计

[多标记的一访 (1)、(3)](../../embedding/association/residence-power.md#结论)对任意这样的 $\rho$ 有效。在每个合格尺度 $s$ 上，普通轴值及真二荷的固定倍率比较成立，且
$$
    g_l/g_s\lesssim(s/l)^\rho,\quad
    \mathcal A_s\asymp g_s,\quad \mathcal B_s\asymp b_s
                                                \qquad(1\le l\le s).
$$
[历史比的单向性](../drift/ratio.md#任意前两尺度的单向界)及滑动红外给
$$
 \frac{\mathcal B_R}{\mathcal B_l}
       \lesssim \frac{\mathcal A_R}{\mathcal A_l}
       \lesssim l/R\qquad(l\le R).
$$
[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)只需二荷合格。由此[局部标记](palm.md)、[弱腿传递](inherit.md)及[本格折扣](block.md)的证明全部可用。里面的普通两点行和均在合格尺度 $s$ 上至多是 $C s^3g_s$，由定义和固定倍率比较直接得到。

说明[条件延迟](delay.md#条件延迟)的两处输入。对于其中较小的合格尺度 $l$ 及 $S\ge l$ 另一合格尺度，两普通端 $i,u$ 距离至多 $C l$，且相隔固定正倍 $l$ 或 $u$ 按至多 $C/l^3$ 的概率权平均。令 $Z$ 是落在直径 $O(S)$ 盒内的实际时间，该盒距 $i$ 至多 $C S$。则在任意进一步削弱图上
$$
                    \int Z\,d\mu_{iu}\lesssim
                             g_l\Gamma_S(l/S)^c.                   \tag{2}
$$
确实在位置 $w$ 切开，用全格一访上界，二进距离 $r=1\vee|w-i|, h=1\vee|w-u|$ 给
$C\mathcal A_{\max(r,h)}\mathcal B_{\min(r,h)}$，距离取到同档二幂。近区 $r,h\lesssim l$ 中，若 $i,u$ 分离，则较远距离与 $l$ 同阶，较近距离按 $h^3\mathcal B_h$ 求和即可。若 $u$ 取平均，则用
$$
    C l^{-3}
       \left(\sum_{r\lesssim l}r^3\mathcal A_r\right)
       \left(\sum_{h\lesssim l}h^3\mathcal B_h\right)
                              \lesssim g_l\Gamma_l .
$$
较远各档 $r\asymp h\gg l$ 的总和至多
$C g_l\Gamma_S\sum_{l\lesssim r\lesssim S}(l/r)(r/S)^{3-\rho}$，
得 (2)。

[指定双荷损失 (4)](delay.md#指定双荷的近区)的近区只需 $\rho<3$ 并相应取高阶。远区用的[保留真实方向 (3)](../virial/ratio.md#定向两端)允许同一范围的 $\rho$，其中对数振荡由 $g_l/g_S$ 的向内幂界控制。故在 (1) 的半径条件下，原条件延迟的 (2) 以 $G_0$ 代替 $L$ 成立。$G_0$ 的门槛只需各局部误差阈值和合格参数。

## 按每一级的对数荷比计量

将[每格的比较量 (4)](branch.md#每格共同的比较量)中的 $L$ 换为 $L_j$。有效下降步的上包络传递仍为
$$
                 R_j\le C+C e^{-(1-\zeta)L_j}R_{j-1}.
$$
用 $J_j=L^{-1}\log_+(R_j/C_1)$，原来的有效步下降 $\xi$ 不变，失效步上升至多 $M\zeta$。因此[误差累计 (7)](branch.md#单点的历史误差)及[增加次数改权 (8)](branch.md#以增加次数改权)中，只需将条件指数率写成 $c_M G_0$，其中 $c_M>0$ 与 $L$ 无关。有效且前一步 $J_{j-1}=0$ 时，所需的 $K$ 仍可统一取，因为误差比例为 $C_1 e^{-(1-\zeta)L_j}$。

除去超过 $\theta n$ 次增加或失效的记录，最后有效级 $j$ 满足
$$
 \begin{aligned}
     \log(p_j/p_0)&\le-\zeta\sum_{k\le n}L_k
                                  +(2\zeta+\xi) M L\theta n,\\
             J_j&\le M\zeta\theta n .
 \end{aligned}
$$
故用 (1) 最后一项时，最终标记上界 $C H_0$ 所乘的指数因子至多
$$
            \exp\!\left[-(2\zeta-2+\eta)\sum_{k\le n}L_k
                        +2(3\zeta+\xi)M L\theta n\right].
$$
先选足够小的 $\theta$，再选 $G_0$ 保证增加过多及失效过多的两项指数界，证明即完。对 $L$ 的要求只在包络的传递时用于吸收固定常数。
