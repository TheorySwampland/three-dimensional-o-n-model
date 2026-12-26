# 全格的热二点消失会传到有限自由盒的能量差

**条件推导，待复核。** 采用[自由盒单标判据](collar.md)的临界柱曲率、热尺度和热单标输入。写 $Y_e=\lambda_R(E_e-\bar E)$，$\bar E$ 为全格临界均值。若在某一列 $R\to\infty$ 上全格分离热热二点趋零，
$$
          \mathbb E_c Y_e Y_f\longrightarrow0
            \quad\text{当 }e^-/R\to x,\ f^-/R\to y,\ x\ne y,       \tag{1}
$$
则沿同一列，$e=(0,e_1)$，
$$
             \boxed{\quad
               \lambda_R(\bar E-\mathbb E_{Q_{4R}}^{\rm free} E_e)
                      \longrightarrow 0 .
             \quad}                                                 \tag{2}
$$
用[两张反向删边面片](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md)及[自由盒的反向一致可积性](../../../ising-to-o-n/work/xy-cft/smoothing/box.md)的几何论证。这里的测试已乘 $\lambda_R$，无一致上确界，故需分别处理带权反射范数和被略去的棱。

## 有限热词及小块删边

固定 $k\ge1$。$F=\prod_{a=1}^k Y_{e_a}$ 的标签都在固定倍 $R$ 的盒内，彼此相距至少 $cR$。允许在每一格距重新选位置。在全格上由 (1) 有
$$
                             \mathbb E_c F\to0 .                     \tag{3}
$$
事实上由[一阶版分离解析核](pair.md#用自由盒一阶范数预测多个标签)，任意子列可再取解析子列。将指定一枚热键放在第一坐标严格最左的开集中，对其作反射 Cauchy，反射平方趋零，其余一组的反射平方一致有界。实解析唯一性及单标中心化给 (3)。只用热标签时分离解析图无需磁尺度。

在以下临界自由图 $G$ 内要求热标签到所有已改动的键至少有 $cR$ 间隙。于是 $|\mathbb E_G F|\le C$，由[分盒预测 (3)](pair.md#用自由盒一阶范数预测多个标签)即得。另有两个一致估计，常数允许依赖固定的 $k,c$ 和位置范围。记 $\gamma>1/2$ 为[严格小接线幂](collar.md#结论)。

* 若 $G'$ 是从 $G$ 删掉半径 $\epsilon R$ 的盒内任意一批键，盒与各标有至少 $cR$ 距离，$R^{-1}\le\epsilon\ll c$，则
  $$
                    |\mathbb E_{G'}F-\mathbb E_G F|
                                      \le C\epsilon^{2\gamma}.      \tag{4}
  $$
* 若删去的键均在 $Q_{MR}$ 以外，$M$ 足够大，则同一差至多 $CM^{-2\gamma}$。

在每个标签处取半径 $s=\lfloor c'R\rfloor$，使全部 $Q_{16s}$ 在未改动区域且互离。令 $Z$ 读所有 $\partial Q_{8s}$，$I$ 为全部 $Q_{4s}$ 的出边，$L=\exp(-\beta_c\sum_{e\in I}E_e)$，下标 $I$ 表删去 $I$。置
$$
       v(Z)=\mathbb E_G[L\mid Z]/\mathbb E_G L,\qquad
       h(Z)=\mathbb E_G[F\mid Z]/v(Z).
$$
有 $\|h\|_\infty\le C$。先把每项投至各自 $\partial Q_s$，然后在小壳和 $Z$ 的联合边缘上作 $I$ 的删边比较，删后小壳各自独立于其余记录，各付 $C\lambda_R p_s\le C$。与[小端换元 (5)](collar.md#小端的一阶范数转给一次内切口)一样，
$$
     \mathbb E_G F=\mathbb E_{G_I}h,\qquad
     \mathbb E_{G'} F=c_1\mathbb E_{G'_I}h,\qquad
       c_1=\frac{\mathbb E_{G_I}L^{-1}}{\mathbb E_{G'_I}L^{-1}} .
$$
对 $Z$ 及 $I$ 端点的联合记录，$G_I$ 相对 $G'_I$ 的边缘密度上界为 $\exp(C\epsilon^{2\gamma})$ 或 $\exp(CM^{-2\gamma})$。这是[自由角锁定的删边比较](../../../ising-to-o-n/work/xy-cft/stress/hole.md#回到删边)和严格小接线估计，第一种取删边端点为小端，第二种取观测集为小端。由 Ginibre 对 $L^{-1}$ 的正余弦展开，$c_1\ge1$，上界由同一密度式给出。再用该式的总变差推论，得两项估计。

## 两道面片的传递

原图取全格，或第一轴上为自由有限区间、另两轴无限的平板。取两根无限坐标轴 $y,z$。对一组直径 $O(R)$ 的待删边 $D$ 记
$$
                   b_D=\frac{\exp(-\beta_c\sum_{e\in D}E_e)}
                                 {\mathbb E\exp(-\beta_c\sum_{e\in D}E_e)} .
$$
对固定有限批彼此分隔 $\gtrsim R$ 的删边组，$1\le\mathbb E\prod b_D\le C$，见[分离删边因子 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#反向比较的方向)。若各组还与热标签的间距 $\gtrsim R$，有
$$
                         |\mathbb E[F\prod b_D]|\le C.              \tag{5}
$$
因为换到同时删去这些组的图上，剩下的热词仍可分盒预测。

设 (3) 已知在原图中对全部上述热词成立。给两组边 $D_-,D_+$，其 $y$ 投影分处热词下方、上方，各有 $cR$ 间隙。则
$$
                           \mathbb E[F b_- b_+]\to0.                 \tag{6}
$$
先保持热词和下方边组不动，移动 $D_+$，沿 $e_y,e_y+e_z,e_z,-e_y+e_z$ 依次移动约 $LR,4LR,6LR,8LR$ 步，$L$ 比初始直径常数充分大。各次起步都有沿该法向的正比例空隙，各次终点允许在最后百分之一内任取。最后两边组全在热词下方。沿 $y$ 的反射 Cauchy 一侧是热词与其镜像的新分离热词，由 (3) 趋零，另一侧是四个分离删边因子的一致界。由[沿分离移动回传](../../../ising-to-o-n/work/xy-cft/smoothing/pair.md#沿一次分离移动回传)在四段上逆序作全纯唯一性，即得 (6)。这里静止组的反射平方也满足 (5)，因为全部热标签和删边组连同镜像仍分离。复传播只需这个范数，不需要未预测的 $F$ 一致有界。位置可变时，若终端一致趋零而前段有坏点，取缩放位置、移动端点和正常族共同子列即得同样矛盾。

## 三个方向切成自由盒

先切第一轴两面，位于 $Q_{4R}$ 的第一坐标两侧。为得到所需平板版 (3)，热词可位于平板内任一距两壁至少 $cR$ 的区域，支撑直径与距原点距离均为 $O(R)$。只删面上落在 $Q_{MR}$ 内的部分，固定大 $M$ 按 (6) 及删边因子乘积均值至少为一得到消失。补删余下部分按 (4) 后的远处版本，最后令 $M\to\infty$。于是平板中也有 (3)。

在这张平板中只需取 $F=Y_e$，$e=(0,e_1)$。下两轴记为 $y,z$。取 $Q_{4R}$ 的 $y$ 侧两组完整出边 $D_-,D_+$。$z$ 侧两组 $G_-,G_+$ 先略去靠 $y$ 侧各 $\lceil\epsilon R\rceil$ 格的部分。四组互离。将静止组改为 $U=F b_{G_-}b_{G_+}$ 和 $b_{D_-}$，移动 $D_+$，仍按上述四段迂回。终端在 $y$ 下侧取一张面，分开 $U$ 与两组 $D$。因 $G_\pm$ 均已缩进，面与所有组间距仍为固定正比例。反射 Cauchy 给出 $C_\epsilon(\mathbb E[U\Theta_y U])^{1/2}$ 的上界。展开反射平方时 $F\Theta_y F$ 是新的分离热词，$G_-$ 与其像可并为一组，$G_+$ 与其像亦然，归一代价由分离删边因子界控制。对这两组沿 $z$ 方向用 (6)，就有 $\mathbb E[U\Theta_y U]\to0$。各次逆向回传仍有 (5)，故同时删去这四组后 $\mathbb E F\to0$。

最后的四条棱带可分为 $O(1/\epsilon)$ 组半径 $C\epsilon R$ 的小块。每步 (4) 都只要求中心热标附近保持完整，常数与已删的小块数无关。总误差 $O(\epsilon^{2\gamma-1})$。先送 $R$ 再令 $\epsilon\downarrow0$，得 (2)。此处严格超过平方根的接线指数用于消去棱带。没有以有限自由图上的热能量差为先验。
