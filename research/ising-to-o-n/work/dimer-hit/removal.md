# 增删一个顶点的平方根估计与多出口切面

考虑任意有限图零场铁磁单位球面模型，$2\le N<\infty$。写 $g_{ab}=\mathbb E(s_a\cdot s_b)$，自由诱导子图上用上标注明顶点集，$G=g/N$ 为单分量二点。所有常数都与未明示的图大小、度数及边强无关。

## 单点增删

从图 $S$ 出发增加一个顶点 $v$，向 $i\in S$ 的边强为 $h_i\ge0$。记
$$
 A_i=\sum_{j\in S}G^S_{ij}h_j .
$$
则任意 $a,i\in S$ 都有
$$
 \boxed{\quad
 \left|\sqrt{g_{ai}}-\sqrt{g^S_{ai}}\right|
 \le C_N\sqrt{A_a A_i},\qquad
 g_{ai}\le C_N(g^S_{ai}+A_a A_i).
 \quad}                                                               \tag{1}
$$
这里不使用加边使两点单调的假设。对比[单点割](pin.md#秩一割的自由子图比较)，它给 $g_{av}\le A_a$，(1) 则控制原图内的读数。即使新点向原图每个点都连边，(1) 的常数也不变。

**角度微分。** 先在一个内部图上考虑两个固定端点 $u,v$，方向分别为 $e,f$，边强向量为 $h^u,\lambda h^v$，$0<\lambda\le1$。两端间也允许直接耦合。令 $c=e\cdot f$，记归一化角核为 $k(c)$。按[条件均值的系数](cubic/angle.md#条件均值的系数)，内点 $i$ 的条件均值写成
$$
 m_i=x_i(c)e+y_i(c)f .
$$
撇号表示对 $c$ 求导，点号表示 $\lambda\partial_\lambda$。下式在 $c=0$ 计算，$T=(\log k)'(0)$，
$$
 |\dot x_i|^2\le 2y_i(-x_i')\le 2 T x_i y_i .
 \tag{2}
$$
确实，对第二组作用量的场单位方向施加平面向量增量 $w$，即在场强度向量 $\lambda h^v$ 后将 $f$ 换成 $f+w$。平面均值的导数矩阵为
$$
 D_i=\sum_j\lambda h_j^v\,\operatorname{Cov}(s_i^{\rm pl},s_j^{\rm pl}),
$$
其中 $\rm pl$ 指 $e,f$ 平面。该矩阵的算子范数至多 $y_i$。对 $N\ge4$ 用[余维二比较](../ising-ii/lorentz.md#共同余维二时的全矩阵上界)，$N=2,3$ 用[斜场比较](../ising-ii/semicircle.md#圆周和三分量的另一种微分证明)，同[有效角核](cubic/angle.md#两个方向的均值)式 (3) 的证明。第一行在 $e,f$ 基下为 $(y_i+x_i',\dot x_i)$，因为 $e$ 向是 $f$ 的单位切向，$f$ 向则就是强度导数。第一行的平方和至多 $y_i^2$。再用 $k x_i$ 的非负幂系数得 $-x_i'\le T x_i$，故有 (2)。因此
$$
 \left|\partial_{\log\lambda}\sqrt{x_i(0)}\right|
       \le\sqrt{T y_i(0)/2}.                                          \tag{3}
$$
积分时可先将根号内加上正小量，消去零点问题。

**从微分到增删。** 可设 $a\ne i$，且 $A_a\le A_i$。若 $A_a$ 大于固定小量 $\epsilon_N$，结论由 $0\le g\le1$ 得到。否则在上述两端图中取 $u=a$，内部图为 $S\setminus\{a\}$，$v$ 的全部入射边，包括可能的 $av$，都乘 $\lambda$。记此时两个端点也参与积分的相关为 $g^\lambda$。由[单点割](pin.md#秩一割的自由子图比较)，
$$
 \tau_\lambda=g^\lambda_{av}\le\lambda A_a,\qquad
 g^\lambda_{iv}\le\lambda A_i .
$$
所以只要 $\epsilon_N$ 充分小，[有效角核](cubic/angle.md#条件均值的系数)的 (7)–(9) 给 $T\le2N\lambda A_a$，$y_i(0)\le2\lambda A_i$。在 $\lambda=0$ 处 $x_i(0)$ 恰为 $g^S_{ai}$，由 (3) 积分可得
$$
 \big|\sqrt{x_i(0)}-\sqrt{g^S_{ai}}\big|\le C_N\sqrt{A_a A_i}
$$
左侧的 $x_i(0)$ 在 $\lambda=1$ 读取。

最后恢复对两个端点的积分。记 $x=x_i(0),y=y_i(0),\tau=g_{av}$。同一角核估计给
$$
 |g_{ai}-x|\le C_N\tau (x+y).
$$
事实上 $x_i(c)=x+O_N(\tau x)$、$y_i(c)=y+O_N(\tau y)$ 一致成立，在条件均值与 $e$ 的内积中对 $c$ 积分即得。因 $x\le1$，$y\le2A_i$，右侧至多为 $C_N(\sqrt{A_a A_i}\sqrt x+A_a A_i)$。若 $\sqrt x\le\sqrt{A_a A_i}$ 则直接开方，否则除以 $\sqrt{g_{ai}}+\sqrt x$ 即得
$|\sqrt{g_{ai}}-\sqrt x|\le C_N\sqrt{A_a A_i}$。三角不等式证明 (1)。

## 任意有限界面的自由子图比较

若顶点 $v$ 的全部入射边强之和至多 $D$，则还有
$$
 A_a\le e^D g_{av},\qquad
 g^S_{ai}\le e^D g_{ai}.
 \tag{4}
$$
因为关于全部新边的未归一化分子幂级数系数非负，第一个只留一次项，第二个只留常数项。分母至多 $e^D$。这些式子及 (1) 给出
$$
 g_{ai}\le C_{N,D}(g^{\setminus v}_{ai}+g_{av}g_{iv}).
 \tag{5}
$$

现取任意内部顶点集 $S$，令 $B$ 为与 $S$ 有正边的外部顶点集。设 $|B|\le m$，$B$ 中每点的全部入射边强之和至多 $D$。则
$$
 \boxed{\qquad
 g_{ab}\le C_{N,D,m}
   \sum_{i\in S,\ j\notin S} G^S_{ai} J_{ij} g_{jb},
 \qquad a\in S,\quad b\notin S .
 \qquad}                                                               \tag{6}
$$
对任意 $b$，包括 $b\in S$，证明较强的
$$
 g_{ab}\le C_{N,D,m}
   \left(\mathbf1_{b\in S}g^S_{ab}+\sum_{u\in B}A^u_a g_{ub}\right),
 \qquad A^u_a=\sum_{i\in S}G^S_{ai}J_{iu}.
 \tag{7}
$$
首项在 $b\notin S$ 时约定为零。$B$ 为空时结论显然。取 $v\in B$，写 $H=V\setminus\{v\}$，在该删点图上用归纳假设。先令
$$
 L_a=\sum_{k\in H} G^H_{ak}J_{kv}.
$$
由 (7) 的归纳假设及 (4)，
$$
 L_a\le C_{N,D,m-1}\left(A^v_a+
  \sum_{u\in B\setminus\{v\}} A^u_a\sum_{k\in H} G^H_{uk}J_{kv}\right)
 \le C_{N,D,m-1}\left(A^v_a+
  e^D\sum_{u\in B\setminus\{v\}} A^u_a g_{uv}\right).
$$
若 $b=v$，单点割给 $g_{av}\le L_a$，即得 (7)。若 $b\in H$，则 (1) 和 (4) 给
$$
 g_{ab}\le C_N(g^H_{ab}+e^D L_a g_{vb}).
$$
首项再用 (7) 的归纳假设及 $g^H_{ub}\le e^Dg_{ub}$。次项代入 $L_a$ 的界，剩下的乘积用[传递不等式](pin.md) $g_{uv}g_{vb}\le g_{ub}$。由此完成 (7)，特别有 (6)。常数可取 $(C_N e^{2D})^m$，本式尚不适合直接控制边界面积趋于无穷的立方体。

## 两个外部端点的度数改进

若界面恰有两个外部端点 $u,v$，则可以去掉对它们的外侧度数的依赖。记
$$
 A=\sum_{i\in S}G^S_{ai} J_{iu},\qquad B_*=\sum_{i\in S}G^S_{ai}J_{iv},
 \qquad \tau=g_{uv}.
$$
对 $a\in S,\ b\notin S$ 有
$$
 \boxed{
 g_{ab}\le C_N[1+\log^2(1/\tau)](A g_{ub}+B_* g_{vb}).
 }
 \tag{8}
$$
若两列向内的耦合和分别至多 $D$，则可以把对数括号换成仅依赖 $N,D$ 的常数，即使两个端点的外侧度数都无界。$\tau=0$ 时，两个端点之间没有正边路径，直接用[秩一割](pin.md#秩一割的自由子图比较)，系数取一。

给定两个端点的自旋 $e,f$，写 $c=e\cdot f$。两侧此时条件独立，记 $a,b$ 的条件均值分别为 $x(c)e+y(c)f$、$p(c)e+q(c)f$，所有系数非负。若 $b$ 等于某个端点，就用常数系数。在 $c=0$ 时取正向坐标 $(e+f)/\sqrt2$，以零为起点，将[半圆逐点估计](../ising-ii/semicircle.md#两个不同背景的点态比较)式 (5) 用于场 $H_j=J_{ju}e+J_{jv}f$。正向坐标为 $(J_{ju}+J_{jv})/\sqrt2$，零场的点用极限。于是
$$
 x(0)^2+y(0)^2\le(x(0)+y(0))(A+B_*),\qquad x(0)+y(0)\le2(A+B_*).
 \tag{9}
$$
若 $\tau$ 不小，可用角核的非负级数把积分限制到 $c\ge0$。具体记全图归一化角核为 $k$。给定端点后两侧的未归一化均值系数幂级数非负，所以 $kxp,kxq,kyp,kyq$ 的幂级数也各自非负，直接边的指数可并入任一侧。因而 $g_{ab}$ 的积分至多为正半轴积分的两倍。在该半轴有 $x(c)\le x(0)$、$y(c)\le y(0)$，且
$$
 \int (p+q)\, k\,d\nu_N\le g_{ub}+g_{vb},
$$
因为 $kp,kq$ 的幂级数非负，$\int ckp,\int ckq\ge0$。故
$g_{ab}\le C(A+B_*)(g_{ub}+g_{vb})$。当 $\tau\ge\epsilon_N$，由传递不等式 $g_{ub}\ge\tau g_{vb}$ 及其对称版即得所需。

以下令 $\tau<\epsilon_N$。在内部图及两端的子图上去掉 $uv$ 直接边，并把 $v$ 向内的耦合乘 $\lambda$，记端到端二点为 $\tau_\lambda$。有
$$
 \tau_1\le \tau,\qquad \tau_\lambda\le \tau/\lambda .
$$
第一式因为外部图及直接边给角核乘了一个非减因子，见[两端角核](cubic/angle.md)。第二式钉住 $v$，按[单点割](pin.md#秩一割的自由子图比较)的实场记号，$\tau_\lambda=m_u(\lambda)$，由 $|m'_u|\le m_u/\lambda$ 知 $\lambda m_u(\lambda)$ 不减。这里没有要求 $m_u$ 本身不减。

以 $x_\lambda,y_\lambda$ 记该内部图的 $a$ 点在 $c=0$ 的系数。取 $\lambda_0=\tau/\epsilon_N$。对 $\lambda_0\le\lambda\le1$ 有 $T_\lambda\le 2N\tau_\lambda$。又
$$
 y_\lambda\le 2(A+\lambda B_*)
$$
由 (9) 即得。代入 (3) 并从 $\lambda_0$ 积分，利用 $\sqrt{u+v}\le\sqrt u+\sqrt v$，
$$
 \sqrt{x_1}\le C_N\sqrt{A+\lambda_0 B_*}
 +C_N\int_{\lambda_0}^1
 \left(\sqrt{\tau A/\lambda}+\sqrt{\tau B_*}\right)\frac{d\lambda}{\lambda}
 \le C_N\left(\sqrt A+\sqrt{\tau B_*}\log(e/\tau)\right).
$$
交换端点得到 $y_1\le C_N(B_*+\tau A\log^2(e/\tau))$。若 $v$ 向内的耦合和至多 $D$，则 $\tau_\lambda\le e^D\lambda\tau$。确实分子的边展开至少一次且非负，分母从 $\lambda$ 到一的比值至多 $e^D$。上式积分中把 $\tau/\lambda$ 换成 $e^D\lambda\tau$，得到 $\sqrt{x_1}\le C_{N,D}(\sqrt A+\sqrt{\tau B_*})$。另一侧同理。

最后，全图角核满足小 $\tau$ 条件，故 $x(c)=x_1+O_N(\tau x_1)$、$y(c)=y_1+O_N(\tau y_1)$，见[角核系数](cubic/angle.md#条件均值的系数)。利用条件独立并把 $b$ 的均值代入，
$$
 g_{ab}\le x_1 g_{ub}+y_1 g_{vb}
     +C_N\tau(x_1+y_1)(g_{ub}+g_{vb}).
$$
用 (9) 及 $\tau g_{ub}\le g_{vb}$、$\tau g_{vb}\le g_{ub}$ 归并即得 (8) 和有向内度数界的版本。证明的积分损失来自只知道 $\lambda\tau_\lambda$ 不减；若能在任意入射强度下将沿线的 $\tau_\lambda$ 一致控制在 $C_N\tau$ 以内，也可去掉对数。

## 以实际磁化读数计量增删代价

在单点增删问题，写 $V=h^{\mathsf T}G^S h$、$m_i(\lambda)=g^\lambda_{iv}$，$m_i=m_i(1)$。还有
$$
 \boxed{\quad
 \left|\sqrt{g_{ai}}-\sqrt{g^S_{ai}}\right|
 \le C_N\sqrt{(1+V)m_a m_i}.
 \quad}                                                               \tag{10}
$$
因此
$$
 g^S_{ai}\le C_N (1+V)g_{ai},\qquad
 A_i\le e^{1/2}(1+V)m_i.                                               \tag{11}
$$
第一式只须再用传递式 $m_a m_i\le g_{ai}$。新点的度数很大但入射场的原图方差有限时，(11) 比 (4) 更适合。

令 $r=(1+V)^{-1/2}$。钉住 $v$，由单向场指数的一次项及[次高斯上界](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)，
$$
 m_i(r)\ge r A_i e^{-r^2 V/2},\qquad
 m_i(\lambda)\le m_i/\lambda\quad(0<\lambda\le1).
$$
第二式在 (8) 的证明中已得。代入 $\lambda=r$ 即得 (11) 的第二式。

为证 (10)，不妨设 $m_a\le m_i$。若 $m_a\ge\epsilon_N r$ 则右侧已足够。否则 $\lambda\ge r$ 时 $\tau_\lambda=m_a(\lambda)\le\epsilon_N$。对 $\lambda\le r$，$m_a(\lambda)\le\lambda A_a\le e^{1/2}\lambda r^{-2}m_a$，故从一开始将 $\epsilon_N$ 再缩小即可在整个区间使用小角核估计。由 (3) 与 $T\le2N m_a(\lambda)$、$y_i(0)\le2 m_i(\lambda)$，两段的总开方代价至多为
$$
 C_N\sqrt{m_a m_i}\left(\int_0^r \lambda r^{-2}\frac{d\lambda}{\lambda}
  +\int_r^1\frac1\lambda\frac{d\lambda}{\lambda}\right)
 \le 2 C_N r^{-1}\sqrt{m_a m_i}.
$$
在 $\lambda=1$ 恢复角积分，使用[两腿的零阶项](cubic/two-pin.md#只剩正交两端的一个混合响应)式 (8) 及其后的 $1-k(0)\le C_N\tau^2$、$x_i(0)\le C_Ng_{ia}$，差值至多 $C_Nm_a m_i$，开方代价至多 $C'_N\sqrt{m_a m_i}$。这证明 (10)。

对于同一自由原图上的任意同轴非负实场 $h$，记 $L^h,T^h$ 为纵向中心化协方差和横向二点。由钉住新点的[剩余项](pin.md#单点条件均值和剩余项)以及 (1)、(10)，$N\ge3$ 时
$$
 |L^h_{ai}|\le T^h_{ai}
 \le C_N\left[G^S_{ai}+\min\big(A_a A_i,(1+V)m_a m_i\big)\right].
 \tag{12}
$$
这里 $m_a$ 正是加场后的第一分量均值。

最后，在 (7) 的证明中可把全部 $e^D$ 代价换成多项式。设所有外界面点在原图中加权度至多 $D$，每次删点前后的 $V$ 至多 $D^2/N$。用 (11) 替代 (4) 的两次出现，常数可取 $[C_N(1+D^2)^2]^m$。

## 以向内方差替代两端的对数

在两外端点问题 (8) 中，令 $V_v$ 为在内部图连同 $u$ 的模型上加入 $v$ 时的入射场方差，仍不包含 $uv$ 直接边。即令 $b_i=J_{iv}$ 对 $i\in S$，则 $V_v=b^{\mathsf T}G^{S\cup\{u\}}b$。交换两端得到 $V_u$。可把 (8) 的对数括号进一步改为
$$
 \boxed{
  \left[1+\log\left(1+\min\!\left\{\tau^{-1},
                    \sqrt{1+\max(V_u,V_v)}\right\}\right)\right]^2 .
 }
 \tag{13}
$$
因此若每列向内的强度和至多 $D$，实际只需 $C_N[1+\log(1+D)]^2$。常数不含外侧边强。

确实，由 (11) 及单点割，
$$
 \tau_\lambda\le\min\{\lambda^{-1},e^{1/2}\lambda(1+V_v)\}\,\tau .
$$
令 $r=(1+V_v)^{-1/2}$，$s=\max(r,\tau/\epsilon_N)$。在 (8) 的积分证明中，$\sqrt{\tau_\lambda A}$ 部分如前，积分至多 $C_N\sqrt A$。对于 $\sqrt{\lambda\tau_\lambda B_*}$ 部分，若 $\lambda\le r$ 用新增的第二个上界，得到积分至多
$$
 C\sqrt{\tau B_*}\int_0^r \frac{\lambda}{r}\frac{d\lambda}{\lambda}
 = C\sqrt{\tau B_*}.
$$
其余区间为 $[s,1]$，仅需付出 $\sqrt{\tau B_*}\log(1/s)$。交换两端后同样成立。因此 (13) 成立。这里若 $\tau\ge\epsilon_N$，原证明已给常数界。
