# 在真实首越后按相反次序释放同一批时间

**研究推导，待复核。** 取[单向角矩阵](chainrow.md#起表活动表和末表)的开桥、任意固定有限整数 $N\ge3$ 和[大跨度的必要性](shortrange.md#在同一处保留前后两段)的格点单位、两侧体窗、$Q$ 及 $\lambda=3-x$。以下先取热力学上极限，不用 W。受[同一路径的两种释放](../../../../phase-diagram/work/fieldpower/bridge.md#相反的释放顺序)启发，分别给出一项可以略去的距离范围。两个范围对应的顺序不同。

## 用到达时那一张角图

记 $y=y_l$，$\tau=\tau_l$，$T$ 为真实寿命。对 $t\in[\tau,T]$ 写
$$
     r_t^+=a_*+T_{[\tau,t]},\qquad r_t^-=a_*+T_{[t,T]}=a_t,\qquad
            L_y(r)=g_r(y,f).
$$
$T_I$ 表实际时间向量。考察两种相同总量的非负增量
$$
         dD_l^+(t)=d L_y(r_t^+),\qquad
         dD_l^-(t)=-d L_y(r_t^-).
$$
两者都从 $\tau$ 至 $T$ 正向积分，由圆周 Ginibre 它们非负，且都是 $L_y(a_\tau)-L_y(a_*)$ 的分割。失败或 $y\notin Q$ 时两者均置零。用 $D_l^\pm[L]$ 计 $I_t\in Q,\ L\le1+|I_t-y|_\infty<2L$ 内的积分。对 $1\le L\lesssim R$，
$$
 \boxed{\begin{aligned}
      \mathbb E\sum_{l\in J}D_l^+[L]
         &\lesssim_\epsilon R^{3+\epsilon}g^{3/2}L^{3-5\lambda/4},
                                      && L<cR/10 ,\\
      \mathbb E\sum_{l\in J}D_l^-[L]
         &\lesssim_\epsilon R^{3+\epsilon}g^{23/20}L^{3-39\lambda/20}.
 \end{aligned}}                                                     \tag{1}
$$
其中 $cR$ 是两窗离高度带的间隙，$\epsilon$ 任给。

## 正向释放

固定 $y$ 及 $i=I_t$。先读 $w\to y$ 的裸前缀与 $i\to f$ 的外段，$p$ 为只扣这两段后的表。按[共同染色](../traceaxis/color.md#一份公共的底层测度)，$r^+_t$ 恰在两外段读完后尚未扣 $y\to i$ 中段，两外段给平面外的块，中段给平面。因此用两外段物理质量和其余图的无源平面振幅律 $\rho_p$ 积
$$
               g_r(y,i)\partial_{r_i}L_y(r),\qquad r=r_t^+ .
$$
首次入面以前的条件仍在第一段上。在 $y$ 不付停留，第一次停留归给中段，$t$ 在 $i$ 处切开。

先设 $i\ne y$。按[角图星导数](../fock/erase.md#在两个时刻之间换色)，把 $i,y$ 及固定个数邻点的角平方振幅提到一，帽号指升后角矩。被积量至多
$$
                 C X A,\qquad
                 X=\widehat{z_i\bar z_y},\quad
                       A=\widehat{z_i^2\bar z_y\bar z_f}.
$$
这一步也可用[角变化率 (3)](../continuation/budget/slow.md#固定终点和一根活动腿)再按角分子在 $i$ 有至少两次接合处理。$i$ 在 $f$ 支撑以外。对 $2i-y-v$ 和 $i-y$ 两枚角荷取 $[-3,1]$ 间的弦，$v$ 为真窗腿位置，再按该腿用 Hölder，得
$$
                X A\le A^{2/3}
                  (\widehat{z_i^3\bar z_y^2\bar z_f})^{1/4}
                  (\widehat{\bar z_i z_y^2\bar z_f})^{1/12}.
$$

在两外段及 $\rho_p$ 上积分。恢复固定星的费用照[升星积分](shortrange.md#对同一对位置的三份积分)。此处第二段同样会用过 $y$，故若补在第一段，还须注意第一段的裸末点在此时剩余量可以很小。为免这个分母，直接删去第一段的**最后入步**，其前一个位置为 $y'\sim y$，于是留下完整 $w\to y'$ 桥，不改变扣量和其它两段，步权有界。首段必至少有一步。放开限制后把上述腿移回 $y$。下文负向释放也删这一步。各星接合数超出对数的尾在两段上只付任意负幂，因每次可先读其中一条，以其余物理真端桥质量常数及窗总权放大。三份一次积分都保留指定配法且同处无自配。除两条外臂外每份各有一条至 $f$ 的边，总共三条体窗边，费用至多 $C_\epsilon R^\epsilon g^{3/2}$。另外的 $i,y$ 之间的桥数依次是一、二、一，由[逐边价格](../returnpath/pair.md#结论)各付 $C_\epsilon R^\epsilon L^{-\lambda}$。合计得 $L^{-5\lambda/4}$。在 $i=y$，$g_r(i,i)=r_i$，$r_i\partial_{r_i}L_i\lesssim L_i$ 由端点角荷分子的局部次数界，仍是三条体窗边。对位置求和得 (1) 首行。

## 从实际前缀看后续下降

这次先读至 $t$，在其已知的 $w\to i$ 段删去首次入面那一步，得到两条完整的 $w\to y'$ 与 $y\to i$ 桥，$y'\sim y$。对该联合测度及剩余振幅要积
$$
                      g_r(i,f)\partial_{r_i}L_y(r),\qquad r=r_t^- .
$$
这里 $i$ 允许在终窗内。$i\ne y$ 时仍可上升固定星后以 $C\widehat{z_i\bar z_f}\,A$ 上控，因 $f_i$ 项正好在 $A$ 的同点一项内。$i=y$ 时上控为 $C(\widehat{z_i\bar z_f})^2$。以下先处理异点。

直接用[小实场 (1) 的证明](priced.md#取回实际的同号腿)。明确地，取 $s=R^{-\epsilon/8}$，
$$
 \widehat{z_i\bar z_f}\,A
    \le s^{-5/4} A^{3/4} C_3(5s)^{1/5} C_{-2}(5s)^{1/20},
         \qquad
 C_k(t)=\widehat{z_i^k\bar z_y e^{t(z_f+\bar z_f)}} .
$$
负指数表示共轭。因在条件角表本身求导，不用振幅 FKG。只须保留固定阶，余项按[实轴磁矩](ceiling.md#真实到达及停留)及 Taylor 公式可取任意负幂。具体对升星后的任意场矩，用单星密度比较先把固定星以外的标签恢复到余图，星点上的项只需 $\sum_{\rm 星} f_i=O(1)$。把两条旧桥与余下的实轴矩接回，取全同色上界，旧端权只损固定多项式。场指数的余项也可先用绝对值配 $e^{|z_f+\bar z_f|}\le e^{z_f+\bar z_f}+e^{-z_f-\bar z_f}$，两份同样有界。

写 $a_L=X_L/L^3$，故 $a_L\gtrsim g$ 且 $a_L\lesssim_\epsilon R^\epsilon L^{-\lambda}$。撤回升星并移回删边的端点后，三份一次积分依次至多为
$$
         C_\epsilon R^\epsilon
                  \left(g a_L^2,\quad g^{3/2}a_L^2,\quad g^2 a_L\right)
                        +O(R^{-10}) .
$$
确实 $A$ 与两条指定桥共四条边，其中两条跨 $i,y$，另两条各到磁窗。$C_3$ 中 $y$ 可接 $i$ 或接场，第一种总共两条跨 $i,y$、三条到窗，第二种一条跨 $i,y$、五条到窗，费用 $g^{5/2}a_L$ 更小。$C_{-2}$ 的三枚同号真腿全接窗，仅旧桥一条跨 $i,y$。额外的同窗对只付定数。这里使用[逐边磁权](../returnpath/pair.md#结论)中**每份固定指定配对**的上界，不对撤回后的两外段分别使用同号 Hölder。即使 $i$ 在窗内，一枚从 $i$ 至窗的腿对每个位置用 $a_{1\vee |i-v|}$ 后求和也至多 $C\sqrt g$，由[宽纪录](../twoplane/regular.md#结论)的 $\rho<3$。$i=y$ 时用两角平方上界 $(\widehat{z_i\bar z_f})^2\le(\widehat{z_i^2\bar z_f^2}\,\widehat{|z_f|^2})^{1/2}$，连旧臂只有两条至窗及四条至窗的几何平均，同点自接可在指定配对的其它各桥之后读，给 $g^{3/2}$，也够。对位置求和，取初始各小量充分小，得 (1) 次行。

## 两个方向在同一条路的限制

例如 $x=x_0=9/8$，$p_0=9/8$，角图整路留在 $Q$ 时，任取
$$
                    \alpha<10/21,\qquad \beta>11/21.
$$
(1) 给某个 $\delta>0$ 使
$$
  \mathbb E\sum_l\sum_{L\ {\rm 二进}}
     \left(\mathbf1_{\{L\le R^\alpha\}} D_l^+[L]
                     +\mathbf1_{\{L\ge R^\beta\}} D_l^-[L]\right)
                             \lesssim R^{1/2-\delta}.
$$
确实两档上界各为 $R^{3/16+o(1)}L^{21/32}$ 和 $R^{27/32+o(1)}L^{-21/32}$。终值 $\sum_l L_{y_l}(a_*)$ 的期望为 $O(R^{3/16+o(1)})$，与[末表 (1)](chainrow.md#起表活动表和末表)同证，邻点允许取自身。因此若[首越大响应](chainrow.md#对无穷远大响应的要求)在所列幂次上不会消失，在正比例的角桥与高度对上，按 $+$ 次序的增量主要须在 $R^\alpha$ 外，而按 $-$ 次序的增量主要须在 $R^\beta$ 内。两种次序的增量可以出现在不同位置。不能据此把两界相加后宣称覆盖了全部增量。
