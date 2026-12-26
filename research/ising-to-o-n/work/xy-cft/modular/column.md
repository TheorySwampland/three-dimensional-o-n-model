# 双臂与无限肩的直接比较

**原格定理，研究推导待复核。** 在 $\beta_\chi$ 自由 XY 的[时间零面](../../ising-ii/plane.md)上，直接控制 Ising II [双臂的角缺额](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Inner/Far/Gap.lean)。所用的条件互信息在未测量的格点态上计算。通过将[长前沿的两个端面](rail.md)置于远端倾斜留下的空隙内，可以省掉对任意已钉扎背景的估计。

## 量和界

对平面 Borel 区域 $E$ 和点 $z$，把原格原点放在 $z$，用均匀方向放置其余格点。记 $h(E,z)$ 为给定落在 $E$ 内的其余格点后原点的熵增量，再取方向平均。无限条件用有限穷竭，递减有界，绝对值至多为单点熵。对联合 Borel 的区域族，有限穷竭逐项可测，故平均后也是可测函数。置
$$
 p(E,z)=[h(E,z)-h(E^c,z)]/2,\qquad
 h(E^c,z)\ge -p(E,z).
$$
后式由弱单调性。两种读数关于 $E$ 都反单调，且在同时刚性运动下不变，反射用原格镜面对称。

取 $0<\lambda\le10^{-6}$，$0<b\le\lambda/4$，$r>0$。记
$$
 \begin{gathered}
 a=b^{13/12}/100,\qquad w=3\lambda/8,\qquad
 q=\lambda^{1/3}/32,\qquad M=8b^{-1/3},\\
 u_\eta=(\sin\eta,\cos\eta),\qquad
 v_\eta=(\cos\eta,-\sin\eta),\qquad z_\theta=r u_\theta.
 \end{gathered}
$$
用开圆盘 $D_r$ 作
$$
 \begin{aligned}
 P&=D_r+[-Mr,0]v_a,&
 R&=\bigcap_{\eta\in\{a,w,-q\}}(D_r+[0,Mr]v_\eta),&
 Q&=P\cup R,\\
 A&=\{(x,y): y<f(x)\},&
 f(x)&=\min_{0\le\eta\le\lambda/2}(r\sec\eta-x\tan\eta).
 \end{aligned}
$$
$A$ 是左肩作水平反射并上移 $r$ 后的图形。$f$ 依次为常值 $r$、上半圆和支撑直线，两处分点为 $0,r\sin(\lambda/2)$。用 $I=(b,\min(2b,\lambda/4)]$，置
$$
             B_{\lambda,b}(r)=r^2\int_I[h(Q,z_\theta)-p(A,z_\theta)]_+\,d\theta .
$$
取 $m=2^j,d=2^l$ 依次为不超过 $r/16,\,2^{-14}r b^{3/4}$ 的最大二进幂。当 $d\ge1$ 时，以[平均矩形的同一序列](mean.md#共同的尺度代价)计费有
$$
 \boxed{\qquad 2b B_{\lambda,b}(r)
       \le C\big[b^{2/3}V_j+b^{1/4}V_l\big].\qquad}                 \tag{1}
$$
当 $d<1$ 时只用单点界 $2b B_{\lambda,b}(r)\lesssim r^2 b^2$。故对所有 $N\ge0$，
$$
      \sum_{n=0}^N \sup_{2^n\le r<2^{n+1}}2b B_{\lambda,b}(r)
                \lesssim b^{1/4} P_N .                              \tag{2}
$$
确实小半径部分按几何数列求和至多 $C b^{1/2}$，其余部分每个 $l$ 或 $j$ 最多用两次。$P_N$ 无条件至多 $C2^{\gamma N}$，$\gamma<1$。在[压强均值条件](../entropy/mean.md)下至多 $C(N+1)$。

## 将前沿夹在两者之间

只须证明 (1)。取横坐标 $[-X,Y)$，其中
$$
          X=rb^{-1/3},\quad Y=r\lambda^{-1/3},\quad W=X+Y.
$$
在两端从外向内各留宽 $d$ 的两栏，外栏为 $A_i$、内栏为 $B_i$。沿用[前沿](rail.md#几何和结论)的记号，取 $y_-=r/2,\ y_+=3r/2,\ u=d/2$。中央高度用 $f$，左、右的 $B_i$ 高度分别用 $p_1=r+d$ 和 $p_2=f(Y)+d$，$A_i$ 高度为各自的 $p_i+k_i$，$2d\le k_i\le 3d-u$。所有调整过的高度均在 $[f(x),f(x)+4d]$ 中，因为 $|f'|\le\tan(\lambda/2)$。上下的截断余量大于 $2m$。

将 $T_0$ 按高度超过所在位置轮廓的差 $s\in[0,u)$ 从小到大加入一侧，并在另一侧用相反次序。对任一时刻 $s$ 同时向下平移 $s$，有以下两个包含。

* 下方条件，包括 $L$、两根外栏的全部增量 $T_1,T_2$、$T_0$ 中已经加入的部分，包含在 $Q$ 内。
* 上方条件，包括前沿上方的剩余矩形部分及 $T_0$ 中尚未加入的部分，包含在 $A^c$ 内。

第二点由调整过的轮廓处处不低于 $f$。第一点中平移后的点 $z=(x,y)$ 满足 $y\ge r/2-u$，$\lvert z\rvert<Mr$，且除端部四栏外 $y<f(x)$。端部允许 $y\le f(x)+5d$。

1. $x\le0$ 时，$v_a\cdot z\le0$。有 $-r<u_a\cdot z<r$，下界用 $X\sin a\le r/100$，上界在左端两栏用
    $$
                   (X-2d)\sin a\ge r b^{3/4}/300>5d .
    $$
    故 $z\in P$。
2. $x>0$ 时，对 $0\le\eta\le w$ 均有 $u_\eta\cdot z<r$。只需核对右端两栏。此处 $x\ge Y-2d$，故
    $$
       r\sec\eta-x\tan\eta-f(x)
          \ge x\lambda/8-r\lambda^2
          \ge r\lambda^{2/3}/16>5d.
    $$
    若 $v_\eta\cdot z<0$，则有 $\eta'\in[0,\eta]$ 使 $v_{\eta'}\cdot z=0$，从而 $\lvert z\rvert=u_{\eta'}\cdot z<r$。否则点落在沿 $v_\eta$ 的长条中。对 $-q$，有 $v_{-q}\cdot z>0$ 且 $-r<u_{-q}\cdot z<r$，因为 $Yq=r/32$ 且 $0<y<r$。故 $z\in R$。

## 从窄带信息读出角积分

按上述次序展开[条件互信息](rail.md#整体的比较) $\mathcal L$。每个新增格点的两份条件互不相交，它们的熵增量之和非负。几乎必然没有并列时刻。事实上对每个非零格位移，两个轮廓片段在位移后高度相同的横坐标只有有限多个，除非两条线段共线，后者只排除有限多个转角。对可数个位移积分即可。

仅保留中央弧 $x=r\sin\theta,\ \theta\in I$ 上的新增点。对给定方向作格胞平移积分，依次以新增点为原点，用平移不变性将对格点的和化为对新增点位置的 Lebesgue 积分。其面积元是 $dx\,ds$。平移 $s$ 后新增点恰为 $z_\theta$。由刚才的包含和强次可加，方向平均后的增量和至少为
$$
         h(Q,z_\theta)+h(A^c,z_\theta)
                       \ge h(Q,z_\theta)-p(A,z_\theta) .
$$
对无界区域的比较只需将有限条件先包含在某个有限穷竭中再取极限。与原有非负性合用，得
$$
             \mathcal L\ge\frac{u r}{2}
                  \int_I[h(Q,z_\theta)-p(A,z_\theta)]_+\,d\theta .
$$
这里用到 $\cos\theta\ge1/2$，整个弧都远离两端四栏。右侧与两个端部的错位无关。对左侧取错位平均，用[两端上界 (2)](rail.md#几何和结论)得到
$$
            2b B_{\lambda,b}(r)
              \lesssim br\left(\frac{W}{m^2}V_j+\frac{V_l}{d}\right).
$$
代入 $W\le2rb^{-1/3},\ m>r/32,\ d>2^{-15}rb^{3/4}$ 即得 (1)。
