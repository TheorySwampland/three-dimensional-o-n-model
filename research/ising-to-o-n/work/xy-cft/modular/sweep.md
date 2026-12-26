# 圆盘和直臂的实际压强代价

**原格定理，研究推导待复核。** 在自由 XY 的 $\beta_\chi$，采用[转动平移平均熵](mean.md#共同的尺度代价)。这里保留实际的 $H_j,P_n,V_j$，不用假定压强均值界。把[圆周扫掠](../../ising-ii/sweep.md)的两处互信息直接交给[整块量子外部](../action/direct.md#任意两层矩形)，可将上侧的余项控制在当阶的 $H_j$。

## 圆盘

令 $D(r)=S(D_r)$，$D_r$ 是半径 $r$ 的开圆盘。则
$$
 \begin{split}
    &\lim_{r\to\infty}D(r)/r=\pi s_*,\\
    & [D(r)-\pi s_*r]_+ + [D(r)-rD'(r)]_+\lesssim H_j
                                      \qquad (2^j\le r\le2^{j+1},\ j\ge0),\\
    & C(r)=D'(r)/\pi-s(2r)\ge0,\qquad
         \int_0^{2^n} C(r)\,dr\lesssim P_n .
 \end{split}                                                        \tag{1}
$$
$s$ 和 $s_*$ 已包括方向平均。$D'(r)=2\pi r h(D_r,z)$，$|z|=r$，见[切点积分](../../ising-ii/disk.md#旋转平均与层集)及[根增量](column.md#量和界)。切圆盘随半径嵌套，且固定非零格点在圆周上只排除零测方向，故 $D'(r)/r$ 非负、连续且不增。[直线扫掠](../../ising-ii/sweep.md#等半径圆盘的运动)给出 $C(r)\ge0$，从而 $D(r)/r$ 的下极限至少为 $\pi s_*$。

上界沿用[凸多边形证明](../../ising-ii/disk.md#边界上一排小矩形)，所用定量输入如下。

* 对固定矩形按 $r$ 倍放大，平均熵除以 $r$ 趋于半周长乘 $s_*$。事实上，边长 $m=2^j$ 的方形有 $|S(m,m)-2ms_*|\lesssim P_j=o(m)$。两边从 $m$ 分别延长至 $O(m)$ 的固定倍数，单位增量下界为 $s(m)$，上界用从 $m/2$ 到 $m$ 的割线，[平均矩形 (1)](mean.md#共同的尺度代价)中的误差为 $O(V_{j-1}/m)$。取 $m$ 为不超过较短边的最大二进幂即可。
* 任一固定多边形边界两侧放宽度固定、长 $L=\sqrt r$ 的矩形，相邻间隔 $\epsilon L$，各顶点留足 $O_\epsilon(L)$。同一侧的总相关熵至多 $O_\epsilon((r/L)L^\gamma)=o(r)$。确实每个矩形都放在一块同阶长宽且留有正比间隙的斜矩形内，用[整个外部上界](mean.md#先做原坐标和外部)逐个展开。由两侧互信息的下界，令 $r\to\infty$，再令 $\epsilon\downarrow0$ 及宽度趋无穷，所得多边形平均熵除以 $r$ 的下极限至少为半周长乘 $s_*$。
* 固定凸多边形可写成有限张**普通转角矩形**的交。上一步适用于各中间并集，半周长在交并下相加守恒，故次模性归纳给出凸多边形的极限。[层集比较](../../ising-ii/disk.md#旋转平均与层集)给出 $D(r)$ 不超过内切半径为 $r$ 的任意正多边形的平均熵。令边数趋于无穷得上界。

再用[相反两弧的圆周扫掠](../../ising-ii/sweep.md#一次整圆运动)得到
$$
                    D(3r)+D(r)\le 4rD'(r)+C_0 H_j .
$$
两块起始短弧扫过区在固定原格水平方向上由长 $\gtrsim r$ 的间隔分开，并可各自用边长同阶的原坐标矩形包住。圆盘与三倍圆盘外部则用内外同心正方形，半边分别取 $r$ 与 $2r$。两处均可直接用[任意两层矩形](../action/direct.md#任意两层矩形)的上界，取其中的压强权指数为 $\sigma$，小半径用单点界。

按[向大尺度的迭代](../../ising-ii/sweep.md#推向较大尺度)，记 $F(r)=r D'(r)-D(r)$，$j(r)=\lfloor\log_2 r\rfloor$，有
$$
 [-F(r)]_+\lesssim \sum_{m\ge0}
       \int H_{j(r e^u)}\,d\mu^{*m}(u),
 \qquad d\mu(u)=\tfrac34 e^{-u}\mathbf1_{[0,\log3]}(u)\,du .
$$
迭代中的余项可由 $D(r)/r$ 和 $D'(r)$ 在 $r\ge1$ 有界送走。由 $H_{j(r e^u)}\le 2^\sigma e^{\sigma u}H_j$ 和 $\int e^{\sigma u}d\mu(u)\le(3/4)\log3<1$，右侧为 $O(H_j)$。再从 $r$ 积至无穷，用 $\sigma<1$ 得
$$
         D(r)-\pi s_* r
          \le\int_0^\infty e^{-u}[-F(r e^u)]_+\,du\lesssim H_j.
$$
最后 $\int_0^R C(r)\,dr=D(R)/\pi-Rs_*+\int_0^R[s_*-s(2r)]\,dr$，条带率误差按 $V_j$ 求和，得 (1)。

## 直臂

对单位向量 $e$ 和 $L\ge0$ 置
$$
       E_r(L)=S(D_r+[0,L]e)-D(r)-L s(2r).
$$
记 $u_\phi=(\sin\phi,\cos\phi)$，$e_1=(1,0)$，$T_{r,v}=D_r+[-vr,0]e_1$，允许 $v=\infty$。定义
$$
 J_v(r,\phi)=2r^2\sin\phi\,[h(D_r,r u_\phi)-h(T_{r,v},r u_\phi)]
                 \qquad(0<\phi<\pi/2).
$$
则 $E_r$ 非负、递增、凹，$J_v$ 非负且随 $v$ 不减，并且
$$
 \boxed{\quad
  E_r(r)\le r C(r)=\int_0^{\pi/2}J_\infty(r,\phi)\,d\phi,\qquad
  E_r(vr)=\int_0^v\int_0^{\pi/2}
               [J_\infty(r,\phi)-J_w(r,\phi)]\,d\phi\,dw .
 \quad}                                                            \tag{2}
$$
第二式的 $v$ 有限。事实上圆盘沿 $e_1$ 每前进一个单位，扫过区单位长度的熵增量是
$$
           r\int_0^\pi \sin\phi\ h(T_{r,L/r},r u_\phi)\,d\phi .
$$
可先在任何长度区间积分，以首次进入点和接触方向换元，所用的条件恰为已扫过的区域。平移积分去掉并列进入的零测情形。增量随 $L$ 不增，趋于 $s(2r)$，因为长条除两端外是宽 $2r$ 的矩形。于是 $E_r$ 有所述凹性和单调性。用 $\phi\mapsto\pi-\phi$ 的对称性，取无穷时用单点界支配，即得 (2)。

特别是 $r=e^t$ 时，圆盘和无穷直臂的总信号 $r C(r)$ 在 $t\le0$ 上为 $O(e^{2t})$，在 $t\le n\log2$ 上的积分为 $O(P_n)$。在[均值条件](../entropy/mean.md)下，这给任意正指数的时间卷积以绝对收敛和有界前缀均值。无条件的增长上界只自动给出大于 $\gamma$ 的指数下的收敛。
