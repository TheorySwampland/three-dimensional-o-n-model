# 两级带权通量给出二荷正部的四分之三次幂

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的平移不变极限态，先取热力学极限。本页组合[第一层带内转移](slab.md)、[第二层的带内转移](../plateau/stair.md)、[逐缝交错](../plateau/ratio.md)及[一枚真根的六点导数](../reconnect/mixed.md#一次正源变化不需要平滑根自身的平方)。不要求 W 或振幅下界。

## 结论

用[净二荷盒缝](weight.md#结论)的 $A(P,Q),B,d\omega$ 及其热力学极限。给充分大的二进 $R_0$，内盒连同邻点支在 $|x|\le R_0/1000$，$P,Q$ 是盒内任意两个非负格点概率，其中
$$
                          \|Q\|_\infty\le C R_0^{-3}.
$$
$P$ 允许真点。取 $R=256R_0$，$s\ge r=2^{10}R$ 二进，令
$$
       U=v_r,\qquad W=v_s,\qquad D=W-U
$$
为[单桥通量](../reconnect/prefix.md#结论)的两枚正径向球壳及其差。沿用该页 $\mathcal E(r,s)=F(r)-F(s)+E_r^2+E_s^2$，并用[一枚真根的记号](../reconnect/mixed.md#结论)
$$
    S(P,Q;f,g)=
          \tfrac12[V(P,f)V(Q,g)+V(Q,f)V(P,g)
                             -\langle z_P z_Q\bar z_f\bar z_g\rangle],
         \qquad S_P=S(P,P;\cdot,\cdot).
$$
用[体积磁窗的四阶亏损](../summable/window.md)和[格点 Laplace 能量](../summable/laplacian.md)，置
$$
       \eta_t^2=t^{-2}+d_t+e_t^2,\qquad
       b_t=\sum_{k\ge0}2^{-k}\eta_{2^k t}^2,\qquad
       \gamma=\mathcal E(r,s)+b_r+b_s+S_Q(W,W).
$$
盒、间隙和高度按本页的几何固定放宽。则有
$$
 \boxed{\qquad
      \int A(P,Q)|B(D,D)|\,d\omega
                        \lesssim \gamma^{3/4}.
 \qquad}                                                           \tag{1}
$$
同样允许 $r/R$ 是任一更大的固定二次幂，常数依赖该比例。该式在极小的近端权重上也成立，不需要给那些记录的相对密度设上界。

## 共用一串旧标签的两个转移估计

下文缩写 $\int X=\int A(P,Q)X\,d\omega$。令 $v$ 为[第一层的六轴双层窗](slab.md#让三枚正腿共用一张窗)，半径取 $R_0$。置
$$
                J_0=R_0^{-3}\mathbf1_{\{R_0/3\le |x|\le3R_0\}} .
$$
即把所引页的 $R_0^{-1}$ 因子收入 $J_0$。再取高度至多 $C R^{-2}$ 的非负外窗 $G\ge v$ 及高度至多 $C R^{-3}$ 的非负外窗 $J_1$，均支在 $|x|\le 4R$。具体取[第二层的带内转移 (1)](../plateau/stair.md#两枚同号近窗)中的 $G=v_1$ 及相应 $J_1$。设对称多线性型为
$$
       C_i(f_1,\ldots,f_{i+2})=
           B(f_1,\ldots,f_{i+2};J_0,J_1^{\,i-1}),\qquad i=1,2,3 .
$$
这里和以下的整数幂均指重复标签。记
$$
  M=B(v,v),\quad K=C_1(v^3),\quad
  M'=B(G,G),\quad K_i=C_i(G^{i+2}),\quad
                         H=K_1+K_2+K_3.
$$
两层转移分别是
$$
 \begin{aligned}
     \int\frac{B(v,D)^2}{M+K}&\lesssim\mathcal E(r,s),\\
     \int\frac{C_1(G,G,D)^2}{H}&\lesssim\mathcal E(r,s).
 \end{aligned}                                                       \tag{2}
$$
第一式是[第一层 (2)](slab.md#让三枚正腿共用一张窗)，只把球壳差的起始半径增大了固定比例。正面近反射平方经[远面衰减](../../continuity/prediction.md#结论)可以传到新的通量起始面。第二式即[第二层 (1)](../plateau/stair.md#两枚同号近窗)，其中必须保留第一层的 $J_0$。分母中新加的 $J_1$ 可以与它不同。

在任一固定净二荷记录上，所用的非零非负标签积分都严格正。这一点在热力学极限也可从固定有限路径见到。取一个包含所有既定外侧标签及外缝端点的有限连通外侧子图，消掉所有离开这个子图的平面边作用，只保留其展开的零次项。子图内沿固定路径把各个平面荷配平，留下严格正的一项。与删去该子图和内盒后的配分之比有严格正下界，因为只删改了固定有限个有界作用，横场按记录固定。这个下界可依赖全部窗和该记录，无需一致。

## 根交错的三个用法

固定缝记录。对于任意正窗 $f$，
$$
                 \rho(f)=\frac{C_1(f^3)}{3B(f,f)}
$$
关于每个坐标不减。事实上将外侧配分的反端源取 $-\mathrm i f$，正端源取 $-\mathrm i u J_0$。先对整份缝标签取固定微分。按[双荷稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)及荷平衡，在 $u=0$ 的 $u$ 对数导数为 $-\rho(f)$。沿反端任一非负方向与 $u$ 方向的混合对数导数非正，由[实 Rayleigh 式](../../continuity/last-axis.md#锥方向的实-rayleigh-比较)或二元实稳定逼近即得。故
$$
                       \frac{K_1}{M'}\ge\frac K M .                 \tag{3}
$$

对任一实窗 $f$，在 $f+tG$ 上分别计算 $B$ 的二次式及 $C_i$ 的 $i+2$ 次式。每一步原有正标签不动，增加一枚非负正标签，故[第一层的极点论证](slab.md#额外一对与根交错)逐次给出实根交错。新旧次数差始终为一，对数导数中的阶乘比只改变一个正常数。对 $f\ge0$ 所有根均非正，故新多项式的根相反数的二次初等对称函数不小于旧的。先用于 $B$ 再用于 $C_1$ 即得
$$
     \frac{B(f,f)}{M'}
         \le\frac{3 C_1(G,f,f)}{K_1}
         \le\binom{i+2}{2}\frac{C_i(G^i,f,f)}{K_i},
                    \qquad i=1,2,3 .                              \tag{4}
$$

对 $f=D$ 可有两种符号的根。记 $C_1((D+tG)^3)$ 的根相反数为 $c_1\ge c_2\ge c_3$，$B((D+tG)^2)$ 的为 $b_1\ge b_2$。于是 $|b_i|\le\max_j|c_j|$，由韦达公式得
$$
 \begin{aligned}
      \frac{K_1}{M'} B(D,D)_+
         &\le K_1\sum_j c_j^2
            =9\frac{C_1(G,G,D)^2}{K_1}-6 C_1(G,D,D),\\
      C_1(G,D,D)_+
         &\le \frac{C_1(G,G,D)^2}{K_1}.
 \end{aligned}                                                       \tag{5}
$$
第二式还用了 $\sum c_j^2\ge(\sum c_j)^2/3$。以上论证均可先在有限图实施，再对固定记录及有限个标签取极限。

## 一枚真根的平移平均

先证对任一支在 $|x|\le 4R_0$、高度至多 $C R_0^{-3}$ 的非负窗 $a$，
$$
       S(P,a;D,D)+S_a(D,D)\lesssim\gamma .                         \tag{6}
$$
后一项是前项在 $P$ 也为普通窗时的情形，论证允许把 $P$ 换成相同支撑范围内有界质量的非负窗。

先说明当 $t=r,s$ 及 $|x|_\infty\le16R_0$，对支于 $|y|\le64R_0$ 的任意两枚有界质量非负窗 $p,q$，有
$$
    S(p,q;v_t-\tau_x v_t,v_t-\tau_x v_t)\lesssim b_t .
$$
事实上按[同层壳比较 (2)](../summable/random.md#相邻增量和短段)的证明，把势改成 $H(\cdot/t)-H((\cdot-x)/t)$，其中 $H$ 是径向母窗的连续牛顿势。该势在半径 $0.9t$ 内恒为零，$2^k t$ 级紧环带上的母窗和固定阶缩放导数为 $O(2^{-k})$，一致于所取平移。逐环分割后作格点 Laplace，[全环带估计 (5)](side.md#覆盖整个环带)给每块的半范数至多 $C2^{-k}\eta_{2^k t}$，对 $p,q$ 不同的情形在两枚正腿上极化。因 $p,q$ 非负，$S(p,q;\cdot,\cdot)$ 半正定。格点与连续 Laplace 的误差按所引证明用绝对值窗的一次势上控，合计 $O(t^{-2})$。用三角与 Cauchy 即得所称估计。

令 $T=v_t$。将 $P,a$ 共同平移，利用刚证的比较，
$$
      S(P,a;T,T)
            \le 2 S(\tau_x P,\tau_x a;T,T)+C b_t .
$$
对 $|x|_\infty\le8R_0$ 均匀平均。每份 $\tau_x a$ 都受 $C L$ 支配，$L=R_0^{-3}\mathbf1_{\{|y|_\infty\le12R_0\}}$，而 $\tau_x P$ 的平均也受 $C L$ 支配。$S_T$ 逐项非负，故右端平均至多 $C S_L(T,T)+C b_t$。对 $T=U$ 按[体积窗上界 (1)](../summable/average.md#两对变量的正性)有 $S_L(U,U)\lesssim d_r$，因为 $r/R_0$ 固定。对 $T=W$，令 $\bar Q$ 为 $Q$ 在 $|x|_\infty\le16R_0$ 的均匀平移平均。则 $L\le C\bar Q$，由 $S_W$ 逐项非负及半正定性，
$$
  S_L(W,W)\lesssim S_{\bar Q}(W,W)
        \le\sup_{|x|_\infty\le16R_0} S_Q(\tau_x W,\tau_x W)
        \lesssim S_Q(W,W)+b_s .
$$
再用固定 $P,a\ge0$ 的 $S(P,a;\cdot,\cdot)$ 半正定性即得 (6)。此处不需 $S_D$ 对带号窗 $D$ 半正定。

## 六点有号积分

置 $Y=C_1(G,D,D)$。下证
$$
                              \left|\int Y\right|\lesssim\sqrt\gamma.
                                                                    \tag{7}
$$
只须考虑 $\gamma\le1$。对 $p=P,Q,J_0$ 均有
$$
       |V(p,D)|\lesssim\sqrt\gamma,\qquad V(p,G)\lesssim1 .
$$
第一项由[球壳通量比较 (6)](weight.md#读出盒缝的局部函数)取 $z_p$ 作为局部插入。第二项直接用高度和二点上界。令 $a=Q+tJ_0$，$t=0,1,2$，则 (6) 适用。

按[一枚真根的导数 (7)](../reconnect/mixed.md#一次正源变化不需要平滑根自身的平方)及其最后的系数等式，
$$
        [x y^2 w]\, e^{-y V(a+x P,D)}
                 \langle e^{z_{a+x P}+y\bar z_D+w\bar z_G}\rangle
                                   =O(\sqrt\gamma) .
$$
去掉指数前因子仍有同一上界，因为其非常数系数均为 $O(\sqrt\gamma)$，所需固定低阶原矩均由逐对抽取有界。取 $t$ 的一次项正比于
$\langle z_P z_Q z_{J_0}\bar z_G\bar z_D^2\rangle=\int Y$，插值即证 (7)。

## 先分第二层

记 $Z=B(D,D)_+$。对 $i=1,2,3$ 写
$$
        L_i=C_i(G^i,W,W)+C_i(G^i,U,U).
$$
$\int L_i\lesssim1$。确实粘回原图后，正腿是 $P,Q,J_0$ 和 $i-1$ 枚 $J_1$，反端是 $G,W,U$ 中的若干枚。相应二点的上界都是常数，使用[逐对抽取](../reconnect/exchange.md#结论)即可。逐缝非负性及 (4) 给出
$$
    Y_+\le L_1,\qquad
    \frac{H}{K_1}L_1\lesssim\sum_i L_i,\qquad
    \frac{H}{M'}Z\lesssim\sum_i L_i .                              \tag{8}
$$
最后一步先用 $Z\le B(W,W)+B(U,U)$。

任取 $T\ge1$。在 $H\le T K_1$ 上以 (5) 的第二式和 (2) 的第二式上控 $\int Y_+$，在余下记录上直接用 (8)，得
$$
                 \int Y_+\lesssim T\gamma+T^{-1}.
$$
于是 (7) 给
$$
                 \int |Y|\lesssim T\gamma+T^{-1}+\sqrt\gamma .     \tag{9}
$$
这一步只在正部需要额外一对时才用更高阶的交错。负部可由有号物理积分恢复。

## 再分第一层

任取 $L\ge1$，分三类记录。

* $K\le L M$ 时，用 $Z\le B(v,D)^2/M$ 及 (2) 的第一式，所费至多 $CL\gamma$。
* $K>L M$ 且 $H\le T K_1$ 时，按 (3) 有 $K_1>L M'$。用 (5) 第一式、(2) 第二式及 (9)，所费至多 $C L^{-1}(T\gamma+T^{-1}+\sqrt\gamma)$。
* $K>L M$ 且 $H>T K_1$ 时，按 (3) 有 $H>L T M'$，故 (8) 给 $C/(LT)$。

取 $T=\gamma^{-1/2}$，$L=\gamma^{-1/4}$，即得正部的上界。$\gamma>1$ 时直接用逐对抽取。最后粘回原图有
$$
           \int B(D,D)=2V(P,D)V(Q,D)-2S(P,Q;D,D).
$$
右边由 (6) 及一次通量至多为 $O(\gamma)$。用 $|x|=2x_+-x$ 即证 (1)。
