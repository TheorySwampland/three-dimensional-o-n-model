# 普通桥在一张平面上计时的两侧首达

**条件推导，待复核。** 三维临界自由 XY 的 $\beta_\chi$，假设[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。取全格零场普通桥 $\mu^0_{ba}$，起点 $b$，终点 $a$，用复单位，总质量 $G_\infty(b-a)$。仍用 $g_j,b_j,d_j=b_j/g_j$ 及 $q=2\Delta,\ \alpha=D_2-q$，$1<q<D_2\le3/2$。普通点名 $b$ 与二荷轴单位 $b_j$ 以是否有下标区分。

取一个 $k=2$ 的坐标格面或 $k=3$ 的体格 $P$，边长至多 $r/10$ 的块 $E\subset P$。设
$$
       r\le\operatorname{dist}(b,E)\le 2r,\qquad
       D\le\operatorname{dist}(a,E)\le2D,\qquad D\ge 10r ,
$$
其中 $a,b\in P$，所有距离为三维最大范数。写 $\Lambda_j=j^k b_j$。从标记 $x_v\in E$ 沿两侧到首次走至距 $x_v$ 为 $\lceil c_0 r\rceil$ 的位置以前，仅计落在 $P$ 上的时间，取两份时间的较小者 $L(v)$。$c_0\in(0,1/100)$ 固定。有
$$
 \boxed{\quad
     \int\!\!\int_{\{x_v\in E\}}
                \mathbf1_{\{L(v)\le t\Lambda_r\}}\,dv\,d\mu^0_{ba}
           \lesssim g_D \Lambda_r t^c
                        \qquad (0<t\le1)
 \quad}                                                             \tag{1}
$$
其中 $c>0$ 与端距比无关。体格可直接用[普通桥的典型中间标记](../../../ising-to-o-n/work/xy-cft/amplitude/palm.md)。说明在格面上如何从[一普通端一场端](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md)得到 (1)。这里把该文的共同场点换成一枚普通端，所有停时和路径本身都用零场图。不能仅将一枚格点纵场取到很小再用原定理，其误差按外壳全钉的磁化支付。

## 停时的两项输入

归一积分写作 $\mathcal I=\int d\mu^0_{ba}/g_D$，总质量有界。对 $E$ 的小固定倍 $r$ 邻域 $V$，在一次到达步停止，不读这次停留，$p$ 为余振幅，$T^+$ 为后段时间。如[停时二点损失 (1)、(2)、(5)](../../../ising-to-o-n/work/xy-cft/amplitude/damage.md#结论)，有
$$
 \begin{aligned}
       \mathcal I(G(i,j)-G_p(i,j))&\lesssim g_r
                                                   &&(i,j\in V),\\
       \mathcal I(T_B^+/\Lambda_r)&\lesssim_\theta
                    (r^{-1}+\mathcal I(|B|)/r^k)^\theta
                  &&(0<\theta<1-D_2/k),\\
       \mathcal I\!\left[
          \sup_{y\in V,\,l\le r}
             \frac{T_{V\cap Q_l(y)}}{\Lambda_r(l/r)^\xi}
                           \right]^m&\lesssim_{m,\xi}1
                  &&(0<\xi<k-D_2).
 \end{aligned}                                                      \tag{2}
$$
第二式的 $B\subset V\cap P$ 任意停时已知。第三式中 $T$ 只计 $P$ 上的时间，$l\ge1$，幂在积分内。第一式直接用[完整桥删路的四点式](../../../ising-to-o-n/work/xy-cft/pressure/mass.md#在原测度保留一条配对)，上界为 $C(a+b-i-j)/(2g_D)$，复 Wick 即可。

说明其余两式对指定普通端的核对。将所引停时证明中的起点、共同场点、$W,R$ 分别换成 $b,a,g_D,r$。经过时间切口后用[保留匹配的双荷增益](../../../ising-to-o-n/work/xy-cft/amplitude/network.md#保留每一条正负配对的二荷增益)。恢复原始两端时，普通远腿 $a$ 无论配到哪一腿，都付 $C g_D$。起腿 $b$ 若未配到 $a$，则付 $C g_r$，其余近普通腿各可按所在分离度付平方根单位。特别多枚相隔 $l$ 的时间标记总量至多 $C_m g_D b_l^m$。因给 $a$ 的长边至少一条，其余 $m$ 条边各至多 $C_m g_l$，每枚双荷仍付自己的 $d$ 因子，等价地按实际最近距先作匹配再换成 $l$。证明第三式的分格因此只需 $D_2<\rho<k-\xi$。

在[停时证明 (7)、(8)](../../../ising-to-o-n/work/xy-cft/amplitude/damage.md)中，普通端 $a$ 代替 $\star$ 仍用相同的两条弱链。停点可以不在面上，必须先把它还原为 $b$。两条链落在同一双荷上时，保留组付 $C g_D b_j$，$j$ 为该处的辅助宽度，取一近一远的三点上界。其它情形保留组有两枚局部普通腿及 $i\le2$ 枚双荷，付 $C g_D g_j b_j^i$，因含远腿的普通匹配仍有一条 $g_D$ 长边。以上每个双荷中心都有自己的反号辅助端，最近距离为 $j$，使用匹配上界即可。最末宽度一、不留辅助点的两项分别付 $C g_D b_r,C g_D g_l$。第一份不含远腿，同一零场上界足够。于是原来的 $d^{-16}\nu^{M\theta'}$ 估计不变，按该文[下降到最小尺度](../../../ising-to-o-n/work/xy-cft/amplitude/damage.md#下降到最小尺度)得 (2) 第二式。这里 $\nu$ 是停时集合体积占比的上界，$d$ 是辅助宽度除以 $r$。

## 迟返和首达

在停止后有 $G_p(y,z)$ 的壳平均下界 $c g_j$ 的点 $y$，$z$ 在面内 $j$ 到 $2j$ 的壳 $\mathcal A_j(y)$，写 $u$ 为停点。用同号三角，
$$
     H^p_{ua}(y)G_p(y,z)
       \le H^p_{za}(y)G_p(y,u)+H^p_{uz}(y)G_p(y,a),
      \qquad H^p_{ij}(y)=C_p(2y-i-j).
$$
其中 $H^p_{za}(y)\lesssim g_D b_j$，$G_p(y,a)\lesssim g_D$，恢复原图用[一近一远三点](../../../ising-to-o-n/work/large-charge/onefar.md#结论)。故
$$
       \int T_y\,d\mu^p_{ua}
        \lesssim g_D d_j G_p(u,y)
          +\frac{g_D}{j^k g_j}
                  \sum_{z\in\mathcal A_j(y)}\int T_y\,d\mu^p_{uz}.
$$
这正是[场端比较 (4)](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#好点上的三角比较)去掉中间项。没有对任一削弱图使用普通二点的固定倍率下界。

令 $l=\lfloor\delta r\rfloor$，$j=\lfloor\delta^Lr\rfloor$，$D_2<L<D_2/(2\alpha)$。按[走远以后的时钟](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#从标记走远之后)在标记处已积时间 $w$，随后首次达到距标记 $\lceil c_0 r\rceil$ 时停止。坏点按 (2) 及该文 (6)，其对归一的两标记迟返量除以 $\Lambda_r^2$ 后的贡献至多
$$
   C\big[\delta^{-\epsilon}r^{-\theta}
          +\delta^{-\epsilon(1-\theta)+(\xi+L)\theta}+\delta^4\big].
$$
好点按上式恢复普通端 $z$，原来的第一端是 $b$，反读从 $z$ 到 $b$，离开 $\lceil c_0r\rceil/2$ 后才返回原切口。归一积分中的 $g_D$ 正好消去。按该文 (7) 及[普通桥的回头代价](../../../ising-to-o-n/work/xy-cft/amplitude/first.md#首达前的时间和回头的代价)，再除以 $\Lambda_r\Lambda_l$ 后至多
$C_\lambda(d_j/d_r)(b_r/b_l)^{\lambda/2}$，任意 $0<\lambda<1$。因为 $L$ 取在所示区间，先把 $\xi,\theta,\lambda$ 取到各自上端附近，再取小的 $\epsilon,\epsilon_1>0$，两项在 $r^{-\epsilon_1}\le\delta\ll1$ 都至多为 $C\delta^\chi\Lambda_r\Lambda_l$，$\chi>0$。

最后，面内小格胞的[一次以下的矩](../../../ising-to-o-n/work/xy-cft/pressure/mass.md#窗与端距)给 $\mathcal I(T_J^p)\lesssim (b_r/b_l)\Lambda_l^p$。故应用[正反时钟](../../../ising-to-o-n/work/xy-cft/amplitude/departure.md#时钟的两个方向)即得 (1)。对 $t\Lambda_r<1$ 用每次到达可计的时间与 $t=1/\Lambda_r$ 上界取小。每点的到达数积分至多 $C g_D b_r$，由[实际时间与访问数](../../../ising-to-o-n/work/large-charge/defect.md#三个精确读数)和一访三点上界即可。
