# 从两场端的标记换到一枚真实普通端

**研究推导，待复核。** 在[合并定向](guest.md)中与 $C(P-a)$ 比较的项可以只留下 $a$ 必须直配的部分。这样能从两臂筛选中去掉全接场项。先给有限图公式，再给临界几何下允许任意首段筛选的比较。

## 只付一条或两条真实直连

在该文有限图、$P=i+j$ 的记号下，置
$$
    K(a,b)=\langle Y_aY_b\rangle_h,\qquad
    L_a(P)=C(P-a)-C(P+a).
$$
$L_a(P)$ 是一枚 $a$ 负腿直接配到 $i,j$ 之一、另一枚正腿接到实际场端的质量。确实三腿都接场时 $a$ 的正负不影响配对权。记 $Z$ 为该文的两条物理直连，$Q=C(P+b-a)$。有
$$
 \boxed{\quad
   2C(P) K(a,b)\le
     m_b L_a(P)+C_*\,[Q+\sqrt{Q(Z+C(P)G(a,b))}] .
 \quad}                                                             \tag{1}
$$
事实上还有两边差的绝对值估计，$m_b L_a(P)$ 与 $2C(P)K(a,b)$ 的差的绝对值不超过右边方括号乘同一个常数。

沿用该文的四个定向数 $A,B,D,E$。由 (2) 所用的同一对合，
$$
     \int B E=C(P+a)m_b,\qquad
     \int D E=C(P) C(a+b).
$$
因而上述差为 $\int (A+E)(D-B)$。在 $A$ 的配对中，$a$ 接到场端的部分恰为 $E$，故 $E\le A$。由该文 (3)、(4)，差的绝对值至多
$$
             2Q+2\sqrt{Q[Z+2R+2J]},
    \qquad R=C(P)G(a,b),\qquad J=C(P-a)m_b .
$$
再用[原比较 (1)](guest.md#一枚接场普通腿的定向比较)上估 $J$ 即得。与原式一样，允许先给定一个非负测度，逐图乘同一权并积分，根号项用 Cauchy。

## 按同一首段测度读三个问题

三维临界自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。采用[场路与内区或平移不变层](../../../ising-to-o-n/work/xy-cft/pressure/visit.md#场端真实路在小目标上的全部固定上矩与一次以下的阶矩)的 $g_d=a_d^2,b_d,d_d=b_d/g_d$，以及外界磁化上界 $W$ 和 $s$，$W\le\epsilon_0 a_s$。内区要求 $Q_N$ 内均为完整普通边，$s\le N/1000$，$W=W_{\lfloor N/8\rfloor}$，以下所有点在 $Q_{\lfloor N/100\rfloor}$。整层取[无限平行硬端的中面](../../../ising-to-o-n/work/xy-cft/pressure/plate.md)，$W$ 为中面磁化，$s$ 不大于到硬端的距离。所有普通点都在中面。取
$$
       D\asymp s,\quad D\le c_0s,\qquad
       |x-a|\asymp D,\qquad |x-b|\asymp r,\qquad
       1\ll l\le c_1r,\qquad r\le c_1 D .
$$
距离为最大范数，$c_0,c_1$ 充分小。以下常数允许依赖 $D/s$ 的固定下界，支撑与几何只要求给定的比较常数。

从 $x$ 发出的两枚同号腿各读至首次抵达 $x+\partial Q_l$，不含出口的这次停留。给两份已读步列和实际时间任一 $[0,1]$ 值的对称测试 $F$。用 $P=i+j$ 表两枚活动端，$p$ 为余振幅，$d\nu_h$ 为带场的前缀权，见[两臂首段](../../../ising-to-o-n/work/xy-cft/amplitude/anchor.md#两臂首段的换端)。取
$$
 \begin{aligned}
      M(F)&=\int F C_h^p(P)\,d\nu_h,\\
      A_a(F)&=\int F L_a^p(P)\,d\nu_h,\\
      V_{ab}(F)&=\int F Z^p\,d\nu_h .
 \end{aligned}
$$
$M$ 的两枚正腿各接实际场端。$A_a$ 恰有一枚直配 $a$，$V_{ab}$ 两枚分别接 $a,b$。三者在[两处切口的实际时间](../../../ising-to-o-n/work/xy-cft/drift/triangle.md#两处时间切口)下，分别是 $\mu_{hh,h}$、$\mu_{ah,h}$、$\mu_{ab,h}$ 在 $x$ 的真实时间切口积分乘固定正因子。对于 $V_{ab}$，也可先撤去场，得到同测试的普通真空桥上界。在内区若普通图有删边，此处撤场后先保留同一图，不能在带筛选时直接增边。

有
$$
 \boxed{\quad
  M(F)\le C\left[
        \frac{W}{g_D} A_a(F)
       +W^2 d_D \sqrt{d_D/d_r}
       +\frac{W}{g_D}\sqrt{b_D (d_D/d_r)\,V_{ab}(F)}
                      \right].
 \quad}                                                             \tag{2}
$$
整层用热力学极限或有限穷竭的上极限。尤其不要求 $m_b^p$ 随既有的两首段还有下界。

## 比较的尺度

首先对所有前缀都有 $c g_D\le 2K^p(a,b)\le G_h^p(a,b)\le C g_D$。上界由 Ginibre 恢复振幅，$G_h\le G_\infty+W^2$。下界用[任意端距比的实际命中](../../../ising-to-o-n/work/xy-cft/pressure/touch.md#任意端距比的小盒命中幂次与中间标记下尾)。在全格真空的 $a,b$ 普通桥上，碰到 $x+Q_l$ 的质量至多 $C g_D(l/r)^\gamma$。同时离开完整内区的路至多 $C g_{\lfloor s/C'\rfloor}$，这里可用[混合触面](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)在更外的六面。选小 $D/s$ 和 $l/r$，剩余路径的权在删边和削弱后都不减。再用 $2K_h^p\ge G_0^p-m_a^p m_b^p$，可令 $W^2/g_D$ 充分小，得下界。

其次由[一枚标点的共同负源证明](../../../ising-to-o-n/work/xy-cft/pressure/marked.md#三枚正腿的同号比)，
$$
       \int F C_h^p(P+b-a)\,d\nu_h
                \le C_h(2x+b-a)\lesssim W^2 b_D\,d_D/d_r .          \tag{3}
$$
首项可接回两臂，因 $a,b$ 均在前缀区外。在整层同样可用该证明。具体取共同负源 $z_\star/W+z_a/g_D$，两枚相同正腿在 $x$ 的费用为 $O(d_D)$，另一枚移到 $b$ 时为 $O(d_D/d_r)$，见[层内同尺度输入](../../../ising-to-o-n/work/xy-cft/pressure/net.md#同一尺度的输入)及[在小窗中的层内裂腿](../../../ising-to-o-n/work/xy-cft/pressure/visit.md#在小窗保留原半径的荷比)。一枚正腿 $x$ 的费用有统一正下界。对 $x,x,b$ 用同号稳定性即得 (3)。

最后 $M(F)\le C_h(2x)\lesssim W^2 d_s\lesssim W^2 d_D$。在 (1) 积分，根号中 $C(P)G(a,b)$ 的积分只付 $C g_D M(F)$，再用 (3) 即得 (2)。和[由两枚未读场端上估一枚普通端](shuttle.md)方向相反，这里只用原场且保留一枚真正到达 $a$ 的要求。
