# 自由柱短端的对数导数与分层采样

取三维零场最近邻单位球面模型，竖直方向两自由端距离 $2L$，横截面为边长与 $L$ 同阶的自由矩形，有限分量数 $N\ge2$ 及逆温度 $\beta>0$ 固定。用[自由端对数配分](../ising-ii/center.md)和[真实两层读数](../ising-ii/prism/comb.md#真实转移的局部读数)的记号。这里把控制高阶交换子的条件换成短端**一个向量**的相对矩，只需在很小的一段边长区间比较，容许单次代价为固定次指数。下述是充分条件，尚没有验证所需的高矩界。

## 判据

以一步正转移的首值归一化，令
$$
 A=T/\|T\|,\quad H=-\log A,\quad v_j=A^j b,\quad
 Z_q=\langle b,A^q b\rangle,\quad
 \nu_j(dx)=Z_{2j}^{-1}v_j(x)^2\,dx .
$$
这里 $b$ 是横层相互作用的半权，$dx$ 为单点先验的乘积。$Z_q$ 已去掉首值的 $q$ 次幂。对 $j\ge1$ 定义
$$
 h_{j,l}(x)=\frac{(H^l v_j)(x)}{v_j(x)},\qquad l=1,2,\ldots .
$$
有限图上 $v_j>0$。令 $M=C\log^2(2L)\ge1$，选择常数使 $\log Z_q$ 在 $[L,3L]$ 内的斜率均在 $[-M,0]$。这由[自由端上界](../ising-ii/center.md#结论)和凸性即得。

固定 $0<d<1$。可选 $p=p_L\ge4$，使
$$
 \frac{\log L}{(1+M/p)\log(2+M)}\longrightarrow\infty .
                                                               \tag{1}
$$
例如 $p=(\log L)(\log\log L)^2$ 对大 $L$ 足够。也可取 $C_d(\log L)\log\log L$，其中常数充分大。如果对 $3L/4-1\le j\le L-1$ 的整数有
$$
 \boxed{\qquad
 \|h_{j,l}\|_{L^p(\nu_j)}\le e^{lL^d},
 \qquad 1\le l<\lceil p\rceil ,
 \qquad}                                                       \tag{2}
$$
则普通精确中心的任一局部聚点都沿柱方向平移不变。若在三方向均成立，结合[平移不变态的分类](../continuity/sphere.md)，即得普通自由立方体中心沿全列收敛。也可直接用实时间增量条件
$$
 \left\|\frac{A^{-iy}v_j}{v_j}-1\right\|_{L^p(\nu_j)}
 \le |y|e^{L^d},\qquad |y|\le e^{-L^d},
                                                               \tag{3}
$$
代替 (2)。关于短端长度的范围可缩为 $L-L^\eta-1\le j\le L-1$，其中 $d<\eta<1$ 固定。后者下文以起始半径 $L^\eta$ 代替 $L/4$ 即可。

## 半整数样本的单侧转移

取[一步插入](../ising-ii/prism/layer.md#一步插入) $D$，可以是任意固定的该类测试。置 $S=T_D/\|T\|$，有
$$
 |S(x,y)|\le C_D A(x,y),\qquad
 S=A^{1/2} M' A^{1/2},\quad \|M'\|\le C_D .
$$
只在第一式使用真实逐点支配。令 $f(z)$ 为[半步采样](../ising-ii/prism/sampling.md#在半步处采样)中的解析函数，已有
$$
 |f(z)|\le C_D e^{2M|\Re z|}\qquad(|\Re z|\le L/4).
$$
对 $a=k-1/2$，$1\le k\le L/4+1$ 为整数，写 $j=L-k$。把长端多出的非负整步移给插入，得到
$$
 \begin{aligned}
 f(a+iy)
 &= Z_{2L}^{-1}
 \langle A^{-iy}v_L,A^{k-1} S A^{-iy}v_j\rangle,\\
 |f(a+iy)|
 &\le C_D\,\|A^k|A^{-iy}v_j|\|_2/\|v_L\|_2 .
 \end{aligned}                                                   \tag{4}
$$
右端只剩短端实时间。更一般地对任意函数 $B$，平方展开及 $A^{2k}$ 的非负核给
$$
 \begin{aligned}
 \frac{\|A^k(v_j B)\|_2^2}{\|v_L\|_2^2}
 &\le \int |B|^2 r\,d\nu_j,\qquad
 r=\frac{Z_{2j}}{Z_{2L}}\frac{v_{j+2k}}{v_j},\\
 \nu_j(r)&=1,\qquad
 \|r\|_2=\frac{\sqrt{Z_{2L-2k} Z_{2L+2k}}}{Z_{2L}}\le e^{2Mk}.
 \end{aligned}
$$
只需用 $|B(x)B(y)|\le(|B(x)|^2+|B(y)|^2)/2$。以 $1,2$ 间插值控制 $\|r\|_{p/(p-2)}$，得
$$
 \frac{\|A^k(v_j B)\|_2}{\|v_L\|_2}\le e^{4Mk/p}\|B\|_{L^p(\nu_j)} .
                                                               \tag{5}
$$
常数项 $B=1$ 本身的左端恰为一。

由 (2) 或 (3) 可得
$$
 |f(a+iy)|\le C'_D,\qquad
 |y|\le\delta_a=\exp[-3-L^d-8M(k+1)/p].
                                                               \tag{6}
$$
对 (3) 直接用 (4)、(5) 即可。对 (2) 将 $A^{-iy}v_j=e^{iyH}v_j$ 展开到次数 $m-1$，$m=\lceil p\rceil$。实 $y$ 时未除以 $v_j$ 的余项二阶范数至多
$$
 \frac{|y|^m}{m!}\|H^m v_j\|_2
 \le |y|^m\|v_{j-1}\|_2 .
$$
后式由 $\|H^m A\|\le(m/e)^m$。在 (4) 中用 $A^k$ 的压缩性，这部分除以 $\|v_L\|_2$ 后至多 $|y|^m e^{M(k+1)}$。正阶各项按 (5) 及 (2) 求和，得 (6)。对负半整数以 $S^*$ 交换两端。实时间反号不改变估计。

## 逐环带降低解析增长率

这一段只用解析界与 (6)，它利用了半整数样本附近的可用竖线段在靠近中心时比较长。令
$$
 u(z)=\log^+(|f(z)|/C'_D)
$$
并增大 $C'_D$ 使虚轴上 $u=0$。若在右半盘 $|z|\le R$ 上 $u(z)\le B_R\Re z$，其中 $R$ 充分大且 $R\le L/4$，则有
$$
 B_{R/8}\le B_R
 \left(1-\frac{c}{1+M/p+L^d/R}\right).
                                                               \tag{7}
$$
这里 $B_{R/8}$ 表示可供下一次使用的上界，无需选择最优常数。

取 $a\in[R/3,R/2]\cap(\mathbb Z+1/2)$，令
$\delta=\exp[-4-L^d-16MR/p]$。设 $G_R$ 是[右半盘 Green 函数](../ising-ii/prism/comb.md#带短线段的半圆)，取
$$
 V(z)=\sum_a\frac1{2\delta}\int_{-\delta}^{\delta}
                 G_R(z,a+it)\,dt .
$$
它在半盘边界为零，在去掉这些线段后调和，且连续至所有线段上。记 $z=x+iy$。在任一线段上
$$
 V(z)\le C[R+\log(1/\delta)]\le C' x(1+M/p+L^d/R).
$$
事实上，对其余线段将右半盘 Green 函数以上半空间对应的对数比上界，即只保留 $\log|(z+\bar w)/(z-w)|$。求和至多 $2\sum_{j\le R}\log(CR/j)=O(R)$，自身那条线段的平均奇性至多 $\log(CR/\delta)+1$。

若 $|z|\le R/8$，$x\ge0$，每一项都有 $G_R(z,w)\ge c x/R$。具体地，分别用 $\log(1+t)\ge t/(1+t)$ 和 $\log(1+t)\le t$ 处理两个对数，得
$$
 G_R(z,w)\ge2x\Re w
  \left[\frac{1}{|z+\bar w|^2}-\frac{R^2}{|R^2-z\bar w|^2}\right].
$$
此处 $\Re w\ge R/3,\ |w|\le0.51R$，所以括号有正的 $c/R^2$ 下界。共有至少 $c'R$ 项，故 $V(z)\ge c'' x$。在去掉所有线段的区域将 $u$ 与
$$
 B_R\left(x-\frac{V(z)}{C'(1+M/p+L^d/R)}\right)
$$
比较。由 (6) 在线段上 $u=0$，其它边界也满足比较，最大值原理即给 (7)。

从 $R=L/4$、$B_R=2M$ 开始，每次缩小八倍，直到半径在 $[L^d,8L^d)$。左半圆也作同样估计。于是最终增长率至多
$$
 2M\exp[-c_d(\log L)/(1+M/p)] .
$$
在 (1) 下趋零；按所述选足够大的固定倍数也趋零。因此每个固定紧集上 $f$ 一致有界，每一正规族极限都是全平面有界整函数，必为常数。由[相邻层恢复](../ising-ii/prism/layer.md#从两层恢复任意厚度)得结论。

## 可直接保证的阶数

第 (2) 式在 $p=2$ 时成本很小。取 $l$ 个整数步作缓冲，
$$
 \|h_{j,l}\|_{L^2(\nu_j)}
 \le \|H^l A^l\|\,\|v_{j-l}\|_2/\|v_j\|_2
 \le e^{Ml}\qquad(l\le L/8).
$$
同理只在二阶范数下有实时间增量的 $|y| e^M$ 界。二阶不满足 (1)，而直接将逐点 Gibbs 密度下界用于高阶会付出整层面积的指数。在一般分量的临界自由柱上，从二阶转向 (2) 或 (3) 仍需新估计。
