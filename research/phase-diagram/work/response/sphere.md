# 每个距离仅作一次盒边界预测

研究推导，待复核。三维最近邻，固定有限 $N\ge2$。用[预测偏差](hollow.md)的 $u=P_\beta(h),M,S$，记 $\Delta$ 为真实 $hX$ 场与零场偶周期极限的期望差。写 $D_r=\Delta(s_0\cdot s_{r e_1})$。以下全部函数都能直接在三个格点或两只有限立方盒的边界上计算。没有柱截面的极限，也不必在每一档上平均距离或指定揭示次序。

## 格点恒等式及统一误差

给定二的幂 $R$，对 $1\le r<R$ 的各个二进数，在 $x_\pm=\pm r e_1$ 周围各取同一整数半径 $l_r$ 的立方盒 $x_\pm+Q_{l_r}$。令 $B_\pm$ 为相应的[零场条件预测](hollow.md)，只读该盒的外邻一层实际自旋。定义
$$
    U_\pm=s_{x_\pm}-s_0,\qquad V_\pm=B_\pm-s_0,\qquad
       W_r=V_+\cdot U_-+U_+\cdot V_--V_+\cdot V_-,
         \qquad T_R^\square=3\sum_{r<R}\frac{\Delta W_r}{2r}.
$$
$W_r$ 依赖于 $\beta$，定义时不读 $h$。若 $u R^2$ 有固定上界，取 $l_r\le C\sqrt r$，另要求 $l_r=0$ 或 $8(l_r+2)\le r$。则
$$
 \boxed{\qquad
       0\le \frac{3D_R}{R}-\partial_\beta P_\beta(h)-T_R^\square
                                                   \le C' u .
       \qquad}                                                      \tag{1}
$$
$\partial_\beta$ 在固定场下计算。可以在所有充分大距离上取 $l_r=\lfloor\sqrt r\rfloor$，也可逐档减小，常数一致。

事实上，
$$
    D_{2r}-2D_r=\Delta W_r+
         \mathbb E_h[(s_{x_+}-B_+)\cdot(s_{x_-}-B_-)] .
$$
这是展开 $U_+\cdot U_-$，零场余项的期望由 DLR 消失。有场余项非负，因为两个函数互为穿过原点的格面反射像，各自只取一侧的变量。乘 $3/(2r)$ 后相邻两档相消，$3D_1=\partial_\beta P_\beta(h)$ 由[键能公式](criterion.md)。对余项用[分离的两盒 (2)](hollow.md#两只相互分离的盒)，$l_r=0$ 直接用单点盒估计。除去常数倍 $u$ 后，只需
$$
     \sum_{r<R,\ r\ {\rm 二进}}
           \left[\min\{S/r,r/S\}+u r^2+r^{-1/4+\epsilon/2}\right]
                                     \le C(1+u R^2).
$$
首项在实际横向行和 $S$ 处分开，两边都是几何级数。末项取 $\epsilon<1/2$。这个分开使 $\sqrt r$ 的选择没有对数损失。

## 阈值差与排除重入

令 $P_\beta(h)=u$，$u$ 固定，$h$ 随 $\beta$ 取反函数。把[同一增压的检验](contour.md)中的 $V_u$ 换成
$$
                V_u^\square(\beta)
                    =\inf_{(l_r)} T_R^\square/(h M).
$$
可选半径取上节范围内任意非空集合。对每个 $R$ 只需在有限个整数表中取最小值。则该文 (1)、(2)、(4) 的下界全部成立。证明时用 (1) 使该文 (3) 换为
$$
       V_u^\square\ge \partial_\beta\log b_\beta(u)
                           +\frac{3D_R}{R hM}-C.
$$
阈值差取 $R\asymp L u^{-1/3}$，全部考察距离的长键下界仍适用。有序有限右端取 $R\asymp u^{-1/2}$，仍有 $D_R\ge-C/R$。两次都满足 $u R^2\lesssim1$。

## 在有大横向行和的温度

设 $R\asymp u^{-1/3}$，$S\ge c_0 R^{9/8}$。对 $0<\gamma\le1$ 允许
$$
                  l_r\le \gamma r^{9/16},
$$
保留原来的分离限制。此时 (1) 右端可改为
$$
               C u + C \gamma^4\,u R^{5/4}/S
                     \le C u+C_{c_0}\gamma^4 M^2/R .               \tag{2}
$$
这里 $u l_r^4$ 一致有界。首个几何级数只用 $l_r^4/(rS)$ 加总，第二个用 $u R^{19/8}$，第三个用 $\epsilon<1/18$，因为 $(9/16)(7/2+\epsilon)<2$。得到 (2)。

因此如果 $\beta_*<\beta_c$，对每个充分小的固定 $h$，可以用[短温段的同一个点](partition.md#若两阈值分离) $\beta_h\in[\beta_*,\beta_*+C h^{2/33}]$。取其 $R$，在这个点上，所有符合 (2) 的选择同时满足
$$
         \boxed{\qquad T_R^\square\ge c M^2/R
                                        \gtrsim u R^{1/8} .\qquad} \tag{3}
$$
的确，那里 $M^2\gtrsim u R^{9/8}$、$\partial_\beta P_\beta(h)\le M^2/(4R)$、$D_R\ge M^2/2$。先取 $\gamma$ 为足够小的固定正数，随后取小场即可。特别在每个充分大的二进 $r$，计算两个 $B$ 时可以把半径 $\lfloor\gamma r^{9/16}\rfloor$ 内的所有自旋都略去。$W_r$ 本身仍显式含有三个原格自旋。

(1) 控制的是替换了两份条件预测后的总误差。还缺对 $\Delta W_r$ 的有号和给出上界。此处没有把两只盒的边界改成同向边界，也没有把真实输入简化为相互独立的自旋。
