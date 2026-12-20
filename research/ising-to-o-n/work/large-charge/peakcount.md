# 荷二壳的计数与磁二点的无条件衰减率

在三维临界最近邻零场铁磁 XY 的自由态，令 $\beta=\beta_\chi$，$z_x=e^{i\theta_x}$，$G(x)=\langle z_x\bar z_0\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$，$g(r)=G(re_1)$，$k(r)=K(re_1)$。$X_R,Y_R$ 分别为两函数在 $[-R,R]^3\cap\mathbb Z^3$ 内的和。用[单尺度定理](localcost.md)的记号
$$
 S_j=2(1-\cos(2^{-j})) F(2^{-j})\asymp 2^{-2j}X_{2^j},\quad
 w_j=2^{3j}k(2^j),\quad y_j=Y_{2^j},\quad D_N=\log_2(S_0/S_N).
$$
$F$ 固定为可和高温侧的轴谱极限，$S_j>0$ 不增。所有格点估计先取自由热力学极限。令 $\log^* t$ 为对 $t\ge1$ 反复取以二为底的对数，直至结果不超过一的最少次数。

**结论。** 无需任何尺度正则假设，有模型常数 $c,C>0$ 使
$$
 \boxed{\qquad
 X_R\le C R^2 \exp(-c\log^* R),\qquad
 G(x)\le\frac{C}{|x|_\infty}\exp(-c\log^*|x|_\infty)\quad(x\ne0).
 \qquad}                                                            \tag{1}
$$
这个速率很慢。更有用的是下列只需代入两点数据的估计。定义
$$
 V_{j,N}=\max_{0\le i\le N}
     2^{-(j-i)_+/16-(i-j)_+/8}\,w_i .
$$
则
$$
 \boxed{\qquad
 \sum_{j=0}^N w_j/V_{j,N}\le C(1+D_N).
 \qquad}                                                            \tag{2}
$$
例如若 $w_i$ 与某个正常数上下可比，或者两相邻壳的比值趋于一，则 $V_{j,N}\le C' w_j$，即得 $X_R\le C''R^{2-\eta}$，$\eta>0$。本页还将证明，如果只有 $y_{j+1}/y_j\to1$，仍有 $X_R\le C R^2/(\log(2R))^c$。这些条件性结论也不要求磁二点有指数。

## 计数

固定 $N$。称 $i\in[0,N]$ 为峰，若
$$
 w_l\le 2^{(i-l)_+/8+(l-i)_+/4} w_i\qquad(0\le l\le N).
$$
每个 $j$ 都可指派给一个峰 $i$，方法是最大化 $2^{-(j-i)_+/8-(i-j)_+/4}w_i$。由正部的次可加性，任何最大点都是峰。且
$$
 w_j\le 2^{-(j-i)_+/8-(i-j)_+/4}w_i,\qquad
 w_j/V_{j,N}\le 2^{-|i-j|/16}.
$$
故 (2) 左边至多为常数乘峰的个数。

称 $i$ 为普通二点的例外，若存在 $0\le l<i$ 使 $D_i-D_l> i-l$。例外数至多 $D_N$。事实上把 $D_i-i$ 的每次下降到新低点的步子标出（持平也可标）。每步至多向下降一，从零到最小值至少需要 $N-D_N$ 个这样的步子，且它们都不是例外。非例外 $i$ 满足
$$
 X_r/X_{2^i}\le C r/2^i\qquad(1\le r\le2^i),
$$
由二进比较及单调性得到。

对非例外峰，取[单尺度定理 (1)、(8)–(9)](localcost.md#纯二点推论)的 $\rho=1,\sigma=1/8$。其向外条件由
$\sum_{l=i}^N2^{-(l-i)/2}w_l\le w_i\sum_{r\ge0}2^{-r/4}$ 保证。故除去两端固定数目的指标，每个非例外峰都要有 $D_{i+1}-D_i\ge c_0>0$。这证明
$$
 \#\{\text{峰}\}\le C(1+D_N)
$$
及 (2)。同一步还给出固定 $\eta>0$ 使 $S_{i+1}\le(1-\eta)S_i$ 的指标数，加上普通二点例外数及常数，控制全部峰数。

## 使很远的峰不能单独遮住整段区间

另有对每个固定 $\xi>0$ 的上界
$$
 w_i\le C y_i,\qquad y_i\le C_\xi 2^{\xi i+C_\xi D_{i+1}} .         \tag{3}
$$
第一式由 $K(x)\ge k(|x|_1)$。考察 $y_j 2^{-\xi j}$ 的新高点。在此处由单调性，对所有 $1\le r\le 2^j$ 有 $Y_r/y_j\le 2^\xi (r/2^j)^\xi$。由[荷二增长的有限尺度结论 (3)](chargecriterion.md)，充分大的新高点均有常值磁窗四阶亏损 $d_{2^j}\ge c_\xi$。因而必有 $D_{j+1}-D_j\ge c'_\xi$。否则沿反例列 $S_{j+1}/S_j\to1$，[单步平坦的高斯自由场结论](exponent.md)使该亏损趋零。具体可用非负光滑窗覆盖整个盒，复 Wick 四点亏损逐项非负，且两个窗的方差可比，故光滑窗亏损趋零就足够。最后 $y_j/y_{j-1}\le C$ 由位置比较和分壳给出，每次新高最多增大固定倍数，得到 (3)。临界性通过上述输入、滑动红外界与自由态可和侧逼近进入证明。

## 两条独立开迹给下界

对所有 $1\le n\le N$，置 $D=1+D_{N+1}$。下证
$$
 n\le C 2^{C D} y_n .                                                \tag{4}
$$
当 $n\le C_* D$ 时显然，以下取 $C_*$ 充分大。对 $1\le r\le 2^{n/2}$，
$$
 c\,2^{-C D}/r\le g(r)\le C/r .
$$
上界为红外界。下界取 $l=\lceil C' 2^{D} r\rceil\le 2^N$，由单调性与轴谱比较，$X_l\ge c2^{-D} l^2\ge 2 X_r$，故 $g(r)\ge c2^{-D}/l$。对 $r$ 的固定倍数也成立，只需增大 $C_*$。

令 $m=\lfloor n/4\rfloor,\ L=2^m$。按[两条开迹 (1)](twotrail.md)，
$$
 \log\frac{2g(L)^2}{k(L)}
 \le C\sum_x\left(\frac{H_{0,Le_1}(x)}{g(L)}\right)^2,\quad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle .
$$
右边至多为 $C2^{C D} y_n$，这里详述[相遇壳求和](shellcost.md#跨尺度求和)中的常数。记 $B_i=2^{3i}k(\lfloor 2^i/4\rfloor)$，则 $\sum_{i=0}^n B_i\le C y_n$。若两端到 $x$ 的距离都在 $[2^i,4\cdot2^i]$，则[径向反射 (2)](radialcharge.md)给 $H_{uv}(x)\le C2^{-5i/2}\sqrt{B_i}$。对离两端较近距离在 $[2^i,2^{i+1})$、$i<m$ 的点，从近端经 $x+2^h e_1$，$i\le h\le m$，连到远端。由[背景矩阵三角不等式](weightaxis.md#格点输入)，沿链对 $(H_{uv}(x)/(G(u-x)G(v-x)))^{1/2}$ 求和。每步至多为 $C 2^{CD} 2^{-h/4}B_h^{1/4}$，最后一步若远端距离小于 $L$ 用 $h=m-1$。因远端距离至少 $L/2$，得
$$
 \left(2^{3i/2}\frac{H_{0,Le_1}(x)}{g(L)}\right)^{1/2}
 \le C2^{CD}\sum_{h=i}^m 2^{-(h-i)/4} B_h^{1/4}.
$$
取四次方并按壳计点，几何核的 $\ell^4$ 卷积界给所需上界。两端本身各贡献一。较近距离在 $[2^i,2^{i+1})$、$m\le i\le n$ 时直接用径向反射，每壳贡献至多 $C2^{CD}B_i$。再外用 $H_{uv}(x)\le G(u-x)G(v-x)$，尾部至多 $C2^{CD}L^2 2^{-n}$。

另一方面 $k(L)=L^{-3}w_m\le C L^{-3} y_n$，故左边至少为 $m\log 2-C D-\log(C y_n)$。取 $C_*$ 足够大，用 $\log y_n\le y_n$ 得 (4)。

## 峰之间的间距

记峰为 $p_1<\cdots<p_M$，添 $p_0=0,p_{M+1}=N+1$（允许首项重复）。对相邻的 $p_a,p_{a+1}$ 取 $n=\lfloor p_{a+1}/2\rfloor$。若 $n\le p_a$ 或 $n\le C_* D$，则 $p_{a+1}\le 2p_a+2C_* D+1$。其余情形中，$j\le n$ 只能被指派给 $i\le p_a$ 或 $i\ge 2n$ 的峰。前一类对 $\sum_{j\le n} w_j$ 的总贡献至多 $C\sum_{i\le p_a} w_i\le C2^{p_a}$，最后用 $k(l)\le g(l)^2\le C/l^2$。后一类由指派的衰减及 (3) 取 $\xi=1/16$，至多
$$
 C\sum_{i\ge 2n}^{N} 2^{-(i-n)/4}2^{i/16+C D}
 \le C2^{-n/8+C D}.
$$
由 $y_n\asymp1+\sum_{j\le n}w_j$ 和 (4) 得
$$
 p_{a+1}\le 2^{C(p_a+D)} .
$$
可增大常数使之涵盖前面两个简单情形。于是 $\log^*(p_{a+1}+D)\le \log^*(p_a+D)+C'$，因为固定倍数和一次取指数至多增加固定次迭代对数。由 $M\le C D$ 得 $\log^*(N+1)\le C D$。再由 $D_{N+1}\le D_N+C$（$X_{2^{N+1}}\ge X_{2^N}$），得到 $S_N\le C\exp(-c\log^* N)$。在相邻二进半径间用单调性及 $G(x)\le C X_{|x|_\infty}/|x|_\infty^3$，即得 (1)。

## 荷二和慢变化时

设 $y_{j+1}/y_j\to1$。有 $y_i/y_j\le C2^{|i-j|/32}$。按峰指派的两侧指数衰减，每个峰 $i$ 对 $\sum_{j\le N} w_j/y_j$ 的贡献至多 $C w_i/y_i\le C$。而
$$
 \log y_N\le C+C\sum_{j\le N}w_j/y_j .
$$
确实，令 $t_j=1+\sum_{i\le j}w_i\asymp y_j$，由 $w_j\le8 w_{j-1}$ 得 $t_j/t_{j-1}$ 有界，故 $\log(t_j/t_{j-1})\le C w_j/t_j$。因此 $\log y_N\le C(1+D_N)$。由 (4) 取 $n=N$，有 $\log(2+N)\le C(1+D_N)$，即
$$
 X_R\le C R^2(\log(2R))^{-c},\qquad
 G(x)\le C |x|_\infty^{-1}(\log(2|x|_\infty))^{-c}.
$$

这些速率均未排除方差定标后的广义高斯场。无条件估计中的主要损失在 (4)，因为起点附近的相遇代价计入了全部较小尺度。若能只计相邻两峰之间的相遇，才有希望把峰间距的大幅增长排除。
