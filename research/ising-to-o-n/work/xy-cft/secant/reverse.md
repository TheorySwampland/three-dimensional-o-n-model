# 不等角的异号弧控制等角作功

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[同号双弧滑动](slide.md)的固定外支线和[异号力](join.md#两种力)。当两段弧转向相反时，较小角可以取较大角的一半。这样旋转后保留一份非零的净转角，可在同一个图形上相减两份半径导数。

## 两个开角

取 $0<v<u\le1/16$，左弧半径 $R$，先顺时针转 $u$，右弧半径 $r$ 再逆时针转 $v$。在两段接点处以切线为水平线，下方为图形 $J$。在右边用切线代替第二段得到 $A$。在左半段、包括左射线上设
$$
  I_{u,v}=F^-_{u,v}(R,r),\qquad
  W_{u,v}=\frac R u\int_{\rm 左}
          (1-\cos\phi)[h(A)-h(J)]\,dl ,
$$
其中 $\phi$ 是左侧切向相对接点的角。两角均取 $u$ 时沿用 $I_u,W_u$。定义
$$
 \begin{aligned}
       L_u&=(R+r)I_u,\qquad
       H_u=u^{-1}\int_0^u L_a\,da,\\
       H_{u,v}&=\frac{R+r}{v}\int_0^v I_{u-v+a,a}\,da .
 \end{aligned}
$$
令 $\mathcal E^-_{u,v}$ 为两段相切弧及其外射线的扣周长熵相对于两根外支线形成的尖角的差。这里两图的差有界，不要求其中之一包含另一图。记 $E_b(\log R)$ 为[孤立圆角](cap.md#孤立的圆角)的相同读数。则
$$
 \boxed{\begin{aligned}
    \mathcal E^-_{u,v}(R,r)
        &=E_{u-v}(\log R)-v H_{u,v},\\
    \partial_{\log R}\mathcal E^-_{u,v}(R,r)
        &=E'_u(\log R)-u W_{u,v}.
 \end{aligned}}                                                     \tag{1}
$$
导数取几乎处处，原函数局部绝对连续。

固定净转角 $u-v$，让右角从零增至 $v$。沿用[移动接点的投影 (3)](slide.md#刚性平移消去竖直分量)，对右弧用有号曲率 $-1/r$。该投影只用两端的切向，故对这只图形仍为零。两圆心之差为 $-(R+r)n$，其中 $n$ 为接点处外法向。右角增加时接点切向顺时针转动，因此两圆心速度之差为 $-(R+r)t$，$t$ 为接点切向。左侧扣曲率后的投影为 $+I_{u-v+a,a}$，因为与[同号式 (4)](slide.md#刚性平移消去竖直分量)相比，左侧的 $h(J)-h(A)$ 取反。故熵差导数为 $-(R+r)I_{u-v+a,a}$，从零到 $v$ 积分即首式。再只增大第一半径，扣除接点平移，左侧外法向速度为 $1-\cos\phi$，右侧为零，得到第二式。两次变分均在固定非零净转角下进行，有限框及穿越的证明和同号相同。净转角退化的极限不用于 (1)。

## 将较小角减半

令 $\partial_x$ 表示保持 $r$ 不变取第一半径 $R=e^x$ 的对数导数，$\mathcal G_u(x)=G_u(e^x)$。给 $v=u/2$，有
$$
 \boxed{\quad
     W_u=2(W_u-W_{u,v})
           +\tfrac12(\mathcal G_v-\mathcal G_u)
           +\partial_x(H_{u,v}-H_u).
 \quad}                                                             \tag{2}
$$
各项都是同一份 $R,r$。事实上由[孤立圆角导数](cap.md#孤立的圆角)，
$$
        E'_u(\log R)/u=[g(x)-\mathcal G_u(x)]/2.
$$
由[等角半径变分 (1)](../modular/fillet.md#公式)，
$\partial_x H_u=W_u-E'_u/u$。将 (1) 代入
$v\partial_x H_{u,v}=E'_v-E'_u+u W_{u,v}$，即得 (2)。

写 $\Delta_u(R,r)=M_{2u}(R,r)-M_{u/2}(R,r)\ge0$，此处 $\Delta_u$ 只表示两只角势之差。由[两侧力单调](../modular/pivot.md#单调性)，
$$
          H_v\le H_{u,v}\le L_u\le 2H_{2u}-H_u,\qquad
          |H_{u,v}-H_u|\le 2\Delta_u/\pi .
$$
而 $J$ 仅在右边改变时，左侧的位置、孤立读数及积分权均不变。故
$$
         0\le W_u-W_{u,v}
             \le R(I_u-I_{u,v})
             \le L_u-L_v\le 2\Delta_u/\pi .
$$
第一处上界用 $(1-\cos\phi)/(u\sin\phi)\le1$。取有界区间 $I=[x_0,x_1]$，$2u\le1/16$，于是有
$$
 \boxed{\quad
   \int_I W_u(e^x,r)\,dx
      \le\frac12\int_I(\mathcal G_{u/2}-\mathcal G_u)\,dx
          +\frac4\pi\int_I\Delta_u(e^x,r)\,dx
          +\frac2\pi\sum_{i=0}^1\Delta_u(e^{x_i},r).
 \quad}                                                             \tag{3}
$$
第一项非负由[同号割线 (5)](slide.md#半径方向的次序)。因此相邻档合计只有两端的角势和一次径向差，不必把每个开角的局部常数反复加入。

## 任意有限个角档

令 $u_j=2^{-j}u_0$，$2u_0\le1/16$，$0\le l\le k$，$x,y\in I$，$R=e^x,\ r=e^y$。把 $\Delta_{l,k}=M_{2u_l}-M_{u_k/2}$。以 $r_0=e^{x_0}$ 为较小半径。由 $W_u(R,r)$ 随 $r$ 增大不增，(3) 给出
$$
 \begin{aligned}
     \sum_{j=l}^k\int_I\sup_{y\in I}W_{u_j}(e^x,e^y)\,dx
       &\lesssim \int_I(\mathcal G_{u_k/2}-\mathcal G_{u_l})\,dx\\
       &\qquad +(1+|I|)\sup_{x\in I}\Delta_{l,k}(e^x,r_0).
 \end{aligned}                                                       \tag{4}
$$
右边只用 $\sum_{j=l}^k\Delta_{u_j}\le2\Delta_{l,k}$。特别在[整段平静](quiet.md#窗口)上，(2)、(3) 两式已使 (4) 的右边在任意固定个内档上趋零。由此可将该页的角平均作功换成逐角作功，只须所用 $2u_l$ 与 $u_k/2$ 在该页非退化内段中。这里和 (4) 都没有对单个半径处的作功取极限。
