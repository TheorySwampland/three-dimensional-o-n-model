# 每枚副本的两根箭和其它开放轨迹

采用[定向轨迹](return.md)和[取根律](palm.md)，$N\ge3$，选向沿 $T$，$\zeta_i=T_i+\mathrm iY_i$。零场有序纯态中 $m=\nu T_0$。有限齐次正场图也可，以下把无限轨迹换为场开迹，$m$ 换成实际磁化。以下为研究推导，待复核。

## 同时记录轨迹时间和箭数

对每条无限轨迹 $\gamma$，记 $k_e(\gamma)$ 为经过无向边 $e$ 的箭数，正反均计。每个副本的两支箭可以分属两条轨迹。对任意有限支撑参数 $u_i,t_e$，
$$
 \boxed{\begin{aligned}
  &\mathbb E\prod_{\gamma\text{ 无限}}
       \left(1+\sum_i u_i w_i(\gamma)+\sum_e t_e k_e(\gamma)\right)\\
  &\quad=\nu\exp\left[\sum_i u_i\zeta_i+
       2\beta\sum_{e=xy}\left(
        t_e(r_y\zeta_x+r_x\zeta_y)+t_e^2\zeta_x\zeta_y\right)\right].
 \end{aligned}}                                                     \tag{1}
$$
$w_i(\gamma)$ 含原点时间份额和投影半径。对每份副本，令两支箭各乘矩阵 $I+t_e A$，$A=\sigma_T+\mathrm i\sigma_Y$。因 $A^2=0$，每条轨迹的非零标记至多一个，闭圈不能带标记。这和[点上的幂零插入](return.md#幂零插入)同时使用仍然如此。由
$$
  \operatorname{Tr}[A(P_xP_y+P_yP_x)]=\zeta_x/r_x+\zeta_y/r_y,
   \qquad
   \operatorname{Tr}(P_x A P_y A)=\zeta_x\zeta_y/(r_xr_y)
$$
即得 (1)。同一副本两箭都被标记时用第二式，这一项不能当作选中两份不同副本。先在有限场图使用，再由局部指数矩和[分组收敛](return.md#排除通过无穷远的连接)传入极限。

若每份边副本另独立公平选一支箭，只允许选中者带标记，记相应次数为 $c_e(\gamma)$，则把 (1) 左侧的 $k_e(\gamma)$ 换为 $c_e(\gamma)$，右侧删去 $t_e^2$ 项并将一次项除以二。

## 按系数比较

记 $D_E$ 为经过有限边集 $E$ 的不同无限轨迹数。在 $Q_\beta$ 下记 $D_E^*$ 为其中除根轨迹外的数目。对 $s\ge0$，
$$
 \boxed{\quad
   \max\{\mathbb E(1+s)^{D_E},\mathbb E_{Q_\beta}(1+s)^{D_E^*}\}
           \le\exp\left[|E|\big(4\beta m s+2\beta m^2s^2\big)\right].
       \quad}                                                       \tag{2}
$$
更强地，分别把 (1) 的左侧记成 $F$，在取根律下只对其余轨迹的同样乘积取均值记作 $F^*$。两者都按 Taylor 系数逐项不超过
$$
        \exp\left[m\sum_i u_i+
             \sum_e (4\beta m t_e+2\beta m^2 t_e^2)\right].           \tag{3}
$$
事实上 $F^*=\partial_{u_0}F/m$。在 (1) 右侧的非负系数展开中可把所有额外半径因子去掉取上界，因给定 $z$ 后同号荷矩非负且 $r_i\le1$。再用[同号荷全阶界 (3)](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)
$$
          0\le\nu\prod_{a=1}^l\zeta_{i_a}\le m^l
$$
即得 (3)。把 $t_e=s\mathbf1_{e\in E}$ 且点参数置零，每条碰到 $E$ 的轨迹至少给一次，故得 (2)。

若只记随机的一根箭，用来计其余无限轨迹的次数，则有无二次修正的逐边阶乘矩界，允许边列重复，
$$
       \mathbb E_{Q_\beta}\sum_{\gamma_1,\ldots,\gamma_l
                          \text{ 互异且非根轨迹}}
                   \prod_{a=1}^l c_{e_a}(\gamma_a)\le (2\beta m)^l .
$$
未取根的同式也成立。$N=3$ 时普通的单边一次矩正好达到这份上界。在全部分量数下，
$$
        Q_\beta(D_E^*\ge1)\le4\beta m |E|.
$$
因此趋向假设的零磁化端点时，体积 $o(1/m)$ 的任意确定区域内，其它无限轨迹在取根律下也以概率趋于一地缺席。对点时间还有逐点的精确差值
$$
        \mathbb E_{Q_\beta}\sum_{\gamma\text{ 非根无限}} w_j(\gamma)-m
             =-\frac{\nu(Y_0Y_j)-\operatorname{Cov}_\nu(T_0,T_j)}m
             \le0 ,
$$
由 (1) 用两枚点标记和[纵横协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)即得。$N=3$ 时，经边 $xy$ 的其余无限箭数的均值差是两端点时间差相加再乘 $2\beta$。该差与根轨迹本身的到达、有限圈的到达一起进入[热响应 (4)](palm.md#与真实温度亏损的关系)，尚不能单独对它作全格求和。

## 用外边界计进入的轨迹

零场有序纯态中，令 $D_B$ 为进入有限点集 $B$ 的不同无限轨迹数，$D_B^*$ 删去根轨迹，$\partial_E B$ 为恰一端在 $B$ 的边集。每条进入的无限轨迹在两个时间方向都离开 $B$，因为有限点集上总箭数几乎必然有限。故在 (3) 取 $t_e=(s/2)\mathbf1_{e\in\partial_E B}$ 有
$$
  \max\{\mathbb E(1+s)^{D_B},\mathbb E_{Q_\beta}(1+s)^{D_B^*}\}
     \le\exp\big[|\partial_E B|(2\beta m s+\beta m^2s^2/2)\big]
                    \qquad(s\ge0).
$$
特别边长 $o(m^{-1/2})$ 的盒内，在取根律下以概率趋于一没有其它无限轨迹。此推论不直接适用于有限场开迹，因为端点可能在盒内。
