# 平滑缝流的矩与一致可积性

沿用[远处的触面迹](wall.md)的三维零场铁磁 XY 自由态，$0<\beta<\infty$ 固定。只假设该文[局部上界 (1)](wall.md#结论)，允许 $0\le\epsilon_s<1/2$、$0\le\epsilon_j<1$。逆尺度 $R\to\infty$ 可以只走给定的一列。记

$$
 Y_R=R a_R,\qquad
 Q_R(\xi)=\frac1{\sqrt{Y_R}}\sum_{z\in\mathbb Z^2}\xi(z/R) I_{0}(z)
$$

其中 $I_t(z)$ 为从 $(t,z)$ 到 $(t+1,z)$ 的 Fourier 整数净流，$\xi$ 为实光滑紧支函数。$a_R$ 与[平滑缝流](../ward/wall.md#输入与结论)的自旋及角流上界使用同一归一。

## 结论

有

$$
 \boxed{\qquad
 \sup_R \mathbb E|Q_R(\xi)|^p<\infty
 \qquad\left(0<p<2+\frac{2(1-\epsilon_j)}{\epsilon_s}\right).
 \qquad}                                                                  \tag{1}
$$

$\epsilon_s=0$ 时取所有有限 $p$。因此 $Q_R(\xi)^2$ 一致可积。无需两点核的收敛、高斯极限或温度微分。只要求一次导数和二次导数一致有界及一个共同的紧支撑，故测试可随尺度更改。

证明把缝与它在正负两侧各若干层的平移相减。由守恒，此差是切向探针，系数为 $O(1/R)$，不随层高变差。远处的各层用折叠后触面迹的多次访问，近处的薄层用格点梯度消去短距离电流接触。以下是研究推导，尚待复核。

## 触面迹的高阶标记

先在关于顶点面 $t=0$ 的有限自由盒内取[折叠配对](wall.md#顶点面折叠与两处标记)，$\vartheta$ 为反射。记 $N_x$ 为内点 $x$ 的触面配对数。令 $1\le h\le R$，$\delta=h/R$，$D$ 包含于
$$
 h\le t\le 3h,\qquad |z|_\infty\le C_0 R.
$$
对每个固定正整数 $m$，有与外盒大小无关的上界
$$
 \boxed{\qquad
 \left\|\sum_{x\in D}N_x\right\|_m
      \le C_m R^2 a_R\,\delta^{-\epsilon_s}.
 \qquad}                                                                  \tag{2}
$$

展开 $m$ 次方，先固定互不相同的 $x_1,\ldots,x_l$，各出现 $d_i\ge1$ 次，$\sum d_i=m$。以 $k_{x_i}$ 表示折叠重图半度，取
$N_{x_i}^{d_i}\le N_{x_i}k_{x_i}^{d_i-1}$。在每个位置标记一个触面配对。在每条有标记的触面迹上，按其原有方向从起点开始，把第一标记前的段反向，第二段保留，以下每经过一处标记便切换是否反向。最后一段可翻转，因为面端不限制 $\alpha$ 的散度。断开标记处，余下同向的两个半边分别接上带标签的外腿，用标签区别原先的入、出半边。$\eta$ 不变。给定所得的无向迹、标记及外端标签后，接回即可唯一恢复原方向，各无标记的迹圈不变。每个标记处的阶乘代价是 $k_{x_i}+1$。

还原原图，所得物理荷为 $\sum_i\sigma_i(x_i-\vartheta x_i)$，$\sigma_i=\pm1$。连同重访项，额外因子至多为 $\prod_i(k_{x_i}+1)^{d_i}$。像[二标记计数](wall.md#顶点面折叠与两处标记)那样展开下降阶乘，最多消去 $m$ 个有向箭头，依[有限移荷](sharpness/charge.md#移动有限个单位荷)用常数 $C_m$ 付清。对物理荷用[复 Wick 配对](../loop/overlap.md)，得

$$
 \mathbb E \prod_i N_{x_i}^{d_i}
 \le C_m\sum_{\sigma,\pi}
       \prod_{i=1}^l g(u_i-v_{\pi(i)}),
                                                                            \tag{3}
$$

这里 $(u_i,v_i)$ 是由 $\sigma_i$ 指定次序的 $(x_i,\vartheta x_i)$，$\pi$ 为 $l$ 个位置的排列。各二点已放大到无限自由态。

对位置求和时可放回重复位置。按排列的圈分解，长度一的圈至多贡献
$$
 \sum_{x\in D}g(x-\vartheta x)
 \le C h R^2 \frac{a_R}{R} (R/h)^{1+\epsilon_s}
 = C R^2 a_R\,\delta^{-\epsilon_s}.
$$

长度至少二的圈为矩阵乘积的迹。任一矩阵的元素形如 $g(x-y)$ 或 $g(x-\vartheta y)$，$x,y\in D$，由局部上界和 $2\epsilon_s<1$，其 Hilbert–Schmidt 范数平方至多
$$
 C |D| a_R^2 R^{2\epsilon_s}
     \sum_{0\le n\le C R}(1+n)^{-2\epsilon_s}
 \le C R^4 a_R^2\delta .
$$
由迹的 Cauchy–Schwarz 和算子范数不超过 Hilbert–Schmidt 范数，圈贡献至多为这些范数之积。重访后 $l\le m$，$a_R\ge c R^{-\epsilon_s}$ 由自旋上界在零点得出。将有限种分组求和即证 (2)。

## 薄层的二阶估计

写 $\xi_z=\xi(z/R)$，$F_t=\sum_z\xi_z I_t(z)$，
$S_k=F_k+F_{-k-1}$，$k\ge0$，$S=S_0$。由逐点净流守恒，

$$
 S_k-S_{k-1}
 =\sum_{z,i=1,2}(\xi_{z+e_i}-\xi_z)
             (I^{(i)}_k(z)-I^{(i)}_{-k}(z)),\qquad k\ge1,                    \tag{4}
$$

$I^{(i)}_k(z)$ 表示第 $k$ 层第 $i$ 个切向正方向的边流。括号中的流差恰是 $\alpha$ 在该切向边上的净流。

任取 $1\le H\le 2R$，$1\ge b_1\ge\cdots\ge b_H\ge0$。在无限自由态中有
$$
 \mathbb E\left|\sum_{k=1}^{H}b_k(S_k-S_{k-1})\right|^2
 \le C Y_R (H/R)^{1-\epsilon_j}.                                           \tag{5}
$$

只证一个切向方向和一侧的系数即可，其余用三角不等式。把沿该方向的边用起点 $x$ 标记，权为 $w_x$，层外补零。由 $b_k$ 的总变差至多二、$\xi$ 的梯度及二次导数界，有
$$
 \sup |w_x|\le C/R,\qquad
 \sum_x |w_x|^2\le C H,\qquad
 \sum_x |w_x|\,|w_{x+d}-w_x|\le C |d|
        \quad(0<|d|\le H).
$$
最后一式对时间位移用 $\sum_k|b_{k+n}-b_k|\le2|n|$，对横向位移用 $O(|d|/R^2)$ 的一步权差及 $H\le 2R$。

记 $K_{ef}=\mathbb E I_e I_f$。对每个 $w_x\ne0$ 的边 $e$，取格点函数
$$
 u_x(y)=(y_i-x_i)\chi((y-x)/H),
$$
其中 $\chi$ 是光滑紧支函数，在半径三的球内为一。由守恒，在 $K$ 的第 $e$ 行配对中可从列权中减去 $w_x\nabla u_x$。在起点距 $x$ 至多 $H$ 处，余下的只有同一方向的权差，特别 $f=e$ 的接触项消失。由上面的平移界，近处的二阶型绝对值至多
$$
 C a_R R^{\epsilon_j} \sum_{1\le n\le H} n^{-\epsilon_j}
 \le C a_R R^{\epsilon_j}H^{1-\epsilon_j}.
$$
对于距 $x$ 在 $H$ 和 $C H$ 之间的截断梯度部分，用梯度有界和 $\sum |w|^2\le C H$ 得同一估计。对距离 $q>H$ 的二进环带，原列权只支在厚度 $H$ 的板内，每行至多 $C H q^2$ 个位置，权乘积至多 $C/R^2$。行数至多 $C H R^2$，故对 $H\le q\le C R$ 的贡献总和至多
$$
 C a_R R^{\epsilon_j} H^2\sum_{q\text{ 二进环带}} q^{-1-\epsilon_j}
 \le C a_R R^{\epsilon_j} H^{1-\epsilon_j}.
$$
这就证明了 (5)。所有用到的位移都在固定倍 $R$ 内。

## 估计方向方差在任意事件上的质量

取 $L$ 为不超过 $R$ 的最大二次幂，$\overline S=L^{-1}\sum_{l=L}^{2L-1} S_l$，并令 $b_k=L^{-1}\#\{L\le l<2L:l\ge k\}$。则
$$
 S=\overline S-\sum_{k=1}^{2L-1} b_k(S_k-S_{k-1}).
$$
在关于 $t=0$ 对称的有限自由盒中，令 $\mathcal F$ 表示折叠重数与 $\alpha$ 无向配对的记录，$V=\mathbb E[S^2\mid\mathcal F]$。对所有 $h=1,2,4,\ldots,L$，记
$$
 U_h=\sum_{h\le k<2h} b_k(S_k-S_{k-1}).
$$
在 $\mathbb E[S U_h\mid\mathcal F]$ 中，内圈的系数为零，每条触面迹的 $S$ 系数绝对值至多 $2\|\xi\|_\infty$。由 (4)，$U_h$ 每次访问支撑内边的权至多 $C/R$。因此[触面迹的交叉估计](wall.md#不消失的概率)和 (2) 给
$$
 \|\mathbb E[S U_h\mid\mathcal F]\|_m\le C_m Y_R (R/h)^{\epsilon_s},
 \qquad \|\mathbb E[S\overline S\mid\mathcal F]\|_m\le C_m Y_R.          \tag{6}
$$
第二项使用正侧高度 $[L,2L]$ 中的时间边，每次访问权至多 $C/L$。全部估计只在与外盒边缘有间距的地方标记。

写 $a=1-\epsilon_j>0$。若 $\epsilon_s>0$，取 $b=\epsilon_s$，否则可取任意小的 $b>0$。对 $\mathcal F$ 可测事件 $B$ 记 $P=\Pr(B)$，$T=\mathbb E[V\mathbf1_B]$。任取 $0<d\le1$，对 $h\ge dR$ 的 (6) 求和，用 Hölder。对更小的 $h$ 合并成一段，用 Cauchy–Schwarz 和 (5)。得到
$$
 T\le C_{m,b} Y_R P^{1-1/m} d^{-b}+\sqrt{C T Y_R d^a}.                       \tag{7}
$$

说明有限体积次序。对每个固定 $R$，(5) 只需用于有限多个上述截断前缀，故在充分大的对称自由盒中放宽常数一倍后成立。若 $dR\le1$，后一组为空，不需 (5)。因此 (7) 对所有 $d$ 和事件同时成立。这里未对给定 $B$ 后的电流协方差使用未条件化估计，Cauchy–Schwarz 只需未条件化的前缀二阶矩。

吸收平方根项，$P>0$ 时取 $d=P^{(1-1/m)/(a+b)}$，得
$$
 \frac{T}{Y_R}\le C_{m,b} P^{\theta},\qquad
 \theta=\left(1-\frac1m\right)\frac{a}{a+b}.
$$
取 $B=\{V/Y_R>u\}$，可得该非负变量的 $q$ 阶矩一致有界，只要 $q<1/(1-\theta)$。先取大 $m$，在 $\epsilon_s=0$ 时再取小 $b$，便覆盖所有 $q<1+a/\epsilon_s$。条件独立公平号给
$\mathbb E[|S|^{2q}\mid\mathcal F]\le C_q V^q$，由 $\cosh t\le e^{t^2/2}$ 即得。

最后，$2F_0-S=F_0-F_{-1}$ 由守恒为零层切向流的 $\nabla\xi$ 加权和，权的平方和一致有界。任意实边权 $w$ 在无源有限图有
$$
 \log\mathbb E e^{w\cdot I}\le \beta\sum_e(\cosh w_e-1).
$$
这是将纯虚扭角的原角积分取绝对值，再把增加的实耦合逐项用余弦至多一估计。因此误差项有一致的各阶矩，且 $Y_R\ge c R^{1-\epsilon_s}$。固定 $R$ 先让盒穷竭，整数流的有限维分布收敛，由 Fatou 保留矩界，得到 (1)。此证明没有假设存在无限体积的折叠配对过程。
