# 固定第二端点的转动与水平力上界

**原格定理，研究推导待复核。** 在自由 XY 的 $\beta_\chi$，取[两侧平衡 (1)](force.md#平面轮廓)的双侧读数 $e=p$，两边为圆弧接切线，开角分别是 $\beta,\gamma$，半径为 $R,r$。记共同的力为 $I(R,\beta;r,\gamma)$。有
$$
 \boxed{\quad 0\le (R+r)I(R,\beta;r,\gamma)\lesssim P_j,\qquad
        j=\max(0,\lfloor\log_2(R+r)\rfloor),\quad
        0<\beta,\gamma\le 1/16 .\quad}                               \tag{1}
$$
这里 $P_j$ 是[实际加权压强](mean.md#共同的尺度代价)。故无条件上界为 $O(1+(R+r)^{\gamma_0})$，其中 $\gamma_0<1$ 表压强增长的指数。若有[压强均值条件](../entropy/mean.md)，则为 $O(1+\log(2+R+r))$，特别满足 Ising II [水平力增长条件](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Loop/Growth.lean)在正半径上的要求。方法取自[旋转两肩的比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Loop/Turn/Gain.lean)，这里直接在两端收窄的有限矩形上估计条件互信息。

## 单调性

用下侧的读数，$r$ 增大时加上的 $U$ 缩小，$\gamma$ 增大时 $U$ 扩大，故 $I$ 对 $r$ 不增、对 $\gamma$ 不减。用上侧读数同理得 $I$ 对 $R$ 不增、对 $\beta$ 不减。这些包含可用圆盘的支撑线描述直接得到。转半周并取补集得 $I(R,\beta;r,\gamma)=I(r,\gamma;R,\beta)$。力的可测性由区域的联合可测及根读数的有限穷竭给出。故只须处理 $R\ge r$，并允许用较小的下侧半径和较大的两个开角作上界。

## 两端不动的圆弧

先用无量纲坐标，横向和纵向均取原坐标的反向。下侧的圆弧加射线在这张图上从原点向右上方走。半径为 $\rho$，开角为 $b$ 时，沿弧的点为
$$
      (X,Y)=\rho(\sin\theta,1-\cos\theta),\qquad 0\le\theta\le b .
$$
$A$ 是边界上方的区域，在 $X<0$ 时由水平线继续。等价地，对所有 $0\le\theta\le b$ 要求
$$
          Y\cos\theta-X\sin\theta>-\rho(1-\cos\theta).
$$

取 $b_0=1/8,\ \rho_0=3/4$。在末射线上固定横坐标为 $4$ 的点 $(4,k)$，即 $k=4\tan b_0-\rho_0(\sec b_0-1)$。其极角记为 $\alpha$，极径为 $D$，有 $0<\alpha<b_0,\ 4<D<5$。对小正参数 $t$ 令
$$
        b_t=b_0-2t,\qquad
        \rho_t=\frac{4\sin(b_0-t)-k\cos(b_0-t)}{1-\cos b_t}.
$$
这使图形逆时针转 $t$ 后的末射线仍通过 $(4,k)$。可固定常数 $\delta>0$ 使对 $0\le t\le\delta$ 同时有
$$
   b_t\ge1/16,\quad
   t<\alpha,\quad
   b_0-t>\alpha,\qquad
   1/2\le\rho_t\le1,\qquad \rho_t'\le-1 .
$$
最后一个由
$\rho'_0=(-4\cos b_0-k\sin b_0+2\rho_0\sin b_0)/(1-\cos b_0)<-1$
及连续性。

再将两点的连线转到水平，横纵坐标记为 $x,y$。下侧边界为
$$
     g_t(x)=\max_{0\le\theta\le b_t}
            \frac{x\sin(\theta+t-\alpha)-\rho_t(1-\cos\theta)}
                 {\cos(\theta+t-\alpha)} .
$$
$g_t(0)=g_t(D)=0$，在 $0\le x\le D$ 为凸函数，所有斜率绝对值至多 $\tan b_0<1/4$。所以
$$
           -\tfrac14\min(x,D-x)\le g_t(x)\le0 .
$$
在 $x>0$ 处，$J$ 和 $A$ 同为 $y>g_t(x)$。的确，若 $y\ge0$，转回原来的 $X,Y$ 后 $Y>0$。若 $y<0$，则 $X>0$。相反一肩新增的区域只可能在 $X<0,\ Y<0$，因为其开角也取 $b_t<\pi/2$。

在弧上，设 $\psi=\theta+t-\alpha$，对取到最大值的 $\theta$ 求偏导，得
$$
    \partial_t g_t(x)
      =\frac{x-\rho_t(1-\cos\theta)\sin\psi}{\cos^2\psi}
                     -\rho_t'\frac{1-\cos\theta}{\cos\psi}
      \ge x .
$$
在射线上则为 $(D-x)\sec^2(b_0-t-\alpha)$。两段在切点处一阶相接。因此开区间 $0<x<D$ 上高度随 $t$ 严格增加。记 $Y_t(x)$ 为该点在转动前的 $Y$ 坐标。对 $0<x<D/2$ 有
$$
                    \partial_t g_t(x)\gtrsim \partial_x Y_t(x) .     \tag{2}
$$
事实上弧上 $x=\rho_t(\sin\theta\cos(t-\alpha)-(1-\cos\theta)\sin(t-\alpha))\gtrsim\sin\theta$，且 $\partial_x Y_t=\sin\theta/\cos\psi$。射线上 $\partial_x Y_t=\sin b_t/\cos(b_0-t-\alpha)$，此处 $D-x>D/2$。

## 扫过区的代价

选 $R/2<M\le R$ 使 $MD=8d$，$d$ 为二进幂。先设 $d\ge1$。将上述图形乘 $M$，故两肩半径取 $M\rho_t$ 和 $r$，两开角都取 $b_t$，只将下肩用作活动边。以 $q_t(x)$ 表在点 $M(x,g_t(x))$ 读出的 $p(A)-p(J)$，实际图形先按上节转动。该值非负。扫过区在[两端收窄带](tent.md)内，从 $\delta$ 逆向到零，下侧图形逐点增加。几乎每个放置没有并列进入。两份边界在任一时刻由一个圆弧和一条射线组成，圆弧同非零平移像只有有限交点，线段重合只排除孤立的参数。其余交点随 $t$ 走过光滑曲线段，具体可用圆圆和圆线求交的公式并在根号为零处另计相切点。每个非零格位移只排除零测平移。由[有序通过 (2)](tent.md#有序通过)和面积换元得
$$
           M^2\int_0^\delta\int_0^D
                      q_t(x)\partial_t g_t(x)\,dx\,dt
                       \lesssim P_{\log_2 d}\lesssim P_j .            \tag{3}
$$

固定 $t$ 后，对 $x$ 积分时改用下侧高度 $M Y_t(x)$，即为[力定义](force.md#平面轮廓)中的变量。由 (2)，(3) 控制了至 $x=D/2$ 为止的那段力乘 $M$ 后对 $t$ 的积分。此后的读数已经在直线上，起始高度距相切点的高度至少为 $c M$，因为切点横坐标小于 $1/2$，射线的 $\partial_x Y_t$ 有正常数下界。因此高度 $s=M Y_t(x)$ 的剩余差至多为 $2B(c' s)$，用[半圆盘 (2)](trapezoid.md#半圆盘的可积性)同时估计两边的读数及其补侧。故
$$
            M\int_{c M}^\infty 2B(c's)\,ds\lesssim P_j .
$$
综上，
$$
     M\delta I(R,\beta;r,\gamma)
          \le M\int_0^\delta I(M\rho_t,b_t;r,b_t)\,dt\lesssim P_j .
$$
用到的只有单调性及 $b_t\ge1/16$。当 $d<1$ 时，可先把开角都增至 $1/16$，下侧有界高度用单点界，其余用可积的半圆盘界。此时 $R$ 有界，故同样得到 (1)。
