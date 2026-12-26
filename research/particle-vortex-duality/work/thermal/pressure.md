# 两侧温窗内的环面压强和柱曲率

**条件推导，待复核。** 三维最近邻自由 XY，$\beta_c=\beta_\chi$，只假设临界[标准柱曲率](../insertion/period.md)一致有界以及[自由盒热尺度 (1)](block.md)，$d_0<2$。写 $T_R=R^3p_R$，可直接用[热单位 (7)](unit.md#最小幂包络)。本页 $\mathcal T_b(r)$ 是逆温 $b$ 下半径 $r$ 的固定端柱曲率，$P_n(b,h)$ 为边长 $n$ 立方环面的每点压强，纵场沿第一分量，$P_\infty$ 为热力学压强。取归一 Haar 测度。$v_R^2=X_R^c/R^3$ 为临界盒和定义的磁单位平方。

## 结论

固定 $L<\infty$，对全部充分大 $R$ 及
$$
                      |b-\beta_c|\le L/T_R
$$
同时有
$$
 \boxed{\begin{aligned}
       0&\le P_r(b,0)-P_\infty(b,0)\le C_L r^{-3}
                   &&(4\le r\le R,\ r\text{ 偶}),\\
             &\mathcal T_b(r)\le C_L(1+r/R)
                   &&(r\ge1).
 \end{aligned}}                                                     \tag{1}
$$
并且[纯虚化学势的每点增压](../../../ising-to-o-n/work/lee/potential.md)满足
$$
                  0\le g_b(\mu)\le C_L(\mu^2/R+|\mu|^3)
                         \qquad (|\mu|\le1) .                       \tag{2}
$$
特别若用 $\limsup_{\mu\to0}2g_b(\mu)/\mu^2$ 定义刚度上界，至多为 $C_L/R$。上述两式不使用磁尺度律。对有场压强另假设 $v_s/v_l\lesssim(l/s)^{\Delta_*}$，$\Delta_*<1$，则
$$
 \boxed{\quad
    P_\infty(b,h)-P_\infty(b,0)
           \le C_{L,A} r^{-3}
       \quad\big(1\le r\le R,\quad |h|\le A/(r^3v_r)\big).
 \quad}                                                            \tag{3}
$$
这允许 $b>\beta_c$。证明使用**真实**两侧均匀温度的普通压强。所有减除只在比较中出现。

## 环面上的热表

先在边长 $R$ 的偶环面工作。对每一对键 $e,f$，把起点位移取各坐标模 $R$ 的最短代表，读出全格临界协方差 $C_R(e,f)$。平局任选一种满足交换对称的代表。令
$$
      \mathcal E_R=\sum_e(E_e-\bar E),\qquad
      Q_{\rm per}=\sum_{e,f} C_R(e,f),\qquad t=b-\beta_c .
$$
用 $\bar E=\mathbb E_c E_e$，真空方差的记号不要求此环面配对矩阵正定。则
$$
       \mathbb E_{R,\beta_c}^{\rm per}
        \exp\!\left(t\mathcal E_R-\tfrac12 t^2 Q_{\rm per}
                              +h\sum_x s_x^1\right)
                         \le C_{L,A},
              \qquad |h|\le A/(R^3v_R).                            \tag{4}
$$
当 $h=0$ 不要求磁尺度。估计亦对指数参数复化后的模成立。

具体沿用[近热对矩形和](block.md)和[分盒预测](pair.md#用自由盒一阶范数预测多个标签)。格盒改为环上的嵌套格盒，第三近距离在环面上计算，截在 $R$。例如在每轴按 $\lfloor kR/2^j\rfloor$ 作端点，直至单点层。选中盒尺度至多 $R/M$，各选中对均可提到同一局部盒内，内部减除恰为原全格配对。跨组配对一律用 $|C_R(e,f)|\lesssim p_{s_{ef}}^2$，其中 $s_{ef}$ 为环距加一。各预测盒可取到直径小于 $R/10$ 且所有需用的切口仍嵌入。切口分片与其余记录有固定比例间隙，把每片对面扩大到本片的局部外壳，越过周期接缝的远边此时均为常数。因此联合壳律相对各自由盒边缘乘积仍只付 $C^N$，亦见[小环面上的分盒法 (3)](../shell/period.md#周期图上多份小窗)。切出的盒内正好用[积分热对 (3)](block.md#局部解析估计与二阶响应)。森林计数只用三角不等式、半径 $d$ 的格球体积至多 $C d^3$ 和每份位置表的分组唯一性。故对 (4) 的级数用[整函数系数界](block.md#恢复任意剂量与磁窗)即得。这里没有假定环面原律与全格临界态对角方差相同。

## 全格下界与跨面差

把全格分割为边长 $R$ 的格胞。每枚正向键归入起点所在胞，包括越出该胞的三组键。在一胞中仍有 $3R^3$ 枚键，记 $\mathcal E_\square$ 为其中心化总和，$Q_\square=\mathbb E_c\mathcal E_\square^2$。在有限自由盒内给不同格胞分别改变逆温，任两胞强度的混合压强导数由 Ginibre 非负。所有增量同号时，合并各胞的对数增量至少为单胞对数增量之和。减温方向也成立，因为混合项有两个负号。在大盒中只取完整胞后送盒至无穷，得
$$
    R^3[P_\infty(b,0)-P_\infty(\beta_c,0)]
       \ge 3R^3 t\bar E+\tfrac12 t^2 Q_\square -C_L .             \tag{5}
$$
确实单胞的归一分母有[真实热表正下界](volume.md#归一化和尾部)，适用于 $d_0<2$ 见[积分热对](block.md#恢复任意剂量与磁窗)。固定 $R$ 后，距大盒边界趋远的各胞单胞增量一致趋于全格值。可用有限磁字的 Ginibre 夹逼和有限维连续函数逼近。未平铺部分的边数占比趋零。

从胞到环面只改动隔着某张切面较近的键对。环距加一在 $[s,2s)$ 的此类对至多 $C R^2 s^4$，因起点距某张面至多 $2s$，第二起点有 $O(s^3)$ 种选择。原胞中这些对的距离不小于环距。由 (1) 号[尺度比较](block.md)与分盒二点界，
$$
      t^2|Q_{\rm per}-Q_\square|
       \lesssim_L (R^3p_R)^{-2}
                    \sum_{s\le C R}^{\rm dyad} R^2s^4 p_s^2
       \lesssim_L\sum_{s\le C R}^{\rm dyad}(s/R)^{4-2d_0}
           \le C_L .                                                \tag{6}
$$
这一步正好需要 $d_0<2$。两边的体积方差各自可大得多。

在临界点，[曲率与环面压强](../../../ising-to-o-n/work/continuity/winding.md#定义与判据)给 $R^3(P_R-P_\infty)(\beta_c,0)\le C$。在有任意实均匀场时，各方向传递仍为正算子，故周期压强随各边长不增，$P_\infty(b,h)\le P_R(b,h)$。把 (4)–(6) 合并，得到
$$
                       P_R(b,h)-P_\infty(b,0)\le C_{L,A}R^{-3}.
$$
对更小的 $r$，有 $|t|T_r\lesssim L(r/R)^{3-d_0}$。径为奇数的有场结论可换到固定倍率的邻近偶数径，$v_r$ 在固定倍率可比。故得 (1) 的压强部分和 (3)。

## 在有限尺度范围内反推端角曲率

须说明[同号双盖](../../../ising-to-o-n/work/embedding/cover.md)中由压强反推标准柱的步骤不需更远的温度控制。先对偶数 $4\le n\le R$。在立方环面以一轴作时间，$H(n)$ 为归一传递的 $n$ 次幂对数迹。由[热迹式 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)，$H(n)\le C_L$，同一截面下 $H(n/2)\le C_L'$，时间长度可换成邻近较小偶数。故[相同证明的 (6)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)给某个 $s_0=s_0(L)>0$ 使 $\mathbb E_{n,b}e^{s_0W_n}\le C_L$。只用该截面上 $E_{2q}\le4E_q$、$E_q\ge|q|E_1$，以及这两份实迹界。

此时在同一个 $n$ 上作横向加倍、时间取最大本征值、自由截面平铺，按[从小指数矩到三次增压 (5)](../../../ising-to-o-n/work/embedding/cover.md#从小指数矩到三次增压)，
$$
                         g_b(s_0/n)\le C_L n^{-3}.                \tag{7}
$$
这里任意大横截面只用于双盖上界与平铺，并未使用那些立方尺度上的 (1)。

若在 $r\le R$ 曲率不受控，为每个坏温度取前缀最大点 $r$，则 $r\to\infty$。由[扇区谱与纪录半径](../../../ising-to-o-n/work/lee/spectrum.md#较短柱体与纪录半径)，某个 $q\asymp\mathcal T_b(r)$ 满足 $r E_q(r)\le C q$。该证明只对比 $r$ 与 $\lfloor r/8\rfloor$ 的曲率，常数在当前温带一致。取偶数 $n\asymp_L r$ 使 $s_0/n\ge 2C/r$ 且 $n\le r$。由[自由柱压强变分](../../../ising-to-o-n/work/lee/potential.md)，
$$
             C_L n^{-3}\ge g_b(s_0/n)
               \ge \frac{q s_0/n-E_q(r)}{(8r+1)^2}
               \gtrsim q/r^3 .
$$
与 $q\to\infty$ 矛盾。得 $r\le R$ 的曲率上界。

## 任意更长柱的串联

对于 $r>R$，把长度 $2r+2$ 分成 $k\asymp r/R$ 段，每段长度介于 $R$ 与 $2R+2$。把每道内截面各自接成一枚自由方向，由[曲率单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md)只会放大端角曲率。第 $i$ 段的固定端角曲率 $t_i\le C_L (r/R)^2$，只须将一端分为 $O((r/R)^2)$ 片，每片用规格为 $\lfloor R/32\rfloor$ 的标准柱。各段核写成相对角 $\phi$ 的偶函数 $Z_i(\phi)$，令 $a_i(q)$ 为其第 $q$ 个 Fourier 系数除以零次系数。中间方向积分后，各 $q$ 的系数相乘。归一后曲率就是质量正比于 $\prod_i a_i(q)$ 的整数方差。

这里有绝对常数 $c>0$，对每段及 $q\ge1$，
$$
             0\le a_i(q)\le
                  \exp[-c\min(1,q^2/(1+t_i))] .                    \tag{8}
$$
确实 $\phi$ 的密度与 $Z_i(\phi)$ 成正比。[端角分解](../../../ising-to-o-n/work/lee/spectrum.md#傅里叶系数与凸性)给 $Z_i(\phi)/Z_i(0)$ 为 $\prod_j(1-p_j+p_j\cos\phi)$ 的极限，$0\le p_j\le1/2$，$\sum_j p_j\to t_i$。由 $1-x\le e^{-x}$，积分归一分母至多 $C(1+t_i)^{-1/2}$。在 $|\phi|\le (1+t_i)^{-1/2}$ 上用 $1-x\ge e^{-2x}$，比值至少为绝对正数。当 $1\le q\le\sqrt{1+t_i}$ 时，在这个区间对 $1-\cos(q\phi)$ 积分得 $1-a_i(q)\ge c q^2/(1+t_i)$。更大的 $q$ 用非负系数对数凹和偶性即得。

取 $Q=\lceil\sqrt{k}\rceil$，由 (8) 得 $\prod_i a_i(Q)\le e^{-c_L}$。对数凹保证从任意 $q\ge0$ 向右平移 $Q$ 质量至多乘 $e^{-c_L}$。正半轴上每 $Q$ 项作一段，二阶矩至多 $C_L Q^2$。因而串联后的曲率至多 $C_L k$，得 (1) 末式。

## 纯虚增压

若 $|\mu|\gtrsim_L R^{-1}$，由 (7) 在相邻偶数上的凸性及固定大参数平凡界，得 (2)。较小的 $|\mu|$ 用[切成接线层](../../../ising-to-o-n/work/lee/potential.md#切成接线层)的上界。具体在横截面边长远大于 $n$ 的长柱上每 $n$ 层接成一枚共同方向，各段纯虚增压的角核用全对齐上界，每段最多为 $t_n(\cosh(n\mu)-1)$。按上节分片，$t_n$ 除以截面面积至多 $C_L(1+n/R)n^{-2}$。取 $n\asymp|\mu|^{-1}$，再除以段长即给 $C_L(|\mu|^3+\mu^2/R)$。此处把内部层接成自由方向后也可继续把各层接到同一个公共点，以[纯虚偏移单调性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)直接取全对齐上界。
