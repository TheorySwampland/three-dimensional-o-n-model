# 单个角段的远臂不等式

**原格定理，研究推导待复核。** 在 $\beta_\chi$ 自由 XY，取[双臂和无限肩](column.md#量和界)及[直臂](sweep.md#直臂)的记号。目标为 Ising II 的 [FarArmBound](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Loop/ForceAnnulus.lean)。主项采用相同角权和原格读数，额外保留一项 $V$ 的平滑均值。此项来自矩形的两个端面和长边，在[压强均值条件](../entropy/mean.md)下有有界前缀均值。尚未证明它逐点由常数与单位臂读数控制。

## 角段、远处与直臂

取 $0<\lambda\le10^{-6}$，$0<b\le\lambda/4$，$r=e^t$，$I=(b,\min(2b,\lambda/4)]$，$a=b^{13/12}/100,\ M=8b^{-1/3}$。令
$$
 \begin{aligned}
     L_{\lambda,b}(t)&=r^2\int_I\theta\,[h(P,z_\theta)-p(A,z_\theta)]_+\,d\theta,\\
     F_\lambda(t)&=\int_{\lambda/128}^{\pi/2}
                        \frac{\lambda}{\phi}J_\infty(r,\phi)\,d\phi,\qquad
     E(t)=E_r(r).
 \end{aligned}
$$
$L_{\lambda,b}$ 正是[角段误差](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Selection/PotentialSectorError.lean)。事实上 $h(D_r,z_\theta)-p(A,z_\theta)$ 是孤立肩的缺额，减去相对长 $M$、转角 $\theta-a$ 的直臂下降 $h(D_r,z_\theta)-h(P,z_\theta)$，即得括号内的差。

记 $K_\alpha(t)=\frac{\alpha}{2}e^{-\alpha|t|}$，$\bar f=K_\alpha*f$。令
$$
       V(t)=V_{\lfloor t/\log2\rfloor}\quad(t\ge0),\qquad V(t)=1\quad(t<0),
$$
其中 $V_j$ 来自[平均矩形](mean.md#共同的尺度代价)。对 $0<\alpha\le1/8$ 有
$$
 \boxed{\quad
  \bar L_{\lambda,b}(t)
     \lesssim b^{1/4-3\alpha/4}\bar V(t)
              +b^{2/3}\bar E(t)+\frac b\lambda\bar F_\lambda(t).
 \quad}                                                            \tag{1}
$$
仅在各卷积有限时才将 (1) 用作有限上界。无条件有下文的局部积分式 (4)。在压强均值条件下，各卷积处处有限，对 $T\ge1$ 有
$$
       \int_0^T(\bar V+\bar E+\bar F_\lambda)(t)\,dt
                  \lesssim_\alpha T ,
$$
因为 $F_\lambda\le128 r C(r),\ E\le r C(r)$，可用[直臂预算](sweep.md#直臂)及 $V_j$ 的前缀和。该均值条件尚未证明。

## 两臂共同进入的有号代价

对给定的 $b,\lambda$，$P,R,Q$ 随半径作位似放大，$P\cap R=D_r$，因为沿 $v_a$ 方向的前后两臂交集就是圆盘。定义
$$
 \begin{split}
     \Delta(r)&=S(P)+S(R)-S(Q)-D(r),\\
     d(U,z)&=\mathbf1_{\{z\notin U\}}\,h(U,z),\\
     g(r,\theta)&=d(P,z_\theta)+d(R,z_\theta)-d(Q,z_\theta)-h(D_r,z_\theta).
 \end{split}
$$
则对 $0<r_1<r_2$，
$$
  \int_{r_1}^{r_2} r\,dr\int_0^{2\pi} g(r,\theta)\,d\theta
       \le\Delta(r_2)-\Delta(r_1)\le M E_{r_2}(r_2).                 \tag{2}
$$

确实，先对同一张格点图逐个加入随 $r$ 增长而进入的点。只加入其中一臂且未进入交集时，$\Delta$ 不减，直接用次模性。进入交集的瞬间，在两臂中凡还缺该点的都同时加上，熵差为 $g$ 中四项在当前方向的值。各开图形从内部逼近当前半径时恰给出该时刻之前已加入的点。不同点的并列只发生在零测转动平移下。对任一非零格位移，在固定半径下两份边界是有限条弧和线段，与位移后的边界相交至多有限点，除非有圆心重合或线段共线。同半径圆弧的圆心为半径乘固定向量，故给定位移后仅有限个半径有重合。线段共线也至多在单个半径，或要求特定方向的位移。其余交点随半径走过的是有限段代数曲线。由此可逐个位移排除零测例外。将首次进入交集的点作平移积分给出的正是 $r\,dr\,d\theta$，故有第一步。

$\Delta(r)$ 是两臂去掉圆盘后的两部分给定圆盘的条件互信息，非负。把 $R$ 扩大到 $D_r+[0,Mr]v_a$，交集不变，信息只增，此时等于
$$
           2E_r(Mr)-E_r(2Mr)\le E_r(Mr)\le M E_r(r)
$$
由[递增和凹性](sweep.md#直臂)。这给出 (2) 的第二步。

## 将角段以外的负部一起计入

记 $\delta=\lambda/128$。对每个 $\theta$ 模 $2\pi$ 选一个包含 $P$ 或 $R$ 的直臂 $T$，其端帽距离两端的角都至少 $\delta$，即

* 选 $P$ 时 $\theta-a\in[\delta,\pi-\delta]$。
* 选 $D_r+[0,Mr]v_\eta$ 时 $\eta-\theta\in[\delta,\pi-\delta]$，其中 $\eta=w=3\lambda/8$ 或 $\eta=-q=-\lambda^{1/3}/32$。

确实，前两种 $a,w$ 所给区间在 $0$ 附近搭接，余下至多是 $[\pi+a-\delta,\pi+w+\delta]$，由 $-q$ 覆盖。对 $\theta\in I$ 总选 $w$。上述差角均取模 $2\pi$，所选臂不含 $z_\theta$。有
$$
  \mathbf1_I(\theta)\,[h(P,z_\theta)-h(Q,z_\theta)]
       \le g(r,\theta)+h(D_r,z_\theta)-h(T,z_\theta).
$$
在 $I$ 上，$P,R$ 都不含根，用 $R\subset T$。在其它角度，若只有一个臂不含根，其增量就是 $g+h(D_r,z_\theta)$。若两个都不含根，再用另一臂的增量不小于并集的增量。

令 $\phi$ 为所选差角及其补角中较小者。最后的两个 $h$ 之差乘 $r^2$ 至多为 $J_\infty(r,\phi)/(2\sin\phi)$，由直臂延长和对称性。每种选择对 $\phi$ 的重数至多二，$2\sin\phi\ge\phi$。故
$$
 r^2\int_I[h(P,z_\theta)-h(Q,z_\theta)]\,d\theta
    \le r^2\int_0^{2\pi}g(r,\theta)\,d\theta
                             +\frac6\lambda F_\lambda(t).          \tag{3}
$$
这里保留了整个圆周有号积分，没有对 $g$ 单独取正部。

## 对数时间

用 $\theta\le2b$，将正部的差先拆为[双臂所付的 $B_{\lambda,b}$](column.md#量和界)和 (3) 的左侧。对 $[x,x+\ell]$ 积分，$\ell=\log2$，由 (2) 得
$$
 \boxed{\quad
     \int_x^{x+\ell} L_{\lambda,b}(t)\,dt
       \le 2b\int_x^{x+\ell} B_{\lambda,b}(e^t)\,dt
          +16 b^{2/3} E(x+\ell)
          +\frac{12b}{\lambda}\int_x^{x+\ell}F_\lambda(t)\,dt .
 \quad}                                                            \tag{4}
$$
以 $K_\alpha(t-x)$ 对 $x$ 积分，每个长 $\ell$ 的区间内核的变化比至多 $2^\alpha$，各项非负。$2b B_{\lambda,b}(e^s)$ 由[端面界 (1)](column.md#量和界)控制在
$$
          C b^{2/3} V(s-4\ell)+ C b^{1/4} V(s-14\ell+\tfrac34\log b).
$$
小半径部分用 $r^2b^2\lesssim b^{1/2}$ 也在第二项内。对第二项的平移，核至多付 $2^{14\alpha} b^{-3\alpha/4}$，故得 (1)。
