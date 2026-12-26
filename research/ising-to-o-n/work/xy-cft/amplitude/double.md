# 固定边界的二荷响应同时省下半径幂和曲率幂

**研究推导，待复核。** 将[平衡定向的比较](../../large-charge/minor.md#不平衡定向的最大值)用于单份图的双荷表，再用[磁张量的阶乘增益](../arm/moment.md#全阶与报告)。这给出低于线性的二荷高矩增长，但单位还是普通磁窗的平方。它与[按二荷盒和的矩上界](../../large-charge/hardycharge.md#定理)插值，得到固定端曲率的中间层降温区间同时有两个严格幂次增益。

## 二倍荷与平方

有限自由图上令 $C(P)=\langle\exp(\mathrm i\sum_j P_j\theta_j)\rangle$，$P$ 为任意整数荷表。则
$$
                     0\le C(2P)\le C(P)^2 .                         \tag{1}
$$
在两份流上固定全部无向重数 $n$ 并保留标号，记散度为 $b$ 的定向数为 $N_b(n)$。两式在和、差方向的系数分别为 $N_{2P}(n)^2$ 与 $N_{2P}(n)N_0(n)$，其余非负权相同。只需 $n$ 处处偶度。此时 $N_b(n)\le N_0(n)$，因为按[同向副本分解 (2)](../../os/direction.md#确定性四端不等式)去掉同向全图，
$$
   N_b(n)(N_b(n)-1)=\sum_{D\subsetneq n}N_b(D)N_0(n\setminus D).
$$
非零项都要求 $D$ 也处处偶度，归纳代入 $N_b(D)\le N_0(D)$，再用偶图 $N_0(n)\ge1$ 及整数性即可。这证明 (1)，包括重合荷。对带非负第一轴场的同一比较，可用一枚共同自由幽灵点补足总荷。

## 自由二荷矩

以下取三维 $\beta_\chi$ 自由 XY，假设[非零全格距极限](../normalization.md)。写
$$
   G(x)=\langle z_0\bar z_x\rangle,\qquad
   B(x)=\langle z_0^2\bar z_x^2\rangle,\qquad
   X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R} B,\quad
   A_R=X_R/R^3\asymp a_R^2 ,
$$
其中 $z_x=e^{\mathrm i\theta_x}$，$a_R^2=G(Re_1)/2$，$Q_R=[-R,R]^3$。存在 $\eta>0$，使 $Q_R$ 内任意复权 $|f_x|\le C_0/R^3$，在全格或任一有限自由子图上都满足
$$
    \boxed{\quad
       \left\|\sum_x f_x z_x^2\right\|_{2p}
              \le C p^{1-\eta} R^{-\eta} A_R ,
                         \qquad p\ge1 .
    \quad}                                                           \tag{2}
$$
这里 $\eta$ 只取某个充分小的固定数。若是有限自由子图，允许内边进一步削弱。

先取整数 $p$。用 (1) 并将位置系数取绝对值，二荷矩展开给
$$
 \left\langle\left|\sum f_x z_x^2\right|^{2p}\right\rangle
   \le (C_0/R^3)^{2p}
       \sum_{x_1,\ldots,x_{2p}\in Q_R}
         \left|\left\langle\prod_{i=1}^p z_{x_i}
                        \prod_{i=p+1}^{2p}\bar z_{x_i}
                 \right\rangle\right|^2 .
$$
每项可用 Ginibre 增边到全格。将复坐标写成两种实坐标，右侧即受[全阶磁张量 (1)](../arm/moment.md#全阶与报告)上界，至多
$$
                 C^{2p} a_R^{4p} ((2p)!)^{1-2\epsilon}
$$
对某个 $\epsilon>0$ 成立。复展开的至多 $2^{2p}$ 个词只损失常数的 $p$ 次幂。因此左侧开 $2p$ 次根后至多 $C p^{1-2\epsilon} A_R$。

另一方面由[严格二荷幂降 (1)](../drift/power.md#结论)和[严格磁维数](../endpoint/strict.md)，存在 $\gamma>0$ 使
$$
                  \sqrt{Y_R/R^3}\le C R^{-\gamma}A_R .
$$
事实上取 $2\Delta<\alpha<3/2$，再取 $0<\gamma<3/2-\alpha$ 不超过二荷幂降的指数。半径 $l\le R$ 的二进壳上有
$B(x)\le C l^{-2\gamma}(R/l)^{2\alpha} A_R^2$，给原点加常数后逐壳求和即可。由[二荷 Hardy 矩界 (2)](../../large-charge/hardycharge.md#定理)，左侧的 $2p$ 阶范数也至多 $C p^b R^{-\gamma}A_R$，其中 $b$ 是固定常数。取两上界的加权几何平均，给后一界一个充分小的固定正权，便得 (2)。非整数阶由向上取整得到。

## 固定边界与温度区间

记 $U_k=\langle\cos(\theta_0+\theta_{e_1})\rangle_{Q_k}^+$，盒外全固定为第一轴正向。$\mathcal T_r$ 为[标准柱](../../large-charge/pinnedcharge.md#正边界)的相对角曲率，$r=\lfloor k/8\rfloor$。则
$$
 \boxed{\qquad
       U_k\le C (1+\mathcal T_r)^{1-\eta} k^{-\eta} A_k .
 \qquad}                                                             \tag{3}
$$
对 $\langle\cos(2\theta_0)\rangle_{Q_k}^+$ 同样成立。具体地，在 $Q_{4r+1}$ 内固定最外层，取 $F=|Q_r|^{-1}\sum_{x\in Q_r}z_x^2$。按[固定边界的内外密度比较](../../large-charge/pinnedcharge.md#正边界)，对任意整数 $p\ge1$ 有
$$
                   U_k\le C e^{C\mathcal T_r/(2p)}
                                      \|F\|_{2p,\mathrm{free}} .
$$
这里相邻点的同号荷可由有界电荷换位移到同一点；本来就是同点时略去换位。取 $p=\lceil1+\mathcal T_r\rceil$，应用 (2) 及固定倍率可比即得。

设 $T=\mathcal T_R\ge1$ 是曲率纪录。按[中段切割](../../large-charge/pinnedcharge.md#保持原柱曲率及低荷谱)取 $n=2\lfloor R/2\rfloor$，以 $I$ 表标准柱中央的 $n+1$ 整层。任意在 $I$ 内逐边减弱 $0\le\Delta_e\le\beta_\chi$，有
$$
   \boxed{\quad
       \sum_{e\subset I}\Delta_e
                 \le c (RT)^\eta \frac{R^3}{X_R}
       \quad\Longrightarrow\quad
       \mathcal T_R(\beta_\chi-\Delta)\ge T/2 .
   \quad}                                                            \tag{4}
$$
沿整个减弱区间，[相位曲率的逐边平方 (1)](../../large-charge/harmonic.md#有限图结论)给每条边的导数至多为该处的同号二荷读数。用 Ginibre 增边到全图并在距它 $\lfloor R/4\rfloor$ 的盒外全固定到同一幽灵点，再用 (3)，即得 (4)。若各时间步按同一表减弱，且每步的总减量不超过 $c'(RT)^\eta R^2/X_R$，则同一中段切割给出相应传递能量 $R E_q\le C q$，$1\le q\le\lfloor T\rfloor$。特别所有边一起降低逆温度时可取
$$
                        \Delta\beta=c''(RT)^\eta/X_R .
$$
常数及 $\eta$ 可缩小。相较于[只保留曲率幂](../charge/soft.md#双流的短贯穿与逐层削边)的区间，这里即使 $T$ 增长得慢于一切正幂，仍取得半径的一个固定正幂。尚未把该温度减量与亚临界相关长度的所需上界接合。
