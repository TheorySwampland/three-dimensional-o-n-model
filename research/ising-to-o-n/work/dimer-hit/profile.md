# 临界竖耦合的单模式剖面

沿用[双层极点比较](edge.md)的归一化 $Y,K,v,d,Z(q)$。取两份自旋，加入竖直耦合 $q W$，$W=\sum_i Y_i\cdot Y'_i$，用 $\mathbb E_q$ 表示扰动后的概率。下文取 $q=1$，即协方差匹配的双层高斯极点。对 XY 的立方体窗，这是每个竖直格点对加 $2/\|G|_D\|_{\rm op}$ 的点积耦合。以下结论不涉及无限垂直层数极限。

设 $K v=v$、$v>0$、$\|v\|_2=1$，有固定 $0<\alpha\le1/2$ 和 $L<\infty$ 使
$$
K_{ij}\ge \alpha v_i v_j,\qquad (K^2)_{ij}\le L v_i v_j .
\tag{1}
$$
在三维盒窗有[单尺度平方泡图上界](edge.md#三维盒窗)时，这些条件由逐项下界、最高向量上界与下界、行平方和及 Cauchy–Schwarz 得到。特别 $\operatorname{tr}K^2\le L$。

记
$$
 A_{ij}=\mathbb E_1 Y_i^1 Y_j^1,\qquad
 B_{ij}=\mathbb E_1 Y_i^1 {Y'_j}^1,\qquad
 a=v^{\mathsf T}A v,\qquad b=v^{\mathsf T} Bv.
$$

**结论。** 下述隐常数只需 $N,\alpha,L$，$N=1,2$。
$$
\begin{aligned}
 b&\asymp d^{-1/2},& 0&\le a-b\le1,\
 0&\le\operatorname{tr} B-b\le C,&
 0&\le B_{ij}\le (b+C)v_i v_j,\
 0&\le A_{ij}\le K_{ij}+(b+C)v_i v_j,&
 \sum_{ij}v_i v_j |B_{ij}-b v_i v_j|&\le C.
\end{aligned}                                                         \tag{2}
$$
同层的最后一个加权误差也有一致上界。若 $d\to0$，将两层磁化窗同时乘 $d^{1/4}$，则所有系数逐点受常数倍 $v$ 控制的线性读数，在均方中都由同一随机 $N$ 维向量和同一个确定性剖面 $v$ 给出，误差为 $O(d^{1/4})$。该向量有一致正二阶矩及一致有界的任意阶矩。双层模型的这个单模式行为是原单层趋于高斯时的**必要**条件，未排除它的发生。

## 由首次越界得到线性比较

将 $\mathbb E_1$ 看成铁磁图，先断掉全部竖边。$A,B$ 对称、逐项非负。取第一层为起始区，按[首次越界](../infrared/scale.md#首次越界与临界下界)划分两点开迹，逐项有
$$
B\le K A,\qquad A\le K+K B .                                           \tag{3}
$$
XY 采用 $G=2C$，越界边 $J$ 在点积归一里系数 $J/2$，改成单分量后是 $J$，再吸收每端的 $\sqrt{w_i/\lambda}$ 后即为矩阵乘积。第二式还包括两端都在第一层且开迹从未越界的情形，这部分由削弱配分比对外部耦合的单调性控制在 $K$ 以内。具体地，整条开迹仅在层内留下削弱因子 $d_e\le1$，比值 $Z(dJ)/Z(J)$ 随逐步添回竖边和另一层边单调递减，因其对数对每条外部边的导数为 $d_e G_{dJ}(e)-G_J(e)\le0$。已越界部分按首次离开第一层的边截断，尾段以上述整图二点函数为上界。Ising 时也可用相同的径向递推，单点公式
$$
\int \sigma F(\sigma)\,d\nu(\sigma)
=\int_0^1\int F'(r\sigma)\,d\nu(\sigma)\,dr,
\qquad \nu=\tfrac12(\delta_1+\delta_{-1})
$$
来自一维微积分。沿路径逐点削弱时每次以 $r$ 乘该点入射耦合，若恰遇目标还乘 $r$ 于尚未停止的目标外腿。由此首次越界系数为 $J$，其余同上；路径余项可按出发次数产生的阶乘控制。先用有限盒再取自由极限，竖直扰动只在给定有限窗，故不需要比较任意两层 Gibbs 态。

将 (3) 夹在 $v$ 中间即得 $b\le a\le 1+b$。跨层矩阵 $B\succeq0$，因为竖直核 $e^{Y\cdot Y'}$ 是正核。逐次展开其幂级数，对任意 $\sum_i c_i Y_i^1$ 的跨层配对得到平方和。于是 $b\le\operatorname{tr} B$。

## 逐列的平稳分解

令 $R=K^2+K^2 B-B$，由 (3) 得 $R\ge0$ 逐项，且 $v^{\mathsf T}R=v^{\mathsf T}$。用 $\|u\|_{1,v}=\sum_i v_i |u_i|$。若 $v^{\mathsf T}u=0$，则
$$
\|K u\|_{1,v}=\|(K-\alpha vv^{\mathsf T})u\|_{1,v}
\le(1-\alpha)\|u\|_{1,v}.
$$
对每列 $j$ 写 $h_j=(Bv)_j$，则
$$
(I-K^2)(B_{\cdot j}-v h_j)=(K^2-R)_{\cdot j},
\qquad
\|B_{\cdot j}-v h_j\|_{1,v}\le C_0 v_j,
\quad C_0=\frac2{1-(1-\alpha)^2}.
\tag{4}
$$
最后一步在 $v^\perp$ 上求和几何级数，右边的两列均非负且加权和同为 $v_j$。将 (4) 乘 $v_j$ 求和，得 $\|h-bv\|_{1,v}\le C_0$，再代回得 (2) 的跨层加权误差不超过 $2C_0$。而
$$
h\le v+K^2 h\le (1+b+L C_0)v
$$
由 $R\ge0$ 及 (1)。把 (4) 与 (1) 代入 $B\le K^2+K^2 B$ 得
$$
B_{ij}\le L v_i v_j+v_i h_j+L C_0 v_i v_j\le(b+1+L+2L C_0)v_i v_j .
$$
取迹即证跨层剩余迹的一致界。最后用 $A\le K+K B$ 得同层逐项界。对 $A-bvv^{\mathsf T}$ 加权求和是 $a-b\in[0,1]$，其正部加权和由同层逐项界控制，故绝对值加权和也有一致上界。

## 响应的量级

由 $Z'(1)/Z(1)=N\operatorname{tr}B$、$\log Z$ 的凸性与[极点及其邻域的上、下界](edge.md)，
$$
N\operatorname{tr} B
\le \frac{\log Z(\sqrt{1+c\sqrt d})-\log Z(1)}
         {\sqrt{1+c\sqrt d}-1}\lesssim d^{-1/2}.
$$

为证下界，用[单方向投影的正张量比较](../loop/overlap.md)。置 $M'=\sum v_iY'_i$，$U=M\cdot M'$，则
$$
N b Z(1)=\mathbb E U e^W\ge\mathbb E U e^U.
$$
确实在每个 $\mathbb E U W^k$ 中的空间系数是 $vv^{\mathsf T}\otimes I^{\otimes k}$，张量上还带分量恒等映射；把后 $k$ 个 $I$ 换成 $vv^{\mathsf T}$ 使相应矩张量的二次型只减不增。设 $p_j$ 是 $M^1$ 的 Lee–Yang 权，$\sum p_j=1$、$\sum p_j^2=d$，令 $p(k)$ 是按这些权独立抽 $k$ 次没有重号的概率。由投影级数直接求导，
$$
\mathbb E U e^U=\sum_{k\ge1}2k\frac{(N/2)_k}{k!}\,p(k)^2 .
$$
保留 $1\le k\le d^{-1/2}$，由并集界 $p(k)\ge1-\binom k2 d\ge1/2$，得到下界 $c_N d^{-(N+2)/4}$。再除以 $Z(1)\lesssim d^{-N/4}$ 即得 $b\gtrsim d^{-1/2}$。

## 同一个两层模式

对固定 $D$ 及任意 $|c_i|\le D v_i$，令 $c^0=c-\langle c,v\rangle v$，则 $|c^0_i|\le2D v_i$。用同层加权误差，
$$
\mathbb E_1\left|\sum_i c_i Y_i-\langle c,v\rangle M\right|^2
=N(c^0)^{\mathsf T}(A-b v v^{\mathsf T})c^0\le C D^2.
$$
另一层有同样估计。又 $\mathbb E_1|M-M'|^2=2N(a-b)\le2N$。因此两层都可取同一个 $M$，乘 $d^{1/4}$ 后均方根误差为 $O(Dd^{1/4})$。$\mathbb E_1|d^{1/4}M|^2=N\sqrt d\,a\asymp1$。扰动图仍为零场铁磁图，由 Wick 界和旋转对称性得 $d^{1/4}M$ 的所有阶矩一致有界。特别地，任意有限组此类观测若取极限，在该量级都只有这些确定性系数和一个非退化随机向量。没有对这个向量的分布类型预置假设。
