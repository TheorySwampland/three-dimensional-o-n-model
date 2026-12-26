# 原格直臂与两条八段路径的检验

**条件定理，研究推导待复核。** 沿用[同一套试验的割线极限](kernel.md)中 $b_j=1$ 的列。先在每个物理半径选出由原格熵差定义的直臂函数。它本身给出 [Ising II 的有限直臂律](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/SweepArm.lean)，无须判定圆盘上的上下磁代数相合。再把 [Ising II 的脉冲估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordLimit.lean)改为一张有号表的检验。只需两类局部替换及一对八段路径的单边比较；也可由一族长路径的增长界代替八段比较。这里还没有在 XY 证明运动路径的比较和末端带符号的条带估计。

## 同一移动半径上的所有直臂

固定 $r>0$，令 $z=X_*(\log r)/r$。在[每个半径的证明](kernel.md#每个半径的有限磁读数)中选 $r_j\to r$，使 $F_j(\log r_j)/r_j$ 的上极限至多为 $z$。记 $N_j=e^{s_j}$，
$$
   e_j(u)=E_{N_jr_j}(N_ju),\qquad
   c_j(u,v)=e_j(u)+e_j(v)-e_j(u+v).
$$
只用[原格直臂的凹性](../modular/sweep.md#直臂)和这份上界，可再取子列使 $e_j\to e$ 在 $[0,\infty)$ 上局部一致。事实上对固定 $u>0$ 最终有 $e_j(u)\le u F_j(\log r_j)/r_j$。故可先在正有理点取列，正轴内部由凹性给局部 Lipschitz 界。靠零用递增性先以任意小的固定正点上盖，即得含零的收敛。$e(0)=0$，$e$ 递增、凹、$0\le e(u)\le zu$。置
$$
   l=\lim_{u\to\infty}e(u)/u,\quad f(u)=e(u)-lu,\quad
   c(u,v)=e(u)+e(v)-e(u+v).
$$
则
$$
 \begin{gathered}
   0\le c(u,v)\le z\min(u,v),\qquad
   c(u,v+w)+c(v,w)=c(u,v)+c(u+v,w),\\
   c(u,v)\uparrow f(u)\quad(v\to\infty),\qquad
   \alpha=f'_+(0)=e'_+(0)-l\le z .                                  \tag{1}
 \end{gathered}
$$
前两项由凹性和直接相消。末行用 $e(v+u)-e(v)\downarrow lu$，可对固定 $u$ 的相邻增量取 Cesàro 平均得到极限。因此 $c$ 满足有限直臂律，$f$ 和 $\alpha$ 正好是其半无限臂与初斜率。没有把 $l$ 预设为零。尤其有
$$
        c(kh,kh)=o(h)\qquad(h\downarrow0,\ k>0\text{ 固定}).          \tag{2}
$$
$c$ 是同一移动半径上真实格点两份直臂条件互信息的极限，方向和位移均按共同放置平均。[有限磁试验](../modular/contact.md)适用时有 $q(r;u,v)\le c(u,v)$，未把这个下界认成等式。每个半径可以各自选列，(1) 无须该磁试验的强实现前提。

## 两种替换

记 $X,Y$ 为两种相反脉冲，$D$ 为时长等于四个脉冲的一段直线。定义
$$
       P=XYYX,\qquad B_m=X^mY^{2m}X^m .
$$
字相乘表示拼接。将每个 $D$ 展成四个零步，$X,Y$ 各为一步，增量分别 $+1,-1$。从零起以单位步长分段线性插值得到高度 $b_w$。末端三坐标为总时长、末高度、高度积分的两倍。末高度和高度积分都为零时称为水平路径。这与 [Ising 的路径坐标](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordPath.lean)相同，和物理步长 $h$ 的换算在下节做。

只给水平路径定义实数 $J$。同一对等末端片段的替换若不论上下文如何放置，只要全路径水平，都给出相同的 $J$ 差，称这对替换有局部性。只要求下列两类有局部性。
$$
           P\leftrightarrow D,\qquad
           XYwYX\leftrightarrow YXwXY\quad(w\text{ 为二字母路径}).     \tag{3}
$$
这里二字母指只用 $X,Y$，允许空字及任意有限长度。后者末端相同，因为 $XY,YX$ 时长相等、净高度均为零，互换位置不改变总高度积分。在 $J$ 上有以下精确公式，对任意正偶数 $m$，
$$
 \boxed{\quad
 J(B_m)=J(D^m)+m[J(P)-J(D)]
       +\frac{m(m^2-1)}6\,[J(B_2)-J(P^2)] .
 \quad}                                                             \tag{4}
$$

证明沿用[成对交换的仿射式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordLocal.lean)，这里仅在 (3) 的片段上作差。任一二字母片段都可先补到净高度零，再接反序得到水平路径。记 $A(w)$ 为 (3) 第二类左边减右边的差。比较 $XYuXYvYX$ 与 $YXuXYvXY$，可先换后两处再换前两处。同理处理中间为 $YX$ 时，有
$$
             A(uXYv)=A(uYXv)=A(u)+A(v).
$$
故 $A$ 只依两个字母的个数，并满足 $A(uv)+A(\varnothing)=A(u)+A(v)$。令 $a,b$ 为各加一枚 $X,Y$ 时的增量，由 $A(XY)=2A(\varnothing)$ 得
$$
             A(w)=a(1+\#_Xw)+b(1+\#_Yw).
$$

对净高度零的路径 $u$ 记 $\widehat u=u\,\operatorname{rev}(u)$。由 (3)，
$$
        J(\widehat{uXYv})-J(\widehat{uYXv})
                     =a(1+2\#_Xv)+b(1+2\#_Yv).
$$
把 $P^{m/2}$ 排成 $X^mY^m$，每一对逆序 $Y_i,X_j$ 恰交换一次，同字母按原次序编号。交换时的后缀中恰有 $m-j$ 枚 $X$ 和 $m-i$ 枚 $Y$。原先第 $j$ 枚 $X$ 前有 $d_j=2\lfloor j/2\rfloor$ 枚 $Y$。因此
$$
  J(B_m)-J(P^m)
    =\sum_{j=1}^m [a\,d_j(1+2(m-j))+b\,d_j(2m-d_j)]
    =\frac{m(m^2-1)}3(a+2b).
$$
最后将 $j=2i-1,2i$ 配对求和。取 $m=2$ 认出系数，再用 (3) 第一类逐个替换 $P$，得到 (4)。这只计算实际要打包的一族路径，未推出任意同长平衡回文都同价。

## 有限表的上界

取 $h>0$，每一脉冲的物理长度为 $h$。给所有路径一个非负、对拼接超可加的总量 $C$，即 $C(uv)\ge C(u)+C(v)$。水平路径另给实数修正 $I$，要求 $J=C-I$ 满足 (3)。对 $W=X,Y$ 记
$$
    A_W(m)=C(W^{2m})-2C(W^m),\qquad \kappa=J(B_2)-J(P^2).
$$
对每个正整数 $m,k$ 取 $n=2mk$，由 (4) 立即有
$$
 \boxed{\quad
 \frac{A_X(m)+A_Y(m)}{4mh}\le
       \frac{J(D^n)}{4nh}
       +\frac{J(P)-J(D)}{4h}
       +\frac{I(B_n)}{4nh}
       +\frac{(n^2-1)\kappa}{24h} .
 \quad}                                                             \tag{5}
$$
确实 $B_n$ 的首末两段合有 $2k$ 组 $X^{2m}$，中段有 $2k$ 组 $Y^{2m}$。超可加性与非负性给 $C(B_n)\ge 2k(A_X(m)+A_Y(m))$，除以 $4nh$ 即得。没有要求两种符号的臂相等。

这里可用下述两种方法去掉末项。

* 在这一对八段路径上有 $\kappa\le0$。
* 在固定 $h$ 上，$J(D^n)=O_h(n)$，且
  $$
             \liminf_{n\to\infty,\ 2\mid n} J(B_n)/n^3\le0 .
  $$
  则由 (4) 第一种方法适用。例如只需在一列偶数 $n$ 上 $C(B_n)+[I(B_n)]_-=o_h(n^3)$。这里的 $[x]_-=\max(-x,0)$。

第一种方法不要求任意长路径的增长控制。在 (5) 只用 $nh$ 有界的比较时，亦可容许 $[\kappa]_+=o(h^3)$。若 $nh$ 还要变大，须分别检查次序，或令 $nh$ 足够缓慢地变大。

## 取等

使用 (1) 的 $f,c,\alpha,z$，考虑下列条件。可以先固定速度参数 $i$，对该参数取 $h\downarrow0$，$m h\to L>0$，最后使 $i\to\infty$。各 $h$ 可用不同的表。要求有 $n=2mk$ 满足

* $J(D^n)\le n f(4h)+o(nh)$，$J(P)-J(D)\le o(h)$。
* $I(B_n)/(4nh)\le-z+\delta_i+o(1)$，$\delta_i\to0$。
* (5) 末项的正部趋零。

以上小量在每个固定 $i$ 上取步长极限，不要求速度一致性。若第三项由 $\kappa\le0$ 得到，可以先在每个 $h$ 上让 $k$ 充分大来实现前两项。则 (5) 给出
$$
  0\le\limsup_{h\downarrow0}\frac{A_X(m)+A_Y(m)}{4mh}
                     \le\alpha-z+\delta_i .
$$
于是 $\alpha=z$，并由 (1) 得 $l=0$、$e'_+(0)=z$。对这类表的每一个末端试验 $Q_i\ge0$，只要
$$
   Q_i\le\liminf_{h\downarrow0}(A_X(m)+A_Y(m)),
$$
便有 $Q_i\to0$。只须一类表给出 $\alpha=z$，其它满足相同预算的表各自得到末端消失。

说明与实际试验的对接。

* 若 $C$ 来自[切分的条件信息链](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordMerge.lean)，每次拼接的条件互信息恰是超可加余量。若直线一次拼接的代价是 $c(4h,4mh)$、直线路径修正和单段代价为零，就有 $J(D^n)=n f(4h)-f(4nh)$。这里亦允许用任何较小的逐次拼接代价。
* 若四段 $P$ 的三个切分各受 $c(k_0h,k_0h)+o(h)$ 控制，$k_0$ 为固定正数，且 $I(P)=o(h)$、$J(D)=0$，由 (2) 即得短段条件。这是 [Ising 短段比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordShort.lean)所用的尺度。采用上述较小的直线代价时仍可用原格 $c$ 控制这三个切分。
* 余下的 (3) 要比较异时路径在不同外部条件下的修正差，参照 [Ising 的切口开合](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/WordInsert.lean)。长段上要求的是同一列格点的完整 $z$。固定长宽比的磁矩形只给出格点互信息下界时，还不能代入这一负项。真实磁试验需要既能给出这份修正，又能以末端试验控制所需的两处光向改动。本页没有从平面上的原格 $c$ 构造这些运动试验。

## 八段符号不能只靠链式公式

设 $|w|_p$ 为脉冲数，令
$$
    C(w)=h^3\left(\int(b_w-\overline b_w)^2\,ds-|w|_p/12\right),
          \qquad I=0,
$$
横线表示全路径上的平均，空路径代价为零。每段内的平方离差至少为其自身均值下的平方离差，故 $C$ 非负且每个单段代价为零。方差分解给超可加性，拼接差自然满足两次切分的链式公式。对水平路径，全局均值为零，故在上下文相同起高 $x$ 的一段用 $\int(x+b)^2$ 计算代价。等末端保证长度和 $\int b$ 相同，差不依 $x$，所以 (3) 成立。

取 $e=f=0$ 和 $z=0$。直线代价为零，$C(P)=h^3$。但 $C(B_n)=h^3(4n^3-n)/3$，$\kappa=8h^3$，每一符号的 $A_W(m)=h^3m^3/2$。因而在 $mh\to L>0$ 时末端不消失。此例只针对抽象有限表，说明在有界物理长度上不可将八段误差 $o(h^3)$ 直接放宽为 $O(h^3)$。
