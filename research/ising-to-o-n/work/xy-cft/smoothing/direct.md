# 只在根部削弱的图，硬端可换成普通端至次幂精度

**条件推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。假设[非零全格距极限](../normalization.md)与[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。沿用[纵场接触权](touch.md)记号，$a_R$ 为单分量核平方根，与复二点的平方根只差常数。记 $L(R)=\exp(C\sqrt{\log(2+R)})$，以下可逐次增大 $C$。

令 $x=0$，$Q_R$ 是最大范数闭格盒。允许任意削弱 $Q_{\lfloor R/8\rfloor}$ 内的边及振幅，其余地方完整。实际读数也含振幅。外沿 $\partial Q_R$ 全钉第一轴正向时，记根磁化为 $m$。设 $f$ 是
$$
                          R/3\le |z|_\infty\le 2R/3
$$
上均匀概率，$G$ 为该削弱图在 $Q_{R-1}$ 内的自由零场单分量核。则有
$$
       \boxed{\qquad
                       G(x,f)\ge m a_R/L(R).
               \qquad}                                              \tag{1}
$$
不要求 $m/a_R$ 有下界。$G$ 亦可取更大自由图上的同一读数。

## 硬端路径所接的簇

在 $Q_{R-1}$ 上，$h$ 是外钉产生的纵场，支于最外一层。$m=K_h(x,h)$，可设 $m>0$。对横向 FK 簇 $C$ 写
$$
       U_C=\sum_{z\in C}h_z r_z,\qquad F_C=\sum_{z\in C} f_z r_z,
       \qquad \xi=K_h(x,f)=E[r_x F_{C_x}].
$$
因 $K_h\le G$，只须对 $\xi$ 给下界。先证明
$$
           P:=E[r_x U_{C_x} F_{C_x}]
                            \ge m a_R/L(R).                         \tag{2}
$$
确实按 $r_xU_{C_x}/m$ 偏置，依[开路与原簇的联合取样](../arm/attach.md#路径给定后的补开)，有一条从 $x$ 到外沿内邻点的横向实色开路，其支撑 $S$ 在 $C_x$ 内。先给定这条路和余振幅，取路上首次到达半径 $\lfloor R/2\rfloor$ 的点 $w$，置 $s=\lfloor c R\rfloor$，$c$ 固定充分小。对每个 $z\in Q_s(w)$，路径从 $w$ 走到首次距 $w$ 为 $s$ 的地方，已给出 $Q_{2s}(z)$ 中某一坐标连续 $s$ 层的投影。$z$ 周围所需的完整缓冲区因 $c$ 充分小而存在。因此[给定开路后的接通 (6)](touch.md#给定一条已抽路径后的接通)给出 $r_z\mathbf1_{\{z\in C_x\}}$ 的条件均值至少为 $a_s/L(s)$。这些 $z$ 的 $f$ 质量有固定正下界。用 $a_s\asymp_c a_R$ 即得 (2)。

## 去掉场权

两次 Cauchy 给出
$$
       P^4\le \xi^2\, E[r_x U_{C_x}^3]\,
                              E[r_x U_{C_x} F_{C_x}^2] .            \tag{3}
$$
第一个均值不超过 $L(R)m$，见[纵场接触权 (1)](touch.md#横向-fk-簇上的纵场权)。第二个均值只取四个标签同簇，故
$$
 \begin{aligned}
 E[r_x U_{C_x} F_{C_x}^2]
 &\le\langle Y_xY_hY_f^2\rangle_h \\
 &\le m G(f,f)+2\xi\sup_q K_{q,h}(f,h)
 \le C(m a_R^2+\xi a_R).
 \end{aligned}                                                      \tag{4}
$$
按[真实配偶](../arm/vacuum.md#记号与抽路)先抽 $x$ 到 $h$ 或到一枚 $f$ 的路，$q$ 表任一余振幅。余图中的 $K_{q,h}(f,h)$ 由 Ward 就是 $f$ 上的纵向均值，放回振幅后由[一荷上界](../crown.md)至多 $C a_R$。$G(f,f)$ 由全格普通二点求和。若 $\xi\ge m a_R$ 已足够；其余情形以 (4) 中的首项控制两项。代入 (3) 和 (2)，得 $\xi\ge m a_R/L(R)$。

## 三荷可见信号

改用复二点单位，记
$$
       g_R=\langle z_x\bar z_{R e_1}\rangle,\qquad
       c_R^2=\langle z_x^3\bar z_{R e_1}^3\rangle,\qquad
       v_R=g_R^{-3/2}\langle z_x^3
                    \bar z_{R e_1}\bar z_{R e_2}\bar z_{R e_3}\rangle .
$$
在[确定小盒削弱](defect.md)的全部前提下，沿该页的不可见共同子列，有
$$
                \boxed{\qquad v_R\ge c_R/L(R).\qquad}              \tag{5}
$$
这里不用选定确定振幅表，直接对[两份独立的本端路径](defect.md#两份独立的本端路径)中一份 $d\sigma(p)$ 积分。具体取 $r=\lfloor R/8\rfloor$，先固定 $\kappa<1/100$ 使局限盒包含在 $Q_{\lfloor r/8\rfloor}$ 内，再固定充分小的 $s$。两条本端路径从 $x$ 分别接到 $u_1,u_2$，两辅助点在 $sR$ 单位下互离且避开根。该页 (3) 及其后的下界给出
$$
                  \int D(p)\,d\sigma(p)\ge c_s c_R g_R ,
$$
其中 $D(p)$ 是 $r$ 处全钉下的第一谐波。对每张 $p$ 在 $r$ 尺度用 (1)，取其环窗 $f$，积分得
$$
 c_s c_R g_R^{3/2}/L(R)
       \le\int G_p(x,f)\,d\sigma(p)
       \le \sum_w f_w C(3x-u_1-u_2-w)\le C_s v_R g_R^{3/2}.
$$
中间的 $G_p$ 用全格复二点。第二个不等式是将余图的最后一条普通腿配回去，再放开局限及配偶限制；最后一个用[三荷信号的固定比例比较](../pole/signal.md)。固定常数吸进 $L$ 便得 (5)。

因此在[可见径向能量界](../visitor.md)的前提下，若固定 $p<L_3$ 及向内纪录常数且适用[三荷分解](../pole/factor.md)，则相应全部充分大纪录上都有 (5)。若不然可取一列违反任意固定 $C$ 的纪录，再取共同子列即矛盾。此处只给次幂精度，$v_R/c_R\to0$ 仍未排除。
