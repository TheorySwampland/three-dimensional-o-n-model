# 固定端曲率、投影簇和轴向二点的指数

三维、零外场、最近邻铁磁 XY，$0<\beta<\infty$。取全格自由态，写 $g(l)=\langle s_0\cdot s_{le_1}\rangle$。以 $m(R)$ 表示把 $S_R=\{x:|x|_\infty=R\}$ 全固定为角零后原点的 $X=\cos\theta$ 均值。另作一次第一分量的 Wolff 簇抽样。给定自旋，同 $X$ 符号邻点间独立以概率 $1-e^{-2\beta |X_iX_j|}$ 开边，其余边关闭。记 $p(R)=\Pr(0\leftrightarrow S_R)$，只需看 $Q_R$ 内的边。本文的 $p(R)$ 不涉及改变原自旋分布。

## 结论

对 $R\ge16$，$1\le r\le R/8$，记 $\mathcal T_r$ 为[自由侧面标准柱曲率](../lee/spectrum.md)。则
$$
 \boxed{\begin{gathered}
 \sqrt{g(2R)}\le m(R)
 \le C (R/r)^2 \exp(C\mathcal T_r)\sqrt{g(2R-8r-2)},\\
 \frac{g(2R)}{2m(R)}\le p(R)\le \frac\pi2 m(R).
 \end{gathered}}
\tag{1}
$$
若 $\beta_\chi\le\beta\le\beta_m$ 且 $\mathcal T_r=o(\log r)$，则
$$
 m(R)=\sqrt{g(2R)}\,R^{o(1)},\qquad
 p(R)=\sqrt{g(2R)}\,R^{o(1)} .
\tag{2}
$$
特别是两个一臂量的负对数下、上指数分别都为轴向二点相应指数的一半。这里不需要假定指数已存在。若 $\mathcal T_r$ 一致有界，可把 (2) 中倍率及其倒数都控制在 $C\log^2(2+R)$ 以内。若再有 $g(R)\le Cg(2R)$，则三者双边可比而无对数损失。

## 截面与条件磁化

先在关于 $H_l=\{x_1=l\}$ 对称的有限自由盒中工作，$l>0$。给定该面，两个半盒条件独立、镜像同律。令 $z=e^{i\theta}$，$U=\mathbb E[z_0\mid s|_{H_l}]$，则
$$
 \mathbb E|U|^2=G(0,2le_1),\qquad
 \mathbb E(\Re U)^2=G(0,2le_1)/2 .
\tag{3}
$$
取 $l=R$。给定 $H_R$ 后进一步固定 $S_R$，由[任意角与全对齐比较](../ising-ii/annulus/twist.md#任意角度与全对齐比较)，有 $|U|\le m(R)$。由 (3) 得第一条下界。对任意 $H_R$ 可测的模至多一的实函数 $F$，在第一分量的簇表示中，原点簇不触及 $H_R$ 时翻转该簇的第一分量，$F$ 不变。于是
$$
 \mathbb E|\Re U|=\sup_{|F|\le1}\mathbb E[X_0 F]
 \le\Pr(0\leftrightarrow S_R).
$$
以 $|\Re U|\le m(R)$ 再用 (3)，得第二条下界。有限盒极限只用于两点函数及固定 $Q_R$ 内的开边事件，不要求无限半面的条件期望逐点收敛。

再取 $l=R-4r-1$。先考虑 $S_R$ 的正第一坐标面上的一片 $A$，中心 $x$ 在该面，$A\subset x+Q_r$。记 $\nu$ 为 $H_l$ 的自旋律，$\nu_A$ 为将 $A$ 上的自旋固定到零角后的同一面自旋律。用有限盒连续条件密度，任意面记录 $\tau$ 满足
$$
 \frac{d\nu_A}{d\nu}(\tau)
 =\frac{p_A(0\mid\tau)}{p_A(0)}
 \le\frac{p_A(0\mid0)}{p_A(0)}
 \le \frac{Z(A0,H_l0)}{Z(A0,H_l\pi/2)}
 \le \exp(C\mathcal T_r).
\tag{4}
$$
前两步分别是[给定分隔面与正交钉扎](../ising-ii/annulus/twist.md#给定分隔界面)。这里**只在全对齐的 $A$ 处**比较密度。最后由[两端相位界](../walsh/finite/opposite.md)及[环带到柱体](../os/vector/twist.md#把三维环带压到一个标准柱体)得到，因 $H_l$ 距 $x$ 至少 $4r+1$。在后一比较中把 $|y-x|_\infty\ge4r+1$ 全锁到外端即可。

给定 $H_l$ 后，固定 $A$ 不改变原点所在半盒的条件分布。故只钉 $A$ 给原点的磁化至多为
$$
 \left|\int U\,d\nu_A\right|
 \le e^{C\mathcal T_r/2}\sqrt{G(0,2le_1)}.
$$
对每一片可单独选对称盒取极限，钉有限集合的响应与自由穷竭无关。六面各用 $C(R/r)^2$ 片，靠棱处可以重叠。非负纵场的磁化次可加，因为 $m(h)=K_h h$ 且横向核 $K_h$ 逐项随场不增，见[正场响应](../lee/response.md)。先用有限场再送至无穷，得 (1) 的第一条上界。

## 自由簇与齐向边界

在包含 $Q_R$ 的更大有限自由盒取 $a_i=|X_i|$。给定全部幅度，第一分量符号为耦合 $\beta a_i a_j$ 的零场 Ising。幅度律满足 [FKG 格条件](../switch/observation.md#振幅的偏序)。条件连接概率是幅度的递增函数，故
$$
 \tfrac2\pi\Pr(0\leftrightarrow S_R)
 \le\mathbb E[a_0\mathbf1_{\{0\leftrightarrow S_R\}}],
$$
其中 $\mathbb E a_0=2/\pi$ 由整体旋转得到。给定幅度，把 $S_R$ 上全部符号固定为正后，原点符号均值即接线连接概率，支配原自由连接概率。再将幅度律按这些符号全正的条件概率增权，只会增大带 $a_0$ 的接线连接概率的期望。这个增权函数递增，可将正符号指示展开成非负的符号单项式之和并用 Ising 的 Griffiths 不等式。增权后的幅度仍满足 FKG 格条件，因为第一分量的配分函数改成固定正边界的铁磁 Ising 配分，混合二阶导的证明不变。因此最后再把 $S_R$ 的幅度全提升至一，又不会减小此期望。可用所有这些幅度至少 $1-\epsilon$ 的递增事件条件化后取极限，有限图积分连续且正。所得正是 $m(R)$，因为整层已固定，内部和外部解耦。取极限得 (1) 的其余上界。

## 对数尺度

由轴向对数凸和 $g(0)=1$，
$$
 g(2R-8r-2)\le g(2R)^{1-(4r+1)/R}.
$$
在所述临界区，[折叠差分界](../sector/fold.md)结合红外上界给 $g(2R)\gtrsim R^{-2}$。取 $r=\lfloor R/(8\log(2+R))\rfloor$，上式右端至多 $C g(2R)$。代入 (1) 得 (2) 及对数界。将轴向指数从 $2R$ 换回所有整数，使用单调性夹在相邻偶数之间即可。若另有倍增，取 $r=\lfloor R/8\rfloor$ 即可去掉对数。

条件 $\mathcal T_R=o(\log R)$ 等价于化学势增压 $g_\beta(s)=o(s^3\log(1/s))$（$s\downarrow0$）。这是[电荷能隙与扭转刚度 (7)](../large-charge/proof.md#临界尺度与压强)的推论。必要性由该式左边及单调性给出。充分性将右边除以 $\log R$，自变量小于固定小数时第 $j$ 项受 $C\rho^j(j+1)^4$ 支配且逐项趋零，其余 $j\gtrsim\sqrt R$ 只需用 $g_\beta$ 在 $[0,8]$ 的界与几何尾。

另见[接触平台上的估计 (4)](../lee/plateau.md)，其中只用到有界曲率下的固定比例面比较。作为对照，[Li、Mei、Xia 的 Ising 一臂估计](https://arxiv.org/abs/2612.27027)也使用反射条件化得到自由簇下界。这里上界改用全对齐面记录的密度与柱体曲率，不用有符号背景的协方差比较。本文没有证明临界曲率为 $o(\log R)$。
