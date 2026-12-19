# 平面平方根比较的无分支通路

## 结论

[单邻点定理](star.md)允许一条边从隐自旋 $x$ 通到记录自旋 $z$。这里把这条边换成任意有限长度的无分支通路，**中间自旋在求平方前已被积分**。这个先后顺序是接缝问题的一部分。

考虑有限上半图，$X$ 的各点互不相邻。每个 $x\in X$ 以强度 $0\le c\le1/4$ 的边接一个共同记录自旋 $m$，还以长度 $L\ge1$ 的通路接一个上侧记录自旋 $z$，通路中的耦合均在 $[0,1/2]$。这些是 $x$ 的全部邻接。通路内部点各有且仅有两条通路边。不同通路可共用 $m$ 或 $z$，长度与各边强度可不同。其余区域为任意有限零场铁磁 XY 图。

在[接缝记号](../seam.md)下，对任意记录对 $z,z'$ 有

$$
\frac{\int A_z(m) A_{z'}(m)\,dm}{\int A_0(m)^2\,dm}
\le\frac{\int B_z(m) B_{z'}(m)\,dm}{\int B_0(m)^2\,dm}.\tag{1}
$$

以下给出整条论证。长度一沿用[单邻点的 Bernstein 插入](star.md)，长度至少二时改用下面的 Poisson 积分。耦合为零由连续性得到。此结果还没有处理体内的分支和 $X$ 内部的相互作用。

## 积分通路

先看长度 $L\ge2$ 的一条通路，边强度 $K_j>0$。用归一化角测度并略去公共常数。积分掉通路内部后，$x$ 与 $z$ 的权重是 $T(x-z)$，Fourier 系数为

$$
\kappa_n=\prod_{j=1}^L\frac{I_n(K_j)}{I_0(K_j)},\qquad
a=\kappa_1,\quad b=\prod_j(K_j/2)\le 4^{-L},\quad u=ca.
$$

以下只讨论一条通路。角函数写成大写字母时，整数下标表示 Fourier 系数。令 $V(m)=\int e^{c\cos(x-m)} T(x)dx$，$P(m)=\int e^{2c\cos(x-m)} T(x)^2 dx$，$A=\sqrt P$。写 $D_n=(\kappa*\kappa)_n$，则 $V_n=I_n(c)\kappa_n$，$P_n=I_n(2c)D_n$。均用双边 Fourier 系数，下标 $-n,n$ 的系数相同。令 $B(m)=V(m)^2$。取常数 $C=3/2$ 和偶函数

$$
R=P-C B.
$$

### 非常数系数与斜率

对 $n\ge1$，$R_n\ge P_n/4$。事实上 $I_n(2c)=\sum_j I_j(c)I_{n-j}(c)$，每一项至多为和的一半。非中央项有另一个相等的项。中央项 $n=2k$ 时，$I_k(c)^2\le(1+1/k) I_{k-1}(c)I_{k+1}(c)$，由 $k!I_k(c)/(c/2)^k$ 对数凸即得。乘以对应的 $\kappa_j\kappa_{n-j}$ 再求和，得 $B_n\le P_n/2$。所有 $R_n$ 非常数项均非负，常数项 $R_0$ 无须非负。

把偶函数写成 $t=\cos m$ 的函数，撇号表示对 $t$ 求导。以下用到

$$
\max P\le1.36,\quad A'\ge1.49u,\quad |V'|\le1.05u,
\qquad
\frac18u^2\le R_2\le 0.445u^2,
\quad\sum_{n\ge3}\binom n2 R_n\le0.041u^2.\tag{2}
$$

下面核对数值常数。由 Bessel 级数，对于 $v\ge0$，

$$
I_n(v)\le \frac{(v/2)^n}{n!}\exp\!\left(\frac{v^2}{4(n+1)}\right),\qquad
I_{n+1}(v)\le\frac{v I_n(v)}{2(n+1)} .
$$

故 $a\le b\le1/16$，$\kappa_n\le a b^{n-1}/(n!)^L$ 对 $n\ge1$ 成立。由 $\max P\le I_0(2c)(1+2a/(1-b/4))^2$ 得第一界。

由 $nD_n=2\sum_j j\kappa_j\kappa_{n-j}$，舍去 $j\le0$ 的项，再用任一通路边的 Bessel 递推和其余边系数随阶数下降，得 $nD_n\le K_1 D_{n-1}$。因此

$$
\frac{P_n}{P_{n-1}}\le\frac{1}{8 n^2},\qquad
\frac{V_n}{V_{n-1}}\le\frac{1}{32 n^2}\quad(n\ge1).
$$

由 $|\frac{d}{dt}\cos(n\arccos t)|\le n^2$ 和 $P_1\ge 2u$，

$$
P'\ge2P_1(2-I_0(\sqrt{1/2}))\ge 3.48u,\qquad
|V'|\le2 V_1 I_0(\sqrt{1/8})\le1.05u .
$$

这里 $I_0(\sqrt{1/2})<1.13$ 可从级数首三项及余项公比 $1/72$ 直接得到。于是 $A'\ge3.48u/(2\sqrt{1.36})>1.49u$。

每个 $K_j$ 均有 $I_2(K_j)I_0(K_j)/I_1(K_j)^2\le e^{1/16}/2$，利用 $I_2(K_j)\le K_j I_1(K_j)/4$。故 $\kappa_2\le0.3a^2$。由 $\sum_{j\ge1}\kappa_{j+2}\kappa_j\le\kappa_2 b^2/(1-b^2)$，

$$
\frac12u^2\le P_2\le
\frac{c^2 e^{1/48}}2\left(a^2+\frac{2\kappa_2}{1-b^2}\right)
\le0.82u^2 .
$$

再用 $B_2\ge V_1^2\ge u^2/4$ 及 $R_2\ge P_2/4$ 即得 $R_2$ 的界。从 $P_n/P_{n-1}$ 的上界看，$\binom n2P_n$ 在 $n=3$ 时至多 $P_2/24$，之后相邻比至多 $1/64$，故余和至多 $0.05 P_2$。这完成 (2)。

## 适用于两个不同记录的上界

把两个记录的圆周中点移到零，写为 $\pm\alpha$，$|\alpha|\le\pi/2$，$q=\cos\alpha$。令

$$
B^{[\alpha]}(m)=V(m-\alpha)V(m+\alpha),\qquad
Q_\alpha(m)=C B^{[\alpha]}(m)+R_0+2\sum_{n\ge1}q^n R_n\cos(nm).
$$

这里第二项与和式合在一起是对 $R$ 的 Poisson 积分。当 $\alpha=0$ 时 $Q_0=P$。关键是

$$
A(m-\alpha)A(m+\alpha)\le Q_\alpha(m).\tag{3}
$$

先将 $q^n$ 换成 $\cos(n\alpha)$。所得上界与左端之差是

$$
\frac12\left[(A(m-\alpha)-A(m+\alpha))^2-
 C(V(m-\alpha)-V(m+\alpha))^2\right]
\ge 2(1-q^2)\,0.56u^2\sin^2m
$$

（由 (2) 和 $1.49^2-C\cdot1.05^2>0.56$）。把系数改回 $q^n$ 时，第一个谐波不变，第二个贡献增加 $2R_2(1-q^2)\cos 2m$。后续项变动的绝对值总和不超过 $2(1-q^2)\,0.041u^2$。这里使用 $|q^n-\cos n\alpha|\le\binom n2(1-q^2)$，由余弦递推和 $|\sin n\alpha|\le n|\sin\alpha|$ 归纳可得。最后 $0.56u^2\sin^2m+R_2\cos2m$ 的下界是 $\min(R_2,0.56u^2-R_2)\ge0.115u^2$，故 (3) 成立。

## 保留双角正性

以下证明 $P(\phi-\theta)Q_\alpha(\phi+\theta)$ 半正定，以便多条通路同时使用。记

$$
\widehat B^{[\alpha]}(n)=B_n\beta_n(q),\qquad
\widehat Q_\alpha(n)=P_n r_n,\qquad
r_n=(1-\lambda_n)q^n+\lambda_n\beta_n(q),\quad
\lambda_n=C B_n/P_n .
$$

### 角系数

每个 $\beta_n$ 在 $q\in[0,1]$ 是一个非负整数值随机变量的概率生成函数，次数与 $n$ 同奇偶。这里给出所需的证明。对每个 $I_n(v)$，用 Laurent 多项式 $(1+v z/(2N))^N(1+v z^{-1}/(2N))^N$ 的系数逼近。乘 $z^N$ 后只有实负根。逐系数乘积保持这一性质。事实上，若 $f,g$ 均为度 $d$、系数严格正、根严格负的多项式，其逐系数乘积在 $z$ 处的值是 $f(t)t^d g(z/t)$ 的 $t^d$ 系数。当 $\operatorname{Im} z>0$，后者视作 $t$ 的多项式，其根全在负实轴或严格下半平面。根的凸包不含零，由 Gauss–Lucas，$d$ 阶导数在零处非零。再用实系数和正性即得断言。

所以 $V$ 可由 $z^{-N}$ 乘一个正系数、仅实负根的多项式逼近。以 $e^{i\alpha}z,e^{-i\alpha}z$ 分别代入并相乘，每个根 $-r$ 对应 $z^2+2rqz+r^2$。逐阶系数因而为 $q$ 的非负系数多项式，次数与 Laurent 指标同奇偶。除以 $q=1$ 时的值，取极限即得概率生成函数。这里 Laurent 系数由对应的 Bessel 系数控制，故逼近在单位圆上一致。$q\uparrow1$ 的连续性排除极限概率质量逃逸。

对 $n\ge0$，在一处的导数为

$$
\beta_n'(1)=
\frac{\sum_{k\in\mathbb Z}(n-2k)^2 V_k V_{n-k}}{\sum_{k\in\mathbb Z} V_k V_{n-k}}
\le n+0.001.\tag{4}
$$

为证上界，$k!V_k$ 对 $k\ge0$ 对数凹。由 $I_{k-1}(x)-I_{k+1}(x)=2k I_k(x)/x$ 及前述级数界，令 $s_k=I_k(x)/I_{k-1}(x)$，有
$$
\frac{s_{k+1}}{s_k}\le\frac{k}{k+1}\left(1+\frac{x^2}{4k(k+1)}\right),\qquad k\ge1.
$$
至少两个 $x\le1/2$ 的此类因子已能抵消 $(k+1)/k$，其余因子小于一。故在 $0\le k\le n$，权重 $V_k V_{n-k}$ 相对二项式权重 $\binom nk$ 对称且更集中于中央。具体说，该比值随 $|2k-n|$ 递减，由一维负协方差可将 $(n-2k)^2$ 的期望上界取为二项式时的 $n$。剩余两端用 $w=cb/2\le1/128$ 及 $V_k/V_{k-1}\le w/k^3$，对 (4) 的贡献至多

$$
2\sum_{j\ge1}\frac{(n+2j)^2 w^{2j}}{(j!)^3(n+1)^{3j}}
\le8\sum_{j\ge1} j^2 w^{2j}<0.001.
$$

对 $n\ge1$，由 Jensen 得 $\beta_n(q)\ge q^{n+0.001}$，从而 $1-\beta_n(q)\le1.001(1-q^n)$。对 $n=0$ 用 $1-\beta_0(q)\le0.001(1-q)$。已有 $\lambda_n\le3/4$ 对 $n\ge1$ 成立。$\lambda_0\le3/2$ 来自 $B\le P$。对 $n\ge3$，用 $I_k(c)I_{n-k}(c)/I_n(2c)\le(3/8)e^{1/32}$ 得 $\lambda_n\le0.581$。这个比值在 $0\le k\le n$ 时由最大二项式系数和 Bessel 级数界得到，区间外由阶数递减得到。因此 $0\le r_n\le1$，还有

$$
\begin{aligned}
&r_0\ge1-0.002(1-q),\qquad 1-r_n\le1.001(1-q^n)\quad(n\ge1),\\
&r_0-r_n\ge k_n(1-q^n),\qquad
 k_1=0.998,\quad k_2=0.248,\quad k_n=0.41\ (n\ge3).
\end{aligned}\tag{5}
$$

这里 $\beta_1(q)\le q$ 来自奇次性。

### 径向系数

取非负整数 $i,j=i+2d$，$d\ge1$，$h=i+d$。则
$$
\frac{P_hP_d}{P_0\sqrt{P_i P_j}}\le
E_d:=1.01\sqrt{d+1}\,64^{-d}\frac{\binom{2d}d^{5/2}}{(d!)^3}.\tag{6}
$$
当 $d=1,i\ge1$ 时，还可将 $E_1$ 乘以 $\sqrt{3/4}$。

先由 Bessel 对数凸修正得 $I_h(2c)/\sqrt{I_i(2c)I_j(2c)}\le \sqrt{i!j!}/h!\le\sqrt{\binom{2d}d}$，且 $I_d(2c)/I_0(2c)\le c^d/d!$。第一界在 $d=1,i\ge1$ 时可用 $\sqrt{3/2}$ 替换 $\sqrt 2$。

为比较卷积项，对每个整数 $k$ 取 $r=\min(d,\max(0,k))$。将 $D_h$ 的第 $k$ 项与 $D_i,D_j$ 中指标 $k-r,k+r$ 的两项比较。由 $(k!)^L\kappa_k$ 在非负阶上对数凸，前者至多是后两者的几何均值乘

$$
\left[\binom{2r}r\binom{2d-2r}{d-r}\right]^{L/2}\le\binom{2d}d^{L/2}.
$$

具体地，对第一个因子，$r>0$ 时有 $k\ge r$，故阶乘比 $\sqrt{(k-r)!(k+r)!}/k!\le\sqrt{\binom{2r}r}$，否则阶数无变化。对第二个因子，若 $d-r>0$ 则 $h-k\ge d-r$。映射 $k\mapsto k-r$ 至多 $d+1$ 对一，$k\mapsto k+r$ 为单射。由 Cauchy 得 $D_h/\sqrt{D_iD_j}\le\sqrt{d+1}\binom{2d}d^{L/2}$。

另一方面 $\kappa_k\le b^k/(k!)^L$ 给出

$$
D_d\le1.01\frac{b^d}{(d!)^L}2^{d(L-2)}\binom{2d}d,\qquad D_0\ge1.
$$

中间段的二项式系数 $L$ 次幂和用最高的 $L-2$ 个因子各取 $2^d$，再对平方求和。两个外尾在提取 $b^d/(d!)^L$ 后至多 $2\sum_{j\ge1}b^{2j}/(j!)^{2L}<0.01$。将各项相乘取 $L=2$ 得 (6)，每增加一个 $L$ 的上界还乘以 $2^{-d}\sqrt{\binom{2d}d}/d!\le1$。

### 正定性

如[单邻点证明](star.md)将 Fourier 矩阵按指标奇偶、正负反射分块，取对角归一化。对 $q<1$，(5) 保证对角严格正。正指标 $1\le i<j=i+2d$ 的非对角项绝对值至多是 (6) 左侧乘下列两个因子之一，

$$
2/0.998,\qquad
\frac{1.001}{\sqrt{k_i k_j}}\frac{h}{\sqrt{ij}}.
$$

后一个界用 $|r_d-r_h|\le\max(1-r_d,1-r_h)$ 以及 $(1-q^h)/\sqrt{(1-q^i)(1-q^j)}\le h/\sqrt{ij}$。零指标行列至多乘 $\sqrt 2/0.998$。对于 $d=1$，用 $\sqrt{k_i k_j}\ge\sqrt{0.248\cdot0.41}$、$h/\sqrt{ij}\le2/\sqrt3$ 及 (6) 的改进项，得所有归一化项小于 $0.4$。对 $d\ge2$，统一取 $4.1(d+1) E_d$，其中 $E_2<0.0048$，$E_{d+1}/E_d<0.022$。每行非对角绝对和小于
$$
2\left(0.4+4.1\cdot3\cdot0.0048/(1-0.03)\right)<1.
$$
所以 $P(\phi-\theta)Q_\alpha(\phi+\theta)$ 的每个有限对称 Fourier 截断半正定。由绝对收敛和对 $q$ 的连续性，原核半正定。

## 归一化与逐条比较

对每条长通路用 (3)，短通路用[单点 Bernstein 上界](bernstein.md)。全对齐时都是等式。把每个已插入的因子逐条还原为 $B^{[\alpha]}$。固定一条长通路，在其余因子组成的背景中，记 $m$ 的边缘概率为 $\nu$，全对齐背景时为 $\nu_0$。与[单邻点证明](star.md)完全相同，其余因子在双角积分中提供半正定核，故对任意 $n$，

$$
|\nu(e^{inm})|\le \nu_0(\cos nm).
$$

假如两记录的中点不为零，在左侧读数中作平移即可，不影响绝对值。因 $R_n\ge0$ 对 $n\ge1$ 成立，$R_0$ 可原样抵消，故 $\nu(Q_\alpha-C B^{[\alpha]})\le\nu_0(R)$。又因 $|\widehat B^{[\alpha]}(n)|\le B_n$，有 $\nu(B^{[\alpha]})\le\nu_0(B)$。注意残差的符号，

$$
\nu_0(R)=\nu_0(P)-C\nu_0(B)\le1.36-1.5<0,
$$

其中 $\nu_0(B)\ge B_0\ge1$，因为背景所有未平移因子的 Fourier 系数非负，积分其余变量后仍非负。于是

$$
\frac{\nu(Q_\alpha)}{\nu(B^{[\alpha]})}
\le C+\frac{\nu_0(R)}{\nu(B^{[\alpha]})}
\le C+\frac{\nu_0(R)}{\nu_0(B)}
=\frac{\nu_0(P)}{\nu_0(B)}.
$$

短通路的还原仍由 Bernstein 的减弱耦合比较完成。所有还原步骤相乘即证 (1)。
