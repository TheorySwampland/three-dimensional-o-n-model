# 条件于单臂远访后，远离受访点的全部一次计数

**研究推导，待复核。** 三维最近邻铁磁 XY，自由穷竭，假设 $\beta_\chi<\beta_c$。沿用[反向端的估计](reverse.md)，在开温带内几乎每个 $\beta$ 工作。一份从原点 $o$ 出发的[普通无穷单臂](../../../ising-to-o-n/work/xy-threshold/arm.md#物理流的两端)连同有向流和局部配对一起取样。令 $N_e$ 为整份流在无向真键 $e$ 上的两个方向总重数，$I_x$ 为开迹访问格点 $x$ 的指示，$\mathbb E I_x=A(x)$。写 $r=|x|_\infty$。记 $\Pi_x$ 为实 $L^2$ 中到如下闭线性空间的正交投影，
$$
       \operatorname{span}^{\rm cl}
       \left\{N_e-\mathbb E N_e:\operatorname{dist}_\infty(e,x)
                                             \ge r^{3/4}\right\}.
$$
允许使用距原点任意远的边，系数可依赖 $x$。

## 结论

对于 $R\ge2$，
$$
 \boxed{\qquad
        \sum_{|x|\ge R}\|\Pi_x(I_x-A(x))\|_2^2
                                \lesssim_\beta R^{-1/2}.
 \qquad}                                                            \tag{1}
$$
这给[整星删点](test.md)的线性部分一个可和上界。证明用同一支撑附近的两份能量差，保留行列式另一侧的能量响应，避免逐键求和损失体积。

## 两种源下的能量差

先在有限图。沿用[零场整数荷矩](../../../ising-to-o-n/work/switch/identity.md#定向数) $c(S)$，写
$$
       b_e(S)=\operatorname{Cov}(C_e,C_S)/c(S),\qquad
       C_S=\cos(S\cdot\theta).
$$
$S$ 暂为中性荷，分母为正。对另一中性荷 $T$，
$$
 \boxed{\quad
    |b_e(S)-b_e(T)|^2
           \le\frac{c(S+T)c(S-T)}{c(S)^2 c(T)^2}
                             b_e(S+T)b_e(S-T).
    \quad}                                                         \tag{2}
$$
事实上在 $\theta=\alpha+\gamma,\theta'=\alpha-\gamma$ 中，
$$
 \begin{aligned}
 c(S)c(T)[b_e(S)-b_e(T)]
 &=\mathbb E\big[(C_e(\theta)-C_e(\theta'))
                              e^{\mathrm i(S\cdot\theta+T\cdot\theta')}\big]\\
 &= 2\mathbb E[\sin(e\cdot\alpha)\sin((S+T)\cdot\alpha)
                \sin(e\cdot\gamma)\sin((S-T)\cdot\gamma)].
 \end{aligned}
$$
第二步用两层各自反号。与[场腿交叉项](arm.md#和角与差角的交叉项)相同，按双角指数的非负系数展开再用 Cauchy，即得 (2)。送盒后，若 $S$ 改为总荷一，仍取 $T$ 中性，则先以 $S-w$ 为中性源，令 $|w|\to\infty$，含 $S$ 的 $c$ 全部换成 $a$，对应的 $b_e(U)$ 换为
$$
              b_e(U)=B_e(U)/a_U
              =\frac{a_{U+e}+a_{U-e}}{2a_U}-c(e).
$$
这两种 $b_e$ 都非负，分别表示带指定荷的归一流的平均无向重数相对真空的增量除以 $\beta$。

## 位移族的温度积分

下面都用二进 $R\ge2$，写 $\mathcal X_R=\{x:R\le |x|<2R\}$。记 $L(d)=\log(2d)$。对任意二进 $d\ge R$，将在估计中用到
$$
   \sum_{x\in\mathcal X_R}\ \sum_{e\subset Q_{100d}}b_e(U_x)
                         \lesssim_\beta R^3 L(d)^C .                \tag{3}
$$
这里 $U_x$ 可用 $2x-o$、$2x+\check x-2o$，$\check x$ 是格点 $x$ 关于原点的镜像。也可用 $2o-y-z$，其中 $y=(-2)^j\check x,\ z=-2y$ 是两个位置，$2^j R=d$，固定 $R,d$ 时 $j$ 已确定。

对前两个模板，在场 $h=d^{-B}$ 下以
$\operatorname{Cov}_h(C_e,C_{U_x})/c_h(U_x)$ 代替 $b_e$。$B$ 为充分大的固定数。按[统一场逼近 (5)](arm.md#一组位置可变的单荷系数)及同节多项式下界，每个商误差至多 $O_\beta(d^{-10})$。确实所有模板及其加减一条真键的腿数有界，直径 $O(d)$，单步移荷后比值有界，且普通边的均值误差至多 $M(h)^2$。第三个模板保持零场不动。在任意内闭温带上，每个模板的实际矩均有 $c d^{-C_B}$ 的统一下界。对总荷一使用上述下界和 $M(h)\gtrsim h$，对中性模板将至多两个偶极用[双副本乘积下界](../../../ising-to-o-n/work/infrared/charged.md#证明)合并。因而在每个固定 $x$ 下，真键求和再对温度积分的代价至多 $C_B L(d)$，先在有限盒作对数温度微分，再用非负性和 Fatou。对 $x$ 求和，用 $R^3L(d)^5$ 除过，再对所有二进 $R\le d$ 求和，温度积分有限。回到零场量即得 (3)。

## 原点附近的平方和

下面写 $S=2x-o$，$r=|x|$。当 $e\subset Q_{R/8}$ 时，用 (2) 比较 $S$ 和 $T=o-\check x$。和源是 $2x-\check x$，差源是 $2x+\check x-2o$。分别有
$$
   a_{S+T}\le A(x),\qquad a_{S-T}\lesssim_\beta A(x)G(x),\qquad
   b_e(S+T)\lesssim_\beta R^{-3} L(R)^C.
$$
第一项来自位置单调，第二项和第三项正是[交换双荷端头 (3)](reverse.md#交换双荷的一枚端头)及[两远点响应 (2)](reverse.md#两个远点形成的一荷模板的温度响应)。故
$$
       |b_e(S)-b_e(T)|^2
          \lesssim_\beta \frac{L(R)^C}{R^3 G(x)} b_e(S-T).
$$
对全部这些 $x,e$ 求和，由 (3) 和 $G(x)\gtrsim R^{-3/2+\delta}$ 得上界 $C_\beta R^{3/2-\delta}L(R)^C$。

再把普通模板 $o-y$ 换成 $o-z$，其中 $y=(-2)^j\check x,\ z=-2y,\ d=2^j R$。在 (2) 用
$$
      c(2o-y-z)\le 2G(y)G(z),\quad G(y-z)\le G(z),\qquad
      b_e(z-y)\lesssim_\beta d^{-3}L(d)^C.
$$
末项用[普通两远点的温度预算 (5)](../../../ising-to-o-n/work/xy-threshold/dormant/reach.md#能量预算同时覆盖所有模板)，第一项用四点正配对。于是
$$
    |b_e(o-y)-b_e(o-z)|^2
        \lesssim_\beta d^{-3/2-\delta}L(d)^C b_e(2o-y-z).
$$
对同一组 $x,e$ 求和用 (3)，这里只付 $R^3$ 个起点。将每个 $j$ 对应的平方和开方后相加，几何级数收敛。远端的极限为 $b_e(o)$。因此
$$
 \sum_{x\in\mathcal X_R}\ \sum_{e\subset Q_{R/8}}
   |b_e(2x-o)-b_e(o)|^2\ \lesssim_\beta R^{3/2-\delta}L(R)^C.       \tag{4}
$$

## 其它位置

当 $e$ 不在 $Q_{R/8}$ 内、距 $x$ 至少 $r^{3/4}$ 时，逐项用两个 $b_e$ 之和。$b_e(o)$ 的平方和对每个 $x$ 至多为 $C_\beta R^{-3} L(R)^C$，由[逐位置预算](../xy/direction.md#结论)。对 $b_e(2x-o)$ 需以下两界，$d$ 为二进尺度，$|e|$ 取到原点的较小距离，
$$
 b_e(2x-o)\lesssim_\beta
 \begin{cases}
        R^{-3/2} L(R)^C,& |e|\le R^2,\\
        R^3 d^{-3} L(d)^C,& d< |e|\le 2d,\ d\ge R^2 .
 \end{cases}                                                        \tag{5}
$$
给出取均值的细节。第一种情形把 $x$ 和 $e$ 各自在边长 $l=\lfloor c R^{3/4}\rfloor$ 的盒内独立平移。$b_e(2x-o)$ 以
$$
   \frac{\operatorname{Cov}_{h}(C_e,C_{2x-o})}{c_h(2x-o)},
                         \qquad h=(R^2)^{-B}
$$
逼近，误差如 (3)。分母可比于中心值，由 $A$ 的[相对差分](arm.md#结论)，且有负幂下界。三个支撑仍相隔至少 $cR^{3/4}$。用[两远点响应的多项式取均值](reverse.md#两个远点形成的一荷模板的温度响应)于分子，付 $C_\beta (L(R)^2/l)^6$ 乘邻域内比值之和，另加 $O_\beta(R^{-10})$。邻域的和用 (3) 在 $d=R^2$ 的估计，$x$ 的半径容许多取相邻两个二进档。因 $l^{-6}R^3\lesssim R^{-3/2}$，得到第一行。

第二种情形只移动 $e$，在边长 $c d$ 的盒取平均。把 $2x-o$ 当作一个支撑半径 $O(R)$ 的有界局部插入，与 $e$ 相隔至少 $d/2$，可用[整组分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#结论)。取 $h=d^{-B}$，分母不动。由 (3) 在这一档的总和上界，乘以 $C_\beta d^{-3}L(d)^C$ 即得第二行。两类多项式误差都可通过增大对数次数的常数，使其在除以负幂分母后仍小于 $d^{-10}$。

现在每组用上确界乘 (3) 的总和。第一组至多 $C_\beta R^{3/2}L(R)^C$，第二组至多 $C_\beta R^6 d^{-3} L(d)^C$，按 $d\ge R^2$ 求和至多 $C_\beta L(R)^C$。与 (4) 相加，故
$$
  \sum_{x\in\mathcal X_R}\sum_{\operatorname{dist}(e,x)\ge r^{3/4}}
        |b_e(2x-o)-b_e(o)|^2\lesssim_\beta R^{3/2} L(R)^C .         \tag{6}
$$

## 条件于访问而保留无向重数

有
$$
    \operatorname{Cov}(I_x,N_e)
                     =\beta A(x)[b_e(2x-o)-b_e(o)] .
$$
事实上[拆点一访恒等式](../../../ising-to-o-n/work/switch/visit/ordinary.md#一访与二访)把 $o$ 到 $x$ 的首段反向，保留了所有无向重数，所以给定访问 $x$ 的重数律正是 $2x-o-w$ 的重数律再送 $w$ 至无穷。也可先对固定边参数微分未归一的一访恒等式。平均重数由边对数导数给出，固定位置的一访及重数矩分别由[迟到返回](../../../ising-to-o-n/work/os/vector/late.md)和[有界荷的重数矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)传极限。

对有限实系数表 $t$，
$$
                   \operatorname{Var}\left(\sum_e t_e N_e\right)
                                   \ge c_\beta\sum_e t_e^2 .
$$
先在有限图给定每键的有向净数，各键的反向对数条件独立。净数绝对值为 $m$ 时，反向对数 $l$ 的权正比于 $(\beta/2)^{2l+m}/(l!(l+m)!)$。在 $m$ 有界时方差有正下界。所有边的净数都有一致的一阶矩上界，所以平均后每个对角条件方差都留下正常数。局部二阶矩可传到单臂。

于是 $\|\Pi_x(I_x-A(x))\|_2^2$ 至多为 $C_\beta$ 乘所用边上协方差的平方和。由 $A(x)\le G(x)\lesssim R^{-1-\epsilon}$，其中 $\epsilon>0$ 取[磁化起点的严格上幂](../xy/endpoint.md#结论)，(6) 给二进档上界 $C_\beta R^{-1/2-2\epsilon} L(R)^C$。按二进档求和得 (1)。

## 包括邻域的加权版本

若去掉距离限制，对全部边的中心化无向重数的闭线性张成作投影，记为 $\Pi$。则
$$
      \boxed{\qquad
       \sum_{|x|\ge R} |x|^\epsilon A(x)
                         \|\Pi(I_x-A(x))\|_2^2\lesssim_\beta R^{-\epsilon}.
      \qquad}                                                     \tag{7}
$$
只须补上受访点邻域中各协方差的平方。此处 $b_e(2x-o)$ 有一致常数上界，直接由有界数目外腿下的平均重数上界。于是 $x\in\mathcal X_R$ 时，这些 $b_e(2x-o)$ 的平方和由 (3) 在 $d=R$ 的总和控制。$b_e(o)$ 本身的全格平方和有限。故补入的带权平方和至多 $C_\beta R^3 L(R)^C R^\epsilon R^{-3-3\epsilon}$，按二进档求和即得 (7)。无权的 (1) 对分离位置使用了更精细的能量差。
