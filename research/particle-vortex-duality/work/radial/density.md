# 只数双腿维数的非零流判据

**条件定理，研究推导待复核。** 用 M、(S) 和[椭球余弦等式](cylinder.md)，不假定磁应力、双锥对偶、根 Casimir 指数矩或系数符号。记 $\mathscr D$ 为反对称两磁腿可见的初级维数 $d>2$ 的集合。数值相同的维数只数一次，无论自旋是否相同。令
$$
           J_{\mathscr D}(R)=2
                \sum_{\substack{d\in\mathscr D\\d-3/2<R}}
                                         \log\frac{R}{d-3/2}.
$$
有界段内的和有限。下述都是额外充分条件，未在实际 XY 验证。

## 两份条件

**只数全部维数。** 取 $1/2<\Delta<1$。若
$$
          \boxed{\qquad
       \liminf_{R\to\infty}
           \big(J_{\mathscr D}(R)-R+(2\Delta-1/4)\log R\big)<+\infty ,
                 \qquad}                                          \tag{1}
$$
则 $B_J>0$，且对每一份伸缩平均有 $a_{2,1}=1$。特别地，若
$$
                        \liminf_{R\to\infty}J_{\mathscr D}(R)/R<1 ,
                                                               \tag{2}
$$
则该平均的整个互离两磁三点都是规范形状，所有 $d>2$ 的 $a_{d,l}$ 均为零。例如 $\limsup_{r\to\infty}\#\{d\le r:d\in\mathscr D\}/r<1/2$ 足够给 (2)，由逐段积分计数函数即可。这里 (2) 不要求任何一列维数精确等距。

**只数自旋一。** 取 $1/2<\Delta<3/4$。若已知[第一角项的余弦等式 (7)](ladder.md#圆盘边值排除没有零层)，例如满足该页 (1) 的**高自旋一行**，用 $\mathscr D_1$ 表自旋一的可见维数 $d>2$。则只须
$$
          \boxed{\qquad
       \liminf_{R\to\infty}
           \big(J_{\mathscr D_1}(R)-R-(3/2-2\Delta)\log R\big)<+\infty
                 \qquad}                                          \tag{3}
$$
就有 $B_J>0$、$a_{2,1}=1$、$a_{d,1}=0$ 于 $d>2$。例如将这些不同维数按 $d_0<d_1<\cdots$ 排列，$d_n\ge1+2\Delta+2n$ 即足够。因而[精确数列条件](ladder.md#条件与结论)在此处的低自旋要求可放宽。若只知道 (7) 对某一特定平均成立，以上关于系数的断言也限于该平均。

下面给出一个共同的谱间隙论证。这里的间隙在余弦展开的**时间变量**上，并非原格平移质量隙。

## 一个有空区的余弦展开

取离散频率集 $\mathcal F\subset(1/2,\infty)$，每个有界段有限。对实系数 $b_\omega$ 和 $b_*$，设
$$
           D(t)=b_*\cos(t/2)+
                        \sum_{\omega\in\mathcal F} b_\omega\cos(\omega t)
                     =0\qquad(|t|<h),\quad h>0
$$
按分布成立。令 $J(R)=2\sum_{\omega<R}\log(R/\omega)$，和只取 $\mathcal F$。考虑下列两种条件。

* 对某个 $0<p<2$，有 $\sum_{D\le\omega<2D}|b_\omega|=o(D^p)$。
* 对某个 $0<\gamma<1$，有 $\sum_{\omega>D}|b_\omega|=o(D^{-\gamma})$。这时置 $p=-\gamma$。

若系数不全为零，则必有
$$
           \boxed{\qquad
                J(R)-\frac{2h}{\pi}R+p\log R\longrightarrow+\infty .
                 \qquad}                                          \tag{4}
$$
$\mathcal F$ 中可以计入实际系数为零的频率。

证明取奇的亚纯函数
$$
                  G(z)= b_*\frac{z}{z^2-1/4}
                          +\sum_{\omega\in\mathcal F}
                                      b_\omega\frac{z}{z^2-\omega^2}.
$$
因 $p<2$，远频尾在紧集绝对一致收敛。若有非零系数，就有真正的极点，$G$ 在零的零阶数 $m\ge1$ 有限。Jensen 圆周平均给
$$
       \frac1{2\pi}\int_0^{2\pi}\log|G(Re^{\mathrm i\theta})|\,d\theta
                   \ge C_G+\log R-2\log(2R)-J(R).
                                                               \tag{5}
$$
确实对圆盘内逐个零点与极点提取一次因子，剩余无零无极的对数模给出调和平均。非原点零点的贡献都非负，极点按允许的全部位置作上盖，$\pm1/2$ 也先算入。若圆上有极点或零点，同一公式按可积对数取连续极限。

当 $p>0$，在上半平面 $iG(z)$ 是 $D$ 对 $e^{\mathrm izt}$ 在正半轴的配对。为解释半轴截断，可先用 $e^{\mathrm iz|t|}/2$ 作用于偶分布。卷积一枚偶的光滑紧支近似单位后测试，逐频率 Fourier 积分等于 $i z/(z^2-\omega^2)$ 乘有界的近似单位乘子，远频有一致的 $\omega^{-2}$ 衰减。因分布在零附近为零，撤去卷积等于在该邻域任意光滑延拓，得所称半轴配对。对 $|z|=R$、$y=\Im z>0$，取光滑切口在 $t\ge h$ 为一，$t\le h-1/R$ 为零，各固定阶导数按 $R$ 的相应幂控制。此切口与 $e^{\mathrm izt}$ 之积的正负频率积分至多
$$
                  C_k e^{-hy}(R^{-1}+y^{-1})(1+\omega/R)^{-k}.
$$
直接估计一次范数，再作 $k$ 次分部积分即可。故对充分大 $R$，
$$
         |G(Re^{\mathrm i\theta})|
            \le \epsilon_R R^{p-1}
                       (1+|\sin\theta|^{-1})e^{-hR|\sin\theta|},
                      \qquad \epsilon_R\longrightarrow0 .          \tag{6}
$$
实系数给下半平面同一界。可取 $k>p$ 以使二进求和收敛。

当 $p=-\gamma$，$D$ 连续且 $D(h+u)=o(u^\gamma)$ 于 $u\downarrow0$。确实 $D(h)=0$，用 $|\cos(\omega(h+u))-\cos(\omega h)|\le\min(2,\omega u)$ 与尾条件即可。故
$$
           |G(Re^{\mathrm i\theta})|
            \le e^{-hy} y^{-1-\gamma} e(y),
            \qquad \sup_{y>0} e(y)<\infty,
                     \qquad e(y)\longrightarrow0\quad(y\to\infty).
$$
这是从 $h$ 起的绝对 Laplace 积分，可把 $e$ 增大为严格正函数。两种情形都得到
$$
       \frac1{2\pi}\int_0^{2\pi}\log|G(Re^{\mathrm i\theta})|\,d\theta
        \le -\frac{2h}{\pi}R+(p-1)\log R-C_R,
                            \qquad C_R\longrightarrow+\infty .
$$
$\log|\sin\theta|$ 可积，后一情形在 $|\sin\theta|>1/2$ 上已有趋向负无穷的对数余量，其余部分有统一上界。结合 (5) 即为 (4)。

## 固定角度的系数

对任一固定 $-1<v<1$，取
$$
             b_{d-3/2}(v)=\sum_l a_{d,l}P'_l(v).
$$
这些系数满足 (4) 的第一种增长条件，$p=2\Delta-1/4<2$。先说明[自旋估计 (3)](ladder.md#角系数的一致累计界)在这里的适用性。该处仅用单个自旋块的正能量二点和张量方向微分，未用 $\Delta<3/4$ 或数列条件，故在本页范围仍有
$$
            |a_{d,l}|\le C 2^d |c_{d,l}|\sqrt{C_{d,l}}\,
                                                  d^{1/4}/l ,
                      \qquad \sum C_{d,l}<\infty .
$$
从角平均还可得到
$$
         \sum_{d\le 2D}4^d c_{d,l}^2
                         \le C (2l+1)D^{4\Delta-2}                  \tag{7}
$$
于每个 $l$。具体取 $q=e^{-1/(2D)}$，$Z(n)=(2q)^{2\Delta}[A(qn,-qn)]$，在两球方向平均
$$
               (2l+1)\iint P_l(n\cdot m)
                          \langle Z(n),Z(m)\rangle\,d\omega(n)d\omega(m),
$$
球面测度为概率。球谐正交投影使每份 Gram 的值非负。只保留初级 $d,l$ 的投影，其 Gram 为 $(2q)^{2d}c_{d,l}^2P_l(n\cdot m)$，故得 (7) 左侧的固定倍下界。上界用 $|P_l|\le1$ 及[反射平方的角积分 (3)](descendant.md#把两腿先作一次角平均)。

由 $|P'_l(v)|\le C_v\sqrt l$，可用[积分公式](ladder.md#沿一族曲线读取空区)在任意内点得到。于是
$$
       \sum_{D\le d<2D}|b_{d-3/2}(v)|
            \le C_v D^{1/4}
               \left(\sum_{D\le d<2D,l}\frac{4^d c_{d,l}^2}l\right)^{1/2}
               \left(\sum_{D\le d<2D,l} C_{d,l}\right)^{1/2}
                =o(D^{2\Delta-1/4}).
$$
最后一步用 (7)、$l<2D$ 及正谱总量有限。对[余弦等式](cylinder.md#结论)在此角度取 $h=\arccos |v|$，$b_*=a_{2,1}-1$。若有 (1)，在 $v=0$ 用 (4) 得 $b_*=0$，故零层存在。若有 (2)，在 $v=0$ 附近一整个小区间仍可用同一论证，故一切 $b_{d-3/2}(v)$ 都消失。每个 $d$ 上是有限项多项式，奇数 $l$ 的 $P'_l$ 次数不同，给 $a_{d,l}=0$。由[椭球分解](harmonic.md#结论)及解析延拓得到完整的两腿平均形状。

## 自旋一的边界计数

若已取得 (7) 号[第一角项恒等式](ladder.md#圆盘边值排除没有零层)，则以 $h=\pi/2$，$p=-(3/2-2\Delta)$，用[自旋一的绝对尾 (5)](ladder.md#角系数的一致累计界)和 (4)，即得 (3) 的结论。为见所列例子，一般取 $a>0$，频率满足 $\omega_n\ge a+2n$，$n$ 从零计。则
$$
           J(R)\le 2\sum_{a+2n<R}\log\frac{R}{a+2n}
                          =R+(1-a)\log R+O_a(1).
$$
将乘积写为 Gamma 比后用 Stirling 即得。这里 $a=2\Delta-1/2$，故 $1-a=3/2-2\Delta$，恰达到边界。没有将这个计数上界当作当前磁场已有的事实。
