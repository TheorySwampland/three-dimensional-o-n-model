# 两次反向推进给有隙薄带的二次条件信息

**研究推导待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的任一磁聚点，固定同一份[物理时空网](../armmotion/boost.md) $\mathcal F$，水平网记为 $\mathcal R$。用[有一端的有限读数](../fixed/matrix.md#定义与结论)
$$
      c(M,N;Y)=\sup_{\Phi:M_d\to Y}[I(\Phi:N)-I(\Phi:M)],\qquad
         \delta_D(A:B)=c(D,D\vee A;B).
$$
用开片本身指相应代数，$\vee$ 也记为相邻乘写。平面内沿有限条直线拼接用[去缝](../cofinal/exact.md#切开任意有限条直线)，沿有限条正则弧用[曲边拼合](../cofinal/conditional.md#平面曲线的拼合)。两端可用[物理内矩阵](../screening/matrix.md)及条件信息的对称与链式公式，底代数可以整份保留。本页不假设 W 或任何直臂取等。

## 结论

在时间零面用水平坐标 $x$、法向坐标 $z$。以下取间隙 $r$ 为坐标单位，实际长度均乘 $r>0$，不在网内作伸缩。置 $P=\{z<0\}$，$I=[0,K]$，$K\ge1$。取
$$
       A\subset \{x\in I,\ |z|<h\},\qquad
       B\subset \{\operatorname{dist}(x,I)>1,\ |z|<h\}.
$$
$B$ 可在左右两端，不限总长。先取各端为有限个水平开矩形的并，或按下文整带扩大，令 $A^\pm,B^\pm$ 分别在直线上、下侧。令 $D=P\setminus(\overline{A^-}\cup\overline{B^-})$。对充分小的 $h>0$，
$$
           \boxed{\quad
              \delta_D(A:B)\le C(1+K)h^2 .
           \quad}                                                   \tag{1}
$$
常数对 $r,K,h$ 和磁聚点一致。任意额外条件只要在两条带内，可先把两条带取满，再将相应部分从端点移入条件，或舍去。条件与端点间只要求相应的代数拼合；例如实际边缘由有限条分段光滑弧组成即可。末节还给出条件只在大框内平直时的 $O(h/R)$ 误差。

不同于[原格薄带的历时平均](../selection/band.md)，(1) 先在每一份固定物理网证明。若两处变化及底片满足[有隙条件信息 (2)](../cofinal/conditional.md#有隙条件信息)的几何约定，可把估计传给原格的相同固定物理几何极限。未在有限格距上作 Lorentz 变换。

## 长平顶的薄口

记 $I^u=\{x:\operatorname{dist}(x,I)<u\}$。固定 $0<l<L$ 及 $d_0>0$。在任一经物理 Poincaré 变换得到的类空仿射面上，用同一单位 $r$ 和该面的正交坐标 $(x,w)$ 取
$$
       D_*=I^L\times(-d_0,0),\qquad
       K_*=I^L\times(0,d_0),\qquad
       X=I^l\times(0,d).
$$
则对 $0<d<d_*(l,L,d_0)$，
$$
             c(\mathcal R(D_*),\mathcal R(K_*)';\mathcal R(X))
                       \le C_{l,L,d_0}(1+K)d .                      \tag{2}
$$
撇号指物理空间中的对易子。$K$ 只影响右侧所写的长度因子。

这里是[物理薄口 (1)](../pulserow/physical.md#先选原格放置再在同一物理空间回转)的一次加长。说明常数。先用[原格平带 (2)](../armmotion/window.md#一次给定任意远区)，把原三角形改为平顶梯形。选 $l<l_1<l_2<L$，在 $I^{l_1}$ 上高为 $s$，两侧各线性降至 $I^{l_2}$ 两端的零，$0<s<d$。按正、反两种次序扫过，费用为两侧根增量之和乘高度速度的积分。两端附近用四处转角，各有固定宽度的相合区域，按所引证明减去互补的无限角读数。由[逐档费用 (11)](../selection/bootstrap.md#闭口与局部求和)，若格单位下 $r$ 的实际长度为 $n$，沿边所得总误差至多 $C/n$。水平平顶离开这四处后的每一点，各侧均有半径 $c n$ 的半圆盘作余量，两侧和至多 $C/n^2$，总长度至多 $C(1+K)n$。高度的积分长度为 $dn$，于是给 $C(1+K)d$。只须每个固定几何上先送格距到零。将该平均上界按物理薄口的同一强实现、弱定位及共同回转传入，矩形的[精确对偶](../cofinal/exact.md#所有边界位置的对偶)使两半框代数就是该文的闭片版本。由物理协变搬到任一所述平面，证明 (2)。

使用 (2) 时，若 $M$ 与 $Y$ 对易，且
$$
      \mathcal R(D_*)\subset M,\qquad
                         M\vee Y\subset\mathcal R(K_*)',
$$
则
$$
           c(M,M\vee\mathcal R(X);Y)
                    =c(M,M\vee Y;\mathcal R(X))
                    \le C(1+K)d .                                  \tag{3}
$$
右边只需要同一份有限输出。对称性也适用于下文中 $M$ 为相对交换子、$Y$ 为矩阵因子的情形。此时可直接在 $M$ 上保留原代数，用[部分读数逼近 (5)](../fixed/matrix.md#一边读数的互信息)只对两端作逼近。

## 两张斜面

令 $q=z-t,\ v=z+t$，平方间隔是 $\Delta q\,\Delta v+(\Delta x)^2$。$P$ 的代数是 $q<0,v<0$ 的负楔。取
$$
            \lambda=1024 h<1/16,\qquad H=2h .
$$
选一条紧支折线 $0\le g\le H$，在 $I^{1/8}$ 上等于 $H$，在 $I^{3/16}$ 外为零。在两次加入之间取一份真实的光面切口
$$
     U=\mathcal F(\Gamma_-(g)),\qquad
     \Gamma_-(g)=
        \operatorname{int}\{q<0,\,
             v\le g(y)+(x-y)^2/(-q)\ \text{对每个 }y\}.
$$
由[光面切口对偶 (3)](../pulserow/notch.md#推到光面)，$U'=\mathcal F(\Gamma_+(g))$，后者取 $q>0$ 且 $v+(x-y)^2/q\ge g(y)$ 的内区。

在两张类空面上各取一组 (2) 的开片 $D_j,K_j,X_j$。参数如下，其中 $w$ 是面内有向距离，
$$
\begin{array}{c|c|cccc}
    j &(q,v)& l&L&d_0&d\\ \hline
    1&(\lambda w,w/\lambda)&1/4&1/2&1/8&3\lambda h\\
    2&(w/\lambda,H+\lambda w)&1/32&1/16&1/16&2\lambda h .
\end{array}
$$
令 $M_0=P,\ M_1=U$。有
$$
 \begin{aligned}
      &\mathcal R(D_j)\subset M_{j-1}\subset\mathcal R(K_j)',\\
      &P\subset U\subset P\vee X_1,\qquad
                     P\vee A^+\subset U\vee X_2.                   \tag{4}
 \end{aligned}
$$
此外 $B$ 在原零面上的正负两部分均与四片 $D_j,K_j$ 对易。第一张面上同 $z=y,\ |y|<h$ 的点比较，法向间隔乘积为
$w^2-wy(\lambda+\lambda^{-1})+y^2$，在所用范围大于 $-1/100$。第二张面为 $(w/\lambda-y)(H+\lambda w-y)$，也大于 $-1/100$。横向空隙至少 $1/2$，故严格类空。这种比较使用了**两端都在厚度 $h$ 内**。

核对 (4)。第一张面上的两半框在普通两楔中。第二张面上 $w>0$ 即有 $q>0,v>H$。$w<0$ 时若 $v>0$，
$$
               (-q)v\le H^2/(4\lambda^2)<(1/16)^2 .
$$
在 $g$ 的平顶之外，$x\in I^{1/16}$ 的点到该处至少有 $1/16$ 的横向距离。平顶内直接用 $v<H$，故整个下片在 $\Gamma_-(g)$ 中。开片的代数包含可先在紧内片上读取。

对于 $U\subset P\vee X_1$，任取 $\Gamma_-(g)$ 内点 $(q,x,v)$。若 $v<0$ 已在 $P$ 内。若 $v\ge0$，有 $v<H$，考察第一张面 $q'=\lambda^2 v'$ 上的因果影。必有 $v'\le v$。$v'<0$ 时属 $P$，$v'>0$ 时
$$
 (x'-x)^2\le(\lambda^2 v'-q)(v-v').
$$
若 $x'$ 在 $g$ 的支撑外，则 $(x'-x)^2\ge(-q)v$，当 $-q\ge\lambda^2v$ 时与上式矛盾。其余情形 $|x'-x|\le 2\lambda H$，且 $x$ 在 $g$ 的支撑内，故仍有 $x'\in I^{1/4}$。所以因果影在 $v'>0$ 的部分都在 $X_1$。在 $v'=0$ 的缝上，用开区内严格余量，有 $(x'-x)^2\le(-q)v$ 的影子也留在 $I^{1/4}$ 内。沿平面去掉这条直缝后，可在影子的面内邻域读取，见[水平投影](../armmotion/boost.md#水平投影与物理网)及[图传播](../armmotion/graph.md)。

对于 $A^+$ 的任一点 $q=v=y\in(0,h)$，第二张面上的影子满足
$$
             q'\le y,\qquad
             (x'-x)^2\le(y-q')(H+\lambda^2q'-y)
                              \le H^2/(4\lambda^2).
$$
因此 $x'\in I^{1/32}$，$q'<0$ 的部分有 $w=\lambda q'\ge-H/\lambda>-1/16$，留在 $D_2$ 内。$q'>0$ 的部分有 $w<2\lambda h$，在 $X_2$ 内。沿同一条缝拼合后，仍由图传播得第二个包含。以上影子检验先用于零面紧片及其充分小的时空邻域，最后由平面开集生成。两张面都用严格正的 $h$，不作退化图上的传播。

## 在直线同侧

先令 $A=A^+, B=B^+$。$B$ 与 $P$ 对易，也与 $X_1,X_2$ 对易，故与 $U$ 对易。按 (4) 及单调链，
$$
 \begin{aligned}
  \delta_P(A:B)
      &\le c(P,U;B)+c(U,U\vee X_2;B)\\
      &\le c(P,P\vee X_1;B)+c(U,U\vee X_2;B)
                          \le C(1+K)h^2 .
 \end{aligned}                                                       \tag{5}
$$
最后一步分别用 (3)，两处 $d$ 都是 $h^2$ 的固定倍。于是没有通过同一张倾斜面同时覆盖一块完整的正厚空间片。

## 一侧加入，一侧撤去

先取 $A^-$ 为紧支非负折线下的整块下开口，确切地说 $-a(x)<z<0$，$0\le a\le h$。允许把支撑在 $I$ 附近略微放宽，仍保留 (4) 中的余量。由[平面折线对偶 (1)](../pulserow/notch.md#平面上的开口)及去缝，写 $P_-=P\setminus\overline{A^-}$ 时有
$$
                    P_-'=P'\vee A^-,\qquad P_-\vee A^-=P .
$$
将 (4) 关于 $z=0$ 作空间反射，记反射后的各量为 $\widetilde M_j,\widetilde X_j,\widetilde D_j,\widetilde K_j$。令
$\widetilde M_2=\widetilde M_1\vee\widetilde X_2$，于是
$$
          P'=\widetilde M_0\subset\widetilde M_1\subset
          \widetilde M_2,\qquad P_-'\subset\widetilde M_2,\qquad
          \widetilde M_j\subset\widetilde M_{j-1}\vee\widetilde X_j .
$$
给 $B^+$ 内任一保单位有限矩阵因子 $J$，它属于三份 $\widetilde M_j$。记 $N_j=\widetilde M_j\cap J'$，则
$$
         N_{j-1}\subset N_j\subset N_{j-1}\vee\widetilde X_j .
$$
确实 $\widetilde M_{j-1}=J\bar\otimes N_{j-1}$，且 $\widetilde X_j$ 与 $J$ 对易。局部下片 $\widetilde D_j$ 与 $J$ 对易，所以包含于 $N_{j-1}$，而 $N_{j-1}\vee J=\widetilde M_{j-1}\subset\mathcal R(\widetilde K_j)'$。正可用 (3)。

对同一个 $J$ 用[有限因子上的纯性 (1)](../pulserow/complement.md#两行的正交分解)，得
$$
 \begin{aligned}
      I(J:P)-I(J:P_-)
        &= I(J:P_-'\cap J')-I(J:P'\cap J')\\
        &\le I(J:N_2)-I(J:N_0)
         \le \sum_{j=1}^2 c(N_{j-1},N_{j-1}\vee\widetilde X_j;J)
         \le C(1+K)h^2 .
 \end{aligned}                                                       \tag{6}
$$
按[内矩阵的上确界 (2)](../screening/matrix.md#结论)即得 $\delta_{P_-}(A^-:B^+)$ 的上界。这里留着 $J$ 切去的那一份条件，未把它从一项条件信息中直接略去。

## 两边同时跨线

可先将各端扩大到折线整开口，取 $A^\pm$ 在 $I$ 一带，$B^\pm$ 在其外两翼，各自到 $I$ 至少有一份固定余量。对任意有界宽的远端可统一略缩间隔、略增 $h$，固定几何常数不变。写 $P_A=P\setminus\overline{A^-}$，$P_B=P\setminus\overline{B^-}$，$Q_A=P^c\setminus\overline{A^+}$ 用开内部。链式给
$$
 \begin{aligned}
   \delta_D(A:B)
       ={}&\delta_D(A^-:B^-)+\delta_{P_A}(A^-:B^+)\\
          &+\delta_{P_B}(A^+:B^-)+\delta_P(A^+:B^+).
 \end{aligned}                                                       \tag{7}
$$
第二、四项已经证明。第一项以 $P'\subset P'\vee A^-$ 为两层、$B^-$ 为测试端，用[单向对偶 (2)](../pulserow/complement.md#从辅助槽返回原测试代数)上盖为 $\delta_{P'}(A^-:B^-)$。因为 $d_{B^-}(P'\vee A^-)=D,\ d_{B^-}(P')=P_B$，这只需同一侧的折线对偶。第三项的测试端改取 $A^+$，用两层 $Q_A\subset Q_A\vee B^-$。确实
$$
       d_{A^+}(Q_A\vee B^-)=(P'\vee B^-)'=P_B,\qquad
                      d_{A^+}(Q_A)=P .
$$
故 $\delta_{P_B}(A^+:B^-)=c(P_B,P;A^+)$ 上盖为 $c(Q_A,Q_A\vee B^-;A^+)=\delta_{Q_A}(A^+:B^-)$，即 (6) 的空间反射。四项都只按 $A$ 的长度计费。(7) 证明了有界整开口的 (1)。原矩形可用稍大的带平顶的折线整开口盖住，链式移去多给部分即可。

如要一次读出**无限长**的两侧整带，取 $A$ 也是整带，先只在 $-M<x<K+M$ 内保留 $B$，记为 $B_M$。令 $T_M$ 为 $B$ 在此范围以外的负侧。$D_M=D\vee T_M$ 正是有限两端使用的底。由链式，
$$
       \delta_D(A:B_M)\le\delta_D(A:T_M)+\delta_{D_M}(A:B_M).
$$
对首项令 $P_h=\{z<-h\}$，则 $P_h\subset D$，而 $D\vee A\subset P_h\vee E$，其中 $E=\{-2<x<K+2,\ -h<z<h\}$。由 (3) 用以 $z=-h$ 为底线、半径为 $M/10$ 的正比框，$M\gg K+1$，得
$$
           \delta_D(A:T_M)\le c(P_h,P_h\vee E;T_M)
                                      \lesssim h/M .
$$
固定底 $D$，$B_M$ 递增生成 $B$，对 $A$ 的每个有限输出使用互信息的递增连续即可送 $M\to\infty$。一般额外条件仍按两端扩大处理。

## 只在一张大框内预读

若 $A,B$ 都在 $|x-x_0|<R$，$R\ge 2$，且只在框 $|x-x_0|<4R,\ |z|<2R$ 内取上述平直条件，其余框外允许另给任意平面开片或加到远端，则 (1) 的右边多付 $C h/R$ 即可。这里 $B$ 指框内指定的端片，正负两侧均允许。

确实先取满框的底 $D_0$，即框的负半部删去 $A^-,B^-$，把框外全部记为 $Z$，则 $D=D_0\vee Z^-$。先给 $B$ 再给全部 $Z$，又单独把 $Z^-$ 加在 $B$ 以前，得
$$
          \delta_{D_0}(A:B\vee Z)
                 =\delta_{D_0}(A:B)+\delta_{D_0\vee B}(A:Z),
   \qquad
          \delta_{D_0}(A:B)
                 \le\delta_{D_0}(A:Z^-)+\delta_{D}(A:B).
$$
两处框外误差均至多 $C h/R$。具体地，将中央高 $2h$ 的完整条 $E$ 在 $|x-x_0|<R$ 内读出，取框内负半部扣去 $E^-$ 作底 $D_*$。则两个误差均不超过 $\delta_{D_*}(E:Z)$。这由 $D_*\subset D_0\subset D_0\vee A\vee B\subset D_*\vee E$ 及包含单调性得到。原格真空的该条费用用[双侧薄带 (1)](../secant/rim.md#结论)，取 $g=0$ 和固定 $\delta$，改为保留 $|z|<2R$ 的框只改变固定几何常数，或直接将上、下半条分别用[原格薄口 (1)](../armmotion/window.md#一次给定任意远区)及纯性。把上界交给物理网时，$D_*$ 是有界折边域，有精确对偶，故[单侧传递 (3)](../cofinal/conditional.md#有隙条件信息)适用，$Z$ 可先只取有界的框外端片再耗尽。最后把这两份误差和全平面 (1) 相加。若有额外条件，只须按链式从扩大的两端移回。

## 不等厚度和任意长的斜翼

以下将 (1) 改进为无长度因子的版本。取 $0<a\le b$，$b$ 充分小，先让 $I=[0,K]$，$K\ge1$ 任意。允许
$$
       A\subset\{x\in I,\ |z|<a\},\qquad
       B\subset\{\operatorname{dist}(x,I)>1,\,
                         |z|<b(1+\operatorname{dist}(x,I))\}.
$$
底仍为 $D=P\setminus(\overline{A^-}\cup\overline{B^-})$。有
$$
            \boxed{\qquad \delta_D(A:B)\le C ab .\qquad}            \tag{8}
$$
这里 $C$ 与 $K$ 及两端截断长度无关。特别包括任意长平行薄片。还包括一次读取
$$
          A=\{x>1,\ |z|<a\},\qquad B=\{x<0,\ |z|<b(1+|x|)\}
$$
及其有界子端，或以两片内任意部分作为附加条件。此处沿用上文的开片与拼合约定。

**长框。** 在 (2) 令 $d_0=K+1$，则右端可改为 $C_{l,L}d$。仍用两端加斜边的平顶梯形，四处折点都只需固定半径的估计。在平顶上离开四处固定邻域后，根的上下条件各自含有与水平线相切的半圆盘，半径可取
$c n(1+\operatorname{dist}(x,\partial I))$，这里 $x\in I$，$n$ 是格单位的间隙，$c$ 充分小。故两侧根增量之和沿平顶的积分至多
$$
       \frac C n\left(1+\int_0^K
                       \frac{dx}{(1+\min(x,K-x))^2}\right)
                            \le C'/n .
$$
再对总长 $dn$ 的高度积分即得。此处只用[半圆盘上盖](../selection/bootstrap.md#用一只钝角模板估计半圆盘)。后面两张类空面均可取这个深度，$I^L,I^l$ 不变。

**两张面。** 在前面 (4) 的证明中改取 $\lambda=1024 b,\ H=2a$，两份薄口的 $d$ 分别为 $3\lambda a$ 和 $2\lambda a$。所有核对照用，因 $H/(2\lambda)\le1/1024$，并且在第二张面的下半框，$(-q)v$ 的上界与框深无关。只须另查远端点与两只长框的类空间隔。令 $d_x=\operatorname{dist}(x_B,I)>1$，远端纵坐标为 $y$，$|y|\le b(1+d_x)$。无论 $w$ 多大，
$$
   \begin{aligned}
       (\lambda w-y)(w/\lambda-y)
         &\ge -(\lambda+\lambda^{-1})^2 y^2/4 ,\\
       (w/\lambda-y)(H+\lambda w-y)
         &\ge -\big((H-y)/\lambda-\lambda y\big)^2/4
                                               + y^2-Hy .
   \end{aligned}
$$
两项都大于 $-d_x^2/100$，而横向距离至少 $d_x/2$。这同时保证 (6) 所需的远端与负半框对易。用加深后的 (3)，再照 (5)–(7) 作两次加入或互补，得任意有界截断的 (8)。有限折线盖住竖直端边时允许留任意小的固定横向余量，间隔和 $a,b$ 只改固定倍数。

**无穷截断。** 以右侧无限平带和左侧无限斜翼为例。固定两端任意有界子片 $A',B'$，先只把条件中扣掉的两条负带截到 $|x|<M$，所得底 $D_M=D\vee T_M$，$T_M$ 为新增的远端负带。按链式，
$$
        \delta_D(A':B')\le \delta_D(A':T_M)+\delta_{D_M}(A':B').
$$
第二项由有界截断版上盖。第一项为 $O(a/M)$。具体取 $R=M/4$ 及[两端有余量的框](../secant/rim.md#结论)，取 $g$ 为 $D$ 的真实上沿，在 $[-2R,-R]$ 上仿射，在 $[R,2R]$ 上为常数。中央允许两处竖直截断。$|g|\le R/2$，两端的导数模均为零。取 $|x|<R$ 内以 $g$ 为中心、高度上下各 $3a$ 的条作测试，$M$ 大时含 $A'$。框内负侧扣去该条为条件，框外全部为另一端。其原格费用不超过 $C a/M$，由[有界条件片的单向传递 (3)](../cofinal/conditional.md#有隙条件信息)给同一物理上盖。这里条件片可取折边域；若上沿有竖直截断，沿竖边拼合用直缝删除。把测试中原来属于 $D$ 的部分及框外相应部分转回条件，即给第一项。令 $M\to\infty$，再用每一端的有界片耗尽和有限输出逼近。固定有限 $I$ 时若 $B$ 需两端无限斜翼，同一证明在大框两端各用一段仿射上沿。至此得到全式 (8)。
