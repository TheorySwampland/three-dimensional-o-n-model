# 用化学势增压控制实场中的每一层距离

**研究推导，待复核。** 三维最近邻铁磁单位球面，任意固定 $N\ge2$。沿第一内轴 $X$ 加齐次实场 $h>0$，取横轴 $Y$，记
$$
 \begin{aligned}
      T(x)&=\langle Y_0Y_x\rangle_h,\qquad
      H(x)=\operatorname{Cov}_h(X_0,X_x),\\
      M&=\langle X_0\rangle_h,\quad \chi=M/h,\quad p=hM,\quad
      r=p^{-1/3}.
 \end{aligned}
$$
$g(\mu)$ 为[同一个内平面上的零场化学势增压](../../../ising-to-o-n/work/continuity/density-energy.md#一扇区和横截面的拼接)。对 $L\ge1$ 和 $\mu>0$，
$$
 \boxed{\quad
 \frac1\chi\sum_{L\le |x|_\infty\le2L} T(x)
  \ \lesssim\
     e^{-c\mu L}\left(1+\frac{g(2\mu)}p\right)
      +\frac{L^3}{r^3}
              \left(1+\frac{g(2\mu)}{p(1+\mu L)^2}\right)^2 .
 \quad}                                                             \tag{1}
$$
也可对 $T+H$ 用同一上界。全程只用两种强度的**体**压强，不需要化学势偏移的有限截面单调性。第一项指数小，第二项在 $L\gg r$ 时通常没有用。对比只用二阶矩的[实场区间 (4)](plateau.md#两个场端的估计)。

## 任意两张正荷源表

在有限铁磁图中写 $z=X+\mathrm iY$，指数内的源取 $\sum_i(u_i z_i+v_i\bar z_i)$，两表均为严格正实数。配分函数的源展开系数非负，记其对数为 $F$。定义
$$
 \begin{aligned}
    a_i&=u_i F_{u_i},& b_i&=v_i F_{v_i},\\
    A_{il}&=-u_i u_l F_{u_i u_l},&
    B_{jl}&=-v_j v_l F_{v_j v_l},&
    W_{ij}&=u_i v_j F_{u_i v_j}.
 \end{aligned}
$$
所有这些量逐项非负。由[混合平方根估计 (2)](../disorder/probe.md#混合二阶导数的平方根)及交换两表，
$$
 \begin{aligned}
  u_i v_j u_l |F_{u_i v_j u_l}|&\le 2\sqrt{W_{ij}A_{il}W_{lj}},\\
  u_i v_j v_l |F_{u_i v_j v_l}|&\le 2\sqrt{W_{ij}B_{jl}W_{il}} .
 \end{aligned}
$$
所引页重点取两表相等的情形，但以上步骤仅在稳定多项式的正实点用三阶界，允许两表不同。其[两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)包括 $N=2$。由 $F(cu,c^{-1}v)=F(u,v)$ 微分，
$$
      a_i=\sum_l(A_{il}+W_{il}),\qquad
      b_j=\sum_l(B_{jl}+W_{lj}).
$$
现在取 $u_i=(h/2)e^{s\phi_i}$，$v_i=(h/2)e^{-s\phi_i}$，其中 $\phi$ 是任一实表。由 Cauchy 有
$$
 \left|\frac{d}{ds}\sqrt{W_{ij}}-
              \frac{\phi_i-\phi_j}{2}\sqrt{W_{ij}}\right|
           \le\|\phi\|_\infty\sqrt{a_i b_j} .                       \tag{2}
$$
事实上对第三导数求和时，两列分别取 $(\sqrt{A_{il}},\sqrt{W_{il}})_l$ 与 $(\sqrt{W_{lj}},\sqrt{B_{jl}})_l$。若 $W_{ij}$ 有零点，可在各正区间积分后用连续性，有限图的非负实解析函数的平方根局部 Lipschitz。$s=0$ 时
$$
          W_{ij}(0)=(h^2/4)\,[T(i,j)+H(i,j)] .                     \tag{3}
$$

## 只改一段时间边

先取整数 $L$，取周期横截面面积 $V$ 的有限长柱，时间两端自由。在柱内选 $0\le n\le 4L$ 的层段，$\phi(n)=n-2L$，两侧各按相邻端值常数延伸到柱端。令 $I$ 为 $1\le n\le4L-1$ 的全部点。置
$$
           D(s)=\frac1{VL}\sum_{i\in I}(a_i(s)+b_i(s)).
$$
先送柱长，再送横截面趋于无穷，则
$$
                      \limsup D(s)\lesssim p+g(2s).                \tag{4}
$$
说明极限次序和边界。对各点两源同时按倍数增加，因非负展开，对数配分是各倍数的对数的凸函数。在层段内部把 $h$ 加倍，两端层只乘 $3/2$。所得对数配分增量至少为 $(\log 2)VL D(s)$。而沿 $s$ 的偶凸性给原对数配分不小于 $s=0$ 处的值。后一偶性只需共轭交换两组源。故只需以上述改动后的配分除以原齐次实场配分。

沿时间逐层作角度的纯虚平移，或在非负定向展开中用守恒。源恢复为实场，只有从第零层到第 $4L$ 层的 $4L$ 组时间边带同一化学势 $s$，其余无偏移。若取向相反，交换 $s$ 与 $-s$ 不改估计。用对称转移 $K_{\sigma,t}$，其中 $\sigma$ 表示化学势，$t$ 表示实场强度。每步两端各取一半的层内作用和场，故原来的 $4L$ 步恰换成 $K_{s,2h}^{4L}$，包括两端的额外半份场。先送两边柱长趋于无穷，归一后的两端都是真正 $K_{0,h}$ 的单位首向量。由于 $K_{s,2h}$ 是正自伴，配分比至多为
$$
                       \left(\|K_{s,2h}\|/\|K_{0,h}\|\right)^{4L}.
$$
用[联合凸性](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)，对数取每层每点后，体极限至多为
$$
                    \tfrac12 g(2s)+\tfrac12 P(4h)-P(h),
$$
其中 $P$ 为只加实场的增压。$P(4h)\le16 hM(h)$ 即得 (4)。此步要求的是转移算子范数的上界，无须识别任何偏移 Gibbs 态。

在固定有限区间 $0\le s\le\mu$，同样取改动后相对原实场的对数配分作上界。其偶凸性使整个区间只需控制右端 $\mu$。因此以下 $s$ 积分取上极限时可先用统一常数界，再使用 (4)。对有限体积的零偏移局部量，先送柱长、再送横截面可得齐次正场极限。

## 积分与求和

取有序点对集合 $E\subseteq I^2$ 满足
$$
         L\le n_i-n_j\le 2L,\qquad
         |x_i^\perp-x_j^\perp|_\infty\le 2L .
$$
横向取周期距离。记 $w(s)=(\sum_E W_{ij}(s)/(VL))^{1/2}$。对 (2) 的每项乘衰减因子，从 $0$ 积至 $\mu$，再用欧氏范数三角不等式。由 $\sum_E W_{ij}(\mu)\le VL D(\mu)$，得
$$
      w(0)\le e^{-\mu L/2}\sqrt{D(\mu)}
         + 2L\int_0^\mu e^{-sL/2}
                \left(\frac{\sum_E a_i(s)b_j(s)}{VL}\right)^{1/2}ds .
$$
横向仍有完整平移对称性。每对时间层至多有 $C V L^2$ 组点对，故被积式的根号至多为 $C L^{3/2}D(s)$，不要求单层密度有上界。由[条件圆周的倍增不等式](../../../ising-to-o-n/work/continuity/thermal-limit.md#一两个上半连续量)及偶凸性，
$$
                 g(2s)\le 4(s/\mu)^2 g(2\mu)
                       \qquad(0\le s\le\mu).
$$
实际上取最大整数 $j$ 使 $2^j s\le\mu$，逐步用 $g(2t)\ge4g(t)$。代入 (4) 和上式得到
$$
     \limsup w(0)\lesssim
        e^{-\mu L/2}\sqrt{p+g(2\mu)}
       +L^{3/2}\left(p+\frac{g(2\mu)}{(1+\mu L)^2}\right).
$$
在 (3) 的体极限，每个所取位移至少有 $cVL$ 组实现。三个方向置换及反号覆盖所需壳层。两边平方，再除 $p=h^2\chi$，得到 $T+H$ 的版本。由[同号两源](../rootwave/window.md#同号两腿限制小体积)，$0\le T-H\le M^2$，这部分除以 $\chi$ 后至多 $C L^3p$。故得 (1)，取整只改常数。
