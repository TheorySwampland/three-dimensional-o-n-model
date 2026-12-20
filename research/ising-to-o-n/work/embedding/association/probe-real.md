# 共线内场下的复高斯探针

在[两探针的记号](two-probe.md)中，设内场 $h_i$ 经一个共同相位旋转后都为实，允许任意变号。则对任意实对称半正定且逐项非负的 $C$，任意二阶 Hermitian 矩阵 $D$，均有
$$
                  \boxed{\qquad \det T(D)\ge K^2\det D.\qquad}           \tag{1}
$$
特别地，探针自身的平移 $x,y$ 仍然可以取任意复数，混合导数的两个实方向也不必平行。由圆复高斯的共同相位对称性，只需考虑实内场。先设 $C$ 正定。

## 实平移处的两个符号

令 $W(x,y)=\mathbb E|p|^2|X+x|^2|Y+y|^2$，在 $x,y$ 实时，记 $\partial_{x,1},\partial_{y,1}$ 和 $\partial_{x,\mathrm i},\partial_{y,\mathrm i}$ 分别沿实轴和虚轴作实导数。先证明
$$
 \big|W\partial_{x,1}\partial_{y,1}\log W\big|
     \le W\partial_{x,\mathrm i}\partial_{y,\mathrm i}\log W=2K.        \tag{2}
$$

把每个顶点分为左右两侧，边从左点 $i$ 到右点 $j$，权 $C_{ij}$。按高斯配对，$W$ 为匹配总权，未匹配的左点给该处的复场或探针平移，未匹配的右点给共轭值。在实参数处，所有单点权为实数。暂将各个单点权看作独立变量。对两个不同的二分图顶点 $u,v$，
$$
 W W_{uv}-W_u W_v=\epsilon_{uv}\sum_{\gamma:u\to v}
          \bigg(\prod_{e\in\gamma}C_e\bigg) W_{\setminus\gamma}^2,
 \qquad
 \epsilon_{uv}=\begin{cases}+1&\text{异侧},\\-1&\text{同侧}.\end{cases}
                                                                    \tag{3}
$$
下标 $u,v$ 表示单点权导数，$W_{\setminus\gamma}$ 表示删去二分图简单路 $\gamma$ 的顶点后的匹配总权。证明时将两个乘积各看作一对匹配。第一项中第二份缺 $u,v$，第二项中分别缺 $u$ 和 $v$。从 $u$ 出发沿交替匹配边，若未到 $v$ 则互换经过的两色，连同缺点所在的颜色一起变更。空路时只需改变该缺点所在的颜色。于是这部分恰好相消。若到 $v$，则奇长度的路只能来自第一项，偶长度的路只能来自第二项。两份匹配在其余顶点自由，故得 (3)。

实方向微分是对左右点相加，虚方向微分是对左右点分别乘 $\mathrm i,-\mathrm i$ 再相加。因此在 (3) 中，实方向得到异侧和减同侧和，虚方向得到两者之和。由于边权非负、各剩余总权是实数，得 (2) 中的不等式。

为算虚方向值，实点处每个虚向一阶导数都由共轭对称性为零。取实部和虚部两份独立的实高斯，各自协方差 $C/2$。则
$$
 W\partial_{x,\mathrm i}\partial_{y,\mathrm i}\log W
                =4\mathbb E[|p|^2\operatorname{Im}X\operatorname{Im}Y].
$$
在 $\prod_{i\in S}[(\operatorname{Re}\xi_i+h_i)^2+(\operatorname{Im}\xi_i)^2]$ 中，从 $\operatorname{Im}X$ 标签沿虚部的高斯配对前进。到达内点时必须使用该处的两枚虚部腿，因此指定链路是到 $\operatorname{Im}Y$ 的普通简单路。每边有 $C_{ij}/2$，每内点有两种腿的选择，合计给 $C_\gamma/2$。余下的矩正是 $\mathbb E|p_{D(\gamma)}|^2$。这证得 (2) 中的等式。

## 从实对称到 Hermitian

置
$$
          J_0=\begin{pmatrix}0&\mathrm i\\-\mathrm i&0\end{pmatrix}.
$$
由共同共轭对称性，$T$ 把实对称矩阵送到实对称矩阵，并且上面的虚部计算给出
$$
                          T(J_0)=K J_0.                                \tag{4}
$$
事实上 $g(X)^*J_0 g(X)=2\operatorname{Im} X$，输出的右上元为 $2\mathrm i\,\mathbb E[|p|^2\operatorname{Im}X\operatorname{Im}Y]$。

先取实对称不定矩阵 $D$，缩放到 $\det D=-1$。若 $T(D)$ 不定，则 $D$ 与 $T(D)$ 都有两个实零二次型方向。按[两探针的等价证明](two-probe.md#三种写法)，可在其中取实的零方向，使
$$
          D=\partial_{x,u} D_x+\lambda D_x,\qquad
          l_y^{\mathsf T}T(D)l_y=0
$$
中 $x,y,\lambda$ 都为实数，$u=\pm1$。具体地，在 $D$ 的两个实零方向中选一个不平行于 $(1,0)^{\mathsf T}$ 的，使其正交补由 $l_x=(1,x)^{\mathsf T}$ 张成，$D_x=l_x l_x^{\mathsf T}$。把 $D$ 在列矩阵 $(l_x,e_2)$ 下作逆合同，右下元为零，非对角元由行列式为 $\pm1$。对 $T(D)$ 选不平行于 $e_2$ 的零方向作 $l_y$。于是
$$
                 4(-\det T(D))
                      =(W\partial_{x,u}\partial_{y,1}\log W)^2
                      \le 4 K^2
$$
由 (2) 成立。若 $T(D)$ 的行列式非负则结论直接成立。

再取实对称半正定 $D$。此时 $D+\sqrt{\det D}\,J_0$ 仍半正定，故其像也半正定。由 (4) 计算像的行列式，即得 $\det T(D)-K^2\det D\ge0$。对半负定矩阵把 $D$ 换成 $-D$ 即可。至此已证全部实对称矩阵的 (1)。一般 Hermitian 矩阵写成 $D+tJ_0$，其中 $D$ 实对称而 $t$ 实。由 (4)，(1) 的两边都只减少 $K^2 t^2$，所以仍然成立。

最后将 $C$ 用 $C+\epsilon I$ 逼近，由有限矩的连续性即得半正定情形。本结论的实内场限制只涉及 $S$，因而特别包含零个或一个内点的所有复场情形。
