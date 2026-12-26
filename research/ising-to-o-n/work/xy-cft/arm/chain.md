# 三枚份额的交替式与一条开迹上的角响应

**研究推导，待复核。** 采用[两方向及单纯形份额](../amplitude/share.md#两方向的共同底图)的有限铁磁 XY 图，任意非负纵场 $h$。下面把[镜像根的三枚标记](../../large-charge/rootring.md)转成带场单图上的恒等式。它可在同号二点很小的情形检验一条开迹的局部长度。只用同一张图的三点磁矩，不把标记落在开迹上的事件当作独立。

## 三枚标记

记 $z_i=e^{\mathrm i\theta_i}=X_i+\mathrm iY_i$，$m_i=\langle X_i\rangle_h$，$K_{ij}=\langle Y_iY_j\rangle_h$，$G$ 是撤去纵场的单分量核。对互异的 $x,w,y$，置
$$
 T_w=\langle z_x z_y\bar z_w\rangle_h,\quad
 T_x=\langle z_w z_y\bar z_x\rangle_h,\quad
 T_y=\langle z_x z_w\bar z_y\rangle_h,\quad
 T_+=\langle z_x z_w z_y\rangle_h.
$$
四项均为非负实数。取两份独立物理流，按差方向在普通点配对，两端均在场边的迹称为开迹。对每条开迹 $\gamma$，记 $R_{\gamma,i}$ 是它在 $i$ 得到的单纯形份额。即给定重数及无向配对，点 $i$ 的单位一均匀分给该点每个接合和一枚余量，各点独立。标点可在同一开迹上多次出现。令 $A_w$ 为
$$
             \mathbb E\sum_\gamma R_{\gamma,x}R_{\gamma,w}R_{\gamma,y}
$$
中只取所选 $w$ 接合在所选 $x,y$ 接合之间的部分，允许两种方向。$A_x,A_y$ 同理。令 $B_{xy}$ 为所选 $x,y$ 的两个接合在同一条迹上，所选 $w$ 接合在另一条开迹上的相应期望，前一条可为开迹或闭圈。则
$$
 \boxed{\quad
       T_w^2+T_+^2-T_x^2-T_y^2
                  =4(A_w-A_x-A_y-B_{xy}) .
       \quad}                                                       \tag{1}
$$

事实上，写物理角为 $\alpha+\delta,\alpha-\delta$，在三处分别插入 $e^{2\mathrm i\sigma_i\delta_i}$，$\sigma_i\in\{-1,1\}$。两份物理积分的乘积正是相应三点荷矩的平方。对普通边和接场边作指数展开，固定全部无向总重数及编号、和方向 $\alpha$ 的取向。差方向 $\delta$ 在各普通点配对。若 $i$ 的无标半度为 $d_i$，两枚同号标腿不能互配，故加入它们相当于拆开一枚普通接合，配对系数由 $1/d_i!$ 变为 $1/(d_i+1)!$。比例 $1/(d_i+1)$ 就是该接合的平均单纯形份额。两枚标腿有编号，在拆开的两侧有两种安放。若该点本无接合，带标项也为零。

一条无标的开迹或闭圈原有两种差方向。若它上面有 $k>0$ 枚所选接合，各段能取向恰要求沿它的标号正负交替，闭圈按循环理解。可取向时各段方向均已确定。因此在无标单纯形项上，这条迹另乘 $2^{k-1}$ 及交替指示。全部场端自由接受两种取向，故开迹首末不另加限制。于是四个平方按 (1) 的系数组合时，

* 三个接合在三条开迹上的项相消，闭圈上只有一枚标记的项为零。
* 两个在同一条迹上时，若为 $x,y$，只有 $T_x^2,T_y^2$ 保留，各给 $-2B_{xy}$。其它两种分组相消。
* 三个在同一条开迹上时，只保留中间标号异于两侧的项，因子为四。三枚标记不能在同一闭圈上交替。

这给出 (1)。此处和方向与差方向的配对规则正是[固定端面双流](../../large-charge/ghost.md#边界定向和跨副本标记)的规则。没有把给定无向总重数后的角积分当作正测度。

## 两枚近点与一枚远点

置
$$
      J_{xw;y}=\langle \sin(\theta_x-\theta_w)Y_y\rangle_h,\qquad
      L_{xw;y}=\langle \cos(\theta_x-\theta_w)X_y\rangle_h .
$$
有 $T_w-T_x=2J_{xw;y}$，$T_w+T_x=2L_{xw;y}$，且 $L_{xw;y}\ge2G(x,w)m_y$，由 Ginibre。又
$$
 0\le T_y \le
           m_xm_wm_y+2m_xG(w,y)+2m_wG(x,y).
$$
确实，$T_y=\langle (X_xX_w-Y_xY_w) X_y\rangle_h+
\langle (X_xY_w+X_wY_x)Y_y\rangle_h$。对第一项按[实色配对](vacuum.md#记号与抽路)展开，$x,w$ 直接互配的贡献完全消去。所剩三腿全接场，或 $y$ 配至 $x,w$ 中的一枚，另一枚接场。后一个期望也只需一次配对再接场。用逐项削弱、撤场二点上界及当前磁化上界即得。因此
$$
  \boxed{\quad
     2 m_y G(x,w)|J_{xw;y}|
        \le \mathbb E\sum_\gamma R_{\gamma,x}R_{\gamma,w}R_{\gamma,y}
                +\tfrac14 T_y^2 .
  \quad}                                                            \tag{2}
$$
这里 $J$ 正时用 (1)，负时交换 $x,w$。这一估计保留了 $T_y$ 的同号近对代价。

## 带场的单壳判据

在 $\beta_\chi$ 三维最近邻图假设[非零全格距极限](../normalization.md)，$a_s^2=G_\infty(0,se_1)$，$\mathcal X_s=s^3 a_s^2$。取边长 $s$ 的体窗 $Q$，假设其中
$$
          c m\le m_i\le C m,\qquad 0<m\le C a_s,\qquad
          G(i,j)\ge c G_\infty(i,j).
$$
对每个 $0<t<1/20$，令 $\mathcal D_t$ 是 $Q$ 中满足
$$
        ts\le |x-w|_\infty\le 2ts,\qquad
        |x-y|_\infty,|w-y|_\infty\ge s/5
$$
的三元组。令 $\mathcal J(t)$ 是这些三元组上 $|J_{xw;y}|/(m a_s^2)$ 的均匀平均。按全部开迹计算，设 $R_\gamma(Q)=\sum_{i\in Q} R_{\gamma,i}$。对任意固定 $1<d<2\Delta$，$ts\ge2$，有
$$
 \boxed{\quad
     \mathcal J(t)\le C_d t^d\left(
       1+t^{-3}\frac{\mathbb E\sum_\gamma R_\gamma(Q)^3}
                             {s^3 m^2\mathcal X_s^2}\right).
 \quad}                                                             \tag{3}
$$
这是对 (2) 求和，使用 $G(x,w)\ge c_d a_s^2 t^{-d}$，$T_y\le C m a_s^2$ 及 $|\mathcal D_t|\ge c t^3s^9$。故若沿一列尺度该归一三次矩趋零，所有固定小 $t$ 的角响应上极限至多为 $C_d t^d$。反之，只要在固定尺度比的极限中排除该角响应的超线性消失，就能在给定窗内取得同迹三次矩的自然尺度下界。式 (3) 仍在所有开迹上取和，未把只回到同一端的迹排除。
