# 固定热密度的恒磁源压力

**研究定理，推导待复核。** 记 $p(s,H)=P(s)+G(s,H)$，$C_e=e^2/(4\pi^2)$，所有质量共用同一个仿射中心。取
$$
   \mathcal R=\bigcup_{s\in\mathbb R}\partial P(s),\qquad
                P^*(r)=\sup_s\{s r-P(s)\}.
$$
由[每个紧段的热压强强凸性 (3)](../current/strict.md#结论)，$\mathcal R$ 是开区间，$r\in\mathcal R$ 时有唯一 $\tau(r)$ 使 $r\in\partial P(\tau(r))$。$\tau$ 连续、不减，在每个热折点的斜率闭区间内恒定。取
$$
 \begin{aligned}
       \mathcal G(r,H)&=\min_s\{p(s,H)-s r+P^*(r)\},\\
       \mathcal A(r,B)&=\sup_s\{A(s,B)-P(s)+s r-P^*(r)\}.
 \end{aligned}                                                       \tag{1}
$$

## 真实热密度约束

在[原 GG 全周期](constant.md)的实际正律中，固定任一基线质量 $t$，令物理边长为 $R$，$V=R^3$，取热和磁读数
$$
             \mathsf r=-T_N(1)/(2eV),\qquad
             \mathsf B=K/R^2 .
$$
$K$ 是全部三个原整数磁通周期。先在每个固定层送体积，再去格距，最后送 $\delta\downarrow0$。在 $|\mathsf r-r|<\delta$ 下作条件，则
$$
       \lim V^{-1}\log E_t
           [e^{V H\cdot\mathsf B}\mid |\mathsf r-r|<\delta]
                                          =\mathcal G(r,H).       \tag{2}
$$
$\mathsf B$ 以速度 $V$ 满足好大偏差，率为 $\mathcal A(r,B)$。两式对同样次序的上、下极限成立，与基线 $t$ 无关。两函数在磁变量上有限、径向、凸且互为共轭。

事实上由[经验律好率](survey.md#结论)对两份线性读数缩并，其中 $\mathsf r,\mathsf B$ 可用全格平移的单位积分光滑窗读取，常数测试差仅为趋零的 Riemann 和系数误差。所需任意固定倍数的指数矩有体积上界，见[物理约束与归一](survey.md#物理约束及归一)。所得联合好凸率是
$$
        p^*(r,B)-tr+P(t),\qquad
        p^*(r,B)=\sup_{s,H}\{sr+H\cdot B-p(s,H)\}.
$$
对偶函数由全周期压强及共同中心直接读出。热坐标单独的率为 $P^*(r)-tr+P(t)$。缩小热窗取条件时，开集下界可直接用给定 $r$ 的律，闭集上界用紧子水平集逼近。因此 $\mathcal A=p^*(r,B)-P^*(r)$，与 (1) 一致。

说明 $p^*$ 在 $\mathcal R\times\mathbb R^3$ 的有限性。取质量零和磁密度 $k B$ 的指定密度切态，热均值记作 $r_k$，$k\to\infty$ 为正整数。则 $r_k/k\to0$。下界由[恒源热场序](domination.md#结论)得 $r_k\ge P'_-(0)$。上界用[热支撑](slice.md#局部联合律)，
$$
      k r_k\le P(k)-P(0)+A(0,k B)-A(k,k B)
                           \le O(k^{3/2})+o(k^2).
$$
最后用[大正质量热压强](../gauge/asymptotic.md#结论)、[固定质量的大磁密度主项](../insertion/burden.md#结论)及任意质量的 Maxwell 下界。该切态按权重 $1/k$ 与磁均值零、热斜率 $(r-r_k/k)/(1-1/k)$ 的某份无源切态混合，后者因 $\mathcal R$ 开而在 $k$ 足够大时存在。两者对原基线都为有限率律，由变分式或共同中心热改权即得，故混合也有有限率。

$p(s,H)$ 在 $H$ 方向相对 $P(s)$ 介于零和 $C_e|H|^2/2$ 之间。因 $r$ 在斜率开区间内，$P(s)-sr$ 在两端增长至少线性，所以 (1) 的极小值存在，所得 $\mathcal G$ 对 $H$ 有限凸。直接作磁共轭即 $\mathcal A$，再作一次给 (2) 的右端。无界指数改权的去尾由共同的更大倍数对数矩界给出。固定热磁坐标的有限率极小律存在，且由联合支撑恰为某一 $\mathcal K(s,H,0)$ 内具有该热磁均值的所有切态。这里任取 $p^*$ 在 $(r,B)$ 处的次梯度 $(s,H)$ 即可。

## 精确小源系数与起压区

令 $s_0=\tau(r)$。由[联合放大极限 (2)–(4)](parabola.md#热密度截面)的函数 $\lambda_{s_0}$，
$$
  \boxed{\quad
     \lim_{H\to0}\frac{2\mathcal G(r,H)}{|H|^2}
        =\inf_{H\ne0}\frac{2\mathcal G(r,H)}{|H|^2}
        =\lambda_{s_0}(r).
        \quad}                                                     \tag{3}
$$
确实对每个 $a>0$，将 (1) 中 $s$ 写成 $s_0+a^2u$，有
$$
   \frac{\mathcal G(r,a n)}{a^2}
           =\inf_u\{F_a(u,n,0)-ur\}\ge\tfrac12\lambda_{s_0}(r),
           \qquad |n|=1 .
$$
上界先固定 $u$，送 $a\downarrow0$ 后再取下确界。于是 $\mathcal G$ 的二次下界在全空间成立。等价地，$\lambda_{s_0}(r)$ 是使
$$
      p(s,H)\ge P(s_0)+(s-s_0)r+\tfrac12\lambda_{s_0}(r)|H|^2
                   \qquad(s\in\mathbb R,\ H\in\mathbb R^3)
$$
成立的最大系数。取共轭即
$$
        \lim_{B\to0}\frac{2\mathcal A(r,B)}{|B|^2}
                             =\frac1{\lambda_{s_0}(r)}
$$
允许右端正无穷。正系数时上界用全局二次下界，下界在共轭中试 $H=B/\lambda_{s_0}(r)$。零系数时试任意固定正倍数的 $B$。

此外
$$
                 \{\mathcal G(r,H)=0\}
                       =\{|H|\le h_*(s_0)\}.
$$
这是因为 (1) 中两个非负量 $G(s,H)$ 和 $P(s)-sr+P^*(r)$ 必在同一个 $s$ 同时为零，且后一项只在 $s_0$ 为零。相应地 $\mathcal A(r,bn)/b\to h_*(s_0)$ 于 $b\downarrow0$。在热折点内部，固定热密度并不改变平台宽度。

## 沿热密度移动

对每个 $H$，$\mathcal G(r,H)$ 随 $r$ 不减。事实上 (1) 的任一极小点 $s$ 满足 $s\le\tau(r)$，因 $G(s,H)$ 随 $s$ 不减，超过 $\tau(r)$ 只会使目标严格增加。$P^*$ 在 $\mathcal R$ 可微，导数为 $\tau$。另一项是 $p(\cdot,H)$ 的凸共轭的负数，故两项之和局部绝对连续，几乎处处导数为 $\tau(r)-s\ge0$。由此 $\lambda_{\tau(r)}(r)$ 也不减，且由 (3) 的下确界和连续性知右连续。$\mathcal A$ 关于 $r$ 不增。若 $P$ 在 $s_0$ 可微，则 $\lambda_{s_0}(r)=\sigma(s_0)$，而在斜率区间内部需按[截面式 (3)](parabola.md#热密度截面)计算。这里没有要求不同密度的实际微观条件律有逐点单调耦合。
