# 同一侧的两条细带没有一次条件信息

**原格比较及条件极限，研究推导待复核。** 取三维自由 XY 在 $\beta_\chi$ 的真空，作[共同转角、格胞平移平均](../modular/mean.md)。以下条件互信息的条件可以是无限格点集 $D$。对有限 $A$，用有限穷竭的递减极限定义 $S(A\mid D)$，由单点熵和弱单调性有界。取
$$
            I(A:B\mid D)=S(A\mid D)-S(A\mid DB).
$$
$B$ 也可无界。有限集上的链式公式取极限后仍成立。所有图形先在每一份放置上计算，最后取平均。

## 平直的试验

给定下半平面，测试在上半平面。设 $R=e^t$，$A,B$ 分别落在高 $hR$、长至多 $D R$、底边沿横轴的两个矩形，矩形间距至少 $R$，$D$ 固定。取[长前缀](prefix.md#选择前缀)的记号，假设 $P_{k_i}\lesssim k_i$，沿该页 (3) 选取 $T_i\le k_i\log 2$ 及共同子列，终端费用中再包括 $e^{2t}B_0(c e^t)$ 在每个固定窗口的积分。则
$$
 \boxed{\qquad
      \lim_{h\downarrow0}\limsup_i
       \frac1h\left\langle I(A:B\mid\{y<0\})\right\rangle_i=0 .
       \qquad}                                                     \tag{1}
$$
给定矩形后可在每份放置上各自选择其中的量子子系统。还可从两矩形中另取与 $A,B$ 不交的附加条件。由链式公式只须给出整矩形的结论。关于宽度的一次节省没有给出幂次，且这里两矩形在直线的同一侧。单用[直线带](../action/start.md#小高度的起步)会给 $O(h)$。

## 两条折线的比较

反射后取 $H=\{y>0\}$ 作条件。给 $0<a,b\le1/16$、$r>0$，在横轴下取
$$
 \begin{aligned}
     U_a &=\{x<0,\ x\tan a<y<0\},\\
     V_{b,r}&=\{x>r,\ (r-x)\tan b<y<0\},\\
     D_{a,b,r}&=(H\cup U_a\cup V_{b,r})^c .
 \end{aligned}
$$
边界一律按未取根时的约定处理。左支线上距折点 $l$ 的点为 $z_a(l)=(-l\cos a,-l\sin a)$。写 $q(a,b,r,l)$ 为该点给定 $D_{a,b,r}$ 的[根增量](../modular/complement.md#无限轮廓的互补增量和两端的斜率)。令 $K_a(l)=K(\pi-a,l)$。横向移动右折点会改变左支线的增量，有
$$
 \begin{gathered}
       K_a(l)\le q(a,b,r,l)\le K_{a+b}(l),\\
       q(a,b,r,l)\ \ge\ q(a,b,r+d,l)\,
                       \ge\ q(a,b,r,l+d) \qquad(d>0).
 \end{gathered}                                                    \tag{2}
$$
第一行以右折点在无穷远及在零处的两角夹逼。第二行最后一项把根沿左支线往左移 $d$。对根坐标下的右端支线，这次移动增加的法向距离为 $d\sin(a+b)$，不小于平移右折点产生的 $d\sin b$。中间的横线也远离根。由条件熵反单调性即得。

给有界 $A\subset U_a,B\subset V_{b,r}$。为使用有限截断，先给 $H$ 再给整个 $\{x<-N\}$，合称 $H_N$，$N$ 大于 $A$ 的横坐标绝对值。还有 $d>0$ 足够大使 $B$ 落在 $V_{b,r}\setminus V_{b,r+d}$ 内。于是得到原格式
$$
 \begin{aligned}
 I(A:B\mid H)
  &\le I(A:\{x<-N\}\mid H)+I(A:V_{b,r+d}\mid H_N)\\
  &\quad+\int_0^a du\int_0^{N/\cos u} l
       [q^N(u,b,r,l)-q^N(u,b,r+d,l)]\,dl .                         \tag{3}
 \end{aligned}
$$
式中 $q^N$ 将 $D$ 截在 $x>-N$。第一项的测试取横坐标小于 $-N$ 且不在 $H$ 的部分，以下类似的交叠也先去掉。事实上链式公式给前两项，余量放大成
$$
 I(U_a\cap\{x>-N\}:V_{b,r}\setminus V_{b,r+d}
                                  \mid H_N V_{b,r+d}) .
$$
沿左支线角度 $u$ 从零扫到 $a$，按格点进入次序展开。平移平均使扫过面积元为 $l\,dl\,du$，并列进入只排除零测平移。沿支线给定的是上侧，由[无限折线互补](../modular/complement.md#无限轮廓的互补增量和两端的斜率)可换成下侧的负增量，故得 (3)。这里左端有一条竖直截线。为用互补式，可先把整图作小转角，使左侧竖直线和两段射线均为同一坐标上的单值图形。

## 长臂截断

在 (3) 中把 $N$ 从 $L$ 到 $2L$ 平均。对固定 $a,b,r,d$ 有
$$
 \begin{aligned}
 &\lim_{L\to\infty}\frac1L\int_L^{2L} dN
     \int_0^a du\int_0^{N/\cos u} l
       [q^N(u,b,r,l)-q^N(u,b,r+d,l)]\,dl\\
 &\hspace{30mm}
     =\int_0^a du\int_0^\infty l[q(u,b,r,l)-q(u,b,r+d,l)]\,dl .
 \end{aligned}                                                      \tag{4}
$$
这一步不用压强均值界。单取每个固定 $l$ 的极限只给下极限的方向，故须处理截线上的余量。

固定 $u$，令 $m=N/\cos u$。左支线与截线相交处的内角记作 $\beta_u$。从左截点沿支线向右的向量是 $(\cos u,\sin u)$，另一边向下，故 $\beta_u=\pi/2+u$。写
$$
        E_N(l)=q^N(u,b,r,l)-K(\beta_u,m-l)\ge0 .
$$
给定区域在此角内。沿 (2) 末项的比较，同时把截线移到 $N'=N+d\cos u$，则 $m'-l-d=m-l$。于是
$$
  0\le q^N(u,b,r,l)-q^N(u,b,r+d,l)
                \le E_N(l)-E_{N+d\cos u}(l+d).                    \tag{5}
$$
在 $l\le m/2$，直线余量给 $E_N(l)\le B_0(c l)$。在 $m/2<l<m$，按[角的局部式 (2)](../secant/corner.md#局部式)，有
$$
           \int_{m/2}^m E_N(l)\,dl\lesssim N^{\gamma-1},
             \qquad 0<\gamma<1 .
$$
这是因为截点相合半径为固定倍数的 $N$，局部费用可用原有[幂次上界](../modular/mean.md#共同的尺度代价)，其余部分仍用半圆盘。在大 $N$、$D_0\ge1$ 且 $D_0+d<m/2$ 时，$\int_{D_0}^m E_N\lesssim D_0^{\gamma-1}$，还用到 $B_0(s)\lesssim s^{\gamma-2}$ 对 $s\ge1$ 成立。

将 (5) 乘 $l$，在 $D_0<l<m$ 和 $L<N<2L$ 积分并除以 $L$。第二项换成 $(N+d\cos u,l+d)$。重叠部分只余权 $d$，故为 $O(dD_0^{\gamma-1})$。第一项未抵消的 $L<N<L+d\cos u$ 只付同阶费用，因为 $l\lesssim L$。在 $D_0<l<D_0+d$ 用 $l B_0(c l)\lesssim D_0^{\gamma-1}$。其余负项可舍去。先令 $L\to\infty$ 再令 $D_0\to\infty$，这给一致消尾。有限段按单点界及穷竭得到 (4)。

## 平均后的一次节省

取 $r=R/3$，两折点在矩形间空隙的三等分处。取 $a=b=4h$，两矩形分别含在 $U_a,V_{b,r}$。令 $d=M R$，$M$ 是充分大的固定数。由[直线带的实际费用](../action/start.md#小高度的起步)并用其同次放置的放大关系，(3) 的前两项在 $N\ge M R$ 时均由同一份直线带试验上盖。其局部方形以 $A$ 的底边中点为心，边长固定小倍数的 $M R$，测试相对高度 $O(h/M)$，其余新增条件和远端都在方形外。该试验在前缀上的均值至多为
$$
           C_D (h/M)\,P_{k_i+\lceil\log_2 M\rceil+C_D}/T_i
                        \lesssim_D h M^{\sigma-1},\qquad \sigma<1.
$$
因此可先按 (4) 取极限，再用这个与 $N$ 无关的上盖。

对 (4) 最右边取前缀均值，选 $0<\eta\ll1$ 和 $F>2M$。

* 在 $0<l<\eta R$，两图都在固定倍数 $R$ 的邻域内与左折点的角一致。由[角的局部式 (2)](../secant/corner.md#局部式)，先在 $l$ 上积分增量差再乘 $\eta R$，均值费用至多为 $C\eta$，一致于 $u$。
* 在 $l>F R$，由 (2) 平移 $l\mapsto l+d$，得到上界
    $$
        d\int_{F R}^{\infty} B_0(c l)\,dl
                    +\int_{F R}^{(F+M)R} l B_0(c l)\,dl.
    $$
    由[局部费用 (3)](polygon.md#端点的局部误差)及 $P_{k+j}\lesssim 2^{\sigma j}P_k$，均值至多为 $C M F^{\sigma-1}$。可取 $F$ 为二进数，把第一项按 $2^j F R$ 分段，第二项用 $B_0$ 单调。
* 中段用 (2) 第一行，差至多为 $K_{u+b}(l)-K_u(l)$。当 $u\ge\delta h$ 时，可改用 $K_{8h}(l)-K_{\delta h}(l)$，$0<\delta<1$。对于固定 $\eta,F,\delta$，
    $$
      \lim_{h\downarrow0}\limsup_i
         \left\langle\int_{\eta R}^{F R}
            l[K_{8h}(l)-K_{\delta h}(l)]\,dl\right\rangle_i=0 .
                                                                    \tag{6}
    $$
    事实上 Fubini 后每一距离的时间长度至多为 $\log(F/\eta)$。故只须证固定两倍数的角带在 $l<F e^{T_i}$ 上的积分除以 $T_i$ 后趋零。由终端固定窗口的 $e^{2t} B_0(c e^t)$ 积分为 $o(T_i)$，可将 $F$ 改成一。此时直接用[凸函数 $a$ 的两侧割线](corner.md#不同距离的代价)夹住 $m_{8h}(T_i)/T_i$ 和 $m_{\delta h}(T_i)/T_i$，两者先取格距极限再缩角都趋向 $\alpha$。余下 $0<u<\delta h$ 的费用由半圆盘上盖，积分后至多为 $C_{\eta,F}\delta h$。

将三段合计除以 $h$，先送格距和角度，再令 $\delta\downarrow0,\ \eta\downarrow0,\ F\to\infty$，最后令 $M\to\infty$，即得 (1)。证明只利用两个固定倍数的角读数在缩角时具有相同的上端值，并没有先假设该值 $\alpha$ 为零。

## 直线两侧也能分离

令 $P=\{y<0\}$，将 $A$ 放在横轴下，$B$ 在上，横向间距和各自宽、高仍如 (1)。则在同一列上
$$
 \boxed{\qquad
    \lim_{h\downarrow0}\limsup_i
           \frac1h\langle I(A:B\mid P\setminus A)\rangle_i=0 .
 \qquad}                                                          \tag{7}
$$
以下 $A$ 是实际移去的格点集。将 $A$ 放大时一并在条件中移去新加入的部分，由链式公式得到上界。

先记两条截断规则。给中央测试区取一个宽为 $hR$ 的水平带，横向长度固定倍数的 $R$。在边长与 $M R$ 同阶的大方形内，记下半边为 $P_0$，上半边为 $P_1$，其余纯化系统为 $Z$。在测试区中令 $U\subset P_0,V\subset P_1$，允许分别用横轴两侧各一条这样的带。由链式公式和纯性，
$$
 \begin{aligned}
 I(UV:Z\mid P_0\setminus U)
   &= I(U:Z\mid P_0\setminus U)+I(V:Z\mid P_0)\\
   &= I(U:Z\mid P_1)+I(V:Z\mid P_0).
 \end{aligned}                                                     \tag{8}
$$
右侧两项都是直线带，按上节费用，均值合计至多为 $C_D h M^{\sigma-1}$。在左侧可将 $UV$ 的子系统移入条件，也可将 $Z$ 的一部分先给出再测另一部分。因此即使两侧同时有局部修改，给定远处条件再作改变，只要切换的是远处条件对测试区的条件信息，仍可如此上盖。另一条规则是
$$
          I(A:C\mid P\setminus(AC))\le I(A:C\mid P^c)              \tag{9}
$$
对下侧测试区的两块 $A,C$ 成立。事实上先用 $P_0$ 代替 $P$，左侧等于 $I(A:C\mid P_1 Z)$，至多为 $I(A:C\mid P_1)+I(A:Z\mid P_1 C)$。末项由直线带控制。对固定 $R,h$ 让大方形趋于整面，取二进长度 $L$，直线带由[原格 (2)](../action/start.md#小高度的起步)至多付 $C hR P_{\log_2 L+O(1)}/L\to0$。其余两个有限测试量按穷竭取极限即得 (9)。这一步未直接交换无穷条件和完整纯化。

在 $A,B$ 之间选长 $R/3$ 的居中空隙，将其正下方高 $hR$ 的整个矩形记作 $C$。有
$$
 I(A:B\mid P\setminus A)
     \le I(A:C\mid P\setminus(AC))
                           +I(A:B\mid P\setminus(AC)).
$$
第一项由 (9) 和 (1) 为 $o(h)$，以下均指 (7) 中的两重极限。第二项改用更低的水平线 $y=-hR$，其下半平面记作 $P'$。原条件在 $P'$ 上方还有一条厚 $hR$ 的带，扣掉 $A,C$。只保留这条带的横向长度 $2M R$ 的中央部分。所需上界误差至多为被截去部分同 $A$ 在保留条件及 $B$ 下的条件信息。用 (8)，在边长略小于 $M R$ 的方形内按**原水平线**读，取 $U=AC,V=B$。这样原有局部条件恰为 $P_0\setminus (AC)$ 加上 $B$，误差均值至多为 $C_D h M^{\sigma-1}$。

保留部分由空隙 $C$ 分成左右两组，将靠 $A$ 的组并入 $A$，另一组并入 $B$。链式公式只会给上界。现在给定 $P'$，所有测试都在上侧高 $2hR$ 的两条有限带内，相距 $R/3$。对固定 $M$ 用 (1)，再令 $M\to\infty$ 即得 (7)。把试验尺度换成固定倍数的 $R$ 时可直接在 (2) 至 (6) 中改变常数，或用两端固定窗口的费用。
