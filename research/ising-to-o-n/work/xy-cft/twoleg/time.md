# 三个超一次增长尺度上的单根时间比较

**原格条件推导，待复核。** 采用[二荷纪录上的单根命中 (1)](density.md)的三维最近邻铁磁 XY、$\beta_\chi$、有限图、非负纵场 $h$、外根 $x$、$F=F_s$、$u_s=X_s/s^3$ 与 $A_L(s)$。取二进半径 $s>t>r$，$K=s/t$，记 $g_l,b_l$ 为全格零场点积轴值与二荷轴值平方根，$q_l=b_l/g_l,\ \Gamma_l=l^3 b_l$。固定 $C_0\ge1$、$0<\eta\le1/2$，设
$$
        X_i/X_l\le C_0(i/l)^{1+\eta}
                   \quad(1\le i\le l,\quad l=r,t,s).               \tag{1}
$$
固定 $C_1\ge1$，另要求
$$
                        r\le s K^{-B},\qquad q_r\le C_1 q_t .       \tag{2}
$$
$B$ 取充分大的固定数，$L$ 取充分大的固定整数，均可先按 $\eta,C_0$ 选择，$r$ 是[停后体积估计](volume.md)中的短偶极长度。没有假设高斯性或非高斯性。

## 结论

存在固定 $D_0,K_0$ 使得在 (1)–(2) 下，
$$
 \boxed{\qquad
           A_L(s)\le\max\{K^{D_0}, K^{-1/30} A_L(t)\}
                     \qquad(K\ge K_0).
       \qquad}                                                     \tag{3}
$$
$K_0$ 允许依赖 $C_1$。本页用于[磁矩损失比较](jump.md)中 $q_t/q_r$ 尚未降到小量的情形。这里 $K$ 可以随半径增长，$D_0$ 不追求最小。

## 对两种路用同一份停止规则

若 $A_L(s)$ 超过 $K^{D_0}$，取一份有限图满足
$$
    X=G(x,F)>0,\qquad
    P=\mu_{xh,h}\{\text{命中 }Q_s\}\ge A_L(s) f X/(2u_s).
$$
这里 $G$ 是本图撤场点积，$0<f\le\sqrt{u_s}$ 是 $Q_{3s}$ 上的实际磁化上盖。由 (1) 及[普通到二荷纪录 (1)](../winding/record.md#两方向的纪录传递)，三处各有 $g_l\asymp u_l$ 与 (1) 所需的二荷历史上界，即[弱磁区的条件 (1)](field.md)。固定倍率内两种轴值也可比。

对 $z\in t\mathbb Z^3\cap Q_{2s}$ 写 $V_z=Q_{3t}(z)$，也用作均匀概率。由滑动红外 $f^2\le u_s\lesssim K^{-1}g_t$，故 $K$ 充分大时，[确定小例外集 (14)](field.md#任意弱根与确定的小例外集)可用于每座 $V_z$。取 $R=K^B$，把各例外集取并记为 $E$，各 $V_z$ 的并记为 $V$。于是
$$
 \begin{split}
        |E|&\lesssim s^3 K^{-B},\\
        \int T_{V\setminus E}\,d\mu_{xh,h}
         &\lesssim K^{B}\frac{f\,\Gamma_t}{u_t}
                                      \sum_zG(x,V_z)\\
         &\lesssim K^{B+2}\frac{f X}{u_s}\,\Gamma_t .
 \end{split}                                                       \tag{4}
$$
最后一步用各窗重叠有界，$\sum_z G(x,V_z)\lesssim K^3 X$。

在实际全场路和撤场普通桥上都只在下列两个量同时低于门槛时入选新窗，
$$
      C_h(F-F)-C_h^p(F-F)<c_* K^{-6}u_s,\qquad
                 T_{V\setminus E}^{\rm 已读}<\Gamma_t .             \tag{5}
$$
$p$ 为当前剩余振幅。左侧第一项用真实纵场读，即使在撤场普通桥上也如此。停止取首次在到达步发现 (5) 不成立的时刻，不读这一次停留，若没有后继到达步则在路末停止。由[真实全场路的磁矩损失 (4)](grid.md#共用的磁矩)和 (4)，在 $\mu_{xh,h}$ 中直到末时 (5) 仍成立的命中部分至少有 $P/2$，只需先固定充分小的 $c_*$，再取 $D_0>\max\{6,B+2\}+1$ 及充分大的 $K_0$。

## 普通桥的时间下界

按[网格首入 (6)–(8)](grid.md#每座网格盒的第一份前缀)，每座窗只在首次进入 $Q_{(L+1)t}(z)$ 时考虑，满足 (5) 且累计权尚未达到 $\delta K$ 时入选。同一步达到累计门槛时仍可收完同入的窗。取
$$
          w_z=\min\{1,(2-|z|_\infty/s)^4\}.
$$
令 $y$ 为该次到达位置，$p$ 为此前的余振幅，
$$
    a_z=G^p(y,V_z),\qquad b_z=G^p(y,F),\qquad
    B_z=\mu^p_{yh,h}\{\text{后段命中 }Q_t(z)\}.
$$
$\int_* d\alpha_0$ 对各入选中心在不含后段的撤场首入权下积分，乘 $w_z$ 求和。由[跨尺度的前缀式 (8)](jump.md#用普通行和做-gram-估计)同一证明，
$$
     B_z\le A_L(t) f a_z/u_t,\qquad
     \int_* B_z\,d\alpha_0\gtrsim K P,\qquad
     \int_* b_z\,d\alpha_0\lesssim K X .                           \tag{6}
$$
只用 (5) 的第一项就有[保留远端 (7)](jump.md#盒单位下的磁矩损失)，因为 $X_t/X_s\lesssim K^{-1-\eta}$。窗内完整，故[普通行下界 (2)](../column/pair.md#普通行下界)适用。对 (7) 选出的未重新归一的终点权 $F'$，按[普通行和的 Gram 估计](jump.md#用普通行和做-gram-估计)得
$$
   c(a_z u_s)^2\le C b_z u_t C_0^p(2V_z-y-F').
$$
$C_0^p$ 为撤场荷矩。这里 $2V_z$ 表两枚独立的同号样本。现在使用[两弱端时间 (5)](../column/record.md#单个纪录内的两弱端时间)在[任一合格半径](../column/pair.md#消去已释放的辅助偶极)上的版本，
$$
    \int (T_{V_z}/\Gamma_t)\,d\nu^p_{yF}
              \gtrsim C_0^p(2V_z-y-F')/u_t
              \gtrsim \frac{(a_z u_s/u_t)^2}{b_z}.                  \tag{7}
$$
$\nu^p_{yF}$ 是余图的零场普通桥，$T_{V_z}$ 是这条后段的实际时间。这里仅用 $t$ 单独的合格性，不用两尺度的磁矩损失。取端点 $F'$ 时它在窗外，放大至 $F$ 只用时间非负。$b_z=0$ 时商为零。

在原图的撤场普通桥 $\nu_{xF}$ 上，令 $Z$ 为入选窗的 $\sum_z w_z T_{V_z}/\Gamma_t$，各项从自己的首入时刻开始计时。把 (7) 分别在各窗的首入前缀上求和，用 (6) 和 Cauchy，
$$
 \begin{aligned}
       \int Z\,d\nu_{xF}
          &\gtrsim \left(\frac{u_s}{A_L(t)f}\right)^2
                                       \frac{(K P)^2}{K X}\\
          &\gtrsim K X\,[ A_L(s)/A_L(t)]^2 .                       \tag{8}
 \end{aligned}
$$

## 停前和停后

在 $\nu_{xF}$ 除以质量 $X$ 的概率下，由[任意自选小集 (2)](../virial/adaptive.md)在初始步取确定集合 $E$，有
$$
       \mathbb E T_E\lesssim (K^{-B}+1/s)^\gamma\Gamma_s
                             \lesssim\Gamma_t ,
$$
末步用 $s\ge K^B$、$\Gamma_s/\Gamma_t\lesssim K^2$ 和充分大的 $B$，如[停后时间 (3)](volume.md#在两个半径之间保留普通二点的下降)。故 $E$ 对 $Z$ 的全程期望贡献有界，由网格重叠有界。停止以前其余部分只需按 $\Gamma_t+1$ 支付，因为检查 (5) 前的一次停留至多额外消耗一份时间。即使在路末没有再检查，结论也相同。

在停止的到达步，入选位置已知，给点 $i$ 的权为 $\sum_{z\ \mathrm{入选}} w_z\mathbf1_{i\in V_z}$。逐点有固定上界，权和至多 $C Kt^3$。按[停后真实时间 (2)](volume.md#结论)取 $\epsilon=1/70$，得到
$$
             \int Z\,d\nu_{xF}\lesssim K^{6/7+1/70} X .
$$
若路已终止则没有停后贡献。在累计权触顶后也不再入选，延至 (5) 的停止步仍可用同一份权。和 (8) 合并，
$$
                 A_L(s)\lesssim K^{-9/140} A_L(t).
$$
取 $K_0$ 充分大即得 (3)。本页仍只对 (1)–(2) 的三枚尺度成立。
