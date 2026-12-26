# 双半径和开角同时变化的下界

**原格定理，研究推导待复核。** 对 $\beta_\chi$ 自由 XY，把[半径变分](fillet.md)与[单肩和开角加倍的代价](variation.md)合并。沿用 Ising II 的[直臂权](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Selection/Inner/Cut.lean)及[保留部分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/FiniteArm/Reserve.lean)。在势函数上加回有号比较中的一项小的非负条件互信息积分，可以直接在有限时间区间作角输运。此式不需要压强均值假设。保留直臂和条带之差仍需下界。

## 真实格点读数

取固定 $\Lambda\ge1$。令 $x,y$ 为对数半径，$R=e^x,\ r=e^y$，满足 $\max(R/r,r/R)\le\Lambda$。取 $0<\epsilon\le 5\cdot10^{-7}$，$0<p\le1/12$。用[幂平均](variation.md#幂平均)记号，给 $[0,\epsilon]$ 内的开角 $b$ 以密度 $p b^{p-1}/\epsilon^p$。记
$$
 \begin{aligned}
     H_\epsilon(x,y)&=\langle b\mapsto M_b(R,r)\rangle_\epsilon ,\\
     W_\epsilon^*(x,y)&=\langle b\mapsto W_b(R,r)+W_b(r,R)\rangle_\epsilon ,\\
     \widehat H_\epsilon(x,y)&=H_\epsilon(x,y)
                    +K[L_\epsilon^*(x)+L_\epsilon^*(y)] ,
 \end{aligned}
$$
其中 $M_b$ 已是 $0$ 至 $b$ 的均匀开角势，$W_b$ 是[一侧作功除以开角](fillet.md#公式)。$L_\epsilon^*$ 在[有号双臂项 (2)](variation.md#幂平均)中定义。记
$$
 \begin{aligned}
      m_\epsilon(\phi)
         &=\min((\phi/\epsilon)^p,1)
                      -A(p+\epsilon^{1/12})c_\epsilon(\phi),\\
      Y_\epsilon^{\rm ret}(x)
         &=\int_0^{\pi/2}m_\epsilon(\phi)
                          J_\infty(e^x,\phi)\,d\phi,\qquad
      B(x)=V_*(x)+X(x)+Y(x).
 \end{aligned}
$$
$X,Y$ 分别是[条带读数和直臂总量](selection.md#前缀和尺度)，$Z_\epsilon$ 是 $c_\epsilon$ 加权的直臂量。设 $\sum_{\tau}$ 表在 $x,y$ 两处相加，即使两者相等也读两次。

存在只依赖 $\Lambda$ 和模型的常数 $K,A,C>0$ 及 $0<v_0\le1$，使对所有满足
$$
                     A(p+\epsilon^{1/12})\le1/2
$$
的参数有
$$
       0\le\widehat H_\epsilon-H_\epsilon
                         \le Cp\epsilon^{2/3}\sum_{\tau}Y(\tau),
       \qquad
       \int_0^{n\log2} B(t)\,dt\lesssim P_n .
                                                                    \tag{1}
$$
对任意有界时间段，同时令 $x,y$ 以速度一前进，$\log\epsilon$ 以速度 $-v$ 改变，$0\le v\le v_0$，并使参数在所述范围内。则沿此路径 $\widehat H_\epsilon$ 绝对连续且
$$
 \boxed{\begin{aligned}
    \frac{d}{dt}\widehat H_\epsilon(x,y)
       \ \ge\ &\frac{\pi}{2}\sum_{\tau}
             [Y_\epsilon^{\rm ret}(\tau)-X(\tau)]
                +\frac{\pi}{2}W_\epsilon^*(x,y)\\
              &+p\sum_{\tau} Z_\epsilon(\tau)
                    - C p\epsilon^{1/8}\sum_{\tau}B(\tau).
 \end{aligned}}                                                     \tag{2}
$$
该式按几乎处处时间理解，积分形式对每个子区间成立。权 $m_\epsilon$ 在 $(0,\pi/2)$ 上介于 $\tfrac12\min((\phi/\epsilon)^p,1)$ 和一之间，开角缩小时递增到一。它尚不能从格点导数中直接换回一，因为所读的 $J_\infty$ 本身随半径变化。

## 半径方向

先固定开角 $b$。把[孤立肩](solo.md#误差)的宽度取为 $b$。有
$$
   G_b(R)\ge
      \int_{b/2}^{\pi/2}J_\infty(R,\phi)\,d\phi
          -X(x)- b X(x)-4U_{2b}(x),\qquad G_b(R)\le2Y(x).           \tag{3}
$$
事实上，[缺额](fillet.md#公式)中
$\cos\phi-1+\tan(b/2)\sin\phi=\cos(\phi-b/2)/\cos(b/2)-1$
非负，关于 $b/2$ 对称。孤立肩读数有同一对称性，因为图形是从零到 $b$ 的支撑半平面的交。圆盘包含在肩内，故读数差非负。将积分折至半段，权上界用 $\tan(b/2)\sin\phi$。写 $T_b=2\tan(b/2)/b\in[1,1+b]$，得到
$$
  \Delta_b(R)/b\le 2T_b U_{2b}(x)
                     +T_b\int_0^{b/2} J_\infty(R,\phi)\,d\phi .
$$
这给 (3)。对 $b$ 取幂平均，首项的角权变成 $\min((2\phi/\epsilon)^p,1)$，至少为 $m_\epsilon+A(p+\epsilon^{1/12})c_\epsilon$。$b X$ 的平均至多 $p\epsilon X$。

固定 $\epsilon$ 同时平移 $x,y$ 时，由[半径变分](fillet.md#改变一个半径)，
$$
          \partial_t H_\epsilon
             = \frac\pi2 \sum_\tau
                     \langle b\mapsto G_b(e^\tau)\rangle_\epsilon
                    +\pi W_\epsilon^* .                             \tag{4}
$$
这里固定任意两个初始对数半径，允许相等。可在变分证明中对左右两个半段同时作有号位移，它们只在一个点相接。亦即截断图形的时间导数有左、右两段的积分，外端减去的两项全微分不变。这说明 (4) 不需要在二维几乎处处导数中强取对角。交换时间和幂平均时，(3) 在半径紧段内由单点界及 $U_{2b}\lesssim R^2 b^2$ 给统一上界。作功用[力上界](pivot.md)即可，故局部绝对连续。

## 开角方向

取相同半径，简写 $I_b=I_b(R,r)$。由[两侧平衡](force.md)，
$$
  0\le (R+r)(I_b-I_{b/2})
     \le(1+\Lambda)\left[
         D_b(x)+D_b(y)+8W_b(R,r)+8W_b(r,R)\right].                   \tag{5}
$$
先固定上侧开角 $\gamma\le b$，把下侧开角从 $b/2$ 增至 $b$。用下侧积分表示力的差。在 $0<z< R(1-\cos(b/4))$ 上，两次读数的位置相同，联合区域缩小，压力增大。只保留孤立区域的变化，积分至多 $D_b(x)/R$，即[开角加倍的差](solo.md#误差)除以半径。其余高度只留最终的非负读数，再把上侧开角也增至 $b$，上界只增。此段 $v_{R,b}(z)\ge\tan(b/8)\ge b/8$，故至多 $8W_b(R,r)/R$。轮流调整两侧并乘 $R+r$ 即得 (5)。

记 $a=\log\epsilon$。有
$$
   0\le\partial_a H_\epsilon=p(M_\epsilon-H_\epsilon)
     \le C_0(1+\Lambda)
        \left[\sum_\tau\langle b\mapsto D_b(\tau)\rangle_\epsilon+
                    W_\epsilon^*\right] .                          \tag{6}
$$
第一式由幂积分直接给出，$M_\epsilon$ 连续。为证上界，只需对非负不减函数 $f(b)=I_b$ 证明
$$
      p\left(\frac1\epsilon\int_0^\epsilon f(z)\,dz
              -\left\langle b\mapsto \frac1b\int_0^b f(z)\,dz
                                                  \right\rangle_\epsilon\right)
       \le C\langle b\mapsto f(b)-f(b/2)\rangle_\epsilon .
$$
用正的 Stieltjes 测度分解为高度一的跳跃，取跳点为 $\epsilon w,\ 0<w<1$。左边是 $p(w^p-w)/(1-p)$，右边去掉常数后为 $\min(2w,1)^p-w^p$。当 $w\le1/2$ 时用 $2^p-1\ge p\log2$，否则用 $1-w^p\ge p(1-w)$。这给出统一常数，合并 (5) 即得 (6)。

## 合并并保留直臂的一部分

取 $v_0$ 充分小使 $v_0 C_0(1+\Lambda)\le\pi/2$。将 (6) 乘 $-v$ 加到 (4)，用 (3) 及 $D_b\le U_b$。关于 $U_b,U_{2b}$ 的所有负项可统一从下放到
$$
            -K\sum_\tau \langle b\mapsto
                               U_b(\tau)+U_{2b}(\tau)\rangle_\epsilon
$$
其中 $K$ 固定。用[有号双臂 (2)](variation.md#幂平均)，其下界为
$$
 -K\sum_\tau \partial_\tau L_\epsilon^*(\tau)
       -C_1\sum_\tau\left[(p+\epsilon^{1/12})Z_\epsilon(\tau)
                                  +p\epsilon^{1/8}V_*(\tau)\right] .
$$
把第一项移到左边，改为沿路径的全导数，开角方向多出的代价至多 $Cp\epsilon^{2/3}\sum_\tau E(\tau)$。为明确链式公式的量词，在幂积分中先用 $b$ 作变元，内层只在对数半径上变，外层只改密度和上端。前者在固定紧区间有统一可积上盖，后者只在正开角处作连续函数的变上端积分，故几乎处处导数和绝对连续性都成立。取 $A$ 充分大使 $\pi A/2\ge C_1+1$，由 (3) 后的角权留出 $p Z_\epsilon$，再用 $E\le Y$ 即得 (2)。(1) 由[直臂及其积分](sweep.md)、[矩形割线](mean.md)和[有号双臂上界](variation.md)直接得到。
