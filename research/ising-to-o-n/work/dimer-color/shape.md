# 保留相对角的单个电荷缺口

设有限零场铁磁 XY 图中，非负磁窗 $f,g$ 分别支在不交的点集 $A,B$。写
$$
 z_f=\sum_i f_i e^{i\theta_i},\quad
 G_{fg}=\langle z_f\bar z_g\rangle>0,\quad
 \rho=\frac{G_{fg}}{\sqrt{G_{ff}G_{gg}}},\qquad
 d=1-\frac{\langle z_f^2\bar z_g^2\rangle}{2G_{fg}^2}.
$$
将 $A$ 全部接到同一角、$B$ 全部接到另一角，得到两角差的未归一化配分函数 $F(\varphi)=\sum c_n e^{in\varphi}$，取 $T=-(\log F)''(0)$ 为[相对角曲率](../os/vector/twist.md)。则
$$
 \boxed{\qquad d\,T\ge \frac{\rho}{4e^2} .\qquad}                    \tag{1}
$$
只用 $ff;gg$ 的荷四点，不用其余电荷分配。对于这个结论，直接比较整体角的高次谐波可以避免[体积净流](wire.md)的多尺度曲率求和。下文也给带多端净荷约束的版本。

## 每个谐波上的收缩

令 $P,Q$ 分别为 $A,B$ 内有界复自旋函数，同时旋转各自区域一个角度 $\gamma$ 时各乘 $e^{in\gamma}$。取 $n\ge1$。有
$$
 \boxed{\displaystyle
 |\langle P\bar Q\rangle|\le \frac{c_n}{c_0}\,
       \langle |P|\,|Q|\rangle
 \le\frac{c_n}{c_0}\|P\|_2\|Q\|_2 .}                               \tag{2}
$$
只需在两组各选一个基准点，将自旋角写成两个基准角 $a,b$ 和各自的内部相对角。先验测度在此变换下是相应的乘积 Haar。固定两组内部相对角后，关于 $a,b$ 及其余自由点的积分就是接线图上的 XY 积分，各边多一个固定实相位。同一组内的边成为常数。由[任意角度与全对齐比较 (3)](../ising-ii/annulus/twist.md#任意角度与全对齐比较)，条件下 $e^{in(a-b)}$ 的均值之模至多为全部相位归零的读数，即 $c_n/c_0$。因 $P\bar Q$ 除此因子外只依赖已固定的相对角，取平均即得 (2)。这一步保留了原模型的幅度，无须比较两个不同条件下的分母。

更一般地，有任意多个两两不交的区域 $A_j$，$P_j$ 在其区域内有总电荷 $n_j$，则
$$
 |\langle\prod_j P_j\rangle|
 \le
 \left\langle e^{i\sum_j n_j\theta_{a_j}}\right\rangle_{\rm wired}
 \langle\prod_j |P_j|\rangle .                                      \tag{3}
$$
这里每个 $A_j$ 单独接到一个自由角 $\theta_{a_j}$，图上没有额外相位。证明对每组作上述同一变换。总荷非零时两边都为零。因而 (3) 同时适用于固定其他所有内部相对角后的条件系数。

## 净荷的阶乘代价

由[两端角的零点分解 (3)](../lee/phase/angle.md#相对转角的零点)，$F(\varphi)/F(0)$ 是
$$
 \prod_j(1-p_j+p_j\cos\varphi),\qquad
 0\le p_j\le1/2,\qquad \sum_jp_j\longrightarrow T
$$
的局部一致极限。若两端有直接边，额外因子 $e^{b(\cos\varphi-1)}$ 可用 $(1+(b/k)(\cos\varphi-1))^k$ 单独逼近。对每个有限乘积，取 $0\le a_j\le1$ 使 $p_j=2a_j/(1+a_j)^2$，每个因子恰为
$$
 \frac{(1+a_j e^{i\varphi})(1+a_j e^{-i\varphi})}{(1+a_j)^2}.
$$
记 $e_k$ 为各 $a_j$ 的初等对称式。由于 $e_{k+n}\le e_k e_n/\binom{k+n}n$，有
$$
 \frac{\sum_{k\ge0}e_{k+n}e_k}{\sum_{k\ge0}e_k^2}
 \le e_n\le\frac{(2\sum p_j)^n}{n!}.
$$
这里用了 $a_j\le2p_j$。分子分母之比是有限乘积第 $n$ 个 Fourier 系数与零次系数之比。取极限得
$$
 \frac{c_n}{c_0}\le\frac{(2T)^n}{n!}.                                \tag{4}
$$

## 从高荷回到四阶

在 (2) 中取 $P=z_f^n,Q=z_g^n$，以[复 Wick 界](../loop/overlap.md)控制各自范数。于是
$$
 D_n=\frac{\langle z_f^n\bar z_g^n\rangle}{n!\,G_{fg}^n},
 \qquad
 D_n\rho^n\le c_n/c_0\le(2T)^n/n! .
 \tag{5}
$$
同时由[无重复谱抽样](spectrum.md#一条或多条前缀路径)，
$$
 D_n\ge\prod_{k=0}^{n-1}(1-kd)\qquad ((n-1)d<1).
$$
这是单个正谱中抽 $n$ 次不重复的概率下界，固定每个 $n$ 先取匹配克隆数趋于无穷即可。若 $d=0$，(5) 对任意大 $n$ 都成立，不可能。故取 $n=\lfloor1/d\rfloor\ge1$，得到 $D_n\ge n!/n^n$。再由 (5)，
$$
 2T\ge \rho\frac{(n!)^{2/n}}n\ge \rho\, n/e^2\ge \rho/(2e^2d).
$$
这就证明了 (1)。在 $n=1$ 时 (2) 还给 $\rho\le c_1/c_0\le 2T$。

## 三维环带

在最近邻三维自由盒中，若 $A\subset Q_R$，$B\subset Q_{4R}^c$，由[环带六面比较](../os/vector/twist.md#把三维环带压到一个标准柱体)与相位 Rayleigh 单调性，$T\le6\mathcal T_R$。固定支撑送自由盒耗尽，得
$$
 d\ge \frac{\rho}{24 e^2\mathcal T_R}.
$$
在[临界纪录尺度](../infrared/scale.md#纪录尺度与反射块)上，两块同阶的固定形状非负非零体积磁窗有 $\rho$ 的正下界。沿任何这样的尺度，由[临界零刚度研究推导](../continuity/onset.md)还知 $Rd\to\infty$。这一推导尚未排除 $\mathcal T_R$ 无界且 $d\to0$ 的情形。
