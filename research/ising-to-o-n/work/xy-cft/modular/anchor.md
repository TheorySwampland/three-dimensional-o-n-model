# 同时固定两处切点的圆周扫掠

**原格定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$，沿用[圆盘与直臂](sweep.md)、[平行双肩](fillet.md)的转动平移平均。下面给 Ising II [单侧上界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Geometry/LoopOneSide.lean)所需的[拱顶比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Loop/Anchor/Reading.lean)。对两个半径的和固定后，整个切点间的双肩图形单调移动。一端用一次直臂接触，另一端直接保留平边。误差只用实际压强的尺度代价。

## 结论

记 $T=R+r$，$1/2\le R/r\le 2$，$0<b\le1/16$。记 $D_*(r)=D(r)-\pi r s_*$，$X,Y,E$ 为[原格直臂读数](variation.md#单个开角)，$E(\log r)=E_r(r)$。采用[平均矩形](mean.md)的 $V_j$，可加固定相邻级及该处阶梯代价而不改变前缀界。置 $V(t)=V_{\lfloor t/\log2\rfloor}$，负半轴取一。用[力和作功](fillet.md#公式)定义
$$
       U_b(r,R)=\frac{D_*(r)+D_*(R)}2+\pi T I_b(r,R) .
$$
则有非负可测的 $A_b(r,R)$ 使
$$
\boxed{\begin{aligned}
 U_b(r,R)&\le C V(\log T)+\frac{D_*(r)-D_*(R+2r)}2
                     +3\pi Y(\log r)+12\pi W_b(r,R)+\pi A_b(r,R),\\
 \int_{T/3}^{2T/3} A_b(r,T-r)\,\frac{dr}T
        &\le C b^{-1} E(\log(T/8))+
                 C b^{-2} V\big(\log[T(1-\cos b)]\big).
\end{aligned}}                                                       \tag{1}
$$
$C$ 无须依赖角度。第一行系数 $12\pi$ 前的作功按定义已除以 $b$。由 $I_\theta$ 的单调性，开角均值 $M_b$ 也有同一上界。

## 一排方格

对边长 $a\in[m,2m]$、$m=2^j$ 的方格，[阶梯条件](../entropy/turn.md#一类不需要任意背景的条件)在共同转动平移平均后，同整个九格以外纯化系统的条件信息至多为 $C V_j$。这里允许实边长。确实该页推导只用固定长宽比的矩形割线、两臂比较及平移和反射。边长在 $[m,8m]$ 的矩形，每条边的每单位增量均在 $s_*\pm C V_j/m$ 内，下界由条带率，上界用从 $m/2$ 到 $m$ 的割线。把[两个臂和一个中央矩形](../entropy/corner.md#两个臂与一个中央矩形)中的 $J_1(a)=J(a,a;a,a)$ 与二进尺度比较，先把端臂加长、再逐边扩大中央矩形，下降至多 $C V_j$，因对齐三矩形只付上述割线。因此
$$
       J_1(m)-C V_j\le J_1(a),\qquad
       J_1(2a)\le J_1(4m)+C V_j .
$$
两次二进增量均已计入 $V_j$。由阶梯估计得断言。$0<a<1$ 时直接用中央格点数的均值乘两倍单点熵。

## 双肩与圆周的共同上沿

用符号
$$
            L=T\sin b,\quad H=T(1-\cos b),\quad d=T/8 .
$$
置 $c=(0,R)$，令 $K_{r,\psi}$ 为半径 $r$ 的开圆盘沿
$$
            c+T(\sin u,-\cos u),\qquad b-\psi\le u\le b
$$
的扫过区，$\pi/2\le\psi\le3\pi/2$。终点圆盘中心为 $(L,H-r)$。在[双肩转平](fillet.md#转平两端)的坐标上，取翻转横轴并平移后的联合图形 $J_r$，即 $y<f_r(x)$，其中
$$
 f_r(x)=\begin{cases}
 0,&x<0,\\
 R-\sqrt{R^2-x^2},&0\le x\le R\sin b,\\
 H-r+\sqrt{r^2-(L-x)^2},& R\sin b\le x\le L,\\
 H,& x>L.
 \end{cases}                                                       \tag{2}
$$
在行进方向的前弧上从内切点读 $\phi$，即
$$
       z_\phi=(L-r\sin(b-\phi),\,H-r+r\cos(b-\phi)) .
$$
故 $0<\phi<b$ 时，$z_\phi$ 在 (2) 的第三段。同一根处孤立肩的条件含有整个终点圆盘。

记 $m=\lceil L/H\rceil$。设
$$
 Q=[L-(m+1)H,L+H]\times[-H,2H],\qquad
 D_0=D_d+(L,H-d).
$$
此处 $D_d$ 以原点为中心。对所有 $\psi$，有下列包含，边界零测约定从略。

* $D_0$ 在终点圆盘内。在 $Q$ 内 $x\le L$ 时，$y<f_r(x)$ 的点都在 $K_{r,\psi}$ 中。
* $D_0$ 在 $J_r$ 内。$x<0$ 处用 $L^2>2dH$，$0\le x\le R\sin b$ 处用终点圆盘同内圆盘相切及该段横坐标，余下由圆盘包含即得。

第一项中 $x\le R\sin b$ 时，$-2H\le x\le R\sin b$，且 $\rho=|(x,y)-c|$ 满足 $R<\rho<T$。从向下方向量起的极角在 $[b-\pi/2,b]$ 内，故所用点在相应盘内。$R\sin b\le x\le L$ 时用终点圆盘本身，其下沿低于 $-H$。

## 一次接触和一排阶梯

固定 $T,b$，让 $r$ 从 $r_-=T/3$ 增至 $r_+=2T/3$，$R=T-r$。在 $0<x<L$ 上 $f_r$ 严格升高，因为两段在会合点一阶相接，且导数依次是
$$
              \frac R{\sqrt{R^2-x^2}}-1,\qquad
              \frac r{\sqrt{r^2-(L-x)^2}}-1 .
$$
在 $z_\phi$ 处的移动面积元恰为 $r[1-\cos(b-\phi)]\,dr\,d\phi$。在同一个 $Q$ 中取
$$
 \begin{aligned}
   B&=D_0\cup\{(x,y)\in Q:x<L,\ y<f_{r_-}(x)\},\\
   U&=\{(x,y):0<x<L,\ f_{r_-}(x)<y<f_{r_+}(x)\},\\
   F&=\{(x,y)\in Q:x\ge L,\ y<H\}\setminus D_0 .
 \end{aligned}
$$
记 $Z$ 为 $Q\cup D_0$ 的整个纯化系统。先有
$$
                 I(U:F Z\mid B)
         \le 8E(\log d)+ C b^{-1} V(\log H) .                      \tag{3}
$$
事实上，先读 $F$，将 $B\setminus D_0$ 并入 $U$ 作上界。两侧分别在从 $D_0$ 向左、右扫长度 $4d$ 的两翼中。因为 $H-2d<-H$，且 $L+2H<4d$，在所在侧沿水平方向移动盘心直至同横坐标即可覆盖。两翼在 $D_0$ 之外不交。[直臂凹性](sweep.md#直臂)给
$$
                 I(U:F\mid B)
                   \le 2E_d(4d)-E_d(8d)\le 8E_d(d).
$$
再读 $Z$。把 $[L-mH,L]\times[0,H]$ 里的已有条件移入 $U$，再把测试扩大到这个长方形。它外面一圈宽 $H$ 的条件恰为底行和右侧一格，顶行和左侧一格全空。对 $D_0$ 在方框内的部分使用 $D_0\subset J_{r_-}$。由右向左依次加入 $m$ 格，每次东、南、东南已填，西、北、西北未填，用上节的一格界即可。由 $m\lesssim b^{-1}$ 得 (3)。

沿 $r$ 的次序加入 $U$。在到达 $z_\phi$ 时，$B$ 与已加部分都在 $K_{r,\psi}$ 内，而再加 $F$ 和整个外部后包含了 $J_r$ 中所有其它格点。用[双肩的互补增量](complement.md#无限轮廓的互补增量和两端的斜率)将 (2) 的 $p$ 换成 $h$。于是定义
$$
 A_b(r,T-r)=T r\int_0^{b/2}\sin\phi\,
        \sup_{\pi/2\le\psi\le3\pi/2}
            [h(K_{r,\psi},z_\phi)-p(J_r,z_\phi)]_+\,d\phi .
$$
上确界只需 $\psi=\pi/2$，故可测。逐点展开 (3) 得
$$
 \begin{aligned}
   \int_{T/3}^{2T/3} A_b(r,T-r)\,\frac{dr}{T}
       &\le C b^{-1} I(U:F Z\mid B).
 \end{aligned}                                                       \tag{4}
$$
确实在所读的半弧，$\sin\phi/[1-\cos(b-\phi)]\le C/b$。每个点的两项条件熵之和按弱单调性非负。较小条件包含在当前扫过区内，较大条件一侧可用反序未加部分的增量上盖 $-h(J_r,z_\phi)$。平移积分正给上述面积元。两圆弧相对于任一非零格位移只在有限点相交，同一段不可能重合，两段曲率方向相反。交点随 $r$ 仅扫有限段代数曲线，故没有正测度的并列进入。这样得到 (1) 的第二行。

## 扣除一侧读数

沿半径 $T$ 的圆周取两段相反的四分之一初始圆弧，每一段再向前走半圆。用[相反两弧扫掠](../../ising-ii/sweep.md#一次整圆运动)的交并式。圆盘半径取 $r$。相反的两段四分之一扫过区隔着宽
$2(T/\sqrt2-r)\gtrsim T$ 的空带，故交并式仍成立。两初始区可用同一转角的矩形以正比例间隙隔开，内半径 $R$ 的圆盘与半径 $R+2r$ 的圆盘外部也可用两层正方形隔开。由[矩形对整个外部](mean.md#共同的尺度代价)，两处互信息的总和至多为 $C V(\log T)$。因此 $D(R)+D(R+2r)$ 的上界为两次新增半圆所付的熵加这项代价。

沿任一新增段，在当前圆心位置，过去弧的角度为 $\psi\in[\pi/2,3\pi/2]$。从向内法向起把前半圆参数化成 $0<\phi<\pi$。首次进入的面积元为 $T r\sin\phi\,d\phi\,d\psi$，两次的 $\psi$ 总长为 $2\pi$。没有重复进入，因为圆心同某点距离小于 $r$ 的角段长至多 $2\arcsin(r/T)<\pi/2$。除去零测的切点及并列进入，每一项增量都按 $h(K_{r,\psi},z_\phi)$ 计算。各项先放大到终点盘的 $h_D$，从中只在 $0<\phi<b/2$ 扣除真实的非负差。由 (4) 中所用的定义，得到
$$
  D(R)+D(R+2r)
      \le 2T D'(r)+C V(\log T)+2\pi A_b(r,R)
         -2\pi T r\int_0^{b/2}\sin\phi\,[h_D-p(J_r,z_\phi)]\,d\phi .
$$
在终点盘相同的孤立肩上 $p\le h_D$，由包含及 $p\le h$。换到[水平力](fillet.md#公式)的高度变量，半弧正给 $dy=r\sin\phi\,d\phi$。剩余高度的作功权至少 $\tan(b/4)\ge b/4$。所以
$$
 r\int_0^{b/2}\sin\phi\,[h_D-p(J_r,z_\phi)]\,d\phi
              \ge I_b(r,R)-4 W_b(r,R)/r .
$$
在上一式中扣去 $2\pi T s_*$，用
$D'(r)-\pi s_*=\pi(Y-X)(\log r)/r$ 和 $T/r\le3$ 得 (1) 第一行。
