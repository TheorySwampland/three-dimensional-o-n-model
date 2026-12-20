# 同一批虚根上的两种荷响应

取任意有限零场铁磁单位球面图，整数 $N\ge2$。令 $D\ge0$ 非零，在场 $rD$ 下取期望，$r\ge0$。以 $X$ 为纵向，$Y$ 为一个横向，记
$$
 M_i(r)=\langle X_i\rangle,\qquad
 K_{ij}(r)=\langle Y_iY_j\rangle,\qquad
 L_{ij}(r)=\operatorname{Cov}(X_i,X_j).
$$
$i,j$ 可以相同，可以不在 $D$ 上。以下对每一对同时使用同一组实数 $s_\ell$ 与 $a_{i\ell}$，但允许复相位依赖于该对。

## 共同谱

将 $\langle\exp(r X_D)\rangle_0$ 写成 $t=r^2$ 的整函数，按重数列出其根 $-s_\ell$。则 $s_\ell>0,\ \sum_\ell s_\ell^{-1}<\infty$。存在
$$
      a_{i\ell}\ge0,\qquad
      \sum_i D_i a_{i\ell}=2,\qquad
      \frac{M_i(r)}r=\sum_\ell\frac{a_{i\ell}}{s_\ell+t}.              \tag{1}
$$
当 $r=0$ 时左侧指右极限。取
$$
  g_{ij}(0)=\sqrt{2 K_{ij}(0)},\qquad w_{ij,\ell}=\sqrt{a_{i\ell}a_{j\ell}}.
$$
存在模长为一的复数 $\xi_{ij,\ell},\zeta_{ij,\ell}$，使得
$$
 \begin{aligned}
  g_{ij}(t)&=g_{ij}(0)
        -\sum_\ell \xi_{ij,\ell}
                   \frac{t\,w_{ij,\ell}}{\sqrt{s_\ell}(s_\ell+t)},\\
  h_{ij}(t)&=\sum_\ell \zeta_{ij,\ell}\frac{w_{ij,\ell}}{s_\ell+t},\\
  \boxed{\quad K_{ij}(r)+L_{ij}(r)=|g_{ij}(t)|^2,\qquad
    K_{ij}(r)-L_{ij}(r)=t|h_{ij}(t)|^2 .\quad}                         \tag{2}
 \end{aligned}
$$
两级数在避开极点的复紧集上绝对一致收敛。第一式采用在零点减去常数的形式。下文不使用相位的唯一性。

## 有限多项式

令 $z_i=X_i+\mathrm i Y_i$，用
$$
  P(p,q)=\left\langle\exp\sum_i(p_i z_i+q_i\bar z_i)\right\rangle_0 .
$$
由[两种荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，$P$ 是实系数多项式的复紧极限。逼近多项式仍记 $P$，它们系数非负，常数项归一为一，交换 $p,q$ 不变，每个单项式两种荷总次数相等，$P(p,-q)$ 实稳定。最后这条用
$P(p,-q)=P(-\mathrm i p,-\mathrm i q)$。交换对称性来自所引逼近在无定向偏差时保持第二坐标的共同反号。

先取 $D$ 严格正，置
$$
 Z(t)=P(tD/2,D/2),\quad
 f_i(t)=\partial_{p_i}\log P,\quad
 R_{ij}(t)=\partial_{p_i}\partial_{q_j}\log P,\quad
 H_{ij}(t)=-\partial_{p_i}\partial_{p_j}\log P ,
$$
所有偏导均在两列源 $(tD/2,D/2)$ 上评价。设 $Z$ 次数为 $n$，则 $P$ 的 $p$ 总次数也为 $n$。$Z$ 的根全实，记为 $-s_\ell$，且 $s_\ell>0$。可先设根互异。确实所引逼近的单点多项式在 $p_iq_i$ 上有互异负根。先将严格正的 $D$ 作任意小的一般位置扰动，使得无相互作用时的各点根互异。再把所引逼近中的全部边强度同时乘以接近一的正数。各项系数在此倍数上都是多项式，未归一化的最高次项不变，因为只有恒等算子保留全部次数。判别式在倍数为零处不消失，故可避去它的全部零点。以上扰动可在每一个固定的逼近阶数下任意小。

$f_i$ 在无穷远为零，且其所有极点留数 $a_{i\ell}$ 非负。事实上把 $p_i$ 增加一个上半平面变量，$t$ 的根不能进入上半平面。对单根的隐式微分给出根沿该变量的导数 $-a_{i\ell}\le0$。故有 (1) 右侧的部分分式，求和关系由
$\sum_i D_i f_i=2Z'/Z$ 得到。两源对称和次数平衡又给
$$
                    \partial_{q_j}\log P=t f_j(t).
$$

在整个实轴上，$Z^2 R_{ij}, Z^2 H_{ij}$ 是非负实多项式。这里需要实稳定多项式在任一非零实点上对数混合偏导非正。固定其余变量为实数后，只保留两个变量。沿第一个变量对数求导，再把它取实数，得到关于第二个变量把上半平面送入闭下半平面的函数，因为第一个变量的根都不在上半平面。由实轴边界处的一阶展开即得符号。两个变量相同时直接用实根性。应用到 $P(p,-q)$ 就得到上述两个非负式。

$Z^2 H_{ij}$ 的次数至多 $2n-2$，$Z^2 R_{ij}$ 的次数至多 $2n-1$，后者由全实轴非负也至多 $2n-2$。因此都能写成次数至多 $n-1$ 的复多项式与其系数共轭多项式的积。只需对实根各取一半重数，对每对非实共轭根取一侧，非零首项系数取正平方根。由此有次数严格低于分母的有理函数 $g,h$，分母均用 $Z$，在实轴上
$$
                  R_{ij}=|g|^2,\qquad H_{ij}=|h|^2 .
$$
在 $-s_\ell$ 处，$R_{ij},H_{ij}$ 的二阶主部系数分别为
$s_\ell a_{i\ell} a_{j\ell},a_{i\ell}a_{j\ell}$。确实二阶项只来自两个一阶对数偏导的积。因此 $g,h$ 在该处的留数模长分别为 $\sqrt{s_\ell}\,w_{ij,\ell}$ 与 $w_{ij,\ell}$。取 $g$ 的相位使 $g(0)\ge0$，部分分式展开即得 (2) 前两式的形式。

## 通过球面极限

由次数平衡，将 $(p,q)$ 换成 $(p/r,rq)$ 不改变 $P$。在真实球面模型上，这将 $(tD/2,D/2)$ 换为物理场的平衡荷源。在 $r>0$ 时
$$
 f_i(t)=M_i(r)/r,\quad
 R_{ij}(t)=K_{ij}(r)+L_{ij}(r),\quad
 H_{ij}(t)=(K_{ij}(r)-L_{ij}(r))/t .
$$
这些式子在零点用延拓。多项式的偏导随配分一起收敛。允许 $D$ 的零坐标，先作正扰动再沿对角列取极限。

$Z(t)$ 在每个复紧集上一致收敛到球面场配分。归一化及 Hurwitz 定理给根参数统一的正下界，且 $\sum_\ell s_\ell^{-1}=Z'(0)$ 在逼近中有统一上界。故可沿子列把所有有限根按重数取极限，未留在有限区间的参数只能趋于无穷。沿每个留在有限区间的根，同时取 $a_{i\ell}$ 及两种相位的极限。这里使用
$$
                       \sum_\ell a_{i\ell}/s_\ell=f_i(0)
$$
给出的统一界。对多重根无需指定原有次序。把 $a_{i\ell}/s_\ell$ 当作该根处的质量，若有质量逃到无穷远，则 $f_i(t)$ 的极限会在所有 $t>0$ 上至少等于该质量。但 $M_i(r)/r\le1/r$，故没有这种质量。这样得到 (1)。由 Cauchy 不等式，$\sum w_{ij,\ell}/s_\ell$ 同样有界且在无穷远没有损失，于是 $h$ 的级数通过极限，$g(t)-g(0)$ 的级数还多一个 $O_t(s_\ell^{-1/2})$ 因子。$g(0)=\sqrt{R_{ij}(0)}$ 直接通过极限。这就证明了 (2)。

## 两个场强间的比较

令 $0\le u<v$，记
$$
    A_i=M_i(u)/u-M_i(v)/v,\qquad B_i=v M_i(v)-u M_i(u).
$$
由 (1) 两者非负，零场商按连续取值。则
$$
 \begin{aligned}
 \big|\sqrt{K_{ij}(v)+L_{ij}(v)}
      -\sqrt{K_{ij}(u)+L_{ij}(u)}\big|
 &\le \sum_\ell\frac{(v^2-u^2)\sqrt{s_\ell}\,w_{ij,\ell}}
                         {(s_\ell+u^2)(s_\ell+v^2)}\\
 &\le\min(\sqrt{A_i B_j},\sqrt{A_j B_i}).                          \tag{3}
 \end{aligned}
$$
这是 (2) 和 Cauchy 不等式。相同地有
$$
 \begin{aligned}
   |h_{ij}(v^2)-h_{ij}(u^2)|&\le\sqrt{A_i A_j},\\
   |v^2 h_{ij}(v^2)-u^2 h_{ij}(u^2)|&\le\sqrt{B_i B_j}.
 \end{aligned}
$$
令两个场强靠拢，(3) 给出几乎处处的估计
$$
 \left|\frac{d}{d\log r}\sqrt{K_{ij}+L_{ij}}\right|
 \le\min_{(a,b)=(i,j),(j,i)}
           \sqrt{(M_a-r M_a')(M_b+r M_b')}.
$$
这些比较只需两个端点的磁化随同一条射线的响应。若 $i=j$ 或两个端点有相似的磁化曲线，(3) 右端的最后一个界可能丢掉大部分谱信息。

## 普通自由中心的必要重叠

在[二点裁剪后的远场谱](../clipped-spectrum.md#普通自由中心)的情形，若普通自由中心异常，可取那里的同一有限削弱、近邻点对 $i,j$ 和远场列 $D$。令
$$
                  \delta=\sqrt{2\eta_p(C_{ij})/N}
                              -\sqrt{2\pi_p(C_{ij})/N}>0 .
$$
在每一张图上任选上述共同表示。对每个固定 $\epsilon>0$，有
$$
  \boxed{\quad
    \liminf_{L\to\infty}
      \operatorname{Re}\sum_{s_\ell<\epsilon}
          \xi_{ij,\ell}\frac{\sqrt{a_{i\ell}a_{j\ell}}}{\sqrt{s_\ell}}
          \ \ge\ \delta .\quad}                                       \tag{4}
$$
确实 $g_{ij}(0)-|g_{ij}(1)|\to\delta$，而 $M_i(1),M_j(1)\to0$。在 (2) 的 $g$ 级数里删去 $s_\ell\ge\epsilon$，再在剩余部分把 $(1+s_\ell)^{-1}$ 改成一，总误差至多
$(\epsilon^{-1/2}+\epsilon^{1/2})\sqrt{M_i(1) M_j(1)}$。取实部即得 (4)。

特别地，两个端点都要在相同的根上出现足够大的权。可以在每个相同根上先对其全部重数求和，令
$$
      m_i(s)=\sum_{\ell:s_\ell=s} a_{i\ell}/\sqrt{s}.
$$
则 (4) 左侧换成 $\liminf\sum_{s<\epsilon}\sqrt{m_i(s)m_j(s)}$ 仍然成立，由 Cauchy 即证。这个必要条件不依赖于如何分开多重根，也可直接从各自磁化的留数读取。它未排除两者在很小的根上同时有质量。
