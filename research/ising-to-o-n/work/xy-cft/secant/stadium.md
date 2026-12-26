# 跑道横向变分把删角代价改成角度除以臂长

**原格定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，用[平均熵](../modular/mean.md)和[真直臂](../modular/sweep.md#直臂)。本页加强[有限割线的上界](../modular/secant.md#割线)。令 $r=e^t$，$0<w\le1$，$L=wr$，$T_{r,w}=D_r+[-L,0]e_1$。记
$$
 \begin{aligned}
    G_w(t)&=S(T_{r,w})-D(r)-L s_*=E_r(wr)-w X(t),\\
    R_\eta(w,t)&=\int_0^{\min(\eta,\pi/2)}
          [J_\infty(r,\theta)-J_w(r,\theta)]\,d\theta,\\
    B(t)&=e^t\int_{e^t/2}^\infty B_0(l)\,dl ,
 \end{aligned}
$$
$B_0$ 是[半圆盘根增量](../modular/trapezoid.md#半圆盘的可积性)。由[角变分的费用 (3)](../selection/polygon.md#端点的局部误差)及 $B_0$ 可积，
$\int_{-\infty}^{k\log2}B\lesssim P_k$。则
$$
 \boxed{\quad
   R_\eta(w,t)
      \le \tfrac{\eta}2 G_w'(t)+2\eta Y(t)
              -\tfrac{(2-w)\eta}2 X(t)+\tfrac{2\eta}{w}B(t+\log w).
 \quad}                                                             \tag{1}
$$
导数在 $w$ 固定时取，按几乎处处 $t$ 理解。$G_w$ 局部绝对连续且 $|G_w|\le w(X+Y)$。代价中只出现当前时间和更早的时间。

## 从两端各留半条直边

在右上四分之一弧上记 $h_w(\theta)=h(T_{r,w},r(\sin\theta,\cos\theta))$，$h_D$ 为圆盘读数，$h_\infty$ 为半无限直臂读数。沿上侧平边从右向左量 $l$，记 $k_w(l)=h(T_{r,w},(-l,r))$。另取图形 $Q$，上边界从负水平线接同一四分之一圆弧，在弧的右端改为竖直向下无限延长。该图是开角 $\pi/2$ 的孤立肩，含整个半无限直臂。写 $h_Q,k_Q$ 为同处读数，则
$$
   h_D\ge h_w\ge h_\infty\ge h_Q,\qquad
   k_w\ge k_Q,\qquad
   0\le k_Q(l)\le B_0(l).
$$
[半边图形的斜率公式 (2)](../modular/complement.md#无限轮廓的互补增量和两端的斜率)给出
$$
             r\int_0^{\pi/2}\cos\theta\,h_Q(\theta)\,d\theta
                         +\int_0^\infty k_Q(l)\,dl=s_*/2 .          \tag{2}
$$
具体取外端高度变量 $x-r<0$，横向坐标朝下，远处斜率为零。该式保留无穷平边的全部读数。

先改变 $r$、保持 $L$ 不动，跑道四组弧的法向速度均为一，两条直边同样向外移动。再加上沿水平方向以速度 $w$ 延伸的导数 $\mathcal D_w$，其中 $\mathcal D_w$ 指对实际长度的导数。由[进入格点公式](../action/polygon.md#横向延长的代价)和对称性，
$$
     G_w'(t)=-4r^2\int_0^{\pi/2}(h_D-h_w)\,d\theta
             +4r\int_0^{L/2} k_w(l)\,dl
             +wr(\mathcal D_w-s_*) .
                                                                    \tag{3}
$$
也可在整体位似时直接分解法向速度。并列穿越只排除零测放置，弧的圆心在跑道内部，平移积分和单点界给紧区间上的绝对连续性。由同高延伸的凹性和无穷端极限，$\mathcal D_w\ge s(2r)$。所以最后一项至少 $-wX$。

由 (2) 及 $g=Y-X=r(2r h_D-s_*)$，有
$$
 \begin{aligned}
 4r^2\int_0^{\pi/2}(h_D-h_\infty)\,d\theta
     &\le 4r^2\int_0^{\pi/2}\cos\theta\,(h_D-h_Q)\,d\theta+2Y\\
     &=2g+2Y+4r\int_0^\infty k_Q(l)\,dl .
 \end{aligned}
$$
第一行用 $1-\cos\theta\le\sin\theta$。代入 (3)，两份直边积分在 $0<l<L/2$ 上可相减，得到更强的式子
$$
 \begin{aligned}
  &4r^2\int_0^{\pi/2}(h_w-h_\infty)\,d\theta
       +4r\int_0^{L/2}(k_w-k_Q)\,dl\\
  &\hspace{20mm}\le G_w'(t)+4Y(t)-(2-w)X(t)+4w^{-1} B(t+\log w).
 \end{aligned}                                                       \tag{4}
$$
取第一项并用 $\sin\theta\le\eta$ 即得 (1)。这里的抵消保证直边读数本身无需先有 $O(1/r)$ 的整段积分上界。

## 完整割线与有限时间窗

按[割线的记号](../modular/secant.md#割线)，$0<\epsilon,v\le1$，可测角权 $0\le m_\epsilon\le1$ 满足 $1-m_\epsilon(\theta)\le\epsilon/\theta$，$L_{\epsilon,v}$ 为削掉的角带在有限割线中的实际代价。令
$$
        d(a)=\min\left(1,\ a(1+|\log a|)^2\right),\qquad a=\epsilon/v .
$$
则
$$
 \boxed{\qquad \int_0^{k\log2} L_{\epsilon,v}(t)\,dt
                       \lesssim d(a)P_k .\qquad}                    \tag{5}
$$
若只删去 $\theta\le\epsilon$，则可将对数的平方改为一次幂。特别地，$v=\epsilon^\rho$ 时可取任意 $0<\rho<1$，不出现压力增长幂。

事实上，取 $T'\in[k\log2,(k+1)\log2]$ 使 $X(T')+Y(T')\lesssim P_{k+1}$。在 (1) 上从零积至 $T'$ 并用 $P_{k+1}\lesssim P_k$，又有 $R_\eta\le Y$，故
$$
     \int_0^{k\log2} R_\eta(w,t)\,dt\lesssim\min(1,\eta/w)P_k .
$$
按 $w$ 在 $[0,v]$ 的均匀概率积分，得到硬截角的结论。再用[角带分拆 (6)](../modular/secant.md#小角的积分)，从 $\eta=\epsilon$ 加到 $2^j\epsilon$ 并付 $O(2^{-j})$，即得 (5)。

给定非负的紧支 $C^1$ 函数 $\psi$，支撑在 $[-a_0,a_0]$。取
$$
    Z=1+X+Y+B,\qquad
    H_T(s)=1+\int_0^T(1+|t-s|)^{-2}Z(t)\,dt .
$$
在 $s\in[a_0,T-a_0]$ 时有
$$
 \boxed{\quad
    \int\psi(t-s)L_{\epsilon,v}(t)\,dt
       \lesssim_\psi d(a)(1+|\log\epsilon|)^2 H_T(s).
 \quad}                                                             \tag{6}
$$
对每个 $w$ 在 (1) 分部积分，$G_w$ 项只付 $C_\psi\eta w H_T(s)$。当 $w\ge\eta\ge\epsilon$，平移后的 $B$ 用 $(1+|\log\epsilon|)^2 H_T(s)$，越过时间零点的部分由 $B$ 在负半轴有界控制。当 $w<\eta$ 时只用 $R_\eta\le Y$。其余步骤同 (5)。本式无需在未来再留对数长度。

## 角度和臂长的对数坐标

在[角接触的延迟](delay.md#两张表)所用前缀上，把 $J_\infty$ 拆为[臂长的 Stieltjes 表](limit.md#两个零点) $\mathrm d_w J_w$，横坐标仍为 $\tau=t/T_i$，加上
$$
       v=\log(1/\theta)/T_i,\qquad
       z=\max(0,\log(1/w))/T_i .
$$
对 $\theta\le b_0$ 取 $dt\,d\theta\,\mathrm d_wJ_w/(2T_i)$ 的任意弱极限，允许 $z=\infty$。则其支集在 $z\ge v$。因为对 $v\ge v_0>z_0\ge0$，只需取 $\eta=e^{-T_i v_0}$，$w=e^{-T_i z_0}$，上面 (5) 之前的硬截角积分界给质量 $O(e^{-(v_0-z_0)T_i})$。用有余量的开集即可。因而在该文从 $u$ 到 $\tau=u+v$ 且 $v>0$ 的读数中，臂的实际长度至多是 $\exp((u+o(1))T_i)$。

另用[短臂和作功的定量化](../selection/torque.md#直臂力和有限割线)后，这部分在普通前缀极限中实际没有质量。
