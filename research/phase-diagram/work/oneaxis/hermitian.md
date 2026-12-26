# 有向开迹的厄米余子式表示

**研究推导，待复核。** 以下把[有向树格林核](../thermal/laguerre.md#结论)中的闭圈、活动点集及反对称边数同时求和。所得矩阵有一行对应一个普通点，作用中保留原来的三分量投影半径。矩阵逐份厄米，行列式可能变号。对任意给定区域限制开迹后，积分过的余子式仍有正性和单调性。末节给出自由柱上需要控制的一组有符号权。

## 公式

取有限简单铁磁图，边系数 $J_{ij}\ge0$，实际自旋 $\boldsymbol s_i$ 在 $S^2$ 上，半径 $r_i\in(0,1]$ 固定。记
$$
        T_i=r_i s_i^1,\quad Y_i=r_i s_i^2,\quad
        c_{ij}=2J_{ij}r_i r_j,\quad b_i=2h_i r_i,\qquad h_i>0 .
$$
$\mu$ 的作用为
$\sum_{i<j} J_{ij}r_i r_j\boldsymbol s_i\cdot\boldsymbol s_j+\sum_i h_i T_i$。
用[自旋量表示](../thermal/spinor.md#两种颜色和一枚箭的记号)，设 $p_i$ 在 $\mathbb C^2$ 的单位球面上取均匀概率，置
$$
   \mathcal Z=\int\exp\left(\sum_{i<j}c_{ij}|p_i^*p_j|^2
                               +\sum_i b_i|p_{i,1}|^2\right)\prod_i dp_i.
$$
它比通常的配分多因子 $\exp((\sum_{i<j}c_{ij}+\sum_i b_i)/2)$。

取任意 $A\subset V$。在每点引入 $v_i\in\mathbb C^3$ 与首坐标 $z_i$，
$$
     v_i=(z_i,\sqrt{1-t_i}\,u_i),\qquad
     z_i=\sqrt{t_i}\,e^{\mathrm i\phi_i},
$$
$u_i$ 是 $\mathbb C^2$ 中的均匀单位向量。$i\in A$ 时再乘测度
$(1-t_i)\,dt_i\,d\phi_i/(2\pi)$，$0<t_i<1$，质量为 $1/2$。
$i\notin A$ 时取 $z_i=t_i=0$。记总乘积测度为 $d\nu_A$，并令
$$
 q_{ij}=v_i^*v_j,\qquad
 H=\sum_{i<j} c_{ij}|q_{ij}|^2+\sum_i b_i t_i,\qquad
 E_i=b_i t_i+\sum_j c_{ij}|q_{ij}|^2 .
$$
在 $A$ 上取厄米矩阵
$$
    W_{ii}=2+E_i,\qquad
    W_{ij}=-c_{ij}q_{ij}+\xi_{ij}\quad(i<j),\qquad
    W_{ji}=\overline{W_{ij}} .
$$
给定 $v$ 后 $\xi_{ij}$ 为独立中心复高斯，$\mathbb E|\xi_{ij}|^2=c_{ij}(1-|q_{ij}|^2)$。
只用一次、二次矩。记
$$
 \begin{aligned}
    P_A&=\mathcal Z^{-1}\int e^H\mathbb E_\xi\det W\,d\nu_A,\\
    K^A_{ij}&=\frac{2r_i r_j}{\mathcal Z}\int e^H
               z_i\overline{z_j}\,
                     \mathbb E_\xi[\operatorname{adj}(W)_{ij}]\,d\nu_A ,
           \qquad i,j\in A .
 \end{aligned}                                                       \tag{1}
$$
矩阵在 $A$ 外补零，$\operatorname{adj}$ 表示古典伴随，空行列式为一。则
$$
    \boxed{\qquad
      P_V=1,\qquad K^V_{ij}=\mu(Y_iY_j),\qquad
      0\le P_A\le P_B,\qquad 0\preceq K^A\preceq K^B
                             \quad(A\subset B).
       \qquad}                                                       \tag{2}
$$
各 $K^A$ 为实对称阵，比较还逐项成立。更强地，对 $P_A,K^A$ 各作集合差分
$\sum_{B\subset A}(-1)^{|A\setminus B|}(\cdot)_B$，仍有相应非负性。

这些公式可用于任意 $N\ge3$，只须先按真实律读出三轴以外的自旋，把 $r_i$ 取为剩余长度，条件计算后再平均。$\mathcal Z$ 只作条件归一化。

## 求和有向边

使用[闭圈和点时间](../thermal/laguerre.md#点时间与余圈)的概率，记活动点集为 $S$，点时间为 $t_i$，$\tau_i=r_i t_i$，有向矩阵与逆为 $L^*,G^*$。将 $S$ 限制在 $A$ 内，先记
$$
   P'_A=\Pr(S\subset A),\qquad
   (K')^A_{ij}=2\,\mathbb E[
        \mathbf1_{\{S\subset A\}}\tau_i G^*_{ij}\tau_j].
                                                                    \tag{3}
$$
于是 (2) 及其加强版对这两量均成立。确实全图公式见[有向核 (2)](../thermal/laguerre.md#结论)，活动图反向保测，$G^*$ 逐项非负，且 $G^*+(G^*)^{\mathsf T}=(G^*)^{\mathsf T}(L^*+(L^*)^{\mathsf T})G^*\succeq0$。集合差分把 $\{S\subset A\}$ 换成 $\{S=A\}$。

固定 $S$。先在其中采用 $d\nu_S\prod_{i\in S}t_i^{-1}$，取有向复矩阵
$$
       C_{ij}=c_{ij}z_i\overline{z_j}\,q_{ij},\quad
       D_i=b_it_i+\sum_j C_{ij},\qquad
       L_{ii}=D_i,\quad L_{ij}=-C_{ij}\quad(i\ne j).
$$
$L$ 只在 $S$ 上。则 $\mathcal ZP'_A$ 及 $\mathcal Z(K')^A_{ij}/(2r_i r_j)$ 是分别将
$$
       e^H\det L,\qquad e^H t_i t_j\operatorname{adj}(L)_{ij}
                                                                    \tag{4}
$$
按上述测度积分后对 $S\subset A$ 求和。后一式只取 $S\ni i,j$。

核对 (4)。对每个 $c_{ij}|v_i^*v_j|^2$ 的副本取两支相反箭。箭 $i\to j$ 的首坐标项为 $z_i\bar z_j$，其余项由 $u_i,u_j$ 及两个剩余半径给出。首坐标箭称为保留箭。普通点保留箭的入出平衡由 $\phi_i$ 积分给出。其余箭由 $u_i$ 积分配对，每圈给二，每点给闭圈入度 $s_i$ 的分母 $(s_i+1)!$。点时间因子正是
$t_i^{d_i-1}(1-t_i)^{s_i+1}dt_i$，其中 $d_i$ 为保留入度，含场边。对每条普通边和场边的所有重数求和，除去树数后正是[重数求和式 (4)](../thermal/laguerre.md#给定记录之后的测度)乘回自旋量配分中的常数。

有向树的每项每条无向边至多用一次。余子式也如此，可先指定从 $i$ 至 $j$ 的简单路径，再接入通向该路径或场点的森林。因此选定一支 $i\to j$ 的保留箭给乘子 $C_{ij}$，因选副本抵消阶乘并保留另一支箭的全部坐标。选一支出场箭给 $b_i t_i$。这正是 (4) 的两个多项式。此处在取树数或余子式时须按**去掉树数的重数律**作多重仿射平均。单个重数图奇异时仍取余子式，不能先把含有奇异重数的项删除。固定 $t_i>0$ 时可先逐项核对，积分时行列式每行至少含一个 $\sqrt{t_i}$，余子式所缺行由外面的 $t_i t_j$ 补齐，故在零端绝对可积。

## 逐点分部

写
$$
   R_i=t_i(1-t_i)\partial_{t_i}
                      +\frac1{2\mathrm i}\partial_{\phi_i},
                  \qquad B_i=t_i(2+E_i).
$$
这是对 $\sqrt{t_i/(1-t_i)}\,e^{\mathrm i\phi_i}$ 的复 Euler 导数。直接求导，
$$
 \begin{aligned}
       R_i H &=D_i-t_i E_i,\\
       R_i D_j &= c_{ij} t_i t_j-t_i C_{ji},\\
       R_j B_i &= t_i C_{ji}-c_{ij}t_i t_j|q_{ij}|^2\qquad (j\ne i).
 \end{aligned}                                                        \tag{5}
$$
对 $i$ 在 $S$ 内的对角项 $D_i$ 用分部，将其余因子记为 $F$。以
$d\lambda_i=(1-t_i)\,dt_i\,d\phi_i/(2\pi t_i)$ 记单点测度，固定 $u_i$ 后有
$$
   \int e^H D_i F\,d\lambda_i
      =\int e^H(B_iF-R_iF)\,d\lambda_i
                              -\left.e^H F\right|_{t_i=0}.           \tag{6}
$$
事实上径向分部中的权为 $(1-t_i)^2$，在一端为零，在零端为一。零端的被积式与相位无关。这个负边界项恰与 $S$ 不含 $i$ 的同一项相消，此时 $u_i$ 保持原来的二维复球面概率。不能固定活动点集后丢弃该项。

在行列式的置换展开中，先固定所有非平凡圈。对余子式还固定从 $i$ 到 $j$ 的简单路径，$i=j$ 时取单点。它们所用的点必在 $S$ 中，且没有对应的对角项。对其它点的对角项按固定顺序使用 (6)，边界项如上成对抵消。微分若同时消去 $k,l$ 两个对角项，设 $k$ 在前，按 (5) 总贡献是
$$
       -R_k D_l-R_l B_k=-c_{kl}t_k t_l(1-|q_{kl}|^2).
$$
确实，第一项在处理 $k$ 时直接落在 $D_l$ 上，第二项在留下 $B_k$ 后由处理 $l$ 的导数给出。两项都只读这两处，不能再被其它点的导数击中。故所有这类配对互不交，其余对角项换成 $B_k$。固定的非平凡圈、路径和 $t_i t_j$ 不会被这些微分碰到。

由此可在普通非对角项 $-C_{kl}$ 上加 $z_k\bar z_l\,\xi_{kl}$ 及其共轭后取平均。只在置换的二圈中可能留下高斯项，它带负号，给出的正是上述配对权。所得矩阵为
$\operatorname{diag}(z)W\operatorname{diag}(\bar z)$。取行列式抵消测度中的全部 $1/t_k$。对余子式再乘 $t_i t_j$，余下的因子为 $z_i\bar z_j$。这就从 (3) 得到 (1)。

## 方向变化的剩余问题

取 $A=V$，记 $\langle F\rangle_*=\mathcal Z^{-1}\int e^H\mathbb E_\xi F\,d\nu_V$。由共同转动 $\mu T_i=\sum_j h_j K^V_{ij}$，对实表 $f$ 置
$$
    \mathcal D(f)=\sum_i h_i f_i^2\mu T_i
                     -\sum_{ij} h_i h_j f_i f_j K^V_{ij}.
$$
令 $x_i=b_i\overline{z_i}$，$F=\operatorname{diag}(f)$，则
$$
 \boxed{\qquad
  2\mathcal D(f)
    =\left\langle
       x^*\left[\tfrac12(F^2\operatorname{adj} W+
                       \operatorname{adj} W F^2)
                           -F\operatorname{adj} W F\right]x
                                      \right\rangle_* .
      \qquad}                                                       \tag{7}
$$
这里厄米化只是将 (1) 两端对称化。取[有小场的真实柱](angular.md#场和半径)，条件于三根轴以外的全部坐标。若固定中心异常，取 $f$ 在左端为一、右端为零、中间线性，向外延伸常数。则对 (7) 外层再按真实半径平均后，左边至少为 $cD/\log(2n)$，其中 $D$ 是截面积除以两端距离。因为 $\mathcal D(f)$ 是 $\frac12\sum h_i h_j K_{ij}^V(f_i-f_j)^2$，只需保留两端配对。

若能用
$\sum_{i<j} J_{ij}(\mu T_i+\mu T_j)(f_i-f_j)^2$
的一致倍数上界 (7) 的平均，甚至允许损失 $o(n^{2\theta}/\log^{1+2\theta}(2n))$，即由[整柱平均](shell.md#整柱求和)排除异常。目前只有 (2) 这样的积分正性，不能在每份 $W$ 上使用正定矩阵的变分原理。例如两点有正边时几乎处处 $|q_{12}|<1$，高斯非对角元便可能使行列式为负。
