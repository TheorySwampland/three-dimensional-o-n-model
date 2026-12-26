# 对数能量的耦合宽度

**条件定理，研究推导待复核。** 在三维零场自由 XY 的 $\beta_\chi$ 上取 [W](../normalization.md)。沿用[各阶物理曲率](amplification.md)的 $H=P_u,\ Q=P_{y^2},\ L=i[Q,H],\ V,\ \mathcal R_m,\ r_m$ 及 $d=\Delta-1/2>0$。本页把高次曲率的指数负增长还原成一个不带高次幂的谱量，给出可在 $0<r_1<d$ 时使用的判据。

## 读数与结论

在非真空空间上取 $v_0,w_0\in V$，$p$ 有正紧支撑。用光滑紧支函数 $F,G$ 截能，$F$ 支在 $[a,b]$，$G$ 在非负轴上支在 $[0,c]$，$0<c<a$。置
$$
 D=\sup\{\log(a/c):\ L(F(H)v_0,G(H)w_0)\ne0\}\ \in[0,\infty],
$$
空集取零。精确的频率间隔只要求比值 $a/c$，低段允许触及零。

设一阶比值有两侧有限界 $h\le\mathcal R_1/H\le k$，只在[原物理测试](amplification.md)上要求。由[开形状上的等价条件](../weakform/return.md)，可用一片开形状上的两侧角向界取得这两常数。则有
$$
 \boxed{\qquad
 \lim_{m\to\infty}\frac1m\log(1+(-r_m)_+)=D/2 .
 \qquad}                                                           \tag{1}
$$
当 $D<\infty$ 时，每一正整数 $m$ 都有
$$
 \boxed{\qquad
       r_m\ge \frac{m(h+k)}2-\frac{k-h}2
                        \frac{\sinh(mD/2)}{\sinh(D/2)} .
 \qquad}                                                           \tag{2}
$$
$D=0$ 时商取 $m$。只要有一个 $m$ 使右侧至少为 $d$，由[单阶判据](power.md#结论)及[横向分离](amplification.md#在任一开盒读取)得到全阶磁共形。例如 $h=d/2$ 时只需 $(k-h)(\cosh D-1)\le d/2$，取 $m=3$。给定任意小的 $h>0$ 和有限 $k$，先取 $m>d/h$，即有一段正的容许宽度。

在 (1) 中，左侧下极限至少为 $D/2$ 的方向无需一阶界。故 $D=\infty$ 的情形也无需一阶界。$D=0$ 时只用一阶的单侧严格正下界就足够得共形，可直接从[无互离耦合到奇次幂](amplification.md#同时作真实时间平移)看出。尚未从 W 取得所需宽度或一阶界。

## 从互离的矩阵元得到下界

写 $c_m=(-r_m)_+$。若有一对截能测试 $v,w$ 在上述两窗上 $L(v,w)\ne0$，固定 $c<c'<a'<a$。当 $c_m<\infty$ 时，用[非负形式与两份能量窗](amplification.md#分离两段能量)的估计于 $H^{-m}v,w$，得到
$$
   |L(v,w)|\le C (1+c_m)(m+1)^4(c'/a')^{m/2}
                   +C(m+1)^8(c'/a')^m .
$$
这里第二项是 $|L(H^{-m}v,H^m w)|$ 的上界，第一项是非负形式的 Cauchy 界，常数不依赖 $m$。于是下极限至少为 $\tfrac12\log(a'/c')$，允许 $c_m=\infty$ 的项。将两端靠拢相应窗口，再取上确界。

## 归一的一阶曲率

以下设 $D<\infty$ 且一阶有两侧界。对 $u,Hu,v,Hv\in V$ 有正紧 $p$ 支撑的向量，令
$$
       T(u,v)=-\tfrac i2\{L(Hu,v)-L(u,Hv)\}.
$$
由[余弦平滑及半径截断](power.md#半径传播与低次幂)，两个一阶界都延拓到这些测试。故有唯一有界自伴算子 $A$，$h\le A\le k$，使
$$
                    T(u,v)=\langle\sqrt H u,A\sqrt H v\rangle .
$$
确实 $H$ 在这里没有零特征值。$\sqrt H F(H)u$ 对 $F$ 光滑支在正能紧段、$u\in V$ 有正紧 $p$ 支撑时张成稠密空间，由 $V$ 稠密和谱截断即得。上述测试满足所需的域条件，因为 $F(H)$ 及 $HF(H)$ 的余弦核有可积的一阶矩。$T$ 的上下界经极化给出所需的算子表示。

置 $X=\log H$。若两个有界区间 $I,J$ 的距离大于 $D$，则
$$
              \mathbf1_I(X) A\mathbf1_J(X)=0.                      \tag{3}
$$
先将两区间略放宽，距离仍大于 $D$。在两份光滑截能向量上，$T$ 的两项分别由 $D$ 的定义为零，因乘 $H$ 保持所用窗口。对原区间的谱向量，用在该区间为一且支在放宽处的光滑截断乘 $H^{-1/2}$，再由 $V$ 的稠密性逼近即可。这一步不要求不连续谱截断保存 $V$。

对[物理测试](amplification.md)的任意阶 $m$，$H^j v\in V$ 对 $0\le j\le m$ 成立，因其 $Q$ 支撑不扩大。望远镜求和给
$$
 \begin{aligned}
       \mathcal R_m(v)
        &=\sum_{j=0}^{m-1} T(H^j v,H^{m-1-j}v)\\
        &=\sum_{j=0}^{m-1}
           \langle H^{j+1/2}v,A H^{m-j-1/2}v\rangle .
 \end{aligned}                                                      \tag{4}
$$
最右侧只需能量矩。对它先以 $\mathbf1_{[-N,N]}(X)$ 截两槽，最后让 $N\to\infty$，按范数收敛即可。故只须在固定截段证明以下算子界，常数要与截段无关。

## 实权配对

在所取截段上压缩 $A,X$，置 $A_0=A-(h+k)/2$。对 $s\in\mathbb R$ 有
$$
  \left\|\tfrac12(e^{sX} A_0 e^{-sX}+e^{-sX} A_0 e^{sX})\right\|
                      \le \tfrac{k-h}2 \cosh(sD).                   \tag{5}
$$
证明直接用实 Fourier 级数。把 $X$ 以间隔 $\epsilon$ 的网格取最近值，得有限谱算子 $X_\epsilon$。由 (3)，$A_0$ 的非零块只在这两份网格值之差不超过 $l=D+2\epsilon$ 处。对 $s\ne0$，$|\xi|\le l$，有
$$
       \cosh(s\xi)=\sum_{n\in\mathbb Z} a_n e^{i n\pi\xi/l},
   \qquad
       a_n=\frac{(-1)^n s l\sinh(s l)}{s^2 l^2+n^2\pi^2}.
$$
系数由直接积分得到，绝对收敛，在 $\xi=l$ 取值得 $\sum_n|a_n|=\cosh(sl)$。故 (5) 左边在 $X_\epsilon$ 上是
$$
        \left\|\sum_n a_n e^{i n\pi X_\epsilon/l}
                         A_0 e^{-i n\pi X_\epsilon/l}\right\|
                          \le\|A_0\|\cosh(sl).
$$
在固定截段上 $X_\epsilon\to X$ 为范数极限，故 (5) 成立，$s=0$ 直接成立。

在 (4) 中两边提出 $H^{m/2}$ 后，中间的指数分别为 $s_j=j-(m-1)/2$ 与 $-s_j$。成对用 (5)，且
$$
             \sum_{j=0}^{m-1}\cosh(s_jD)
                    =\frac{\sinh(mD/2)}{\sinh(D/2)} .
$$
加回常数部分得到 (2)，继而上极限不超过 $D/2$，证明 (1)。
