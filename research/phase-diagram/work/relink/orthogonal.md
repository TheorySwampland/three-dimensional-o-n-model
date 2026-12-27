# 正场中任意两条远键的逐项界与三、四分量的加倍幂次

研究推导，待复核。$N=3,4$。在任意有限铁磁单位球面图上加非负纵场表，沿 $X$ 方向。$Y$ 为一根横轴。记
$$
       M_i=\langle X_i\rangle,\qquad K_{ij}=\langle Y_iY_j\rangle,
       \qquad C_{ij}=s_i\cdot s_j,\qquad
       A_{ij}=X_iX_j-Y_iY_j .
$$
$A_{ij}$ 在本页是未取均值的变量。对两个位置对 $I=(i,j),J=(k,l)$，写
$$
       b_I=M_i+M_j,\qquad K_{I,J}=\sum_{a\in I,c\in J} K_{ac}.
$$
点对不必是图的边，四点允许重合，求和按标号计数。

## 逐项比较

令 $D_I,D'_J$ 各自在 $XX,YY$ 中选取，$Y$ 始终是同一横轴，则
$$
 \boxed{\quad
    |\operatorname{Cov}(D_I,D'_J)|
           \le \operatorname{Cov}(A_I,A_J)
           \le C\big(b_I b_J K_{I,J}+K_{I,J}^2\big).
        \quad}                                                      \tag{1}
$$
若也允许 $D,D'$ 取点积 $C$，仍有首尾两端的比较，常数可放大。

取另一根横轴 $W$，按 $X,W$ 平面的逐点半径条件化。由[两块的格条件](../disorder/charge.md#两个平面比较)，半径律满足 FKG。给定半径时，$X_iX_j$ 的条件均值随每个半径不减，$Y_iY_j$ 的条件均值不增，且两组条件独立。同一块内两份 $XX$ 的条件协方差非负，两份 $YY$ 的条件协方差也非负。确实第一块在非负纵场下用圆周 Ginibre，第二块为无场 Ising 或圆周，各个余弦积拆成和、差角余弦。故对任意两对位置，
$$
 \operatorname{Cov}(XX,XX)\ge0,\qquad
 \operatorname{Cov}(YY,YY)\ge0,\qquad
 \operatorname{Cov}(XX,YY)\le0 .                                    \tag{2}
$$
这说明展开 $\operatorname{Cov}(A_I,A_J)$ 的四项全部同号。

置 $z=X+\mathrm iY$，$z_f=\sum_i f_i z_i$，$f,g$ 均为非负表。由[二元行列式及四阶项](../center/product.md#二元行列式)直接有
$$
 \left|\operatorname{Cov}(\operatorname{Re}z_f^2,
                         \operatorname{Re}z_g^2)\right|
     \le C\big(M_f M_g K(f,g)+K(f,g)^2\big).                         \tag{3}
$$
具体地，把正负荷变量分别沿 $f,g$ 合并，仍满足该处稳定逼近的要求。施加同号和异号的两个行列式，交叉块平方范数的极限之和为 $2K(f,g)$，单侧迹分别趋于 $M_f,M_g$，取四阶式半和即得。用
$$
             2A_{ij}=\operatorname{Re}(z_i+z_j)^2
                          -\operatorname{Re}z_i^2-\operatorname{Re}z_j^2
$$
在两组分别极化，得 (1)。

若涉及点积，需要两根不同横轴的读数。实配对给
$$
 \operatorname{Cov}(Y_iY_j,W_kW_l)
      =\operatorname{Cov}(Y_iY_j,Y_kY_l)-H,\qquad
 H=\tfrac14\langle w_i w_j\bar w_k\bar w_l\rangle\ge0,
             \qquad w=Y+\mathrm iW.
$$
$H$ 是跨两组的两种无场腿配对权之和。用[同一强平面中的荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，或[横向二路的比较](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md#结论)，得 $H\le C K_{I,J}^2$。只须在 $Y,W$ 平面把 $I$ 合并作一组正源、$J$ 合并作一组负源。因背景场在平面外，$\langle e^{x w_I}\rangle=1$，对数在负源变量上的二阶导数非正，故
$$
       \langle w_I^2\bar w_J^2\rangle
                         \le 2\langle w_I\bar w_J\rangle^2
$$
其中 $w_I=w_i+w_j$，只需取二阶平衡项。合并后的左侧含四倍所求单项，其余项均非负。逐个分量相加即证点积版本。

## 不限长度的键表

现在取三维最近邻，正紧逆温区间，正齐次场 $0<h\le1$，有限偶周期体积 $V$，写 $M$ 为实际磁化，$\chi=M/h$。对任意位移 $r$，有
$$
 \boxed{\quad
   \frac1V\operatorname{Var}\sum_x D_{x,x+r}
      \le C\left(M^3/h+\sqrt{M/h}+\chi^2/V\right).
       \quad}                                                       \tag{4}
$$
允许用任意带符号的系数表，若每点作端点的总绝对权不超过二，计数时无向键两端各收费一次。这由 (1) 的首尾式、横向行和 $\chi$ 和[横向平方和 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#一正场周期图上的横向平方和)即得。长边只作为观测，未对增加长边后的模型使用高斯支配。

同一估计对任意 $N\ge3$ 的 $D=A$ 仍成立，这时直接用 (3) 和极化，没有用 (2)。

## 两个远点的温度模

对 $N=3,4$，$m_b=0$，有
$$
 \boxed{\quad \sup_r
  \left|\nu_\beta D_{0,r}-\nu_b D_{0,r}\right|
           \le C_\theta|\beta-b|^\theta,\qquad 0<\theta<7/52 .
    \quad}                                                         \tag{5}
$$
$D$ 可取点积、同一轴的横向二点或纵向二点，$\nu$ 沿同一纵轴撤场。若 $M_b(h)\lesssim h^s$，$0<s\le1/5$，可将幂上端点换为 $6s/(2+6s)$。

用[等磁化曲线](level.md#只在磁化过小的区段提高场强)，取
$$
    \delta=|\beta-b|,\qquad t=\delta^{3/(2+6s)},\qquad
    u^2=\delta t^{-2/3}\sqrt{\log(2/t)} .
$$
仍先在有限图走曲线，场强 $h_V\ge t$，磁化 $M\ge u\ge t^{1/5}$。用 (4) 代替该页 (3)；得分方差仍由实际最近邻能量方差控制。由[带磁化的能量估计 (1)](../pressure/pilot.md#结论)，参照该页 (6) 作 Cauchy，曲线导数的绝对值至多
$$
 C\sqrt{\log(2/t)}
       \big(h_V^{-2/3}+h_V^{-5/12}M^{-5/4}\big)+o_V(1)
       \le C' t^{-2/3}\sqrt{\log(2/t)}+o_V(1).
$$
在固定 $\delta$ 上余项一致。积分再送体积极限得费用 $O(u^2)$。两端的极限场如超过 $t$ 则磁化恰为 $u$，否则磁化至多为 $C u$，见等磁化曲线的证明。在任一端，正场 $H$ 回到零时，横向二点不减、纵向二点不增，两者变化的绝对值之和等于 $\mu_H A_{0,r}-\nu A_{0,r}\le M(H)^2$，用[真实球面的场导数 (1)](../fieldpower/physical.md#真实场的微分)及同号荷上界。故两次撤场均只付 $O(u^2)$。允许 $s<7/135$ 给出 (5)。

特别在[严格幂边界态](level.md#严格衰减点的扩散常数)将 (5) 用于 $K_\beta$，原式 (8) 的指数可改为
$$
          \boxed{\quad 0<\lambda<
                         \frac{7\epsilon_b}{52(1+\epsilon_b)} .\quad}
$$
这两次估计均以绝对误差比较有限位置，不给 $r\to\infty$ 后的首项系数提供逆温单调性。
