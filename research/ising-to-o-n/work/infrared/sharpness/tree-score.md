# 树枝上投影后的转角读数

采用[对称部分](symmetric.md)的两种坐标，$t_i=|z_i|^2$，$u_i=\langle z_i\mid t\rangle$，$Y$ 是平面外一根实轴，$K^t_{ij}=\langle Y_iY_j\mid t\rangle$。下文的证明允许 $N\ge3$。设有限铁磁图上只在根 $o$ 加单个负荷 $\bar z_o$。正源为零，故半径和余下全部坐标的律不受扰动，均为真实无场律。写 $p=\mathbf1_{\{o\}}$，给任意实点势 $f$，令
$$
    C_i=f_i p_i+\sum_j a_{ij}(f_i-f_j)u_j,\qquad a_{ij}=J_{ij}/2 .
$$
于是
$$
  \sum_i C_iY_i=f_oY_o+
       \sum_{i\to j}a_{ij}(f_i-f_j)(Y_i u_j-Y_j u_i).
$$
右侧每条边任选一个方向，只计一次。

**树上结论。** 若图是树，则
$$
  \boxed{\qquad
  2\mathbb E\, C^{\mathsf T}K^t C
     \le \frac32\left\{
          f_o^2\mathbb E u_o+\sum_{\{i,j\}}a_{ij}
                        (f_i-f_j)^2\mathbb E u_i u_j\right\}.
  \qquad}                                                          \tag{1}
$$
右侧括号在 $N\ge5$ 恰为 $Q(fu)$。常数不依赖边强、树深和度数。树上使用的是投影后的两点，而不是未投影的普通角流。

## 桥上的条件平均

把树从根向外定向。写 $r_i=\sqrt{t_i}$，令
$$
 B(s)=\frac{\int_0^{2\pi} \cos\theta\,e^{s\cos\theta}\,d\theta}
                  {\int_0^{2\pi}e^{s\cos\theta}\,d\theta},
       \qquad b_{ij}= B(J_{ij}r_i r_j).
$$
在给定半径的圆周图上，插入 $z_i$ 后展开 $\exp(\bar z_o)$，只有一次项存活。树上角差独立给出
$$
             u_i=r_o r_i\prod_{e\in[o,i]} b_e,\qquad
             u_j=u_i\frac{r_j}{r_i} b_{ij}\quad(i\to j).
$$
在真实无场模型中，给定父侧全部自旋后，子点的条件密度正比于 $e^{J_{ij} s_i\cdot s_j}$。这是因为积分掉后代只留下一个与 $s_j$ 方向无关的常数。写 $k_J$ 为这个单边分布的平均点积。由旋转对称及条件角积分，
$$
   \mathbb E[Y_j\mid s_i]=k_J Y_i,\qquad
   \mathbb E[r_j b_{ij}\mid s_i]=k_J r_i.
$$
所以按父先于子的顺序逐点披露时，每条
$\zeta_{ij}=Y_i u_j-Y_j u_i$
都是零均值的鞅差。它们两两正交，并且与 $Y_o$ 正交。还得到
$\mathbb E u_i u_j=k_J\mathbb E u_i^2$。

## 单步方差

设 $P$ 为投影到 $z$ 平面的正交投影，$e_Y$ 为 $Y$ 轴向量。给定父侧，向量
$$
            w=e_Y-\frac{Y_i}{t_i}Ps_i
$$
垂直于 $s_i$。在给定子点平面外坐标后，$-u_i w\cdot s_j$ 的条件均值为 $\zeta_{ij}$。用 Jensen 和单边横向二阶矩得
$$
       \mathbb E\zeta_{ij}^2
          \le \frac{k_J}{J}\,
                   \mathbb E\left[u_i^2\left(1+\frac{Y_i^2}{t_i}\right)\right].
                                                                        \tag{2}
$$
该二阶矩等式可将轴向密度 $e^{Jv}(1-v^2)^{(N-3)/2}$ 在 $[-1,1]$ 上分部，得到
$\mathbb E(1-v^2)=(N-1)k_J/J$。只需处理正边强。

在半径表上，$u_i^2/t_i=t_o\prod_{e\in[o,i]} b_e^2$ 逐点不减，因为 $B'$ 是余弦的方差。半径表正关联。这里树图可直接验证，将单点先验相乘，另乘每条边的两个因子
$$
             A_2(J\sqrt{t_i t_j}),\qquad
             A_{N-2}(J\sqrt{(1-t_i)(1-t_j)}),
$$
其中 $A_d(s)$ 是 $d$ 维单位球面单分量的矩母函数。两因子在各自的半径乘积上是非负偶级数，故满足格条件。具体地，对 $\sum_n c_n x^n y^n$，矩形行列式按指数对 $n<m$ 分组后逐项非负，同时反转两个坐标仍如此。于是应用 FKG，不需要任意高分量图的两键正关联。

给定半径表，$Y_i^2$ 的均值是 $(1-t_i)/(N-2)$，而无条件 $\mathbb E t_i=2/N$。将 $u_i^2/t_i$ 分别与这两个单点量比较，得到
$$
           \mathbb E \frac{u_i^2Y_i^2}{t_i}
                       \le \tfrac12\mathbb E u_i^2.
$$
结合 (2)，每条边贡献
$2 a_{ij}^2\mathbb E\zeta_{ij}^2\le(3/2)a_{ij}\mathbb E u_i u_j$。根点则有 $2\mathbb E Y_o^2=\mathbb E u_o$。用鞅差正交即得 (1)。

## 任意图接出的无源树枝

在任意球面铁磁图上可先加两种任意非负平面荷，再接出若干无源树枝。对只在树枝内部有梯度、在原图及每条接出边上恒零的 $f$，仍有 (1) 的边项，常数改成只依赖 $N$ 和树枝边强上界的量。此处 $u$ 用两种荷的条件角平均计算，$C_i$ 中 $f_i p_i$ 恒为零。

确实，给定原图的半径表后，对原图的平面外坐标有真实条件律。可再按无场单边分布生长所有接出的树枝，保留各点平面外坐标和半径。接点处平面内的角度可以任选，因为将这个角度绕平面转动只改变后代的共同平面角。条件于全部半径时积分掉无源树枝角差也只给公共因子，故原图上 $u$ 不变，在后代处仍有相同的乘积递推。鞅差与 (2) 保留。对有贡献的 $i\to j$，$i$ 在树枝中且已有父点 $k$。给定 $k$ 侧后，$u_i^2/t_i=(u_k^2/t_k)b_{ki}^2$ 关于 $t_i$ 不减，而 $s_i$ 相对单点均匀律的密度介于 $e^{-2J_{ki}}$ 与 $e^{2J_{ki}}$。用均匀律的单点单调性，再按密度比比较，即得
$$
     \mathbb E(u_i^2 Y_i^2/t_i)
             \le \tfrac12 e^{4\sup J_{ki}}\,\mathbb E u_i^2 .
$$
从而有上述扩展。这里没有把一组并联边组成的格点截面当成桥。一般柱还缺少不同边之间的相关控制。
