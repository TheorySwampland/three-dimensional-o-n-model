# 两点之间通过数的增边导数

**研究推导，待复核。** 取[两点之间的更新](posterior.md#任意两个点)的 XY 图。角耦合 $K_f\ge0$，取两处不同顶点 $o,l$，记在这两点不接合时沿一个方向从 $o$ 到 $l$ 的段数为 $k$。本页给出任意图上 $\partial_{K_e}\Pr(k\ge q)$ 的平方展开。若所有从 $o$ 到 $l$ 的**简单路径**在用边 $e$ 时都是同一个方向，展开逐项非负。允许有不经 $e$ 的路径。

所以在这类边上任意逐边增耦合，$k$ 依随机序增加。可直接用于[固定标记和保留率的定量比较](gate.md#通过数的普通幂系数)，标记位置条件沿用该页。在只有 $o,l$ 两处连接标记支的情形，现在允许两点间任意串并联图的任意边。也允许内部图任意，只改动与 $o$ 或 $l$ 相接的边。在有平面嵌入的图中，若删掉 $e=xy$ 后四点 $o,x,y,l$ 在同一面边界上按此顺序出现、可沿面内互不交的弧接至一个圆盘边界的相同顺序，则也满足条件。因为反方向需要两条顶点不交的 $o$ 到 $y$ 和 $x$ 到 $l$ 路径。

## 任意图上的平方展开

记 $F(\delta)$ 为角差 $\theta_o-\theta_l=\delta$ 的密度，相对圆周均匀概率归一，$Z$ 为角配分。定向 $e=xy$。对每份非负整边重数 $m=(m_f)$ 写
$$
 \begin{aligned}
    S_m(\delta)
       &=\int\sin(\theta_x-\theta_y)
                    \prod_{f=ij}\cos^{m_f}(\theta_i-\theta_j)
                     \prod_{z\ne o,l}\frac{d\theta_z}{2\pi},
                       \qquad \theta_o=\delta,\quad\theta_l=0,\\
    w_m &= \prod_f(2K_f)^{m_f}/m_f! .
 \end{aligned}
$$
$S_m$ 是奇三角多项式，取 $\Phi_m$ 为 $-\partial_\delta\Phi_m=S_m$ 的偶原函数。常数任选，例如在 $\cos\delta=0$ 取零。用归一圆周卷积，置
$$
       B_m(\cos\delta)=(\Phi_m*\Phi_m)(\delta),\qquad
                 B_m(x)=\sum_{r\ge0} B_{mr} x^r.
$$
于是对任意 $q\ge1$，
$$
 \boxed{\qquad
   \partial_{K_e}\Pr(k\ge q)
         =\frac{2}{Z^2}(2q)^2\binom{2q}{q}4^{-q}
                        \sum_m w_m B_{m,2q}.
       \qquad}                                                     \tag{1}
$$
公式没有先假定 $B_{m,2q}$ 的符号。

首先对 $j\ge1$，由 Ginibre 的双角展开，
$$
  \partial_{K_e}\langle\cos(j(\theta_o-\theta_l))\rangle
     =\frac{2}{Z^2}\sum_m w_m
          \left(\int\sin(j\delta)S_m(\delta)\,
                                      \frac{d\delta}{2\pi}\right)^2 .
                                                                    \tag{2}
$$
确实两份角取成 $\theta=\alpha+\beta,\theta'=\alpha-\beta$，独立均匀积分保持原样。两项差相乘再除二给两份正弦积和系数二，边权指数中的两份余弦和变为两倍余弦积。方括号内为 $j\widehat\Phi_m(j)$。因此按所有谐波，有
$$
       \partial_{K_e} F(\delta)
          =\frac{2}{Z^2}\sum_m w_m(-\partial_\delta^2)
                                                B_m(\cos\delta).
$$
常数项两边均为零。关于 $x=\cos\delta$ 的系数运算合法。事实上 $S_m$ 次数至多 $1+\sum m_f$ 且在实圆周上绝对值至多一，转到 $x$ 的任意复紧集只需至多指数增长的界，$w_m$ 使级数局部一致绝对收敛。由[通过数公式 (1)](gate.md#通过数的普通幂系数)，$\Pr(k=r)$ 是 $F$ 的 $x^{2r}$ 系数乘 $c_r=\binom{2r}r4^{-r}$。而
$$
     -\partial_\delta^2 x^{2r}
           =(2r)^2 x^{2r}-2r(2r-1)x^{2r-2},
        \qquad (2r)^2c_r=2r(2r-1)c_{r-1}.
$$
故每个 $x^{2r}$ 只把质量从 $r-1$ 搬到 $r$，对尾和恰得 (1)。也可只算有限的下尾再取负号。

## 一条边所在的简单路径

若 $o$ 到 $l$ 的简单路径用 $e$ 时都从 $x$ 到 $y$，则对每份 $m$ 都有
$$
                 S_m(\delta)=\sin\delta\sum_{r\ge0} d_{mr}
                                       \cos^r\delta,\quad d_{mr}\ge0 .
                                                                    \tag{3}
$$
将余弦写成两个实单位向量的内积，正弦写成同一对向量的有向面积，取使 $\sin(\theta_x-\theta_y)$ 成立的次序。对固定 $m$，各内部点向量的齐次次数固定。把内部点全部换成标准二维实高斯，只使积分乘上一个正因子，即各高斯长度对应次幂的期望的乘积。因此可在高斯积分中同时检查每一份 $m$ 的符号。

取每条边一个独立形式变量 $t_f$，组成对称矩阵 $T$，对角为零。置 $I=V\setminus\{o,l\}$，$A=1-T_{II}$，$D=T_{I,\{o,l\}}$。给内部高斯和两个固定端点乘
$\exp(\sum_{f=ij} t_f S_i\cdot S_j)$，其中这里的 $S_i$ 是向量。归一权为
$$
     \det(A)^{-1}\exp\left(t_{ol}\cos\delta+
          \tfrac12\sum_{b,c\in\{o,l\}}
                        (D^\mathsf T A^{-1}D)_{bc} S_b\cdot S_c\right).
$$
它关于 $t$ 和 $\cos\delta$ 都有非负系数。缺边取 $t_{ol}=0$。内部条件均值由 $M=A^{-1}D$ 作用在两端给出，协方差的颜色部分为对角。补上 $M$ 的两端行为单位阵。因此面积的未归一积分恰为上式乘
$$
                     \sin\delta\cdot\det M_{\{x,y\},\{o,l\}}.
$$
行列按这里写出的顺序取。

该二阶行列式的路径展开为
$$
     \sum_{\pi_1,\pi_2}\operatorname{sgn}(\pi_1,\pi_2)
         \left(\prod_{f\in\pi_1\cup\pi_2} t_f\right)
                  \frac{\det A_{I\setminus U,I\setminus U}}{\det A}.
                                                                    \tag{4}
$$
$\pi_1,\pi_2$ 分别由 $x,y$ 到两个不同外点，是顶点不交的简单路径，外点只能是终点，源本身为外点时取零步。$U$ 为它们占用的内部点，按到达次序 $o,l$ 取正号，反之负号。确实两个源均内部时，在 $A$ 中以 $D$ 的两列按序替换第 $x,y$ 列，行列式除以 $\det A$ 即为所求。沿排列从两条替换列所指的源出发，直至取用某条替换列。这样恰好取出上述两条路，未用的行列给余下主子式。每条未到外点的边的负号被排列伸长产生的换位消去。若有外点源，按相应单位行展开，给同一公式。最后子式比有非负幂系数，因为取对数得到
$$
             \sum_{j\ge1}
                  \frac{\operatorname{tr}T_{II}^j-
                    \operatorname{tr}T_{I\setminus U,I\setminus U}^j}{j},
$$
即仅保留访问 $U$ 的闭走。

任一负号路径对与原来的 $xy$ 边相接，会从 $o$ 到 $l$ 给一条反向用边的简单路径。因此无负号项。高斯积分关于 $t$ 逐项取系数，再去掉正因子，得 (3)。

由 (3) 可取 $\Phi_m(\delta)=\sum_r d_{mr}\cos^{r+1}\delta/(r+1)$。两个非负系数的余弦幂多项式卷积，仍有非负的普通幂系数。只须积分中间点的一份球面矩，每一份配对的内积是 $1$ 或 $\cos\delta$，权为正。于是 $B_{m,2q}\ge0$，由 (1) 得证。若没有用该边的简单路径，(4) 为空，导数全部为零。

## 对一般边的限制

有两种方向的简单路径时，(4) 仍然按实际外点次序带符号成立。只要对各 $m$ 分别有 (3) 或其负号版本，也可用 (1)。但即使在四点图上也会出现 (1) 的负系数，见[交叉接边的两种抵消](cross.md)。这尚未否定将所有重数加起来以后的尾序。
