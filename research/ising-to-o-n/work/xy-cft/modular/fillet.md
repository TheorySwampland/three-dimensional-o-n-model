# 由平行双肩的一个熵差得到两种变分

**原格定理，研究推导待复核。** 在 $\beta_\chi$ 自由 XY，证明 Ising II [开角均值的半径变分恒等式](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Loop/ForceBox.lean)。先将两条末射线转平，再给联合区域取一个大矩形截断。转动开角和移动一个半径在同一个有限熵上进行，远端各只多一个可写成全微分的直角项。证明不需压强均值条件，也不需给定任意实角背景。

## 公式

记 $D_*(R)=D(R)-\pi R s_*$，$D$ 为[平均圆盘熵](sweep.md)。对 $R,r>0$ 和 $0<b\le1/16$，取[双侧力平衡](force.md#平面轮廓)的两肩同开角 $b$。记
$$
 \begin{aligned}
   d_{R,r,b}(y)&=p(A,z_{-y})-p(J,z_{-y}),\qquad
   I_b(R,r)=\int_0^\infty d_{R,r,b}(y)\,dy,\\
   y_R(\phi)&=R(1-\cos\phi),\\
   v_{R,b}(y_R(\phi))&=\tan(\phi/2)\quad(0\le\phi\le b),\qquad
   v_{R,b}(y)=\tan(b/2)\quad(y>y_R(b)),\\
   W_b(R,r)&=\frac{R}{b}\int_0^\infty v_{R,b}(y)d_{R,r,b}(y)\,dy .
 \end{aligned}
$$
$W_b$ 是[一侧作功除以开角](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Loop/ForceWork.lean)，非负且不超过 $R I_b(R,r)$。设 $h_D=h(D_R,z)$，$|z|=R$，$X,Y$ 为[条带和直臂](selection.md#前缀和尺度)的原始读数，满足 $Y(\log R)-X(\log R)=R(2R h_D-s_*)$。定义
$$
 \begin{aligned}
   \Delta_b(R)&=2R^2\int_0^b
      [\cos\phi-1+\tan(b/2)\sin\phi]
            [h_D-p(A,z_{-y_R(\phi)})]\,d\phi,\\
   G_b(R)&=\frac{2\tan(b/2)}{b}[Y(\log R)-X(\log R)]
                       -\frac{\Delta_b(R)}b,\\
   M_b(R,r)&=\frac{D_*(R)+D_*(r)}2+
                    \frac{\pi(R+r)}b\int_0^b I_\theta(R,r)\,d\theta .
 \end{aligned}
$$
则 $M_b$ 在各自的对数半径上局部绝对连续，对固定另一半径有
$$
 \boxed{\quad
    \partial_{\log R}M_b(R,r)=\frac{\pi}{2}G_b(R)+\pi W_b(R,r).
 \quad}                                                             \tag{1}
$$
导数取几乎处处，右侧在每个紧区间可积。第二个半径的式子将 $R,r$ 交换。特别地，对任意两个端点，将右侧在它们之间积分得实际差值。

## 转平两端

将 $J$ 顺时针转 $b$，用转过后的横纵坐标 $u,w$。所得图形是 $w<g(u)$。左段的弧取 $0\le\theta\le b$，
$$
           (u,w)=R(\sin\theta-\sin b,\ \cos\theta-\cos b).
$$
它向左以水平线 $c_-=R(1-\cos b)$ 继续。右段用同一式子换 $R$ 为 $-r$，向右接 $c_+=-r(1-\cos b)$。$b=0$ 时规定 $g=0$。记 $Q_L=(-L,L)^2$，置
$$
    E_L=S(Q_L\cap\{w<g(u)\})-S(Q_L\cap\{w<0\})
                                       -\tfrac{s_*}{2}(c_-+c_+).
$$
以下证明 $E_L$ 有极限 $E$。在任一参数段上，若 $\tau$ 为 $b$ 或 $R$，则极限的变化等于下面右端的积分，
$$
          \partial_\tau E=\int_{\mathbb R}
                      p(J_{\rm rot},(u,g(u)))\,\partial_\tau g(u)\,du .
                                                                    \tag{2}
$$
从 $b=0$ 时 $E_L=0$ 和第一条路径得极限存在，再走第二条路径。开角与半径都只在固定紧区间中变化，半径离零有正距离。

先在足够大的固定矩形中沿一条路径逐点加入或移走，格胞平移积分给出右侧的有限条件版本，不过用 $h(Q_L\cap J_{\rm rot},z)$ 且要减去 $\tfrac{s_*}{2}\partial_\tau(c_-+c_+)$。确实 $\partial_\tau g$ 有界，每个横坐标上图形随参数分半段单调，下文直接计算其速度。圆弧与射线的并列同[两端扫过区](pivot.md#扫过区的代价)只涉及零测放置。具体地，一条水平射线与另一条的平移重合需要固定的纵投影，或只在孤立参数发生，圆弧交点则沿分段光滑曲线运动。静止部分无需计入。利用有号面积元 $\partial_\tau g\,du\,d\tau$，进入和离开可合并成同一行积分。

固定参数，将线积分分为中央紧段、两端各一段长 $a$ 的端段和中间剩余的直线。中央紧段取极限时用内部穷竭。所得 $h$ 等于 $p$，由[无限轮廓的互补增量](complement.md#平行的两端)，把 $u,w$ 换轴反射即可。端段从截线向内读，对每个固定 $a$，所得增量的积分趋于 $\int_0^a h(W_0(t),0)\,dt$。这是[微倾比较](trapezoid.md#给端部留一个微倾余量)的平行尾情形，远处的高度偏差有界，只在距端段至少 $L/2$ 处出现，有限的下截边不影响局部穷竭。两端 $\partial_\tau g$ 分别为 $\partial_\tau c_\pm$。在剩余直线处，单侧根增量绝对值至多为
$$
        B_0\big(\min(|u|/2,L-|u|)\big)
$$
其中 $B_0$ 为[可积的半圆盘增量](trapezoid.md#半圆盘的可积性)，中央紧段已取足以含住两倍长度的非直部分。故使中央紧段和 $a$ 一起增大时，这些剩余项一致趋零。两端留下的常数各为 $s_*/2$，恰与 $E_L$ 中所减的项抵消。上述分解也给出参数段上一致的积分绝对值上界，因而可对参数积分使用支配收敛，证明 (2)。

## 改变开角

左弧的原圆心角是 $\phi=b-\theta$。在固定的 $u$ 处，隐式求导给
$$
        \partial_b g(u)=R\,\frac{\sin\phi}{\cos\theta},
               \qquad |du|=R\cos\theta\,d\phi.
$$
所以 $\partial_b g(u)\,|du|=R\,dy_R(\phi)$。在左水平线上 $\partial_b g=R\sin b$，而原高度差为 $\sin b\,|du|$。右侧同样是负的 $r$ 乘原高度差。因此
$$
     \partial_b E
        =R\int_0^\infty p(J,z_{-y})\,dy
                    -r\int_0^\infty p(J,z_y)\,dy .
$$
用[两段积分 (2)](complement.md#无限轮廓的互补增量和两端的斜率)，两处仿射斜率均为 $\cot b$，所以孤立读数的积分分别为 $\pm s_*(1-\cos b)/2$。再用力平衡，得
$$
       \partial_b E=(R+r)[s_*(1-\cos b)/2-I_b(R,r)] .
$$
由 $E=0$ 于 $b=0$，积分得到
$$
       (R+r)\int_0^b I_\theta(R,r)\,d\theta
          =(R+r)\tfrac{s_*}2 (b-\sin b)-E .                         \tag{3}
$$

## 改变一个半径

只改 $R$，右半段不变，左弧在固定 $u$ 处有
$$
       \partial_R g=\frac{1-\cos\phi}{\cos\theta},\qquad
       \partial_R g\,|du|=v_{R,b}(y_R(\phi))\,dy_R(\phi).
$$
左水平线对应 $\partial_R g=1-\cos b$，给同一公式。故
$$
   \partial_R E=\int_0^\infty v_{R,b}(y)\,p(J,z_{-y})\,dy .
$$
把 (3) 代入 $M_b$，利用 $D'(R)=2\pi R h_D$，得到
$$
   \frac{1}{\pi R}\partial_{\log R} M_b
      =R h_D-\frac{s_*\sin b}{2b}
         -\frac1b\int_0^\infty v_{R,b}(y)\,p(A,z_{-y})\,dy
         +\frac{W_b(R,r)}R .                                        \tag{4}
$$
令 $m=\tan(b/2)$。因 $m-v_{R,b}$ 只在弧上非零，
$$
  \int_0^\infty(m-v_{R,b})\,dy=R(2m-b),\qquad
  \frac{\Delta_b(R)}{2R}
      =\int_0^\infty(m-v_{R,b}(y))[h_D-p(A,z_{-y})]\,dy .
$$
再用 $\int_0^\infty p(A,z_{-y})\,dy=s_*(1-\cos b)/2$ 和 $m(1+\cos b)=\sin b$，(4) 的前三项合成 $G_b(R)/(2R)$。这就是 (1)。
