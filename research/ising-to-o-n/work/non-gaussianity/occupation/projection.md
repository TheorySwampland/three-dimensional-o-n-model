# 同一镜面上的全图双真空比较

**研究稿，待复核。** 任意有限反射对称铁磁 XY 图，零场自由边界。用[镜面折叠](../../sector/fold.md)的记号，镜面为 $S$，左内区为 $L$，反射为 $\vartheta$，没有跨过镜面而不碰镜面的边。给定任意 $W\subset L$，比较三种概率。

* $p_\alpha$ 是单份真空折叠，给右半反向后的 $\alpha$ 方向配对，有触面迹经过 $W$ 的概率。
* $p_\eta$ 是单份真空折叠，给保留原箭头的 $\eta$ 方向配对，有触面迹经过 $W$ 的概率。
* $p_2$ 取两份**独立全图**普通真空，同向叠加，逐点均匀配对。它是有一条重配圈既碰 $W$ 又碰 $S$ 的概率。只把其中一份反向后再叠加也一样。

以下比较不要求二点幂包络，也不把图截到左半。

$$
 \boxed{\qquad
  p_\eta\le p_\alpha,\qquad
  p_\alpha+p_\eta\le 2p_2 .
 \qquad}                                                          \tag{1}
$$

更精确地，按[完整披露](../../large-charge/foldlaw.md)记录碰到 $W$ 的全部配对圈、圈上的另一方向和 Beta 参数，若发生相应触面事件，改记同一个符号 $*$。两份全图真空中不出现 $*$ 时，这些圈也都位于左内区。三种记录的概率律分别为 $P_\alpha,P_\eta,P_2$，总变差按事件差上确界计，则
$$
 \boxed{\quad
 \|P_\alpha-P_2\|_{\rm TV}\le
 \|P_\eta-P_2\|_{\rm TV}=p_2-p_\eta .
 \quad}                                                            \tag{2}
$$
特别地，对任意独立随机 $W$，包括给定另一条普通开迹后取其在左侧测试窗内的访问集，都能先固定 $W$ 应用 (1)，再平均。因此普通开迹撞到真空触面集的概率至多为它撞到全图双真空中碰面的重配圈并集概率的两倍。这一替代无需按碰到的点数付费。

## 三种密度

每个非星号记录 $\Gamma$ 先保留所有配对圈及另一套箭头。按[真空删环](../../ising-i/trace.md)拆配对分母，禁点 $W$ 上余因子 $p_v=0$，其余在 $L$ 内逐点引入 $p_v=\sqrt{t_v}$，未被披露的点取一。已披露部分在非配对方向贡献的散度为偶数，所需余荷按符号约定写成 $2q$。已披露的每条边都在 $L$，$q$ 支于这些圈，并有 $\sum_v q_v=0$。所有组合权、已用边权及 Beta 积分合为共同测度 $d\rho(\Gamma)$，不含余图配分，也不含整图真空配分的倒数。

给定镜面角 $\tau$，以 $Z_0(\tau)>0$ 表未改左半积分，面内作用两侧各分一半。$A(\tau)$ 为同一积分中将边权改为 $p_u J_{uv}p_v$ 并插入 $z^q$ 的结果，$p$ 在镜面取一。全图配分为 $Z=\int Z_0^2d\tau$，$d\tau$ 是 Haar 概率。记
$$
 d\nu(\tau)=Z_0(\tau)^2 d\tau/Z,\quad
 H_\Gamma(\tau)=A(\tau)/Z_0(\tau),\quad
 m_\Gamma=\mathbb E_\nu H_\Gamma\in\mathbb R.
$$
实性来自所有角同时变号。设 $U_\Gamma=\operatorname{Var}_\nu(\Re H_\Gamma)$、$V_\Gamma=\mathbb E_\nu(\Im H_\Gamma)^2$。在非星号记录上有
$$
 \begin{aligned}
 dP_2/d\rho &=m_\Gamma^2,\\
 dP_\eta/d\rho &=\mathbb E_\nu|H_\Gamma|^2
                  =m_\Gamma^2+U_\Gamma+V_\Gamma,\\
 dP_\alpha/d\rho &=\mathbb E_\nu H_\Gamma^2
                  =m_\Gamma^2+U_\Gamma-V_\Gamma .
 \end{aligned}                                                       \tag{3}
$$
后两式正是[标记核 (2)–(3)](../../sector/marked.md)的无外腿版本。折叠情形的余荷在两半分别同号、异号，故余积分是 $A^2$ 或 $|A|^2$ 对镜面角的积分。第一式中两份图各只在左侧削弱，配对方向无源，另一方向所需的 $2q$ 分成两份相反荷。给每一份补回其未改右半，归一化的两积分分别为 $\int A Z_0d\tau/Z$ 和其共轭。两份未改右半在此独立积分。两者相乘就是 $m_\Gamma^2$。三个计算中禁点不留余边，故记录均能唯一找回，无其它回避因子。

记 $U,V$ 为 $U_\Gamma,V_\Gamma$ 对 $\rho$ 的积分。由 (3)，
$$
 p_2-p_\eta=U+V,\qquad
 p_2-p_\alpha=U-V .
$$
立即得到 (1)。非星号上 $P_\eta-P_2$ 非负，$P_\alpha-P_2$ 的正、负部质量分别至多 $U,V$。加入星号补足总质量后，后一对律的总变差至多 $\max(U,V)$，得到 (2)。

## 小盒内完成的记录

三维最近邻临界 $\beta_\chi$ 自由态，令 $W\subset Q_h$，镜面取 $x_1=n$，$n\ge 8(h+1)$。给定 $h\le r$，$8(r+1)\le n$。令 $E_r$ 表示非星号且所披露的圈都在 $Q_r$ 内，空披露也算。先固定位置，取关于指定平面的自由盒穷竭。记 $|P-Q|$ 为差测度的变差测度。则有
$$
 \boxed{\quad
 |P_\alpha-P_2|(E_r)\le |P_\eta-P_2|(E_r)
       \le C(r+1)/n .
 \quad}                                                            \tag{4}
$$
这里的 $P_2$ 在 $E_r$ 上只读全图双真空重配中碰 $W$ 的圈是否全在 $Q_r$ 内及相应记录，不需定义无穷圈的闭合。特别是对 $E_r$ 内任意事件有相同误差，也可用 $[0,1]$ 值读数。

事实上令 $z_v=e^{\mathrm i\theta_v}$，以 $p$ 只在左内区改动，置局部函数
$$
 \Phi_\Gamma=z^q
 \exp\left(\sum_{uv}J_{uv}(p_u p_v-1)\cos(\theta_u-\theta_v)\right).
$$
在 $E_r$ 上其支撑包含在 $Q_{r+1}$ 内。有限图中 $H_\Gamma$ 是 $\Phi_\Gamma$ 给定镜面角的条件期望。因此 $U_\Gamma+V_\Gamma$ 是中心化后实部、虚部的两个反射平方范数之和。它只用 $\Phi_\Gamma$ 的一阶矩及与其反射像的二阶矩。固定记录后这些局部矩都传到全格极限。由于圈全部在固定盒中，参与的边数有限，指数和的绝对值有只依赖固定盒的界。$\rho(E_r)$ 有限，直接把圈限制放宽为该盒内的两份有向流，所有边重数以阶乘级数求和，逐点已披露配对的排列数由对应的配对分母抵消。因此亦可在 (3) 中先固定 $r$ 后传极限。

对 $\Phi_\Gamma$ 的两个中心化实分量应用[穿过正间隙的预测估计 (1)](../../continuity/prediction.md)。取近镜距 $l=2(r+1)$。每个分量的远反射平方范数至多是 $C l/n$ 乘六个近反射平方范数之和。对每个近镜面，$E_r$ 中的同一记录仍严格在镜面一侧，可用同一 $\rho$、同一局部函数。近反射的两项之和对 $E_r$ 积分至多为一，因为它们之和就是该近镜面相应的 $d(P_\eta-P_2)/d\rho$。据此积分得 (4)，没有按盒中边数或披露重数收费。

只用 (4) 时，若在 $Q_r$ 内尚未完成披露，误差仍至多是相应越盒概率。故它不单独给出[占盒容量所需的衰减](../../large-charge/hitcapacity.md)。同样，(1) 只给出用全图双真空代替反射真空的方向，还需独立控制重配圈的触面概率。

## 正容量也可转移

仍在三维临界自由态，固定有限窗 $D\subset L$。$F_\alpha,F_\eta$ 为两种折叠中触面迹在 $D$ 内访问的点集，$F_2$ 是两份全图真空重配中所有碰面的圈在 $D$ 内访问的点集。随机集在同一个有限反射图上计算，正容量始终用全格自由二点 $G$ 定义，$C_+(\varnothing)=0$。则
$$
 \boxed{\quad
 \mathbb E C_+(F_\alpha)+\mathbb E C_+(F_\eta)
        \le C \mathbb E C_+(F_2).
 \quad}                                                             \tag{5}
$$
常数不依赖半径和有限图。可对右侧改用碰到 $D$ 又离开其任一固定左侧缓冲区的全部重配圈在 $D$ 内的访问集，所得上界更大但只用有限区内的配对信息。

为证 (5)，取不小于 $\max(1,\operatorname{diam}_\infty D)$ 的二进数 $T$，用[占盒容量 (3)–(5)](../../large-charge/boxcapacity.md)构造
$$
 q_T(L)=X_T^{-1}I+\gamma L+\sum_\nu c_\nu(I-e^{-s_\nu L}),
 \quad K_T=q_T(L)^{-1},\qquad L=-\Delta ,
$$
其中 $X_T=\sum_{Q_T}G$，$\gamma,c_\nu\ge0$，$s_\nu>0$，写成有限和。$K_T$ 是一条平移不变连续时间随机游走的 Green 核，最近邻每条边率 $\gamma$，另在速率 $c_\nu$ 的各时钟响时按热核 $e^{-s_\nu L}$ 跳一步，按速率 $1/X_T$ 独立杀死。记死前轨迹的点集为 $\mathscr R$，含起点。对 $A\subset D$，
$$
 \sum_{z\in\mathbb Z^3}\Pr_z(\mathscr R\cap A\ne\varnothing)
       = X_T C_{K_T,+}(A)\asymp X_T C_+(A),                         \tag{6}
$$
其中 $C_{K_T,+}$ 把容量定义中的 $G$ 换成 $K_T$。事实上，取以 $K_T$ 定义的极小能量概率乘以容量，得支于 $A$ 的非负测度 $\lambda$，满足 $K_T\lambda=1$ 于 $A$。这一点用所引文中截断后的平衡势。空集取零。故 $K_T\lambda(z)$ 是命中概率，因为游走首次进入 $A$ 前累计的 $\lambda$ 积分为零，进入后由强 Markov 性其均值为一。对起点求和，$K_T$ 每列之和为 $X_T$。容量可比来自所引文中对 $D$ 上非负测度的两个二次型比较。

现在独立取 $W=\mathscr R\cap D$，逐起点用 (1) 再以 (6) 求和，即得 (5)。特别地，若 $D=K_R$ 为[坏尺度](../../large-charge/criticalcapacity.md)的深窗，$T\asymp R$，则
$$
 \frac{1}{R^3}\sum_z
 \Pr_z(\mathscr R\cap F_2\ne\varnothing)=o(1)
 \quad\Longrightarrow\quad
 A_R\mathbb E C_+(F_\alpha)=o(1),\qquad A_R=X_R/R^3 .
$$
先取有限图上极限，再放大 $R$。这只需估计一个独立游走的命中概率，无需逐盒上界。还可以用 $F_\alpha$ 自身替换左式中的 $F_2$，此时为等价判据。
