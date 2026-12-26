# 使两根磁腿在圆周同侧的解析圆盘

**研究推导，待复核。** 下文的几何用于把[同侧的一流公式](diagonal.md)搬到两根磁腿夹住电流的构形。允许的法向是带号格轴或面对角，本文将法向都归一为 Euclidean 单位向量。

## 选择两个正交方向

给两点 $x,y\in\mathbb R^3\setminus\{0\}$。若没有任何允许的法向使二点同在过原点平面的严格一侧，则有带号格轴 $n$ 和与之正交的允许法向 $m$，使
$$
 \begin{gathered}
       n\cdot x=l_1>0,\qquad n\cdot y=-l_2<0,\\
       m\cdot x=l_1 a,\qquad m\cdot y=-l_2 b,\qquad
                         a,b\ge0,\quad a+b\le1 .                   \tag{1}
 \end{gathered}
$$
确实按格轴反射可令 $x$ 和 $-y$ 都逐项非负。按 $x$ 从大到小排列，平局处再按 $-y$ 降序。若 $x_i>x_j$，则 $-y_i\ge-y_j$，否则 $e_i-e_j$ 给严格同侧。于是两个表都降序。令 $n$ 为最大的格轴，按各表首项归一后记第二、三项为 $u,v$ 和 $u',v'$。若 $v+v'\le1$，取末轴为 $m$。否则取第二轴减末轴再除 $\sqrt2$，这时 $a+b\le(2-v-v')/\sqrt2<1$。

## 一份实部同号的圆盘

对 (1) 的 $a,b$，存在两个全纯函数 $z_1,z_2$，定义在闭单位圆盘的开邻域，满足
$$
   z_1(0)=a,\qquad z_2(0)=-b,\qquad
                  \max_{j=1,2;\ |\zeta|\le1}|\Im z_j(\zeta)|<1.    \tag{2}
$$
在圆周上，$u_j(\theta)=\Re z_j(e^{\mathrm i\theta})$ 恰有两处共同的零点，其余处严格同号。$u_1,u_2$ 及 $l_1u_1-l_2u_2$ 的各个零点都可以要求为简单零点。

选正数 $p$ 使
$$
           A=\frac2\pi\operatorname{arsinh}p>a,\qquad
           B=\frac2\pi\operatorname{arsinh}(1/p)>b .
$$
这是因为 $\log\sinh$ 在正半轴上凹，
$\sinh(\pi a/2)\sinh(\pi b/2)\le \sinh^2(\pi/4)<1$。
考虑
$$
          f(\zeta)=\frac2\pi\operatorname{arsinh}
                                  \left(p\,\frac{1+\zeta}{1-\zeta}\right),
       \qquad
          g(\zeta)=\frac2\pi\operatorname{arsinh}
                          \left(\frac1p\,\frac{1-\zeta}{1+\zeta}\right).
$$
取右半平面上在正轴为实的支，两者实部为正，虚部的模至多一。圆周上以 $p|\cot(\theta/2)|=1$ 确定两个端点。$f$ 的实部只在大于一的那段为正，$g$ 的实部只在另一段为正。前者在 $0<\theta<\pi$ 上不增，后者不减，均偶。端点处连续，$\theta=0,\pi$ 处至多有对数奇性。

取固定 $\lambda<1$ 充分接近一，先把自变量换成 $\lambda\zeta$，再分别减去该函数在上半圆端点处的实部，记为 $F,G$。两函数在中心的值 $A',B'$ 仍分别大于 $a,b$。在上半圆，$\Re F$ 严格递减、$\Re G$ 严格递增，导数在开弧上非零。事实上内圆上的实部是边值的 Poisson 平均，端点的对数奇性可直接用控制收敛取极限。对于偶的单调实部，分层为对称弧的指示函数，中心在角零的每一真弧的 Poisson 平均在 $0<\theta<\pi$ 上导数为负，由两端的核值之差即见。另一种单调性用中心在 $\pi$ 的弧。

现在取小正数 $\epsilon,\epsilon'$，令
$$
  z_1=\frac{a}{A'}F+\epsilon H,\qquad
  z_2=-\frac b{B'}G+\epsilon' H,\qquad
                     H=\frac F{A'}-\frac G{B'} .
$$
则 (2) 及共同零点、符号条件都成立。为使最后的差也只有简单零点，可改变 $l_1\epsilon-l_2\epsilon'$。在圆周上 $\Re H$ 也只有相同的两个简单零点，故差的实部除以 $\Re H$ 后实解析，随此参数只加常数。避开原来函数在这两点的值及临界值的相反数即可。常函数情形避开一个值。

## 位置小扰动

给定 (1) 的构形，在真实格点使用趋向 $x,y$ 的两列位置时，可按实际的第 $n$ 坐标绝对值 $l_{j,R}$ 和第 $m$ 坐标调整以上系数，仍用同一 $F,G,\epsilon,\epsilon'$。容许调整后的 $a,b$ 有趋零的负值。严格的虚部余量以及圆周上的导数、共同零点和同号性均保持。因此三个实部的绝对值中至少一个小于 $t$ 的圆周长度至多 $C t$，常数局部一致。这里的三个实部指 $l_{1,R}z_1,l_{2,R}z_2$ 和两者差的实部。
