# 单轴平方的正旋转核

采用[单轴恢复](recover.md)的平移遍历正磁化态，$N\ge4$。取正交坐标 $X,Y,Z$，其中 $X$ 沿磁化，旋转参数 $0<\theta<\pi/2$。写
$$
 c=\sin\theta,\quad d=\cos\theta,\qquad V=cX+dY,\quad U=dX-cY,
 \qquad q_i=V_i^2.
$$
以下条件记录为全格 $q$。记
$$
 M_i=\nu(V_i\mid q),\quad N_i=\nu(U_i\mid q),\qquad
 K^q_{ij}=\nu(Z_i Z_j\mid q),\quad C^q_{ij}=\operatorname{Cov}(V_i,V_j\mid q),
 \quad K_{ij}=\nu(Z_iZ_j).
$$
由[给定半径后的方向律](replace.md)和[单轴符号律](recover.md#单轴的条件符号律)，给定 $q$ 后 $V$ 与其余方向独立，$M_i,C^q_{ij}$ 来自正边界 Ising，均非负。给定 $U^2$ 后 $U$ 的符号同样是正边界 Ising，所以 $N_i\ge0$。给定 $Z^2$ 后 $Z$ 的符号可以取自由 Ising，因为其磁化为零，见[平稳联合律分类](replace.md#在给定半径分布下的全体平稳联合律)。因而 $K^q_{ij}\ge0$。

## 两个恒等式

任意仅含有限个 $q$ 变量的 $C^1$ 函数 $F$ 满足
$$
 \begin{aligned}
 \nu(Y_i F(q))&=2d\sum_j \nu(K^q_{ij} M_j\,\partial_j F(q)),\\
 \frac{d}{d\theta}\nu(F(q))&=2\sum_j\nu(M_j N_j\,\partial_j F(q)).
 \end{aligned}                                                        \tag{1}
$$
第一行取保持磁化的旋转，$Z'=Y$、$Y'=-Z$，作用于 $Z_i F(q)$。第二行直接用 $V'=U$。给定 $q$ 后的独立性给出各系数。特别地对坐标递增的 $F$，两个左端均非负。此处不需 $q$ 律的 FKG 格条件。

## 旋转核给条件磁化的导数上界

取固定 $l$。视 $M_l(q)$ 为全格正边界 Ising 磁化乘实际幅度，定义于每个严格正的 $q$ 构形。坐标偏导存在且非负。则对每个固定 $\theta$，
$$
 \boxed{\quad
 0\le 2\sum_j \nu(K^q_{ij}M_j\,\partial_j M_l)
       \le K_{il}-\nu(C^q_{il}) .
 \quad}                                                               \tag{2}
$$
对几乎每个 $\theta$ 还满足
$$
 2\sum_j\nu(M_j N_j\,\partial_j M_l)\le m\cos\theta .                   \tag{3}
$$
尤其 (2) 包括了逐对比较 $0\le\nu C^q_{il}\le K_{il}$。未在这两式中断言导数求和以后必取到等号。

取正边界有限 Ising 盒的 $M_{l,L}(q)$。对 $q_j>0$ 求偏导是显式幅度的导数加该点各边的协方差之和，系数非负，由 Griffiths 整个导数非负。对固定 $j$ 送 $L\to\infty$，偏导收敛至无限态的同一公式，因为仅改变一个 $q_j$ 时只改变有限多条边，倾斜及其导数均是有界局部读数。对每个有限盒可在 (1) 中代入 $M_{l,L}$。若有端点平方根，先把 $q$ 截在 $[\epsilon,1]$ 或把平方根换为 $\sqrt{q+\epsilon}$，再送 $\epsilon\downarrow0$。每个偏导至多为盒相关常数乘 $q_j^{-1/2}$，而 $M_j\le\sqrt{q_j}$，故无端点损失。第一行对 $L$ 用 Fatou，注意
$$
 \nu(Y_i M_l)=\nu(Y_i V_l)-d\,\nu C^q_{il}
             =d(K_{il}-\nu C^q_{il}),
$$
得 (2)。第二行先在任意角区间积分，左侧端点差趋向 $m$ 乘正弦差，右侧对 $L$ 用 Fatou，即得 (3)。

同样对 $G_{lk}(q)=\nu(V_l V_k\mid q)$ 使用有限盒正边界近似，导数仍非负。因
$$
 \nu G_{lk}(q)=K_{lk}+\sin^2\theta\,\big(\nu(X_l X_k)-K_{lk}\big),
$$
故对几乎每个 $\theta$，
$$
 \sum_j\nu(M_j N_j\,\partial_j G_{lk})
 \le cd\big(\nu(X_l X_k)-K_{lk}\big).                                   \tag{4}
$$
特别是 $\nu(X_l X_k)\ge K_{lk}$，还可由[整数荷正性](../../embedding/charge-axis.md)直接得出。取 $k=l$ 时，$G_{ll}=q_l$，(4) 必取等号，且
$\nu(M_l N_l)=cd(\nu(X_l^2)-K_{ll})>0$。

## 一项限制

不能在任意正同轴场图上用 $\operatorname{Cov}(Y_i^2,Z_j^2)\le0$ 消去[横向迹](shear.md)。取两个互相以强度 $J$ 相连的顶点，都加相同的 $hX$，$h>0$。在 $J=0$ 两点独立，故
$$
 \left.\partial_J\operatorname{Cov}(Y_i^2,Z_j^2)\right|_{J=0}
 =\operatorname{Cov}_h(Y^2,X)^2>0 ,
$$
右端是单点协方差的平方。其非零是因为给定 $|X|=a$ 时 $X$ 均值为 $a\tanh(ha)$，而 $Y^2$ 条件均值为 $(1-a^2)/(N-1)$，在非退化的幅度律下两者严格反向。因此充分小的正 $J$ 给严格正协方差。这没有排除零场有序态上该量比横向二点衰减更快。
