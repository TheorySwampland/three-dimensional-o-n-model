# 正边界二荷的曲率预算

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$。假设[非零全格距极限](../normalization.md)。沿用[原半径二荷](calibrate.md)的 $a_R,b_R,W_R,U_R$，标准固定端柱的曲率记作 $T_R$，令 $\Gamma_R=R^3 b_R$。存在绝对有限的 $A$ 使
$$
    \boxed{\quad U_{5R}\le C b_R(1+T_R)\log^A(2R).\quad}             \tag{1}
$$
因此任意 $\eta>0$ 有
$$
      W_{5R}\le C_\eta a_R
             \left[(1+T_R)\log^A(2R)\right]^{\Delta/D_2+\eta}.      \tag{2}
$$
$\Delta,D_2$ 为自由全格第一、第二谐波的尺度维数。若在某列上 $T_R\ge R^\sigma$，$\sigma>0$，则 (2) 可省去对数。这里只需[两核正则变化](../pole/harmonic.md)、[原半径比较](calibrate.md)和 (1)，把 $\eta$ 先换成 $\eta/2$。当 $s=s(W_{5R})\le R$，用 $a_s/a_R\lesssim_\eta(b_s/b_R)^{\Delta/D_2+\eta}$。若 $s>R$，直接用 $W_{5R}\lesssim a_R$。

## 入窗总质量

在 $Q_{4R}$ 外全正固定，等效纵场写为 $h$，取全部端点的[真实横向路](vacuum.md#记号与抽路) $\mu=\mu_{hh,h}$。给定 $Q=Q_R$，$H$ 表示至少一次访问 $Q$，$D=\sum_{i\in Q}T_i$ 是该路在 $Q$ 的总绝对时间。由于[接线计数 (1)](wire.md#记号与结论)及[内外环带比较](../../large-charge/arm.md#强场和软场各自的代价)，
$$
                             \mu(H)\le 6 T_R .
$$
另一方面，由[单个时间切口 (3)](pairing.md#一枚访问点)和正场比较，
$$
                 \int D\,d\mu=2\sum_{i\in Q}\langle z_i^2\rangle_h
                              \ge 2|Q|U_{5R} .                       \tag{3}
$$
这里先把外场作为连至公共点的正耦合，再用移动中心后的半径 $5R$ 立方体包含 $Q_{4R}$。

## 长路截断

$\mu$ 的两个端点都在 $Q$ 外，故 $D$ 至多是起步于 $Q$ 的实际步骤数。由[两点间实际步数 (3)](../amplitude/relative.md#随阶数的费用)，对所有整数 $k\ge1$，
$$
 \int D^k\,d\mu
      \le (C k)^{Ck}\Gamma_R^k
                 \sum_{u,v}h_u h_v [G_\infty(u,v)+a_R^2]
      \le C R^4(C k)^{Ck}\Gamma_R^k .
$$
$G_\infty$ 为零场自由点积，后一项用场支撑在六张面上且场值有界。取 $k=\lceil\log(2R)\rceil+1$，用 Hölder 得
$$
      \int D\,d\mu\le \mu(H)^{1-1/k}
                   \left(\int D^k\,d\mu\right)^{1/k}
         \le C(1+T_R)\Gamma_R\log^A(2R) .
$$
合并 (3) 即得 (1)。这一步只在高阶上界内撤去了外场。若在入窗总质量上也撤场，便会重新付出表面积大小的费用。

同一证明还给任意非负有限外场表支在 $Q_{4R}$ 外的版本。对内窗 $Q_R$ 中 $\langle z_i^2\rangle$ 的平均值，先用全正固定作上界，即可保留 (1) 右侧，不需再平移半径。若能在正边界图上对所有固定阶 $k$ 把高阶估计中的 $R^4$ 换成 $(1+T_R)^C$，$C$ 与 $k$ 无关，取充分大的固定 $k$ 就会使 (2) 中的对数在全部尺度消失。
