# 外部函数与内端毗邻时保留同一份倍率滤波

**原格推导，待复核。** C127 沿用 [C126](leg.md#参数和两种余量) 的共同长度及柱。对固定互离的 $b$ 进构形 $G$，偶数腿 $N$，以 $G_S=\prod_i\tau_{S x_i}M_S^{c_i}$ 表实际读数。令 $g_S=P G_S$，$G_{2,S}$ 为单位距同色二点，$g_{2,S}=P G_{2,S}$。记
$$
    \mathfrak D_S G[U]
           =P[(G_S-g_S)U],\qquad
     \mathfrak R_S G[U]
           =\mathfrak D_S G[U]-\frac N2\frac{g_S}{g_{2,S}}
                                      \mathfrak D_S G_2[U] .
$$
若作用的 $U$ 依赖构形，第二项也取相应的二点版本。$g_{2,S}=1+O(d^{\gamma+4\kappa})$，$g_S$ 共同有界。记 $D_{k+n}$ 为[实际端和形式端的标记比值之差](../calibration/chart.md#对任意主尺度的匹配)。

称一列关于 $n$ 的量可消去，若它在任意固定有界整数段上为 $O_\star$ 加有限份矩阵幂的矩阵元的线性组合。只要求矩阵的维数和范数有共同上界，且谱与一保持正距，组合系数可以依 $d$，不能依 $n$。下文矩阵还有共同有界逆。按 [Ca5 的同余式](../calibration/actual.md#相邻层的两个频率集合)，可统一附这些矩阵的消去式，误差仍为 $O_\star$。以 $\equiv$ 表差可消去。

## 结论

取光滑 $0\le\psi\le1$ 在单位球为一，支在半径二内。置 $\psi_v=\psi(v/R_+)$。有
$$
 \boxed{\qquad
      D_{k+n}\equiv
          \mathfrak R_S G\left[
                     \sum_v\psi_v r_v-
                     \frac12\sum_{v\ne u}\psi_v\psi_u A_v A_u
                           \right] .
           \qquad}                                                  \tag{1}
$$
两项之和都在起点字母层。对有序对可以把 $\psi_v\psi_u$ 改成任一共同有界且支在 $C R_+$ 内的权，只要改动仅在 $|v|,|u|\ge c R_+$，且改动**不依 $n$ 和构形**。$c>0,C$ 固定。

## 不读内端的固定外测

令 $E$ 只读 $c R_+$ 以外，$\|E\|_\infty\le C$，$P|E|\le d^{3\gamma/2}$，在所有采样点用同一份 $E$。则
$$
                         \mathfrak R_S G[E]\equiv0 .               \tag{2}
$$
证明时在 $c'R_+$ 壁以前将 $G_S-g_S$ 展开至 $H'$，高尾至多 $C(S/R_+)^{H'-1}\le d^{4\gamma}$。真空系数可按 [C126](leg.md#参数和两种余量) 舍去。在每个正能层 $h$，所读的系数列为
$$
    b^{hn} T_h(R,n\ell)^{-1}\lambda_{h,S}(G_S-g_S)
$$
与同一 $P[E W_h(R)]$ 的配对。后者至多 $C d^{\gamma-\epsilon}$，由 [Ac14 (4)](../activation/block.md#对真实列和换算的结论) 在 $c'R$ 壁用有界近似乘 $P|E|$ 或真一阶近似乘 $\|E\|_\infty$。各 $\lambda$ 和 $g$ 中的 $M_S$ 均可换为 $W_\Delta(S)$，费用 $C d^{\gamma+4\kappa}$，因在给定互离小壁有 [C126 (1)](leg.md#一份固定有限柱)。换后固定几何的相邻时差至多 $C d^{\gamma+\eta}$，由[实际全纯行](../extended/terminal.md#带投影的全纯读数)的高带版，见 [Ga16 的换算说明](../gas/matrix.md#由磁输入取一份图)。因此这些系数均可冻结，$T_h$ 则用 $e^{-n\ell M_h(R)}$ 至 $O(d^{\gamma+\eta})$，$M_h(R)=\mathfrak B_h(Z^0_{t(R)})$。配外测后的误差为 $O_\star$，所余矩阵趋于 $b^h1$。这就得到 (2)。

稍后用到含任意固定次数位置和的 $E$。这些和可先在自身允许支撑内对大项数作截断。确实对至多 $O(D^3)$ 个位置，按 [C123 (1)](remnant.md#指定位置的壁费用)，有
$$
     P\{\#\{v:A_v\ne0\}\ge j\}
                  \le C_j d^{j(\gamma-1/5-\epsilon-3\beta)} .
$$
取大固定 $j$ 后，丢弃的原真实读数在本页中都为 $O_\star$，因所有原柱、原权、和式以及归一前因子仅有固定的幂损失。未截去处 $A$ 只剩固定数枚，$r_v-A_v$ 则逐值总模为 $O(D^3d^{1/5})$。截断须只数外部位置。截后 $P|E|$ 可由 [C122 (1)](residue.md#结论) 的 $P|B-1|$、$P|r_v|$ 和有界次数位置和给出，以下都小于 $d^{3\gamma/2}$。这也证明 (1) 最后的改动合法。

## 先展开两份整盒

按 C122 和 [C123 (2)](remnant.md#指定位置的壁费用)，在真律下读 $q-\mathcal Q$ 时，乘子为
$$
             1-B+B\sum_{v\in I} r_v-
                       \tfrac12 B\sum_{v\ne u\in I}A_v A_u ,
                      \qquad I=B_{\lfloor D/3\rfloor},
                                                                    \tag{3}
$$
误差乘 $G_S$ 的模上盖 $C d^{-2(N_0+2)\alpha}$ 后仍为 $O_\star$。该乘子的真一阶至多 $d^{3\gamma/2}$。实际和形式读数都归一，故可对每份原词先居中。按一阶 Taylor 在 $g_{2,S}$ 展开形式分母，两次差的乘积是 $O_\star$。整体前因子 $g_{2,S}^{-N/2}$ 用一代替也为 $O_\star$。所以 $D_{k+n}$ 恰为将 (3) 放入 $\mathfrak R_S$ 的结果到 $O_\star$。

令 $P_0=c_0R_+$，$c_0$ 取足够小的固定数。含 $B-1$ 的各项若其余位置都在 $P_0$ 以外，由 (2) 可消去。若至少一处 $v$ 在 $P_0$ 内，考虑另一处 $u$，允许其不存在。
* 若 $|u|\le d^{-\beta/2}$，或没有第二处，对 $F=G_S-g_S$ 及给定的 $v,u$ 先在 $C d^{-\beta/2}$ 壁读 $F r_v$ 或 $F A_v A_u$。$m$ 费用分别至多 $C d^{\gamma-\epsilon-2(N_0+2)\alpha}$、$C d^{2\gamma-2\epsilon-2(N_0+2)\alpha}$，直接用 C123 的模估计。第二项全数求和再配 $B-1$ 仍为 $O_\star$，因为[由外向内的一阶估计 (1)](../extended/egress.md#成对的两项估计)在间隔 $D/d^{-\beta/2}$ 给 $C d^{\gamma-\epsilon}$，足以支付 $O(D^6)$ 计数。
* 若 $|u|>d^{-\beta/2}$，将 $(B-1)\sum A_u$ 按上一节截断成一份有界外测，真一阶至多 $d^{3\gamma/2}$。对内侧所余的一枚与上一种的单枚同时处理。在 $C P_0$ 壁已可用刚才的单枚 $m$ 上盖。其真均值按 $P|r_v|$ 至多 $C d^{2\gamma-\epsilon-2(N_0+2)\alpha}$。扣真空后送至 $d^{-\beta/3}$ 壁再乘 $(CP_0d^{\beta/3})^{8\delta}$。给 $v$ 求和再配外测，后一段仍按外向内估计给 $C d^{\gamma-\epsilon}$。因 $\beta\delta\gg(N_0+10)\alpha$，结果为 $O_\star$。同一论证适用于无第二处时的 $B-1$。

## 两个位置之间的剩余交叉

在不含 $B-1$ 的各项中，若从 (3) 改到 (1) 的差只读 $P_0$ 以外，又由 (2) 可消去。所余一处 $|v|\le P_0$，另一处 $|u|\ge R_+$。先证在 $C_1P_0$ 壁有
$$
              m\left(F\sum_{|v|\le P_0} A_v\right)
                                     \le C d^{\gamma+c}             \tag{4}
$$
某 $c>0$。$C_1$ 充分大，且 $C_1 c_0$ 充分小。把 $v$ 按半径 $V=O(S)$ 内盒及 $S\ll V\le P_0$ 的几何环分组。内盒先在 $C_2 S$ 壁估计，离磁点有固定余量的直接用 [C126 (1)](leg.md#一份固定有限柱)，其余逐个邻域用 [C126 (3)](leg.md#第一层的单次相碰)。互离的其它磁腿在自己的壁上只付共同常数。总费用 $C d^{\gamma-\epsilon}$。外环先将 $F$ 送到 $c'V$ 壁，得 $C(S/V)^{8\delta}$。每枚 $A_v$ 另付 $C d^{\gamma-\epsilon}V^{-3}$，在 $C_2 V$ 壁合并。各环再去真空继续送至 $C_1P_0$，得到 $C(V/P_0)^{8\delta}$。所有真空项的绝对和至多 $C P_0^3 d^{2\gamma-\epsilon-2(N_0+2)\alpha}$，按原始模界和单个真概率即可。环数 $O(L)$，合计证明 (4)。

最后在 $u$ 处用半宽 $c'|u|$ 的壁，付 [C126 (2)](leg.md#一份固定有限柱) 的 $C d^{\gamma-\epsilon}|u|^{-3}$。同时切盒，合计 $C Ld^{2\gamma+c-\epsilon}=O_\star$。此处外处的权恰为 $1-\psi_u$，内处恒一。以上对二点参照原样成立。合并得 (1)。
