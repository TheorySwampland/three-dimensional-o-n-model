# 实时间单极的临界测试阶

**研究推导，待复核。** 用[两侧能量代价](energy.md#两边同时加权)加强[实时间点单极和磁流](../lattice/real.md)。同一普通 GG 配平点和同一整数荷直和表示，时间演化 $M(t)=e^{itH}M e^{-itH}$。本页只在时间上限制测试的 Gevrey 阶。固定空间点 $x$ 已允许。

## 二阶 Beurling 测试与共同域

设 $F$ 紧支，满足
$$
       \sup_{n\ge0}
       \frac{\int\|\partial_t^n F(t,\cdot)\|_X\,dt}{B^n(n!)^2}
                      <\infty\qquad\text{对每个 }B>0 .               \tag{1}
$$
$X$ 对点单极取空间有限测度的全变差范数，对线性磁流及热场取空间 $L^2$。以这些半范数及固定紧支集给出测试的拓扑。置
$$
      \mathcal E=\bigcap_{L>0}\operatorname{Dom} e^{L\sqrt{1+H}} ,
            \qquad \|v\|_L=\|e^{L\sqrt{1+H}}v\| .
$$
则 $\mathcal M_l(F), j^\mu(F),\mathcal T(F)$ 都是 $\mathcal E\to\mathcal E$ 的连续算子，保留[原有的形式伴随和守恒](../lattice/real.md#共同的实时间测试域)、[实时间局域性](../lattice/causal.md#结论)和[局部磁荷作用 (2)](../lattice/ward.md#结论)。局域性使用原来的传播锥。这里 (1) 要求每个 $B$，改为某个 $B$ 后连真空点向量都可能不存在，见末节。

证法取 $P_j=\mathbf1_{[j,j+1)}(H)$，$A=\pi l^2/e^2$，$l\ne0$。对任意 $\lambda>\sqrt A$ 与 $D>0$，有
$$
 \begin{aligned}
   \|P_j\mathcal M_l(F)P_k\|
      &\le C_{\lambda,D,F}\,
           e^{\lambda(\sqrt j+\sqrt k)-D\sqrt{|j-k|}},\\
   \|P_j B_0(F) P_k\|
      &\le C_{D,F}\sqrt{1+j+k}\,e^{-D\sqrt{|j-k|}}
                   \qquad (B_0=j^\mu,\mathcal T).                  \tag{2}
 \end{aligned}
$$
第一条在时间零用[双权界 (6)](energy.md#两边同时加权)，第二条用[线性场能带式 (3)](../lattice/real.md#从空板撤去到有限能带)。在每一带中去掉整数频率 $j,k$ 后，余下时间生成元范数至多一。对任意 $B>0$，其指数关于实时间的第 $m$ 阶导数至多 $C_B B^m(m!)^2$。连同 (1) 逐项分部积分，取 $B$ 足够小，阶数取 $c\sqrt{|j-k|/B}$ 的整数部，得 (2)。右边的常数只用固定的测试半范数。由 $\sqrt{1+j}\le\sqrt{1+k}+\sqrt{|j-k|}$ 及行列和估计，任意输出半范数均可用较强的输入半范数控制。

紧支的 (1) 型测试可在时间上用阶数严格小于二的紧支近似单位卷积，支撑只放大趋零的宽度。每个固定阶导数在 $L^1(dt;X)$ 收敛，尾由 (1) 取 $B/2$ 控制。实时间传播锥和局部磁荷条件中的严格间隙因此可保留，局部荷的时间核仍取积分一。先对卷积后的测试在原来的较小共同域使用局域与交换子公式，再按 (2) 和有限能量截断在 $\mathcal E$ 中的稠密性传递。最后去卷积。对离散的空间点位可直接使用这个证明。一般空间测试可先在有限能带上近似，紧支内按空间网格把单极的测度推到各格点，线性场用投影到格胞阶梯函数，所有时间导数界不增。由有限带内的空间平移连续性和 (2) 得到全部矩阵元与所需向量收敛。

## 线性场的实指数群

取 (1) 下的厄米线性场 $B_0(F)$ 或有限实线性组合 $T$。由 (2)，$\|T u\|_L\le C_{L+1} b^{-1}\|u\|_{L+b}$，$0<b\le1$。逐次分配宽度 $1/n$ 得局部解析向量，故 $T$ 在 $\mathcal E$ 上本质自伴。对这里的临界域还需保证整个实参数群保持 $\mathcal E$。

设 $W_L=e^{L\sqrt{1+H}}$。在有限能带的向量上有
$$
                   \|[W_L,T]W_L^{-1}\|\le C_L .                   \tag{3}
$$
在带 $j,k$ 上先分别换成 $\exp(L\sqrt{1+j})$ 及 $\exp(L\sqrt{1+k})$。各端相对误差至多 $C_L/\sqrt{1+j}$、$C_L/\sqrt{1+k}$。标量之比减一的绝对值至多
$$
       L e^{L\sqrt{|j-k|}}\,\frac{|j-k|}{\sqrt{1+j}+\sqrt{1+k}}.
$$
与 (2) 第二式相乘时，两个相对误差也至多再花 $C_L(1+\sqrt{|j-k|})$，故 (3) 由行列和得到。

记 $\Pi_R=\mathbf1_{[0,R]}(H)$。用有界截断 $T_R=\Pi_R T\Pi_R$，(3) 对它同样成立，因截断与 $W_L$ 对易。微分指数群给
$$
                \|W_L e^{izT_R} v\|
                        \le e^{C_L|z|}\|W_Lv\|,\quad z\in\mathbb R .
$$
在 $\mathcal E$ 上 $T_R\to T$ 逐向量成立，因其为核心，预解在 $(T\pm i)\mathcal E$ 上收敛，再由稠密性得强预解收敛。故实指数逐向量强收敛。用上式的较强权 $L+1$ 控制高能尾，得到 $\mathcal E$ 各半范数收敛及整个实参数群的连续性。在该域内导数为 $iT e^{iz\overline T}$，由群在 Hilbert 空间中的积分式及各半范数连续性即可。因此可在 $\mathcal E$ 上把已证的交换子公式积分到全部实参数。线性实场的强局域和它们对单极闭包的交织按原证传递。没有断言二阶 Beurling 测试的线性场在此域上有收敛半径无穷大的复幂级数。

## 只有一个二阶常数时的分界

固定空间点 $x$。取紧支光滑函数 $\chi$，在零点附近等于一，Gevrey 阶严格小于二。令
$$
       u_{\sigma,b}(t)=
            \mathbf1_{t>0}\chi(t)t^b e^{-t-\sigma/t},
                             \qquad \sigma>0,\quad b\in\mathbb R.
$$
这类测试满足 (1) 中**某个** $B$ 的界。确实在正实 $t$ 附近半径 $ct$ 的复圆中，$t^b e^{-\sigma/t}$ 的上界为 $C_b t^b e^{-c'\sigma/t}$。Cauchy 估计后对 $t$ 取上确界，给 $C^{n+1}(n!)^2$，零点的任意阶导数消失。乘上其余光滑因子后结论不变。

在有限能带间直接积分 $u_{\sigma,b}(t)\mathcal M_l(t,x)$，$l\ne0$，由此定义相容的能带读数。对任一非零的有限能带输入，撤掉输出截断后有 Hilbert 空间极限，恰在
$$
        \boxed{\qquad
           2\sigma>A\quad\text{或}\quad
           2\sigma=A,\quad b>\Delta-5/4 .
           \qquad}                                                \tag{4}
$$
成立时对固定输入能带按算子范数收敛，所得稠定算子可闭。不成立时甚至不存在以真空为输入、保留相应有限带矩阵元的向量。

**时间变换。** 取正号 Fourier 变换，记 $f(E)=\widehat u_{\sigma,b}(E)$，$\lambda=\sqrt{2\sigma}$，$p=b/2+3/4$。对任一固定 $R$ 及实 $E\to+\infty$，
$$
 \begin{aligned}
   |f(E)|&\asymp E^{-p}e^{-\lambda\sqrt E},\\
   \sup_{|z|\le R}|f(E+z)/f(E)-1|&\le C_R E^{-1/2}.               \tag{5}
 \end{aligned}
$$
为证此式，先不乘 $\chi$，记所得积分为 $I_b(E)$。写 $z_0=1-iE$，在右半平面将积分射线转到辐角 $-\arg(z_0)/2$，取 $t=\sqrt{\sigma/z_0}\, e^v$。零端和无穷端均由相应实部为正消去连接弧，得
$$
    I_b(E)=(\sigma/z_0)^{(b+1)/2}
        \int_{\mathbb R}e^{(b+1)v-2\sqrt{\sigma z_0}\cosh v}\,dv
      = \sqrt\pi\,\sigma^{b/2+1/4}z_0^{-p}
            e^{-2\sqrt{\sigma z_0}}(1+O(E^{-1/2})).
$$
最后一步可令 $w=2\sinh(v/2)$，$\cosh v=1+w^2/2$，其余因子的偶部在零处为 $1+O_b(w^2)$，无穷远仅有固定幂增长。复高斯的实部系数至少为模的固定正倍数，故误差有上述界。还可直接用 $I_b'=iI_{b+1}$ 得实轴导数界。

对复数 $|z|\le R$，把 $\chi(t)e^{izt}$ 的 Fourier 变换和 $I_b$ 卷积，前者由严格小于二的 Gevrey 阶有一致上界 $C_R e^{-c_R |w|^\alpha}$，$\alpha>1/2$，其积分除以 $2\pi$ 为一。对 $|w|\le E/2$，
$$
 |I_b(E-w)-I_b(E)|\le C |w| E^{-p-1/2}
                                  e^{-\lambda\sqrt E+\lambda\sqrt{|w|}} .
$$
余下尾只需 $I_b$ 在实轴有界。卷积给 $f(E+z)=I_b(E)+O_R(E^{-p-1/2}e^{-\lambda\sqrt E})$，即 (5)。这里没有在 $|\Im z|$ 大时延用无截断积分。

**恢复输出带。** 令 $u$ 为输入，$H\le F$，$F$ 固定。对充分大的 $s$ 取窗口 $D_s=\{|\sqrt H-s|\le K\sqrt s\}$，仍以 $D_s$ 记谱投影。由[正时间点对的范数合并 (12)](fusion.md#连续点的系数)，
$$
        \|e^{-tH/2}\mathcal M_l(x)u\|^2
                 =(1+o(1)) L(t)\,\|u\|^2 ,
       \quad L(t)=e^{-F_{(l,-l)}(0,e_1)}t^{-2\Delta}e^{A/t}.
$$
这是将 $e^{aH}u$ 作右端，固定 $a>0$，故误差对输入能带的单位球一致。按[配方后的谱窗口估计](sandwich.md#一侧撤到零时的临界能量权)，取 $K$ 为一充分大的固定数，有
$$
      \|D_s e^{-\sqrt{AH}}\mathcal M_l(x)u\|
                          \asymp_F s^\Delta\|u\|.                 \tag{6}
$$
上界对任何固定倍宽度也成立。

写 $T$ 为时间涂抹的能带读数。在 $D_s$ 上 $f(H)$ 可逆，取 $R>2(F+1)$，则
$$
 \begin{aligned}
 D_s f(H)^{-1}Tu
    &= D_s\mathcal M_l(x)u
      +\sum_{n\ge1}
           D_s\frac{f^{(n)}(H)}{n!\,f(H)}
                            \mathcal M_l(x)(-H)^n u .               \tag{7}
 \end{aligned}
$$
确实对输入端的 $e^{-itH}$ 展开，因时间窗有限且两能带固定，可直接在算子范数中逐项积分。由 (5) 的 Cauchy 估计，这些比值的上界为 $C_R s^{-1}R^{-n}$。给 (7) 左乘 $e^{-\sqrt{AH}}$，则余和按 (6) 至多为 $C_F s^{\Delta-1}\|u\|$。因此 (6) 对 $\mathcal M_l(x)u$ 换成 $f(H)^{-1}Tu$ 也成立。

在 $D_s$ 上，$|f(H)|e^{\sqrt{AH}}$ 的大小为常数倍的 $s^{-2p}e^{(\sqrt A-\lambda)\sqrt H}$。若 $\lambda<\sqrt A$，用窗口上的下界得 $\|D_sTu\|\to\infty$。若 $\lambda>\sqrt A$，窗口上有指数快降。在等号情形，$\|D_sTu\|\asymp_F s^{\Delta-2p}\|u\|$。每个二进区间 $[Y,2Y]$ 的 $\sqrt H$ 坐标内可排入 $c\sqrt Y$ 个互离窗口，也可用 $C\sqrt Y$ 个覆盖。故平方和有限的条件恰为 $2\Delta-4p+1/2<0$，即 (4) 中的严格不等式。充分条件的上界对输入单位球一致，给算子范数收敛。对反号荷及共轭测试的同一结果给稠定伴随，证明可闭性。
