# 正多边形的径向比较与短臂损失

**原格定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[公共顶弧](crown.md)的平均熵、角度、时间卷积和实际压强代价。参照 Ising II 的[多边形尖端](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Inner/Polygon/Tip.lean)、[径向估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Inner/Polygon/RadialBound.lean)和[损失的分拆](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Inner/Polygon/Loss.lean)。这里将每一阶多边形直接同其内切圆盘对齐，沿径向同时扣除整盘导数。这样可跳过圆角方形和有限矩形比较。无条件给出有幂次小量的有限前缀上界，也给出指数卷积版本。

## 角读数

令 $r=e^t$，按[圆盘和直臂](../modular/sweep.md)置
$$
 \begin{gathered}
  Y(t)=r C(r)=\int_0^{\pi/2}J_\infty(r,\theta)\,d\theta,\qquad
  X(t)=r[s_*-s(2r)],\\
  R_\eta(v,t)=\int_0^\eta
         [J_\infty(r,\theta)-J_v(r,\theta)]\,d\theta,\qquad
  R=R_{\pi/2},\qquad E_v(t)=E_r(vr)=\int_0^v R(w,t)\,dw .
 \end{gathered}                                                     \tag{1}
$$
$J_v=2r^2\sin\theta$ 乘以单点增量从圆盘变到向左扫 $vr$ 的直臂所减少的量。$R_\eta$ 非负，关于 $v$ 不增，且不超过 $Y$。记 $0<p\le1/384$，取
$$
    Z_p(t)=\int_0^{\pi/2}\min(\theta^p,1)J_\infty(r,\theta)\,d\theta .
$$
对任意 $0<\epsilon\le1$ 和 $0\le m_\epsilon\le1$，要求 $1-m_\epsilon(\theta)\le\epsilon/\theta$，定义
$$
   L_\epsilon(t)=\int_0^1\int_0^{\pi/2}
       (1-m_\epsilon(\theta))[J_\infty(r,\theta)-J_w(r,\theta)]\,d\theta\,dw .
$$
特别可取
$$
  m_\epsilon(\theta)=
     \min((\theta/\epsilon)^p,1)-
       c_\epsilon\min((\theta/\epsilon)^p,\epsilon/\theta),
               \qquad 0\le c_\epsilon\le1 .
$$

按[实际压强](../modular/mean.md#共同的尺度代价)取 $0<\gamma<\sigma<1$。将 $V_j$ 取大至同时覆盖[公共弧](crown.md)、[单肩](../modular/solo.md)、$H_j$ 和 $X$，仍有 $\sum_{j=0}^k V_j\lesssim P_k$。对 $0<v\le1$ 有
$$
 \boxed{\begin{aligned}
  \int_0^{k\log 2} L_\epsilon(t)\,dt
         &\lesssim \epsilon^\delta P_k,\qquad
        \delta=\min(1,7(1-\sigma))/50,\\
  \overline E_v(t)/v
         &\lesssim_\alpha v^{-1/4}\,[\bar V(t)+\overline Z_p(t)],\\
  \overline L_\epsilon(t)
         &\lesssim_\alpha \epsilon^{3/200}\,[\bar V(t)+\overline Z_p(t)] .
 \end{aligned}}                                                     \tag{2}
$$
第一行不要求压强均值条件。后两行只在 $\bar V(t)<\infty,\ 0<\alpha\le1/8$ 时使用。此时所有要用的非负项均可积。事实上 $\int_0^{k\log2}Y\lesssim P_k$，$V_j\ge H_j$，对各级前缀乘 $2^{-k\alpha}$ 后求和即知 $\bar Y$ 有限。负半轴用单点熵和有限的条带率上界。这给 Ising II 两项多边形估计带有 $\bar V$ 代价的版本。未将 $\bar V$ 替换为对时间一致的常数。

## 径向导数的共同主项

固定 $n\ge10^7$，置 $\phi=\pi/(2n)$，$d_n=2n\tan\phi$。固定内切半径 $q>0$，$r=e^t<q$ 时取
$$
       l=2(q-r)\tan\phi,\qquad A=A_n(l,r),\qquad
       F_n(q,r)=S(A)-s_*[d_n(q-r)+\pi r].
$$
中括号是半周长。当 $r=q$ 时图形退为圆盘，$F_n(q,q)=D(q)-\pi q s_*=:F(q)$，且
$\partial_t F(e^t)=\pi(Y(t)-X(t))$。

用 $z_\theta=r(\sin\theta,\cos\theta)$ 和
$$
         \Delta(\theta)=h(D_r,z_\theta)-h(A,z_\theta),\qquad
         w(\theta)=\tan\phi\sin\theta-(1-\cos\theta).
$$
沿固定的 $q$ 改变 $r$ 时，正多边形的直边不作法向移动。每个圆角处以两条相邻直边的交点为固定点，圆心沿内角平分线移动，向内的单位半径法向速度为 $\cos(\theta-\phi)/\cos\phi-1=w(\theta)$。由[进入格点公式](../modular/trapezoid.md#刚性移动)，
$$
       \partial_t F_n(q,e^t)
           =4 n r^2\int_0^\phi w(\theta)\Delta(\theta)\,d\theta
                         -(d_n-\pi)(Y(t)-X(t)).                     \tag{3}
$$
这里有 $2n$ 个圆角，每个圆角按对称性折半。原来是负号乘 $h(A,z_\theta)$ 的积分，换成增量差时用 $h(D_r,z_\theta)=D'(r)/(2\pi r)$ 及 $\int_0^\phi w=\tan\phi-\phi$。式子只需几乎处处成立。紧半径区间上的绝对连续性由对称差面积乘单点熵给出，包括到 $r=q$。圆弧上并列进入的排除与[公共顶弧](crown.md#切点固定后的上沿)相同。不移动的直边只需排除落在该直线上的格点。

由 $D_r\subset A$，有 $\Delta\ge0$。$A$ 包含长度 $l$ 的直臂 $B(l,r)$，又在所有支撑角 $[0,2\phi]$ 的半平面交中。因此对 $0<\theta<\phi$，
$$
 \frac12 J_{l/r}(r,\theta)
     \le r^2\sin\theta\,\Delta(\theta)
     \le W_{2\phi}(t,\theta)
$$
右侧采用[单肩的记号](../modular/solo.md#误差)，因 $p(A_{2\phi},z)\le h(A_{2\phi},z)$。令
$$
       H_n(q,t)=\partial_t[F_n(q,e^t)-F(e^t)] .
$$
在 (3) 的上界只留 $w\le\tan\phi\sin\theta$，把 $W_{2\phi}$ 换成 $J_\infty/2$ 和误差。$J_\infty$ 的积分系数恰为 $d_n$。在下界用
$$
  \frac{w}{\tan\phi\sin\theta}=1-\frac{\tan(\theta/2)}{\tan\phi}.
$$
扣掉的末项在 $0<\theta\le\phi$ 上至多 $C(\theta/\phi)^p$，漏掉的 $\theta>\phi$ 部分也由 $C n^p Z_p$ 计费。由于 $4\phi\le10^{-6}$，得到
$$
 \boxed{\qquad
     -C[R(l/r,t)+n^p Z_p(t)]
           \le H_n(q,t)\le C[U_{4\phi}(t)+X(t)] .
              \qquad}                                               \tag{4}
$$
另有 $H_n(q,t)\ge-C Y(t)$，直接从 (3) 舍去非负的积分得到。

## 横向延长的代价

令 $A^-=A+(-\infty,0]e_1$，$e_1$ 为正横轴单位向量，置
$$
     G_n(q,r)=r^2\int_0^{\phi/2}\sin\theta\,
                [h(A,z_\theta)-h(A^-,z_\theta)]\,d\theta .
$$
有
$$
       0\le G_n(q,r)\le r[d_n^{-1}\partial_q F_n(q,r)+s_*-s(2q)] .  \tag{5}
$$
事实上将 $A$ 向右扫 $u$，在各高度 $y$ 从右端 $z(y)$ 读入。新点进入时，将图形向左平移回去，条件为 $A+[-u,0]e_1$。平均熵的初斜率是沿 $y$ 积分的 $h(A,z(y))$，无穷斜率换成 $h(A^-,z(y))$。严谨地可先对有限延长量按进入位移积分，再从两端分别取极限。无穷端用单调穷竭，零端用单点界和局部收敛。以 $z(y)$ 为根时，非零格点落在同一图形边界上的方向至多有限个，因所有圆心都在图形内部。扫描区域的熵除以长度趋于 $s(2q)$，由同高矩形只相差两端有界面积即得。因此初斜率减 $s(2q)$ 是积分非负的根差，取所用圆弧的部分再乘 $r$ 即为 $G_n$。

为看初斜率的系数，将正 $2n$ 边形写成 $n$ 个长度为 $l$、方向依次相差 $\pi/n$ 的线段之和，允许整体平移。确实这组线段的和具有依次转过 $\pi/n$ 的 $2n$ 条等长边。增加所有线段同一长度时，法向速度是各正向投影之和，因为支撑函数相加。各次延长的进入公式按转动对称给相同初斜率。若将线段取为中心对称的线段，速度换为绝对投影的一半，积分不变。再乘 $\partial_q l=2\tan\phi$，即得 (5)。本次运动可取固定多边形中心，绝对连续性及进入公式同 (3)。

取[公共顶弧](crown.md#公共弧的代价)中的标签，令 $n\ge v^{-8}$，$q_-=nvr/16,\ q_+=nvr/12$，$G_{n,v}(t)=\mathbb E_\xi G_n(nv\xi r,r)$。由 (5)，对 $q$ 积分得
$$
 G_{n,v}(t)\lesssim\frac1{nv}\left(
    [F_n(q_+,r)-F_n(q_-,r)]_+
           +\int_{\log q_-}^{\log q_+} X(z)\,dz\right).             \tag{6}
$$
在差的两个端点各自用
$$
              F_n(q,r)-F(r)=-\int_t^{\log q} H_n(q,z)\,dz .         \tag{7}
$$
这里正好是同一圆盘余项，无须再证明对一个参考多边形的有限放大上界。

## 两种时间估计

先只用 $-C Y$ 和 (4) 的上界。在 (6) 代入 (7)，得
$$
       G_{n,v}(t)\lesssim\frac1{nv}
               \int_0^{\log(nv)}[X+Y+U_{4\phi}](t+z)\,dz.
$$
用[各角带的和](../modular/solo.md#误差)及 $P_{k+j}\lesssim 2^{\sigma j}P_k$，右侧从 $0$ 到 $k\log2$ 的积分至多为 $C(nv)^{-1}\int_0^{\log(nv)} e^{\sigma z}P_k\,dz$。于是
$$
                \int_0^{k\log2}G_{n,v}\lesssim (nv)^{\sigma-1} P_k . \tag{8}
$$

若用指数卷积，则取 $\tau=1/4$，
$$
          M(t)=\int_0^1\tau u^{\tau-1}R(u,t)\,du .
$$
有 $E_1\le M\le Y$ 和 $R(w,t)\le\max(1,w^{-\tau})M(t)$，均由单调性。对 $z<\log q$，取 $\rho=e^z$ 时，
$$
       \frac{l}{\rho}=2\tan\phi\,(e^{\log q-z}-1)
                      \gtrsim n^{-1}(\log q-z).
$$
故 (4) 下界的第一项只需 $C n^\tau[1+(\log q-z)^{-\tau}]M(z)$。另一方面由[单肩卷积 (3)](../modular/solo.md#平均选择角段的下端)，
$$
      \overline U_{4\phi}\lesssim
          \bar V+\overline E_1+n^p\overline Z_p .
$$
确实远处读数 $F_{4\phi}$ 的支撑离零至少 $\phi/32$，其权有界。单肩末项中的 $\theta^{1/12}$ 至多为 $\theta^p$。

在 (6)、(7) 中只需取 $q_+$ 处的下界和 $q_-$ 处的上界。对 $L>0$，
$$
       \int_0^L e^{\alpha u}[1+(L-u)^{-\tau}]\,du
                     \lesssim_\alpha e^{\alpha L}.
$$
每个读数向前平移 $u$ 的卷积代价至多 $e^{\alpha u}$ 倍，故
$$
 \overline G_{n,v}
     \lesssim_\alpha (nv)^{\alpha-1}n^{1/4}
                          [\bar V+\bar M+\overline Z_p]
     \lesssim_\alpha n^{-1/2} [\bar V+\bar M+\overline Z_p].         \tag{9}
$$
最后一步用 $nv\ge n^{7/8}$ 及 $\alpha\le1/8$。

## 扣下尖端

对 $0<\eta\le\phi/2$，有
$$
           R_\eta(v,t)\le 2 G_{n,v}(t)+2\eta W_{n,v}(t),           \tag{10}
$$
其中 $W_{n,v}$ 为[公共顶弧的无权根差](crown.md#公共弧的代价)。事实上长度 $vr$ 的直臂含 $B(l,r)$，而 $A^-$ 含无穷直臂。将差在 $A$ 处分成两段，一段保留 $\sin\theta$，另一段用 $\sin\theta\le\eta$，两段均可放大积分到 $\phi/2$。对标签取平均即得。

取 $n=\lceil Q v^{-8}\rceil,\ \eta=n^{-6}$，$Q\ge10^7$ 待定。由 (9)、(10) 和[公共顶弧 (1)](crown.md#公共弧的代价)，
$$
      \overline R_\eta(v,\cdot)
           \lesssim_\alpha Q^{-1/2} v^4 [\bar V+\bar M+\overline Z_p].
                                                                    \tag{11}
$$
角度其余部分至多为 $n^{6p} Z_p\lesssim Q^{6p}v^{-48p}Z_p$。将两项对 $\tau v^{\tau-1}dv$ 积分，因 $48p<\tau$，第二项可积。取 $Q$ 足够大吸收第一项中的 $\bar M$，得
$$
                 \bar M\lesssim_\alpha\bar V+\overline Z_p .
$$
结合 $E_v/v\le v^{-\tau} M/(1-\tau)$ 得 (2) 第二行。

最后只需
$$
          L_\epsilon\le E_v+ R_\eta(v,\cdot)
                              +(\epsilon/\eta) E_1 .                \tag{12}
$$
这是先去掉 $0\le w\le v$，余下对小角只取 $w=v$，对大角使用权上界。取 $v=\epsilon^{1/50}$，仍用上述 $n,\eta$，则 $\epsilon/\eta\lesssim_Q \epsilon^{1/25}$，$v^{1-\tau}=\epsilon^{3/200}$。由 (11) 和 (12) 得 (2) 末行。

有限前缀取同样参数，$Q$ 只须固定为 $10^7$。用 $E_v\le v Y$、(8) 和[公共顶弧 (1)](crown.md#公共弧的代价)，三项的前缀和至多为
$$
       C P_k \left(v+(nv)^{\sigma-1}+n^{-2}+\epsilon n^6\right)
                   \lesssim \epsilon^\delta P_k .
$$
这证明了 (2) 第一行。
