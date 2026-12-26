# 自由盒预测定义的温度单位

**条件推导，待复核。** 三维临界自由 XY，$\beta_c=\beta_\chi$。以下只假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。先给出一个所有半径上的正边界估计，再从真实单键能量的一阶壳预测定义温度单位。扩展至全阶温度形变时另用磁尺度条件。

## 所有半径的正边界二荷

在 $Q_R$ 的最外层固定角零，相当于将该层缩至一枚可自由旋转的共同点 $\star$，所有含外端的读数按整体中性补荷。以 $\mathbb E_R^+$ 表固定角零后的期望，写
$$
     z_x=e^{i\theta_x},\qquad W_R=\mathbb E_R^+ z_0,\qquad
     V_R=\mathbb E_R^+ z_0^2,\qquad
     U_R=\mathbb E_R^+ z_0 z_{e_1},\qquad
     A_R=v_R^2=X_R/R^3 .
$$
则存在与半径无关的 $\delta>0$，使
$$
      \boxed{\qquad
             U_R\lesssim V_R\lesssim R^{-\delta} A_R
                       \qquad(R\ge2).
      \qquad}                                                       \tag{1}
$$
这里无需磁指数、全格距极限或所测半径的平方泡图比较。第一步用[有限荷数的移位 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)。第二步借用[两个外端的三点交换](../mass/plane.md#两个任意远端)，但移动后只有一枚固定外端，直接用符号条件化即可。

给大 $R$，在 $[R^c,R^{1/2}]$ 内取一枚普通增长纪录 $s$，使
$$
          X_u/X_s\le (u/s)^{3/2+\eta}\qquad(1\le u\le s).
$$
常数 $c,\eta>0$ 来自[全部前缀的增长纪录 (3)](../../../ising-to-o-n/work/xy-cft/drift/record.md#全部前缀)。由[二荷交替环矩界 (5)](../../../ising-to-o-n/work/xy-cft/amplitude/cycle.md#三维临界尺度)，对任意固定 $p\ge2$ 和某个不依赖 $p$ 的 $\sigma>0$，
$$
      F_s=\sum_{y\in Q_s} z_y^2,\qquad
                 \|F_s\|_{L^p({\rm free})}
                        \le C_p X_s s^{-\sigma} .
$$
可在任何包含 $Q_s$ 的有限自由盒上用此式。在 $\star$ 缩并的 $\ell=\lfloor R/2\rfloor$ 盒上，$|F_s|$ 的矩与固定边界下相同。[全对齐内区密度比较](../../../ising-to-o-n/work/large-charge/pinnedcharge.md#正边界)和柱曲率界将 $Q_s$ 的正边界边缘压到相应自由盒边缘的常数倍。确切地，在全自由 $Q_\ell$ 里给定外层全零角，相对密度在 $Q_s$ 全零时最大，取对数至多为常数乘该小盒到外层的扭转曲率。因此
$$
                     \|F_s\|_{L^p(\star,\ell)}
                         \le C_p X_s s^{-\sigma}.                    \tag{2}
$$

在缩并图写 $G^{[R]}_{ab}=\mathbb E[z_a\bar z_b]$，
$H^{[R]}_{ab}(x)=\mathbb E[z_x^2\bar z_a\bar z_b]$。由[交换三角式 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)，
$$
                  V_R G^{[R]}_{0y}\le 2W_R H^{[R]}_{y\star}(0).
$$
对 $y\in Q_s$ 求和，左端至少为 $V_R X_s$，因为接线可在更大自由图中增边实现。右端逐项作空间变换 $x\mapsto y-x$，再将 $\partial Q_\ell$ 强接到原幽灵点，原移位后的外层完全位于该壳之外。Ginibre 给
$$
                  V_R X_s \le 2W_R\sum_{y\in Q_s}
                                      H^{[\ell]}_{0\star}(y).       \tag{3}
$$
这里改变的是一枚对应正边界的**共同**幽灵点，不能把同一操作直接用到任意给定的外角型。

令 $X_x^{(1)}=\cos\theta_x$。在仍有全局旋转的 $\ell$ 缩并图上，给定各点 $|X_x^{(1)}|$，记
$$
      D=\mathbb E[X_0^{(1)} X_\star^{(1)}
                                \mid (|X_x^{(1)}|)_x] .
$$
给定幅度后第一坐标符号是铁磁 Ising，故 $0\le D\le1$，$\mathbb E D=W_\ell/2$。而 $\Re F_s=\sum(2|X_y^{(1)}|^2-1)$ 也由幅度读取。用整体荷筛选、Hölder 和 (2)，
$$
   \sum_{y\in Q_s} H^{[\ell]}_{0\star}(y)
           =4\mathbb E[D\,\Re F_s]
           \le C_p W_\ell^{1-1/p}X_s s^{-\sigma}.                   \tag{4}
$$
不可直接将带号的 $X_0^{(1)} X_\star^{(1)}$ 作这一步的一阶估计。由[一臂上界](../../../ising-to-o-n/work/continuity/arm.md#结论)，$W_\ell,W_R\lesssim v_R$；$v_R\gtrsim R^{-1}$ 来自[临界盒和下界](../../../ising-to-o-n/work/infrared/scale.md#结论与临界点)。取 $p$ 充分大使 $1/p<c\sigma/2$，由 (3)、(4) 得 (1)。使用的严格二荷估计只在一个远小于 $R$ 的半径上。

## 一阶热预测的上界

记 $e=(0,e_1)$，$E_e=\cos(\theta_{e_1}-\theta_0)$，$\bar E=\mathbb E_c E_e$。令 $E_R^+,E_R^0$ 分别为外层全固定和删除外层后此键的均值。则
$$
       E_R^0\le\bar E\le E_R^+,\qquad 0\le E_R^+-E_R^0\le U_R .
                                                                    \tag{5}
$$
第一组用增边及外层接线。第二组在接线图上用从 $0$ 到 $e_1$ 的有向普通桥。删掉所有通向 $\star$ 的边，不经过 $\star$ 的每一步列权只增，见[路径删减 (4)](window.md#多端路径上的删减)。丢掉的总质量恰为 $H_{0,e_1}^{[R]}(\star)=U_R$，由[单访恒等式](../../../ising-to-o-n/work/switch/visit/ordinary.md#一访与二访)。

用[一阶预测 (1)](collar.md#结论)定义 $h(R)=h_\varepsilon(R)$，其中 $\varepsilon_e=E_e-\bar E$。对任意外角，条件均值至多为 $E_R^+$，这是[全对齐比较](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。在 $Q_{4R}$ 自由图上未条件化均值至少为 $E_R^0$。对预测的正部和均值分别用 (5)，得
$$
           h(R)\le 2(E_R^+-\bar E)+\bar E-E_R^0
                    \le 2 U_R\lesssim R^{-\delta} A_R .             \tag{6}
$$
同一估计适用于全格预测的一阶范数。没有使用任意外角均值的逐记录下界。

## 最小幂包络

令 $h(1)=1$。取 $0<D<2$，设
$$
             p_R=\max_{1\le s\le R} (s/R)^D h(s),\qquad
             \lambda_R=p_R^{-1},\qquad
             T_R=R^3p_R .                                         \tag{7}
$$
于是有 $c\le p_s/p_R\le(R/s)^D$ 对 $1\le s\le R$ 成立。上界来自保留历史极大项。下界只需 $h(R)\le C h(s)$。在 $Q_{4R}$ 中用两道整壳的条件 Jensen，再切断 $Q_{4s}$ 出边，$\partial Q_s$ 的边缘由[单向删边比较](collar.md#整块与整壳的总变差)至多为 $Q_{4s}$ 自由边缘的常数倍，正给此式。若 $s=1$ 直接用有界性。(7) 在满足 $p_R\ge h(R),\ p_s/p_R\le(R/s)^D$ 的所有单位中逐点最小。

现在另假设各格点尺度 $v_s/v_R\lesssim (R/s)^{\Delta_*}$，$1/2<\Delta_*<1$。则[积分热对判据](block.md)的**热输入已齐**。$D\le7/4$ 还可用[逐位置的自由盒单标判据](collar.md)。对 $\beta_c+\lambda_R b_R(e)/R^3$ 可共同选列作[紧支形变](volume.md)和[整空间升温](hot.md)，包括任意有界局部弱收敛非正表。选 $2\Delta_*<D<2$，由 (6) 还有
$$
              p_R\lesssim A_R R^{-\min(\delta,D-2\Delta_*)},
        \qquad
             \frac1{T_R}\gtrsim
                         R^{\min(\delta,D-2\Delta_*)}/X_R .         \tag{8}
$$
例如[全格距非零的情形](../../../ising-to-o-n/work/xy-cft/normalization.md)可选 $\Delta_*<3/4$。真实均匀升温 $\beta_R(t)=\beta_c-t/(3T_R)$ 的质量满足 $m(\beta_R(t))\lesssim_t R^{-1}$，二点在每个固定物理距离仍有临界量级。标准柱曲率给出[单键整壳预测](../shell/edge.md)和[光滑流窗](../shell/gram.md)，故还可取[带积分热对的多流紧支形变](blend.md)和[整空间升温](background.md)，包括相位微分中的接触项。

**这还没有证明热差在磁场上可见。** (7) 可能长期由小半径决定。即使 $h(R)$ 与 $p_R$ 同阶，[热二点非退化及等价的全格单位](pin.md)也未保证该非零热读数能在极限中由磁场读取。[纪录尺度的热检验](witness.md)给出全正壳与原格热响应的联系。检验真形变也可用[非零一阶磁响应](hot.md#怎样确认是真形变)或[周期小盒的质量下界](cell.md)。
