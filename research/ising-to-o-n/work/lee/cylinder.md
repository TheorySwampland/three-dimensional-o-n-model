# 不同截面的首投影与自由柱的一荷能隙

在三维最近邻自由 $XY$ 模型，$\beta=\beta_\chi$。取横截面 $B_R=[-4R,4R]^2$ 的无限长自由柱，用[一荷首达](../large-charge/passage.md)的记号
$$
 m_R=E_1(R),\qquad
 a_x=\langle\psi_1,z_x\psi_0\rangle,\quad
 a_* = \max_x a_x,\qquad B(R)=|B_R|\,a_*^2.
$$
$B(R)$ 是首投影的标量读数，与横截面集合 $B_R$ 区分。令 $L_R=\log(2R)$。这里证明
$$
 \boxed{\quad
 \limsup_{R\to\infty} R^{3/2} L_R^{3/2} E_1(R)>0 .
 \quad}                                                             \tag{1}
$$
它加强了沿子列的一荷幂次。已知[所有半径上的 $5/3$](../large-charge/scale.md)仍有较大的尺寸损失。在 (1) 选到的半径，电荷凸性也给同时对所有整数 $q$ 的 $E_q\ge |q| E_1$。

## 同层的加权读数

以下用 $Y_d(Q_n)=\sum_{x_1=0,\,|x|_\infty\le d}G_{Q_n}(0,x)$，其中 $Q_n=[-n,n]^3$ 为自由盒，$G$ 为零场点积。由[一荷首达 (2)、(5) 及结尾的虚角下界](../large-charge/passage.md)，有
$$
 c R^{-2}\le m_R,\qquad c\le B(R)\le C R^2m_R .                        \tag{2}
$$
以 $G_{\rm cyl}$ 表示半径 $R$ 的无限长柱点积。对任意非负权 $f$，由[改换终点的距离权公式 (2)](../large-charge/profile.md)有
$$
 \boxed{\quad
 \min_{i\in B_R}\sum_{y\in B_R}f_y G_{\rm cyl}((0,i),(0,y))
 \le C\frac{B(R)^2 L_R}{R^2}\sum_{y\in B_R} f_y .
 \quad}                                                             \tag{3}
$$
具体地，远层到中央层的点积在间距 $k$ 时至多 $C e^{-m_R k/2}/(1+k)$，总和由 (2) 至多 $C L_R$。所引公式中 $S=\sum_x a_x^2\le B(R)$ 且 $\sum_y f_y a_y\le a_*\sum_y f_y$，即得 (3)。这里 $f$ 可依赖于所有截面的确定性数据。

## 将另一个柱的低能模放进自由盒

若 $m_R\le1/R$，取 $k=\lceil1/m_R\rceil$，则
$$
 \boxed{\qquad
 Y_d(Q_d)\ge c k^2 a_*^2
 \qquad(d\ge C_0 k L_R).
 \qquad}                                                            \tag{4}
$$
在 $a_x=a_*$ 的点，按一荷传递算子的正谱，
$$
 G_{\rm cyl}((0,x),(k,x))\ge a_*^2 e^{-m_R k}\ge e^{-2} a_*^2.
$$
把柱在时间 $-D$ 和 $k+D$ 截成自由柱，$D=\lceil C_1 k L_R\rceil$。切两面边时按[能量协方差](../embedding/energy.md)及[复 Wick 界](../loop/overlap.md)插值，每条变动边的代价至多 $C e^{-2m_R D}$。两端到切面的距离均至少为 $D$，任一段的点积由增边至无限柱及一荷扇区范数至多 $e^{-m_R D}$。这里可先在大有限柱删两排边后送外端到无穷。因此总损失至多 $C R^2 e^{-2m_R D}\le e^{-2}a_*^2/2$，最后用 (2) 的 $a_*^2\ge c/R^2$ 及足够大的 $C_1$。

由 $R\le k$，平移并旋转这个截柱，整个图可置于 $Q_{C_2 k L_R}$，两点位移为横向的 $k e_2$。对每个横向 $|y|_1\le k$，使用[有限图的反射比较](../large-charge/slide.md#有限图的比较约定)，先将轴向位移缩到 $|y|_1$，再把它拆到两个横向坐标。每次允许先把图增大到含有其镜像的对称图，最后统一放进 $Q_{C_0 k L_R}$。这些图皆只有固定次反射，常数 $C_0$ 独立于 $R$。因而至少 $c k^2$ 个同层端点的点积各不小于 $c a_*^2$，得到 (4)。

## 跨截面的下包络

反设对某个 $0<\varepsilon\le1$ 和全部充分大的 $r$ 有
$$
 m_r\le \varepsilon r^{-3/2} L_r^{-3/2}.                                 \tag{5}
$$
记 $b_r=B(r) r^{-1/2} L_r^{3/2}$，由 (2) 得 $0<b_r\le C\varepsilon$。有固定 $r_0$ 和任意大的 $R$，可以选到 $I=I_R>0$ 使
$$
 I\le b_r\quad(r_0\le r\le R),\qquad b_R\le 2I .                        \tag{6}
$$
若 $\liminf b_r=0$，取 $r_0$ 足够大使 (5) 在此后始终成立，再取新低点。否则先取 $I$ 为该下极限的 $3/4$ 倍，再按下极限的定义选 $r_0,R$。以下让 $R$ 沿上述序列增长，$I$ 始终有绝对上界，但可趋零。

对任意整数 $1\le d\le 4R+1$，有
$$
 \begin{aligned}
 Y_d(Q_d)&\ge c\sqrt d,\\
 Y_d(Q_d)&\ge c\varepsilon^{-2} I^2 d/L_d
     &&\text{当 }d\ge\max\{d_0,I^{-2}\}.
 \end{aligned}                                                        \tag{7}
$$
第一式只须在[有限盒下界](../large-charge/slide.md)中取 $d$ 的一个小常数倍作内半径。第二式的 $d_0$ 可依赖 $r_0$，但不依赖 $I,R$。取
$$
 r=\left\lfloor c_1(I d)^{2/3} L_d^{-5/3}\right\rfloor .
$$
因 $I d\ge\sqrt d$ 且 $I\le C$，在 $d_0$ 足够大时有 $r_0\le r\le R$，$L_r\asymp L_d$，比较常数可与 $r_0$ 无关。对这根较窄的柱，用 (2)、(5)、(6) 得
$$
 c I r^{-3/2}L_r^{-3/2}\le a_*(r)^2\le C m_r,
 \qquad
 \varepsilon^{-1}r^{3/2}L_r^{3/2}\le k_r=\lceil1/m_r\rceil
              \le C I^{-1}r^{3/2}L_r^{3/2}.
$$
取先前的 $c_1$ 足够小，就有 $C_0 k_r L_r\le d$。因此由 (4) 得
$$
 Y_d(Q_d)\ge c k_r^2 a_*(r)^2
   \ge c\varepsilon^{-2} I r^{3/2} L_r^{3/2}
   \ge c'\varepsilon^{-2} I^2 d/L_d .
$$
这证明 (7)。$c_1$ 先由 (4) 选定，$d_0$ 最后选定。

## 侧壁补偿

对每个 $y\in B_R$，记 $d(y)=1+\operatorname{dist}_\infty(y,\partial B_R)$，最外圈点有 $d(y)=1$。令 $D_0=\max\{d_0,I^{-2}\}$，取如下非负权的和，
$$
 f_y=\mathbf1_{\{d(y)\le 10D_0\}}d(y)^{-1/2}
           +\frac{\varepsilon^2}{I^2}\frac{L_{d(y)}}{d(y)} .
$$
则 (3) 左边至少为 $c>0$。事实上对 $d(i)\ge4$，把半径 $d=\lfloor d(i)/2\rfloor$ 的自由盒放在 $(0,i)$。同层盒内诸点有 $d(y)\asymp d$。若 $d<D_0$ 用 (7) 首式和第一项权。若 $d\ge D_0$，用 (7) 次式和第二项权。若 $d(i)<4$，保留 $y=i$ 的一项即可。另一方面，每种深度至多有 $C R$ 个格点，故
$$
 \sum_{y\in B_R}f_y
 \le C R[\sqrt{d_0}+I^{-1}+\varepsilon^2 I^{-2} L_R^2].
$$
由 (3) 和 $B(R)\le2I R^{1/2}L_R^{-3/2}$，
$$
 1\le C\left[\frac{I^2\sqrt{d_0}+I}{L_R^2}+\varepsilon^2\right].
$$
先令 $R\to\infty$，最后一式中的 $C$ 与 $\varepsilon$ 无关，故在起初选 $\varepsilon$ 充分小时有矛盾。这证明 (1)。

这里的第一次对数代价来自将低能模保留在自由盒，第二次来自对所有侧壁深度求和，第三次来自一荷首达前的访问总数。由于 (3) 用了 $B(R)$ 的平方，它们最终给出 $3/2$ 的对数幂。只在下包络半径得到矛盾，不曾假定相邻截面的首投影可比。
