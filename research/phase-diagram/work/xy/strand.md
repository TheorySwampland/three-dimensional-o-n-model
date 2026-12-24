# 随机稀疏点上全部无向直线的一荷密度

研究推导，待复核。三维最近邻零场铁磁 XY，$z_v=e^{\mathrm i\theta_v}$，$s_v=(\operatorname{Re}z_v,\operatorname{Im}z_v)^{\mathsf T}$，$W_v=z_v^2$ 与无向直线 $s_vs_v^{\mathsf T}$ 相互确定。取 $\beta_\chi\le\beta<\beta_c$。下文用温带内的[三份场估计](third.md)，故未把结论延至 $\beta_c$。这份推导将[单轴振幅的独立近似](dust.md)改成全部无向直线的平方可积密度，不要求二荷的加权相交和收敛，也不要求逐点衰减率。

## 结论

记 $\mu$ 为 $W$ 的真空律，$\nu$ 为圆周 Haar 概率。对连续柱函数 $F(W)$ 定义[一荷矩阵泛函](../../../ising-to-o-n/work/xy-threshold/dormant/variation.md)
$$
        \mathcal M_x(F)=\lim_{|b|\to\infty}
              \frac{2\langle s_xs_b^{\mathsf T}F(W)\rangle}{G(x-b)},
        \qquad G(u-v)=\langle z_u\bar z_v\rangle .
$$
在全格舍去任意有限窗后，这个泛函即使限于整体正交不变的函数，变差也无界。

令 $D$ 各点独立以概率 $q_v$ 入选，$0\le q_v\le1$，$a=\|q\|_2<\infty$。则几乎每份 $D$ 同时对每个根 $x$ 都有
$$
 \boxed{\quad
     d\mu_D=f_D\,d\nu^{\otimes D},\qquad
     d\mathcal M_{x,D}=H_{x,D}\,d\nu^{\otimes D},\qquad
     \mathbb E_D\big[\|f_D-1\|_2^2+\|H_{x,D}-I\|_2^2\big]
                          \le C_\beta a e^{C_\beta a^2}.
       \quad}                                                       \tag{1}
$$
矩阵按各项平方和取范数，右边与根的位置无关。第二个等式指在只读 $D$ 的柱函数上有这一表示，未声称矩阵密度非负。取 $D_m=D\setminus Q_m$ 时，左边期望内的和随 $m$ 几乎必然趋零。真空律与独立先验等价。单取固定一轴的振幅时，两份[概率型单源](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md)在 $D$ 上也与相应独立先验等价。

特别可取[一条普通单臂几乎必然访问无穷次](scatter.md#结论)的 $D$。相反，若 $\sum_v q_vq_{v+e}=\infty$ 对某个单位格向 $e$ 成立，则几乎每份 $D$ 的真空直线律与独立先验互奇。故对 $q_v=(1+|v|)^{-s}$，$s=3/2$ 正好是**真空与独立先验**之比较的分界。未由此推出真空与单源之间也有相同的分界。

## 四次方可和

用格点同时表示相应的单位整数表，记 $c(n)=\langle z^n\rangle$，$[n]=\sum_v n_v$，$|n|=\sum_v|n_v|$，$q[n]=\prod_{v:n_v\ne0}q_v$。下文对表求和都只取有限支撑表。对任意固定 $d\ge1$、任意 $\|t\|_\infty\le2$ 的有限整数表 $t$，有
$$
         Z_t(q;d)=\sum_n d^{|n|}q[n]c(n+t)^4
                           \le \exp(C_{\beta,d} a^2).               \tag{2}
$$
与 $t$ 的支撑大小无关。只须对有限支撑 $q$ 证明。

把格点按奇偶分为两类。给定一类上的角度后，另一类各点条件独立，场强至多 $6\beta$。分别条件化并将两份上界相乘开方，得
$$
     0\le c(n+t)\le\prod_{v:n_v\ne0} b_{|n_v|},\qquad
     b_k=\max_{|j-k|\le2,\ j\ge0}
                 \min\{1,(3\beta)^j/j!\}^{1/2} .
$$
用的是[单点 Bessel 界](filter.md#分离标签的费用)，允许 $t$ 与 $n$ 重叠。在三份独立真空中置 $U_v=z_v^{(1)}z_v^{(2)}z_v^{(3)}$，则
$$
 \begin{aligned}
 Z_t(q;d)
 &\le \mathbb E\left[U^t\prod_v
         \left(1+2q_v\sum_{k\ge1}d^k b_k\operatorname{Re} U_v^k\right)\right]\\
 &\le \mathbb E\exp\left(2\sum_{k\ge1}d^k b_k\sum_v q_v\operatorname{Re} U_v^k\right).
 \end{aligned}
$$
第二步先把乘积换为指数，保留 $U^t$。逐项的系数及期望都非负，这一步即使括号有负值仍成立。再以 $|U^t|=1$ 去掉背景。由[整数倍的对数凹 (7)](interval.md#同一个整数表的所有倍数)，$c(kA)^3\le c(A)^3$。故按指数级数逐项比较，$\log\mathbb E\exp(h\sum_v q_v\operatorname{Re} U_v^k)$ 在 $h\ge0$ 时不超过 $k=1$ 的同一量。后者由[三份场 (1)](third.md#结论)、实虚部展开和对称性至多为 $C_\beta h^2 a^2$。因为 $\sum d^k b_k<\infty$，对各次指数用 Hölder 即得 (2)。以下允许任意固定次的 $1+|n|$ 因子，这些都可并入 $d^{|n|}$。

## 两种端点

对总荷一的表 $P$，记 $a_P=\lim_{|b|\to\infty}c(P-b)/G(b)$，固定平移下分母比趋一，见[一荷极限](../../../ising-to-o-n/work/xy-threshold/separation.md#结论)。由[中点比较 (3)](../../../ising-to-o-n/work/xy-threshold/dormant/midpoint.md#多对补边)取零条补边，
$$
 \begin{array}{ll}
       a_{x+2n}\le c(n)a_{x+n}    & ([n]=0),\\
       a_{-x+2n}\le c(n-x)a_n     & ([n]=1).
 \end{array}                                                         \tag{3}
$$
普通两流开迹换向还给
$$
        a_P\le\sum_{u:P_u>0} P_u c(P-u),\qquad
        c(m+u)\le\sum_{v:m_v<0}|m_v|G(u-v)c(m+v)
                               \quad([m]=-1).                       \tag{4}
$$
第一式见[差路 (5) 的证明](locate.md#任意耦合中的差路)，保留换向后另一份中的中性矩。第二式由同一换向在指定外腿 $u$ 处开始，若 $m_u<0$ 则直接取 $v=u$ 即可。

对非负有界表 $F$，记
$$
 \begin{aligned}
 S_0(F;d)&=\sum_{[n]=0} d^{|n|}q[n]c(n)^2
                  \sum_{u:n_u>0} F(u)c(n+x-u)^2,\\
 S_1(F;d)&=\sum_{[n]=1} d^{|n|}q[n]c(n-x)^2
                  \sum_{u:n_u>0} F(u)c(n-u)^2 .
 \end{aligned}
$$
由 (3)、(4) 和 Cauchy，
$$
 \sum_{[n]=0} q[n]a_{x+2n}^2+\sum_{[n]=1} q[n]a_{-x+2n}^2
             \le C\big(Z_0(q;4)+S_0(1;4)+S_1(1;4)\big).             \tag{5}
$$
第一类的 $Z_0$ 对应把 $x$ 当作另加的一枚正腿，即使 $n_x<0$ 仍可给上界。每个求和中的重数及正腿总数由 $4^{|n|}$ 支付。

以下只需证明对 $a\le1$，(5) 右边有统一上界，对 $a>1$ 则至多为 $C e^{C a^2}$。在 $S_i$ 中先取 $n_u\ge2$，将两个平方之积用两个四次方的均值支付。第一项用 (2) 和 $u$ 的选择数至多 $|n|$。第二项置 $m=n-u$，此时 $q[n]=q[m]$，$u$ 为 $m$ 的支撑点之一，背景变为 $x$ 或零。仍可用 (2)。所以这部分至多为 $C_d\|F\|_\infty e^{C_d a^2}$，以下常数也依赖 $\beta$。

## 消去一枚孤立的正腿

当 $n_u=1$，记 $m=n-u$，$w=q F$，则 $q[n]F(u)=q[m]w_u$。在 $S_i$ 中相应部分等于 $dR_i(w;d)$，其中
$$
 \begin{aligned}
 R_0(w;d)&=\sum_{[m]=-1} d^{|m|}q[m]c(m+x)^2
                             \sum_{u:m_u=0}w_u c(m+u)^2,\\
 R_1(w;d)&=\sum_{[m]=0} d^{|m|}q[m]c(m)^2
                             \sum_{u:m_u=0}w_u c(m+u-x)^2 .
 \end{aligned}
$$
令 $T_w(v)=\sum_u w_u G(u-v)^2$。再用一次 (4) 展开含 $u$ 的矩，平方时以 $(1+|m|)^2$ 支付选择数和重数，令 $n=-m$，得
$$
 \begin{aligned}
 R_0(w;d)&\le C S_1(T_w;4d),\\
 R_1(w;d)&\le C S_0(T_w;4d)+C T_w(x) Z_0(q;4d).
 \end{aligned}                                                       \tag{6}
$$
第二行含有直接连至 $x$ 的项。若 $u=x$，它本身已经足够支付该项。若 $w\in\ell^1$，则不再用 (6)，直接把平方之积换为两个四次方之和，对每个 $u$ 将 $m$ 的和放宽到全部表，(2) 给
$$
                  R_i(w;d)\le C_d\|w\|_1 e^{C_d a^2}.               \tag{7}
$$

由[严格幂 (1)](endpoint.md#结论)，$G^2\in\ell^{3/2}$。取 $w_1=q$，$w_{j+1}=qT_{w_j}$，Young 和 Hölder 依次给出
$$
 \begin{array}{c|cccc}
 j &1&2&3&4\\ \hline
 w_j &\ell^2& \ell^{3/2}&\ell^{6/5}&\ell^1\\
 T_{w_j}& \ell^6&\ell^3&\ell^2&
 \end{array}
$$
各列所用范数均至多为 $C a^j$，特别每次新出现的 $F=T_{w_j}$ 有界。故至多作三次 (6)，每次把 $n_u\ge2$ 的部分单列，最后可用 (7)。证明了 (5) 所需的上界，且对每个有限支撑截断一致。

## 回到密度

在 $W$ 的 Fourier 单项式 $W^n$ 上，真空系数为 $c(2n)\le c(n)^2$，矩阵的各项为 (5) 中系数及其反号表版本的固定线性组合。期望中只保留 $D$ 上的表正好给因子 $q[n]$。由 (2)、(5) 及所得上界，全部平方和的选点期望至多为 $C e^{C a^2}$。对 $a\le1$，只取 $n\ne0$ 时还可提出 $a$，因为 $q[n]\le a(q/a)[n]$，零表另计。$a=0$ 时结论直接成立。逐个有限支撑截断再用单调收敛、Parseval 和连续柱函数上的三角逼近，即得 (1)。几乎每份 $D$ 的非零表平方和有限，去掉递增的内部后只余趋零的尾和。真空与单轴概率型单源的等价性再按[振幅证明末段](dust.md#只截断第一份单臂)用有限窗条件等价和尾部总变差即可，真空直线的条件等价由 Gibbs 条件律直接给出。

最后若 $\sum q_v q_{v+e}=\infty$，将这批边分为两类不交边，至少一类和仍发散，独立性给出几乎必然有无穷多选中边。固定这样一份 $D$，在这些边上读 $\operatorname{Re}W_v\bar W_{v+e}$。真空均值为 $K(e)>0$，独立先验均值为零。真空的纯性保证任何一条已固定边与远处同型边之间的协方差一致趋零，见[极端性](../../../ising-to-o-n/work/continuity/order.md)。可依次取出子列，使第 $j$ 条与各前项的协方差绝对值均至多 $2^{-j}$。则最初 $2^l$ 条的均值方差为 $O(2^{-l})$，两份律都几乎必然收敛至各自的均值。因此两律互奇。
