# 正场闭迹的加权耗时与增压损失

沿用[二访三角界](triangle.md)的有限图、根和闭迹。记 $G$ 为同一图的零场点积核。本文证明，给定任意非负权 $w$，$\sum_x w_x\ell_x$ 的指数矩可在零场高斯重叠的极点内控制。在三维候选温带，权取离某个点的距离的逆平方时，指数矩对任意固定参数一致有界。末节说明降耦合中允许这类放大的大小。仍缺将真实损失控制到这一范围的无条件不等式。

## 全阶标记

在原物理两份的正场乘积态中置 $H_j=1-X_j X'_j-Y_jY'_j$。对任意带标签的位置 $x_1,\ldots,x_m$，允许重复，有
$$
 \boxed{\quad
 \int \prod_{i=1}^m\ell_{x_i}\,d\nu_{j,h}
   \le \left\langle H_j\prod_{i=1}^m(-2 Y_{x_i}Y'_{x_i})\right\rangle .
 \quad}                                                               \tag{1}
$$
右侧在 $m$ 为奇数时等于 $2^m\langle Y_j\prod_i Y_{x_i}\rangle^2$，在 $m$ 为偶数时等于
$2^m[\langle\prod_i Y_{x_i}\rangle^2-\langle X_j\prod_i Y_{x_i}\rangle^2]$。

事实上，照[二访公式 (4)](triangle.md#两个横向插入)把删迹后的每个插入写成 $\ell_x+\cos 2\delta_x-t_x\cos2\alpha_x$。乘开，取用到后两项的标签集为 $I$。这一项是
$$
 \prod_{i\notin I}\ell_{x_i}\;
 2^{-|I|} a_I^{\mathsf T}\left(\bigotimes_{i\in I}
        \begin{pmatrix}1&-t_{x_i}\\-t_{x_i}&1\end{pmatrix}\right)a_I,
 \qquad
 (a_I)_\epsilon=R_{\sum_{i\in I}\epsilon_i x_i}.
$$
这里 $R_p=F_{q+p}(r;h)/F_q(r;h)$，空集项的二次型读成一。每项非负，保留空集即得 (1)。

给定 $w\ge0$，记 $K=\sqrt w\,G\sqrt w$，$w$ 在矩阵式中是对角矩阵。则
$$
 \boxed{\qquad
 \int \exp\!\left(\sum_x w_x\ell_x\right)\,d\nu_{j,h}
 \le 2\det(I-K^2)^{-1/2}
 \quad (\|K\|_{\rm op}<1).
 \qquad}                                                              \tag{2}
$$
沿指数级数使用 (1)，右侧成为 $\langle H_j\exp(-2\sum_x w_xY_xY'_x)\rangle$。用 $0\le H_j\le 2$ 后，由反射对称只留偶次矩。对任意带标号的单项式，
$$
 0\le\left\langle\prod_iY_{x_i}\right\rangle_h
    \le\left\langle\prod_iY_{x_i}\right\rangle_0 .
$$
确实如[横向响应](../../lee/response.md#正场与分离源)，给定所有 $X_x^2$ 后，横向单项式的条件期望是横向幅度的乘积乘零场铁磁 Ising 关联，随各 $X_x^2$ 不增。纵向磁化的条件期望不减，幅度分布满足 FKG，故该横向矩对每个场强的导数非正。零场时用[带标签复 Wick 比较](../../loop/overlap.md#极点以内)，将 $Y$ 整体旋到 $X$，展开 $X=(z+\bar z)/2$，在相同标号上的实高斯 Wick 上界成立，协方差为 $G/2$。两份独立实高斯的指数积分恰为 (2) 的行列式因子。特别地，若 $\operatorname{Tr}K^2\le1/2$，则右端至多 $2e^{1/2}$。

## 任意指数参数的空间权

以下固定三维全空间零场的 $b<\beta_m$。$G_b$ 表示该温度的自由态点积核，$Q_R$ 为最大范数球。记
$$
 X_R(b)=\sum_{x\in Q_R} G_b(x),\qquad
 d_k=2^{-2k}X_{2^k}(b),\qquad B_R^0=\sum_{x\in Q_R}G_b(x)^2.
$$
由[无磁化红外界](../../infrared/sharpness/extension.md)和[内壳和](../../os/temperature.md)，有
$$
 \sum_{k\ge0}d_k<\infty,\qquad
 G_b(x)\le C2^{-k}d_k\quad (2^k\le |x|_\infty<2^{k+1}).
$$
给非负函数 $w$ 定义
$$
 V_z(w)=\sum_x w(x-z)\ell_x .
$$
若
$$
 \sum_{x,y\in\mathbb Z^3} w(x) w(y) G_b(x-y)^2<\infty,                      \tag{3}
$$
则对每个 $A<\infty$，
$$
 \boxed{\quad
 \sup_{\Lambda,j,z,\beta\le b,h\ge0}
     \int e^{A V_z(w)}\,d\nu_{j,h}^\Lambda <\infty .
 \quad}                                                               \tag{4}
$$
上确界包括任意有限自由子图、任意非负逐点场，根 $j$ 和权中心 $z$ 可以不同。只需取 $A>0$。在 $|x-z|_\infty\le R$ 内的项用 $\ell_x\le1$ 直接放大。在外部用 (2)，因为自由子图的零场点积核逐项不超过 $G_b$，而 (3) 的尾和乘 $A^2$ 可小于 $1/2$。

例如 $w(x)=G_b(x)^2$ 满足 (3)，因为 $G_b\in\ell^3$，可用 Young 卷积不等式。还可直接取
$$
 w(x)=\frac{\sqrt{\log(2+|x|_\infty)}}{(1+|x|_\infty)^2}.                   \tag{5}
$$
确实，按 $|x|_\infty$ 小于 $|u|_\infty/2$、$|x-u|_\infty$ 小于此数、两者都不小于此数且 $|x|_\infty\le2|u|_\infty$、以及更远四段求和，得
$$
 \sum_x w(x)w(x-u)\le C\log(2+|u|_\infty)/(1+|u|_\infty).
$$
前两段各用 $\sum_{x\in Q_R}w(x)\le C R\sqrt{\log(2+R)}$，最后一段对 $w^2$ 的尾分壳求和。再乘 $G_b(u)^2$ 求和只需 $\sum_k(1+k)d_k^2<\infty$，该式由 $\sum_kd_k<\infty$ 和 $d_l\le C d_k$ 对 $l\ge k$ 成立立即得出。

还有同时考虑所有半径的读法。记 $Y_R(z)=\sum_{x\in z+Q_R}\ell_x$。以
$$
 V_z^*=\sup_{k\ge0}
 \frac{Y_{2^k}(z)}
   {\sqrt{2^{3k}B_{2^{k+1}}^0}\,\log(2+k)}
$$
代替 $V_z(w)$，(4) 也成立。事实上，对每个 $k$，$Y_{2^k}(z)/\sqrt{2^{3k}B_{2^{k+1}}^0}$ 在一个固定小正参数 $c$ 有一致指数矩，由 (2) 在盒内取常数权即得。因此当 $t$ 足够大时，$V_z^*>t$ 的测度至多 $C\sum_k(2+k)^{-ct}$。给定任意 $A$，先去掉固定前段，使余下的和以严格快于 $e^{-At}$ 的速度下降。前段有确定上界，故得结论。

## 对降耦合的用处

取[温区判据](../criterion.md)的候选闭温区 $[a,b]\subset(\beta_\chi,\beta_m)$、$h_n=2^{-n}$、$M=M_\beta(h_n)$、$\chi=M/h_n$、$b_\beta(h_n)$、$q_\beta(h_n)=b_\beta(h_n)/(h_n M)$。以下 $V_z$ 可取满足 (3) 的 $V_z(w)$ 或 $V_z^*$。对任意 $p>2$，
$$
 \boxed{\quad
 \int\sum_z \ell_z e^{A V_z}\,d\nu_{0,h_n}^\Lambda
       \le C_{p,A,b}\chi^{1/2+1/p}.
 \quad}                                                               \tag{6}
$$
常数还可依赖所选权。用 (4)、$\ell_z\le1$、[闭迹的一访界](../closed.md) 和 Hölder，每个 $z$ 的贡献至多 $C(T_{0z}^\Lambda)^{2-2/p}$。记 $s=2-2/p$。半径 $\sqrt\chi$ 内用 $T_{0z}^\Lambda\le C/(1+|z|_\infty)$，外部用一份 $T$ 作行和，其余用上确界，合计至多 $C\chi^{(3-s)/2}$。固定小场下 $\chi\ge1$，有限盒的行和由 Ward 式及磁化单调性至多 $\chi$。

因此若在某个正测度的候选温度集、某个 $\epsilon>0$ 以及各充分小二进场下，增压损失满足
$$
 \int(1-e^{-2D})\,d\nu_{0,h_n}^\Lambda
 \le C_\beta b_\beta(h_n)\chi^{1/2-\epsilon}
       \int\sum_z \ell_z e^{A V_z}\,d\nu_{0,h_n}^\Lambda ,                  \tag{7}
$$
即可排除该温带。这里 (7) 只需按自由盒的左侧下极限、右侧上极限成立，$A$ 可依赖于温度。取 $1/p<\epsilon$，右侧除以 $M^2$ 至多 $C_\beta q_\beta(h_n)\chi^{1/p-\epsilon}$。由[场下界](../../lee/transverse.md) $\chi\gtrsim2^{2n/3}$ 及[温度积分](../criterion.md#温度积分) $\int_a^b q_\beta(h_n)\,d\beta\le C(n+1)$，在几乎每个温度此界关于 $n$ 可和。这与 $\log M_\beta(2h_n)-\log M_\beta(h_n)$ 的发散级数矛盾。若 $\epsilon$ 依赖温度，只需在正测度子集上取一个共同的正下界。

另一种直接充分条件是允许损耗随整条迹的总耗时 $Y$ 按 $3/2$ 次方增长。若同样在正测度温度集上最终有
$$
 \liminf_{\Lambda}\int(1-e^{-2D})\,d\nu_{0,h_n}^\Lambda
 \le C_\beta\sqrt{n}\, b_\beta(h_n)
        \limsup_{\Lambda}\int Y^{3/2}\,d\nu_{0,h_n}^\Lambda ,              \tag{8}
$$
就得到矛盾。由[二访界](triangle.md)和[温区判据的横向平方和](../criterion.md#横向平方和)，右端除以 $M^2$ 至多
$$
 C_\beta\sqrt n\, q_\beta(h_n) B(h_n)/\sqrt\chi
  \le C'_\beta\sqrt n\, q_\beta(h_n)d_{\lfloor n/6\rfloor}^{3/2}.
$$
除去 $C'_\beta$ 后，对温度积分得到 $O((nd_{\lfloor n/6\rfloor})^{3/2})=o(1)$。限制到 $C'_\beta$ 有界的正测度子集，对 $1\le n\le N$ 取平均和下极限，与[五次方上界](../field.md)所需的 $\log M_\beta(2h_n)-\log M_\beta(h_n)$ 的下平均至少为 $(\log2)/5$ 矛盾。可先用可数个整数上界和起始指标选取该子集。

(7)、(8) 均为待证的充分条件。一般的正系数比较只给出随整条迹耗时指数增长的因子，(4) 仅控制有空间衰减的权，不能直接把两者等同。
