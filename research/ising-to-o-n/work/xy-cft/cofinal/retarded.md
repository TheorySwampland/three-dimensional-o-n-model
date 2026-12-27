# 同一光滑初态和各槽内部的真时间变化

**条件定理，研究推导待复核。** 采用[真实两场的假设 (1)](ordered.md#圆柱径向隙)。本页在每个固定试验上得到所需的[一次变分 (2)](series.md#含一枚修正时的公式)，包括全部辅助输出。$D$ 为圆柱径向能量，$\Lambda=1+D$，$V$ 为[单位球的维三场积分](radial.md)。时间方向取 $V(s)=e^{isD}V e^{-isD}$，在下面的积分中不要求 $V(s)$ 是逐点算子。

## 公式

取任意实光滑紧支 $\chi$，积分为一，支在 $[-\delta,\delta]$。记
$$
     \widehat\chi(x)=\int e^{isx}\chi(s)\,ds,\qquad
     g_\chi(s)=\int_s^\infty\chi(u)\,du,\qquad
     v_\chi=\widehat\chi(D)D^{-1}V\Omega .
$$
零层取零。$v_\chi$ 属于所有 $\Lambda$ 图阶，因 $V$ 有固定多项式的能带估计。对任一实磁场窗
$F=\int f(t,n)\,Y_\sigma(t,n)\,dt\,dn$ 取
$$
 \boxed{\quad
   \dot F_\chi
      =-i\int f(t,n)\,[\mathbf1_{\{s<t\}}-g_\chi(s)]\,
                         [V(s),Y_\sigma(t,n)]\,ds\,dt\,dn .
     \quad}                                                         \tag{1}
$$
严谨定义先把 $V(s)$ 替为 $V_\epsilon(s)=\int\rho_\epsilon(a)V(s+a)\,da$，其中 $\rho_\epsilon$ 是实偶光滑紧支近似单位，再送 $\epsilon\downarrow0$。

设 $W$ 为任意有序实时间光滑磁窗词，或[真磁场的 Gevrey 门词](series.md)。在极限场中以 (1) 代入乘法则，指数用
$\dot{(e^{iF})}=i\int_0^1e^{i(1-u)F}\dot F_\chi e^{iuF}\,du$。
则有
$$
       \boxed{\quad
       \lim_i\frac{\omega_{Q_i}(W)-\omega_{P_i}(W)}{b_i}
           =\langle v_\chi,W\Omega\rangle+
              \langle\Omega,Wv_\chi\rangle+
                       \langle\Omega,\dot W_\chi\Omega\rangle .
            \quad}                                                  \tag{2}
$$
真空取内积第二项线性，辅助常数矩阵保持不变。若每枚窗在对应片的紧内圆柱双锥，且到各自双锥边的圆柱余量大于 $2\delta$，则 $\dot F_\chi$ 在同一双锥局部。这个余量只要求在所用的固定表上，不要求对所有检测精度一致。

## 单窗的图阶与局域性

先在 $P_E=\mathbf1_{D\le E}$ 之间估计正则化算子。$V$ 左右能量为 $x,y$ 时，时间积分给其矩阵元乘以
$$
       \widehat\rho_\epsilon(x-y)
               \frac{\widehat\chi(x-y)-e^{it(x-y)}}{x-y}.            \tag{3}
$$
这是将 $\int\chi(r)\int_r^t e^{is(x-y)}\,ds\,dr$ 乘以 $-i$。在交换子的第二项另取负号。

下设 $\chi(s)=\delta^{-1}\chi_0(s/\delta)$，$0<\delta\le1$，固定 $\chi_0$。中间能量至多 $32(1+E)$ 的部分只收 $(1+E)$ 的固定幂，因用积分原式只对 $V$ 两端乘酉，分带后每项的高阶费用由[球面场带界](../copy/cylinder.md#球面和正半径)控制。

令中间能量在大于 $16(1+E)$ 的光滑二进带 $L$，先以 $V$ 在左为例。此时 $|x-y|\asymp L$，$x\le E$。对于 (3) 中的 $e^{it(x-y)}$，右边相邻磁点在时刻 $t$，故中间的 $e^{-ity}$ 恰好消去磁点的左相位，只留下两个外端酉。对余下的
$\widehat\rho_\epsilon(x-y)/(x-y)$，以 $x/L,y/L$ 作变量并加固定稍大的截止，各阶导数都是 $O_l(1/L)$，一致于 $\epsilon$。在 $x/L$ 上展开 Fourier，系数关于 $y/L$ 的固定阶窗范数之和仍为 $O(1/L)$，将 $y$ 的二进窗也并入。由[中间带 (1)](radial.md#中间带的增益)，整带至多收
$$
                  C (1+E)^b L^{-\gamma}\|f\|_{C^N}.
$$
含 $\widehat\chi(x-y)$ 的项直接用光滑下降。具体地可同样在 $x/L$ 展开，任意固定 $J$ 下代价为 $C_J L^{-1}(1+\delta L)^{-J}$，再用粗的带界，取 $J$ 足够大。

另一乘积由伴随得到。各个固定带上送 $\epsilon$ 至零后，已得 $P_E\dot F_\chi P_E$ 的算子范数极限，至多为 $C\delta^{-J}(1+E)^b\|f\|_{C^N}$。这里 $b$ 不需随 $J$ 增大。

还可把两枚时间同时平移。导数移到 $f,\chi$ 上，阶数任意固定，$\chi$ 的导数可能积分为零，此时在 (1) 中把指标函数乘以 $\int\chi$。对 $\partial^l\chi$ 所需的 Fourier 估计只多 $\delta^{-l}$ 的代价，因 $\chi_0$ 光滑。于是 $(\operatorname{ad}D)^j \dot F_\chi$ 在 $P_E$ 间所需的 $(1+E)$ 次数与 $j$ 无关。在两个单位带间提出带号之差，按[单位带比较](../comparison/gate.md#逐带估计)可换得任意阶离对角下降。故 (1) 是共同光滑域的对称连续自映射，正则化算子在此域上逐向量按各图收敛，而且任一固定非负整数 $j$ 都有充分大的整数 $B$ 满足
$$
          \|\Lambda^j\dot F_\chi\xi\|
                    \le C_j\delta^{-B}\|f\|_{C^B}
                                           \|\Lambda^B\xi\| .        \tag{4}
$$
说明局域性。固定 $\epsilon$ 时，先作 $s$ 积分后，(1) 是两点的光滑紧支窗词。只有 $s$ 在 $t$ 和 $\chi$ 支撑之间的部分可能贡献。令第一个点的真实时间为 $s'=s+a$。类空处的交换子为零，故只须留下
$\operatorname{dist}_{S^2}(m,n)\le |s'-t|$ 的邻域，$m$ 是 $V$ 的角位置。这里在圆柱图中使用[真点场的局部性](../copy/covariant.md#共同域和局部代数)。对类空的一对点也可先将两时间居中，取二角的中点为球面图中心，此时二者在同一普通类空图中有正余量。若 $Y_\sigma$ 的支撑在以 $n_0$ 为中心、半径 $R$ 的时零双锥内，则
$$
      |s'|+\operatorname{dist}_{S^2}(m,n_0)
        \le |t|+\operatorname{dist}_{S^2}(n,n_0)+2\delta+2\epsilon .
$$
因而对充分小 $\epsilon$ 可在同一双锥紧内作截止，余量不依赖 $\epsilon$。正则化的式子同保持光滑域的补片卷积对易，送极限后仍对易。这也给[门变化的补片判据](series.md#含一枚修正时的公式)。

## 每个内部隙只剩一条时间积分

先将 $V$ 替成 $V_\epsilon$，在 $v_\chi$ 中也作同一替换。取磁窗词，$W_j(s)$ 表在第 $j$ 和第 $j+1$ 枚磁点之间追加 $V_\epsilon(s)$ 的真空配对，$j=0,k$ 表在整串之前或之后。所有式子均以磁窗各自时间涂抹，暂保留 $t_j$ 记号。令 $g_j(s)=\mathbf1_{s<t_j}-g_\chi(s)$。逐槽的 (1) 给
$$
     -i\sum_{j=1}^k\int g_j(s)[W_{j-1}(s)-W_j(s)]\,ds .
$$
内部每个 $1\le j<k$ 的系数正是
$$
       i\int_{t_{j+1}}^{t_j} W_j(s)\,ds .
$$
在两磁点的传播间换元 $s=t_{j+1}+u(t_j-t_{j+1})$，得到[真实割线式 (2)](ordered.md#圆柱径向隙)里的 $W^{[j]}$，仅在插入点的两侧能量 $x,y$ 上多乘 $\widehat\rho_\epsilon(x-y)$。

首项 $W_0(s)$ 的各能量分量按 $e^{-isx}$ 变化，$-i\int g_1(s)W_0(s)\,ds$ 将它乘以
$(e^{-it_1x}-\widehat\chi(-x))/x$。与 $v_{\chi,\epsilon}$ 的左配对相加，余下 $e^{-it_1 x}/x$，即所引原文的 $V_\epsilon D^{-1}$ 外端。末项用 $e^{isx}$ 的右配对同理。

上述运算可先加全体传播的光滑二进截止，逐项在有限带计算。固定 $\epsilon$ 时，移除截止的极限就是用正则化的 (1)，因为该两点窗在 $t,s'$ 上联合光滑，关于时间变量的测试可按能带差任意降幂。另一方面，[分带估计](ordered.md#右端的分带求和)全部一致于 $\epsilon$。在两带不可比、需用中间带增益的 (4) 中，可以先在**较低**端的能量除以高带尺度这一变量上展开 $\widehat\rho_\epsilon(x-y)$ 的 Fourier 级数，各阶光滑界一致。其余情形直接按 $\rho_\epsilon$ 积分，两侧多两个不增加范数的酉。因此撤去 $\epsilon$ 后，三项之和恰为[已证的实时间边值](ordered.md#两场差商到实时间边界)。同时 (4) 前的图收敛给出 (2) 右侧。对于磁门词，再用[整差商 (3)](series.md#含一枚修正时的公式)即证。

## 一份局部等距列的代价

同一片上的酉门取自[前缀试验](duet.md#唯一计费的操作)。令 $V_{\rm out}$ 是在原辅助纯向量上取列所得等距，$c=\dot V_{\rm out}\Omega$。固定 $j\ge0$，存在整数 $L$ 使
$$
      \|\Lambda^j c\|
                   \le C_j\delta^{-L}p_L(1+p_L)^L,\qquad
      p_L=\sum_{\text{所用门}}\|f\|_{C^L}.                            \tag{5}
$$
辅助酉不计。确实 (4) 的图界在张量任意辅助时不变，乘一枚辅助投影也不变。在[门变化 (3)](series.md#含一枚修正时的公式)中对 (4) 左右的完整门段分别用[酉传播 (5)](../comparison/gate.md#沿酉演化传播)，按要求的两个图阶增加固定窗导数。对每项只将变化的那一枚窗费留在和内，其余公用总窗费的固定幂，即得 (5)。常数不依赖门数和辅助阶数。

这里的 (2) 只在**先固定表**后断言。即使在一张固定有隙几何内，若要让逐级精度趋零，$\delta$ 的允许上界与 $p_L$ 都可能退化。故未单凭本页断定真实条件信息的导数就是 $v_\chi$ 的补片配对。
