# 团直径真空项和固定倍率环面

**原格研究推导，待复核。** 取[紧支热表](table.md)的 $a,K,B_R,S_R,H_R$。本页只用对全轴成立的上盖和实分母。涉及核的收敛时，沿给出一份临界聚点 $Q$ 的原格列取极限。在所有图上仍按临界全格真空作减除。

## 只按团直径截断

将每条键 $b$ 的位置改取键中点 $w_b$。写
$$
   B_R^\circ(f)
      =\sum_{j=2}^K\frac{1}{j!\,T_R^j}
        \sum_{b_1,\ldots,b_j}
        \mathbf1_{\{\operatorname{diam}_\infty(w_{b_1},\ldots,w_{b_j})<R/32\}}
                     \kappa_c(E_{b_1},\ldots,E_{b_j})\prod_i f_R(b_i).
                                                                    \tag{1}
$$
对实、复有界紧支表，$B_R-B_R^\circ$ 连同固定阶导数一致有界且按体元弱收敛取极限。确实只保留直径有正下界的团，按[树上盖 (4)](table.md#森林界的逐项输入)，根因子有界，树边均有共同的 $L^q$ 余量。去掉窄对角、用互离热核并放回对角即可。直径恰等于阈值的连续位置组为零体积。改用 (1) 不改变[紧支级数及分母](table.md#紧支结论)和[全部相位微分](phase.md#结论)的结论。

在边长 $N$ 的立方环面上，$R\le N\le C_*R$，把 (1) 的距离换成周期距离。保留的团能唯一提回全格，差一个共同周期平移。仍取全格临界累积量，$S_R$ 亦始终减去全格临界 $\bar E$。
对每个固定 $L$ 和 $\|f\|_\infty,\|g\|_\infty\le L$，有
$$
 \boxed{\begin{aligned}
    D_{N,R}^\circ(f,g)
       &=E^{\rm per}_{N,c}\exp\{S_R(f)+H_R(g)-B_R^\circ(f)\},\\
    |D_{N,R}^\circ(f,g)|&\le C_{L,C_*},\qquad
    D_{N,R}^\circ(f,0)\ge c_{L,C_*}>0 \quad(f\text{ 实}).
 \end{aligned}}                                                     \tag{2}
$$
上界允许另一份任意固定阶的真实相位响应。对[全阶森林](table.md#森林界的逐项输入)按环距作第 $K$ 邻居分团，调小预测壳使各普通小团及其八倍工作盒都有局部提升，团内全部真空减项同全格。跨团块按有无直径截断保留或去掉，保留时仍用同一树界。切出小盒时只需将每一切口分片后把对端扩大到该片附近的局部外壳，所以[周期分盒](../../../../particle-vortex-duality/work/shell/period.md#周期图上多份小窗)不付周期长度损失。相位槽按周期距离分块，每份局部微分仍按[奇模板和整壳估计](phase.md#流阶固定的森林界)。森林的后标分摊只用球体积上界及三角不等式。因而同样有体元 $L^q$ 系数界，得到上界。

下界按[实分母的逐片论证](table.md#直接用体元余量取得实分母)。局部小表直接用 (2) 上盖证明中的体元余量，微分相减时仍由直径下界控制。Ginibre 用在本环面，所以不要求环面系数收敛。

## 同一份反项在周期与体压强间消失

令 $b=\beta_c+u/T_R$，$|u|\le L$，$P_N(b,h)$ 和 $P_\infty(b,h)$ 为周期与体压强，按每点计，$h$ 是第一色齐次纵场。令 $b_R^\circ(u)$ 表 (1) 在常值表上限第一枚键的起点于一只 $R^3$ 点格胞，其余键仍在全格求和的值。于是 (1) 在完整常值环面上恰为 $(N/R)^3 b_R^\circ(u)$。有
$$
       R^3[P_\infty(b,0)-P_\infty(\beta_c,0)]
                    -3u\bar E/p_R-b_R^\circ(u)\ge-C_L .            \tag{3}
$$

确实对 $v$ 在零至 $u$ 之间，取一只 $R^3$ 点格胞在全部方向的指标表 $h_0$，符号同 $u$。截 $v$ 到该胞的 $R$ 邻域，记为 $\tilde v$。在齐次 $v$ 图上读 $S_R(h_0)$ 的均值不小于在紧支图 $\tilde v$ 的均值，由同号 Ginibre 比较。后者按紧支实分母和复域 Cauchy，等于
$$
       (B_R^\circ)'(\tilde v;h_0)+O_L(1)
                    =\operatorname{sgn}(u)(b_R^\circ)'(v)+O_L(1).
$$
因近团都在截断区域，系数按平移相同。第一项的齐次均值正是 $3\operatorname{sgn}(u)(\bar E_{\beta_c+v/T_R}-\bar E)/p_R$，$\bar E_b$ 为当温全格自由均值。[零场压强导数](../../continuity/sphere.md)允许按实轴积分，得 (3)。

按 (2) 用常值热表及 $|h|\le A/(R^3v_R)$，结合[临界周期压强](../../continuity/winding.md#热迹和压强)，(3) 的左边换成
$R^3[P_N(b,h)-P_\infty(\beta_c,0)]-3u\bar E/p_R-b_R^\circ(u)$
时有上界 $C_{L,C_*,A}$。故对上述偶数周期
$$
       0\le P_N(b,0)-P_\infty(b,0)
           \le P_N(b,h)-P_\infty(b,0)\le C_{L,C_*,A}N^{-3}.        \tag{4}
$$
首项用正转移，第二项用反号对称。对 $N<R$ 换成 $N$ 单位并用 $T_N/T_R\le C(N/R)^{3-a}$。

因此在 $r\le A R$ 前缀，实际 $b$ 的标准柱曲率一致有界，且[有限前缀小接线](../../../../particle-vortex-duality/work/thermal/prefix.md)的某个 $\gamma'>1/2$ 可用。此处从 (4) 到柱界只调用[压强反推柱曲率](../../../../particle-vortex-duality/work/thermal/pressure.md#在有限尺度范围内反推端角曲率)的后一段，不调用该文 $d_0<2$ 的跨面配对。由[两侧温窗的磁与流估计](../../../../particle-vortex-duality/work/thermal/cold.md#磁上界)，在同一前缀也有实际全正一臂 $C_{A,L}v_r$、磁二点上盖及单键流的自由盒壁预测二阶上界 $C_{A,L} r^{-2}$。
