# 一枚紧奇簇与外磁点的三次投影

**原格推导，待复核。** C124 用 [Ga14 的有界输入](../gas/cancel.md#结论)、[Ga17 的磁模板图](../gas/general.md#分开非三次的每一层) 和 [Z98 的同层标记](../sixshell/octave.md#结论)。物理单位是本层 $s$ 格胞，$t=t(s)$，$\lambda_{h,s}$ 是包含所有预定有限带的真实行。按 [Ga14](../gas/cancel.md) 取 $s$ 位于该文的起始可用区间内。由 [Z98 共同参数](../sixshell/octave.md#共同参数)，可以同时让 $s$ 在中心时刻前后足够小固定倍 $L=\log(\mathrm e/d)$ 内移动。记 $a=d^{\gamma+o(1)}$，$\Delta$ 是基点首磁能量，$0<\Delta<3/4$。在实对称三次层写
$$
           I_s=P_{\rm x}-D_s P_{\rm m},
$$
$D_s$ 为 [Ga16 (1)](../gas/matrix.md#由磁输入取一份图) 的矩阵。$\lambda_{3,s}$ 在下文只取实对称三次层，$\lambda_{\Delta,s}$ 取整层。

## 结论

取 $\delta>0$ 足够小，使内部同时反号的奇层在 $\Delta$ 以上有至少 $8\delta$ 的隙。固定 $C$ 及 $0<c_0<C$，对足够小的 $\zeta>0$，$d^\zeta\le r\le r_0$，$r_0$ 充分小，令 $Y_r$ 是支在半宽 $Cr$ 以内的奇读数，$\|Y_r\|_\infty\le C$，且 $\lambda_{\Delta,s}Y_r=0$。另一枚 $F$ 是位于 $c_0\le |x|\le C$ 的首磁点，允许任意固定紧标号，在本点的充分小固定壁上作预测。则
$$
 \boxed{\begin{aligned}
        |\lambda_{3,s}(F Y_r)|&\le C' r^{\Delta+3\delta},\\
        |I_s\lambda_{3,s}(F Y_r)|&\le C' a\, r^{\Delta+2\delta}.
 \end{aligned}}                                                       \tag{1}
$$
只有第一层标号的张量分量在主项中需要分开，故 $Y_r$ 可以是奇磁点词在各自互离小壁的预测，减去本簇的完整 $\Delta$ 投影。对任一这样的固定形状族，单个磁点在自身 $r$ 尺度的相对标号要在给定正紧区间内。

第一式及以下所需的奇层衰减都由 [实际高带余项 (2)](../extended/small.md#一组真一阶很小的初端制备) 给出。更明确地，任何奇输入 $Y$ 在半宽 $u$ 的壁上有费用 $m$ 时，扣去 $\Delta$ 列后到半宽 $v\ge C_1u$ 的壁上有上界
$$
                   C(u/v)^{\Delta+4\delta}m .                       \tag{2}
$$
可先保留超过第一隙的有限带，一步换算的增长率取得小于 $\delta$。若使用不同终点，保留相同的低列及足够大的固定倍 $L$ 余量。下文 $\lambda_{\Delta,s}$ 可一直用同一终点，故扣除在原输入上准确相容。

## 将远端改成局部计数

令 $X=FY_r$，可先作整体真格对称平均，以下仍逐项使用原几何。由 (2)，$m(X)\le C r^{\Delta+4\delta}$ 在任一给定足够大的固定外壁成立。用 [Ga17 的磁模板](../gas/general.md#分开非三次的每一层) 记
$$
        Z=X-\sum_{h\le D_*} G_{h,s}(P_{\rm m}\lambda_{h,s} X).
$$
$D_*$ 和 $G_{h,s}$ 用 Ga14–17 的同一选择。所有系数为 $O(r^{\Delta+4\delta})$，$Z$ 有固定模界，所有至 $D_*$ 的磁投影准确为零。若支撑大于原单位，可直接用[固定大支撑的版本](../gas/general.md#固定大支撑仍用原单位)。由该页 (4)，补回的 $h\ne3$ 模板在 $I_s\lambda_{3,s}$ 下至多 $C a r^{\Delta+4\delta}$，$h=3$ 恰为零。以 $L_1=s d^{-x'}$、$H_i$ 为 Ga14 中的低权指标，该页 (2) 给
$$
    I_s\lambda_{3,s}Z
       =\sum_{|i|_\infty\le L_1} I_s\lambda_{3,s}(Z H_i)
                                     +O(d^{\gamma+c_1})             \tag{3}
$$
某 $c_1>0$。$\zeta$ 可在 $c_1$ 以后取小。

对 $|i|_\infty\asymp u s$、$u$ 大于固定常数的各段，原点使用 $u s/100$ 的壁。由磁低层已扣及 [有界列的准确行](../activation/row.md#结论)，其费用至多
$$
               C\left(r^{\Delta+4\delta}u^{-D_*}
                                        +d^{\gamma-\epsilon}\right).
$$
首项用 $Z$ 的上述起壁 $m$，第二项用其模界。将 $D_*$ 取到充分高的实际能级。对 $i$ 自己的壁，[Z98](../sixshell/octave.md#结论) 给 $C a (us)^{-3}$。合并后按 [Ga15 (3)](../gas/response.md#在增长内盒还原一枚标记) 付 $C u^{3+\epsilon}$，故外段求和至多 $C a r^{\Delta+4\delta}+C d^{\gamma+c_2}$，$c_2>0$，因 $4x'+2\epsilon<\gamma$。在任意固定大盒内的模板项可以直接取模板的模界及单个 $H_i$ 在固定比例壁的费用，合计 $O(a r^{\Delta+4\delta})$。对 $X$ 本身在 $|i|_\infty\ge c_0s/100$ 的部分也如此，因 $Y_r$ 先向外到固定小壁给 (2) 的幂。即使 $H_i$ 落在 $F$ 的小壁内，$F$ 直接按模界舍去，随后给 $H_i$ 只用一份固定比例壁。

## 在奇簇一边保留第一层以下的间隙

剩余位置按以 $Y_r$ 中心为原点的二进半径 $u$ 分段，最内一段 $|i|_\infty\le C_2 r s$ 取 $u=C_2 r$。$C_2$ 足够大。记本段的未平均内端
$$
                       B_u=Y_r\sum_{i\text{ 在本段}} H_i .
$$
在半宽 $C_3 u s$ 的壁上，有
$$
                        m(B_u)\le C a(r/u)^{\Delta+4\delta}.
$$
最内段舍去 $Y_r$ 的模界，以 $m_{c u s}(H_i)\le C a (u s)^{-3}$ 求和即可。其余段先将 $Y_r$ 送至 $u s/100$ 的壁，再与各 $H_i$ 的小壁同时切盒。取 $\zeta$ 小于 Z98 的窗口余量。若最外几段已碰到 $F$ 的固定壁，改按上节的固定正距估计；只须把该节的 $c_0/100$ 换成足够小的固定数。

$B_u$ 是奇的。令 $\lambda_{\Delta,s} B_u=b_u$。先按 (2) 去掉第一层后，余项配 $F$ 的费用逐段至多 $C a r^{\Delta+4\delta}$。而
$$
           |b_u|\le C u^{\Delta-\delta} a(r/u)^{\Delta+4\delta}.
$$
给这份第一层输出配 $F$ 时，使用
$$
                  |I_s\lambda_{3,s}(F W_\Delta(t))|
                                            \le C d^{\gamma-\epsilon}.
$$
确实磁首层给两只固定小壁后有共同模界，套用有界输入的非磁行及 $D_s$ 的上盖即可。于是第一层各项合计不超过 $C a r^{\Delta-\delta}d^{\gamma-\epsilon}$。其余至多 $C a(1+|\log r|)r^{\Delta+4\delta}$。把 $\zeta$ 取小，使 $d^{\gamma+c_j}$ 和第一层总量均小于 $a r^{\Delta+3\delta}$，得到 (1)。这一估计的额外 $\delta$ 来自先对 $\Delta$ 层作投影，再对其余奇层用谱隙。
