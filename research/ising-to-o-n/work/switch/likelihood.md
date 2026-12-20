# 高斯中介下的似然区间

[四次对数估计](sparse.md)允许某一层上有很多位置同时发生响应。下面给出这种情形对条件似然分布的必要条件。只需相邻两层的高斯中介，允许原图两种不同的左侧先验。端点比较仍取从旧柱到加长柱的方向。

## 一般估计

用[可观测部分](seam.md#从中央一层到所有层的可观测部分)的记号，$P$ 为短柱，$Q$ 为左端延长后的柱，接缝两层记为 $X,Y$，$Z=a(X+Y)+G$，$a=\sqrt\beta$。给定 $Y=y$，令
$$
 L=\log\frac{dP(Z\mid Y=y)}{dQ(Z\mid Y=y)},\qquad
 J(y)=\mathbb E_P[L\mid Y=y],\qquad
 d_i=m_{P,i}(Z)-m_{Q,i}(Z),
$$
其中 $m_{R,i}(Z)=\mathbb E_R[X_i\mid Z]$。给定 $Y$ 和 $Z$ 时仍是同一个后验均值。以下用 $\mathbb E_y$ 表示在 $P$ 中给定 $Y=y$ 后的期望。

对实直线上任意长度为 $r$ 的区间 $I_y$，可依赖 $y$，有
$$
 \boxed{\displaystyle
 a\left(\sum_i\left(\mathbb E_y
       \mathbf1_{\{L\in I_y\}}|d_i|^2\right)^2\right)^{1/2}
 \le r/2+\sqrt{2(J(y)+\log 2)} .
 }\tag{1}
$$
区间也可换成总长度为 $r$ 的有限个区间的并。并且有不作截断的版本
$$
 \boxed{\displaystyle
 a\left(\sum_i(\mathbb E_y|d_i|^2)^2\right)^{1/2}
 \le \sqrt{\operatorname{Var}_P(L\mid Y=y)}+\sqrt{2J(y)} .
 }\tag{2}
$$

**证明。** 固定任意单位二次范数的实系数 $w=(w_i)$，令
$$
 \xi_R(y,Z)=\mathbb E_R\left[\sum_i w_i G_i\cdot X_i\mid Y=y,Z\right].
$$
在相应的 $R$ 下给定 $y$ 后，它有参数一的次高斯界，因为条件于原自旋后取平均之前的量是标准高斯。先对有界光滑 $f$ 及有界导数计算。高斯分部积分及 $\nabla_{z_i}L=a d_i$ 给
$$
 \mathbb E_y[f(L)\xi_P]
   =a\,\mathbb E_y\left[f'(L)\sum_i w_i d_i\cdot m_{P,i}\right].
\tag{3}
$$
同理先把期望换到 $Q$ 的条件律，用 $e^L f(L)$ 分部积分再换回，有
$$
 \mathbb E_y[f(L)\xi_Q]
   =a\,\mathbb E_y\left[(f'(L)+f(L))\sum_i w_i d_i\cdot m_{Q,i}\right].
\tag{4}
$$
固定两柱后，原自旋的密度比有上下正界，故对给定 $y$，$L$ 有界，计算不涉及跨柱的一致指数矩。

对 (1) 先取 $0\le h\le1$ 光滑、积分至多 $r$。令
$$
 f(s)=\int_{-\infty}^s h(t)\,dt,\qquad
 g(s)=\int_{-\infty}^s e^{t-s}h(t)\,dt .
$$
则 $f'=h,\ g'+g=h,\ 0\le g\le1$。在 (3) 用 $f$，在 (4) 用 $g$，两式相减，右端恰是 $a\,\mathbb E_y[h(L)\sum_iw_i|d_i|^2]$。第一项由 $\mathbb E_y\xi_P=0$、$\mathbb E_y \xi_P^2\le1$ 及 $\operatorname{Var}(f(L)\mid y)\le r^2/4$ 上界为 $r/2$。第二项绝对值至多 $\mathbb E_y|\xi_Q|$。由 $Q$ 条件下 $\mathbb E[e^{t|\xi_Q|}\mid y]\le2 e^{t^2/2}$，相对熵变分界及对 $t>0$ 优化给第二个根号。对 $w$ 取上确界，再用积分上界为 $r+o(1)$ 的光滑函数逐点逼近区间指标即得 (1)。对 (2) 直接取 $f(s)=s,g(s)=1$，第二项无须在期望之内取绝对值，故 $\log 2$ 可省去。

## 位置计数与似然波动

令
$$
 M=\#\{i:b_i\ge\epsilon\},\qquad
 b_i=\mathbb E_P |d_i|^2,\qquad
 J=\mathbb E_P J(Y)\le D_k-D_{k+1}.
$$
取 $0<\epsilon\le4$。若给定 $Y$ 可选若干区间，总长度至多 $r$，并且 $P(L\notin I_Y)\le\epsilon/8$，则由 $|d_i|^2\le4$ 和 (1)，
$$
 \frac{a\epsilon\sqrt M}2
 \le r/2+\sqrt{2(J+\log2)} .                                           \tag{5}
$$
例如可用 $e^{-L}$ 在 $P$ 条件下期望为一，将左尾截到固定长度。正部的一次矩至多为 $J+1$，所以右尾可在 $O_\epsilon(1+J)$ 处截断。若 $M>0$ 时还有 $J$ 的一致正下界，则 (5) 包含 $M\le C_\epsilon J^2$。这个下界确实成立，见[移动中介](sparse.md#一侧二阶导数)取单个位置的证明，那里只须在 (4) 端点改用给定 $Y$ 的中介相对熵。确切地，各分量同时趋向右层观测时，$D(a)$ 降到 $D_{k+1}$，而平衡点值为 $D_{k+1}+J$。

反向，若 $M$ 大于 $C_\epsilon (1+J)$ 的充分大倍数，则 (5) 迫使每个能覆盖所需质量的区间族都有总长度至少 $c_\epsilon\sqrt M$。即使根据右层自旋选择区间也成立。给定右层后的似然若只在几个狭窄区间内跳动，不足以产生如此多的异常位置。

更直接地，对 (2) 平均，平方得到
$$
 \sum_i b_i^2\le \frac{2}{\beta}
     \left(\mathbb E_P\operatorname{Var}_P(L\mid Y)+2J\right).
$$
若在全部内区接缝上能把第一个量之和也控制在 $O(\log^2 n)$，就能把[四次对数](sparse.md#结论)降为二次对数。还未得到这个条件，也没有由似然波动本身排除指定中央点集中。
