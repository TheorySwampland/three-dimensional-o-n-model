# 一次自旋的精确 Stein 回归

此处给出一个不加外场的充分条件。它只要求控制一个线性回归残差在特定三次观测子空间上的投影。全残差的范数可以很大。

## 回归与硬约束

在有限铁磁 XY 图的零场自由律中写 $z_i=e^{\mathrm i\theta_i}$，$G_{ij}=\mathbb E z_i\bar z_j$。取 $f,w\ge0$，约定

$$
M=\sum_i f_i z_i,\quad \mathbb E |M|^2=1,\quad u=Gf,\quad Q=\sum_i w_i z_i^2,
$$
$$
D=2-\mathbb E|M|^4,\qquad L=\sum_i w_i u_i^2,\qquad B=\sum_{ij}w_iw_j G_{ij}^2 .
$$

令 $\mathcal L$ 为角变量的可逆扩散生成元，

$$
\mathcal L F=\sum_i \left(\partial_i^2 F+\left(\partial_i\log p\right)\partial_i F\right),
\qquad p\propto\exp\left(\sum_{i<j}J_{ij}\cos(\theta_i-\theta_j)\right).
$$

对任意 $i$ 记

$$
S_i=-\mathcal L z_i=z_i+\tfrac12\sum_j J_{ij}(z_i^2\bar z_j-z_j).
$$

于是 $\mathbb E S_i\bar z_j=\delta_{ij}$。特别地，$\sum_i u_i S_i$ 在所有一次自旋的线性张成空间上的正交投影恰为 $M$。写

$$
U=\sum_i u_i S_i-M,\qquad P=\sum_i f_i u_i z_i^2.
$$

**定理。** 有

$$
\begin{aligned}
&\mathbb E[U M\bar Q]=2L-\mathbb E[M^2\bar Q]-\mathbb E[P\bar Q],\\
&0\le\mathbb E[M^2\bar Q]\le L,\qquad
0\le\mathbb E[P\bar Q]\le \sqrt{DB},\\
&0\le\mathbb E[U M\bar M^2]\le D.
\end{aligned}\tag{1}
$$

因而 $U$ 对主方向的三次观测 $M\bar M^2$ 的读数随 $D$ 自动消失，而对局部二次谐波的读数至少为 $L-\sqrt{DB}$。

**证明。** 分部积分给
$\mathbb E[S_i F]=\mathbb E[\mathrm i z_i\partial_i F]$。
对 $F=M\bar Q$ 求导得到第一式，导数作用在 $M$ 上的项恰给 $-P\bar Q$。由[定向拆点](identity.md)，$0\le\mathbb E[M^2\bar z_i^2]\le u_i^2$，且 $\mathbb E z_i^2\bar z_j^2\le G_{ij}^2$。

关键的是
$$
\mathbb E|P|^2
\le\sum_{ij} f_i u_i f_j u_j G_{ij}^2
\le\sum_j f_j u_j^3\le D.\tag{2}
$$
第二个不等式使用单访给出的 $u_iG_{ij}\le u_j$。最后一个不等式可由[固定两条腿的 Gram 表示](../embedding/gram.md)看出。写
$$
T(ab;cd)=G_{ac}G_{bd}+G_{ad}G_{bc}-\mathbb E z_a z_b\bar z_c\bar z_d,
$$
将顶点参数双线性延伸到权向量。$T(fi;\cdot,\cdot)$ 半正定，$T(fi;ii)=u_i$，$T(fi;fi)=u_i^2$，所以 $T(fi;ff)\ge u_i^3$，乘 $f_i$ 后求和即得。结合 $\mathbb E|Q|^2\le B$ 证明第二行。对 $F=M\bar M^2$ 再分部积分，得到 $\mathbb E[U M\bar M^2]=D-\mathbb E[P\bar M^2]$，后者被扣去的项在 $[0,\sum f_i u_i^3]$ 内。证毕。

## 三次投影条件

令 $\Pi$ 为 $L^2$ 中到 $\{\bar M\sum_i h_i z_i^2:h_i\in\mathbb C\}$ 的正交投影。由[全纯乘法界](stein.md)，对非负 $w$，

$$
\mathbb E |M Q|^2\le\mathbb E|Q|^2+4\mathbb E\left|\sum_i w_i u_i z_i\right|^2\le 5B.
$$

于是

$$
\boxed{\quad L\le\left(\sqrt D+\sqrt5\,\|\Pi U\|_2\right)\sqrt B.\quad}\tag{3}
$$

只要在候选序列上 $D\to0$ 会迫使 $\|\Pi U\|_2\to0$，便得到所需结论。若有 $\|\Pi U\|_2\le C\sqrt D$，得到线性单泡界。这个条件没有在三维临界模型上证明。

投影条件可以写成一个正定矩阵的有限维计算。令
$$
A_{ij}=\mathbb E |M|^2 z_i^2\bar z_j^2,\qquad
v_i=\mathbb E U M\bar z_i^2.
$$
则 $\|\Pi U\|_2^2=v^\mathsf T A^{-1}v$。$A$ 正定，因为 Gibbs 密度处处为正，$M$ 不恒为零，非零的二次谐波和不可能几乎处处消失。式 (3) 在正测试问题上允许把投影限制到非负系数方向的单位球取上确界，或进一步只取目标窗口。


此处的局部读数 $v_i$ 甚至逐项非负。写 $K_{ij}=\mathbb E z_i^2\bar z_j^2$，$H_i=\mathbb E M^2\bar z_i^2$。恒等地，

$$
v_i=(u_i^2-H_i)+\sum_j f_j G_{ij}(u_i-u_jG_{ij})+
     \sum_j f_j u_j(G_{ij}^2-K_{ij}).
$$

三项分别由拆点、单访和两点荷二上界为非负。这分开了局部硬约束、路径经过标记点的损失与同图重配的损失。

## 一个无须算逆矩阵的充分输入

若存在复值随机向量 $\xi=(\xi_i)$，在当前 Gibbs 律上满足

$$
\mathbb E[M F]=\mathbb E\sum_i\mathrm i z_i\xi_i\,\partial_i F
\qquad \text{对所有光滑 }F,\tag{4}
$$

则 $\mathbb E \xi_i=u_i$。如此向量总存在，例如 $\xi_i=M\bar z_i$ 可由全局转角得到，但其涨落未必够小。将 $F=M\bar Q$ 代入 (4)，与 (1) 相减，得

$$
L\le\sqrt{DB}
+2\left|\mathbb E M\sum_i w_i(\xi_i-u_i)\bar z_i\right|
+\sqrt B\left\|\sum_i f_i(\xi_i-u_i)z_i^2\right\|_2.\tag{5}
$$

对后两项的控制可独立选取任意满足 (4) 的表示。也可在 (4) 右端加一个回归误差 $\mathbb E[R F]$，只需在 (5) 再加 $\sqrt{5B}\|\Pi R\|_2$。例如用 $(-\mathcal L)^{-1}M$ 的梯度给出另一种精确表示。它不具有形式上可随意设成常数 $u_i$ 的自由度，因为若直接代入常向量，误差恰是上面的 $U$。

## 荷二通道较弱时

令 $K_{ij}=\mathbb E z_i^2\bar z_j^2$，$K_w=w^\mathsf T K w$。还可以不用 $B$ 去粗略估计三次观测的尺寸。[正系数混合矩](visit/mixed.md)给出

$$
\mathbb E|M Q|^2\le(2+\sqrt6)K_w,\qquad
\frac{L}{\sqrt B}\le\left(\sqrt D+\sqrt{2+\sqrt6}\,\|\Pi U\|_2\right)\sqrt{K_w/B}.
\tag{6}
$$

这里对 (1) 中的最后一个误差直接用 $|\mathbb E[P\bar Q]|\le\sqrt{D K_w}$。因此当 $K_w/B\to0$ 时，只需三次投影范数一致有界。反过来，若 $D\to0$ 而 $L/\sqrt B$ 不消失，沿一个子列此投影至少以 $\sqrt{B/K_w}$ 的速度增长。与[弱观测的拼合](junction.md)可在明确的条件下导出所需的荷二通道削弱。

不能直接将 $\Pi U$ 换成 $U$ 并预设其范数有界。确实，二次分部积分给出

$$
\|U\|_2^2=u^\mathsf T H u-1,\qquad
H_{ii}=1+\sum_j J_{ij}G_{ij},\qquad
H_{ij}=-\tfrac12 J_{ij}(1+K_{ij})\quad(i\ne j).
$$

这是由 $H_{ij}=\mathbb E S_i\bar S_j=\mathbb E[\mathrm i z_i\partial_i\bar S_j]$ 直接计算的。$H$ 的非对角支撑局限于边集，而 $\sum_i u_i^2$ 在临界窗中可以增长。

一个检验是将图取为相互独立的固定大小块，每点的总耦合有统一上界。对块 $j$ 写 $M_j,U_j,Q_j$ 为相应部分，$v_j=\mathbb E|M_j|^2$。由 $G\ge0$ 逐项与 $G_{ii}=1$，$\sum_{i\in j} f_i^2\le v_j$。当每块大小至多 $k$，每点总耦合至多 $J_*$ 时，

$$
\|M_j\|_\infty\le\sqrt{k v_j},\qquad
\|U_j\|_\infty\le [(1+J_*) k+\sqrt k]\sqrt{v_j},
$$

因为 $u_i\le\sqrt{v_j}$。对任意带符号或复数对角权，分块旋转对称性给

$$
\mathbb E[U M\bar Q]=\sum_j\mathbb E[U_j M_j\bar Q_j],\qquad
\mathbb E|M Q|^2\ge(1-\max_j v_j)\sum_j\mathbb E|Q_j|^2 .
$$

后式只保留 $M$ 与 $Q$ 分属不同块的项，各项在不同块电荷标签下正交。结合 Cauchy–Schwarz，

$$
\|\Pi U\|_2^2\le C(k,J_*)\frac{\sum_j v_j^2}{1-\max_j v_j}.
$$

又 $\sum_j v_j^2\le k^3\sum_i f_i^4\le k^3 D$，这里使用 (2) 与 $u_i\ge f_i$。所以 $D\to0$ 时条件 (3) 所需的投影估计确实成立。固定的非平凡小块可以使全残差即使在归一化和的极限中也不消失。例如一条正耦合边上的 $U_j$ 有非零的 $z_i^2\bar z_k$ 系数，故其 $L^2$ 范数非零。复制许多独立同样块并用相同的方差归一化权时，全残差方差保持不变。

## 只求投影有界也需要几何条件

给出一个固定度数、固定耦合的检验。取 $b$ 叉树，根到叶的距离为 $r$，每边同一耦合 $J>0$。单边一阶和二阶 Fourier 系数分别记 $t=I_1(J)/I_0(J)$、$s=I_2(J)/I_0(J)$，有 $0<s<t^2<1$。固定 $b$ 足够大使 $bs^2>1$。取 $p$ 份相互独立的这棵树，$f$ 在各根点取 $1/\sqrt p$、其余取零，$w$ 在各叶取一、其余取零。于是 $D=1/p$，$L=b^r t^{2r}$。同一棵树中若两叶到最近共同祖先的距离为 $k$，则两点读数为 $t^{2k}$，荷二读数为 $s^{2k}$。对每片叶按 $k$ 分组，有

$$
B\asymp p b^{2r} t^{4r},\qquad K_w\asymp p b^{2r} s^{2r}.
$$

故取 $p=r\to\infty$ 时 $D\to0$、$K_w/B\to0$，但 (6) 迫使

$$
\|\Pi U\|_2\gtrsim r^{-1/2}(t^2/s)^r\to\infty .
$$

这里 $L/\sqrt B\asymp r^{-1/2}$ 本身趋于零，所以不否定所需的平方泡图比较。它说明把 (6) 的充分条件加强为所有有限图上 $\|\Pi U\|_2$ 一致有界会失败。这个例子与[树上的弱观测检验](visit/broadcast.md)同样依靠树枝的独立角增量。
