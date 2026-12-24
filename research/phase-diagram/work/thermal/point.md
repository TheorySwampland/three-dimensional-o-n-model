# 一个远点上继续与终止的真实温度导数

三维最近邻单位球面铁磁，任意固定整数 $N\ge2$。$J$ 为有序集的任意紧区间，$h>0$ 为齐次无量纲场，$R=h^{-1/2}$，$T$ 为纵轴，$Y$ 为一根横轴。正场体量记为 $\mu_h$。沿用[只在一个远点比较](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md)的开链和[固定位置的乘权](stop.md#固定位置)。以下为研究推导，待复核。

## 结论

令
$$
       G_h(x)=\mu_h(Y_0Y_x),\qquad
       L_h(x)=\beta\sum_{y\sim x}\mu_h(Y_0Y_x T_y),\qquad
       b_h=\mu_h(T_0 T_{\mathbf e_1}-Y_0Y_{\mathbf e_1}),\qquad
       c_h=b_h/M .
$$
这里的 $L_h$ 专指继续走步的读数。对 $x/R$ 位于 $\mathbb R^3\setminus\{0\}$ 的任一给定紧集，$\beta\in J$，一致有
$$
   \boxed{\begin{aligned}
          \frac{L_h(x)}{G_h(x)}&=6\beta c_h+O_\epsilon(R^{-1+\epsilon}),\\
          \partial_\beta\frac{L_h(x)}{G_h(x)}
                    &=6\partial_\beta(\beta c_h)+O(R^{-1/8000}).
   \end{aligned}}                                                     \tag{1}
$$
温度导数保持 $h,x$ 不动，$\epsilon>0$ 任取。特别，
$$
       \boxed{\qquad
       \lim_{h\downarrow0}\lim_{n\to\infty}
               (\mathbb E_{E_x}K-\mathbb E_{C_x}K)
                        =\beta\partial_\beta\log\alpha ,
             \qquad \alpha=\frac{m}{6\beta b_0}.
            \qquad}                                                \tag{2}
$$
$n$ 为偶周期边长，$K$ 为整张图的格边副本总数，$E_x$ 为在 $x$ 结束的指标，$C_x$ 为在 $x$ 继续走步的次数，两个下标均表示在从标记场腿出发的图上按相应读数乘权归一。极限对上述 $\beta,x/R$ 一致。原单元的[温度积分 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md#一个点的温度积分)允许两端不在同一有序分支。本页在分支内部得到了逐温度的极限，不必先作温度积分，也不必对所有观察点求和。

## 两条波之间的相消

固定格步 $d$，置 $P_x=Y_x T_{x+d}-c_h Y_x$，$H(x)=\mu_h(Y_0 P_x)$。按[角流余项](residual.md#两个-ward-恒等式)，$s(k)^2=4\sum_i\sin^2(k_i/2)$，$F(k)=J(k)-u(k)Y(k)$，$u=s B_h/M$。记每点 Fourier 交矩为 $\langle\ ,\ \rangle$，第二项取共轭，自旋谱为 $Q(k)$。采用 $\widehat H(k)=\sum_x e^{-\mathrm i k\cdot x}H(x)$。对 $P(-k)$ 作同一格点转动分部，
$$
    h\widehat H(k)+s\langle J(k),P(k)\rangle
          = (1-e^{\mathrm i k\cdot d})\mu_h(Y_0Y_d).
$$
确实被转动的 $Y_x$ 给 $\mu_h(T_0T_d)-c_h M$，转动 $T_{x+d}$ 给 $-e^{\mathrm i k\cdot d}\mu_h(Y_0Y_d)$。因此
$$
      \frac{M}{Q(k)}\widehat H(k)
          =(1-e^{\mathrm i k\cdot d})\mu_h(Y_0Y_d)
                                      -s\langle F(k),P(k)\rangle .  \tag{3}
$$
$k=0$ 时 $\widehat H(0)=0$ 由共同转动直接得到。

在原场，$P$ 的前两阶转动均值均为零，见[局部读数的修正](torque.md#为何需要二次型)。由[两阶旋转的块矩](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)于 $L\asymp R^{1+\delta}$ 的全图，$P$ 的自谱至多 $C_\epsilon R^\epsilon$。$F$ 的谱一致有界，由同频正交性及角流次高斯界。所用体量按[近远比较和插值](cascade.md#体量与有限图)得到。记 $W(k)=R^2/(1+R|k|)^2$，有
$$
        |\langle F,P\rangle|\le C_\epsilon R^\epsilon,\qquad
        |\langle Y,P\rangle|\le C_\epsilon R^\epsilon\sqrt{W(k)} .
$$
而
$$
  \partial_\beta\langle F,P\rangle
      =V^{-1}\kappa(U,F(k),P(-k))
            +\beta^{-1}\langle F,P\rangle
            +(u/\beta-\partial_\beta u)\langle Y,P\rangle .
$$
$c_h$ 的显式导数项消失，因为 $\langle F,Y\rangle=0$。第一项由[三读数估计 (1)](triple.md#结论)至多 $C R^{1-\sigma}$，$\sigma=1/4000$。由[横向倒数 (1)](inverse.md#结论)，$|\partial_\beta u|\le C_\epsilon s R^{1/2+\epsilon}$，$|\partial_\beta Q|\le C_\epsilon W R^{1/2+\epsilon}$，且 $s\sqrt W\le C$。固定窗的温度导数由[局部微分](local.md#从正场撤回)一致有界。故 (3) 给出
$$
      |\widehat H(k)|\le C_\epsilon R^\epsilon s W(k),\qquad
      |\partial_\beta\widehat H(k)|\le C R^{1-\sigma} s W(k) .        \tag{4}
$$

## 还原远点

给出温度导数下去掉频率截断的理由。令 $0<\delta'<\sigma/4$，$a=\lfloor R^{1-\delta'}\rfloor$。用[同向高阶差分的带符号平均](mixed.md#从谱回到局部交矩)，在三根适合 $x$ 的整数格基方向各取一维光滑归一采样 $v$，支持长度 $a$，再取 $I-(I-v*)^j$。三份合成的卷积权 $v_*$ 支撑半径 $O_j(a)$，其 Fourier 变换绝对值至多 $C_{j,p}(1+a|k|)^{-p}$，$p$ 可任意固定。

对 $H$ 和 $G_h$，由[反射差分](../../../ising-to-o-n/work/infrared/decay.md#空间正则化)与局部有界性，在 $x$ 的半径 $O_j(a)$ 邻域内，各基方向的同向 $j$ 阶差分均至多 $C_j R^{-j}$。所以平均误差至多 $C_j R^{-j\delta'}$。这一误差也可对温度求导而仍小于 $R^{-3}$。确实在稍大的有序紧区间，$H,G_h$ 的温度二阶偏导绝对值至多 $C R^8$。在 $L\asymp R^{1+\delta}$ 的周期盒中，两枚总能量插入直接付 $C V^2$，所读的 $x$ 仍在边长 $O(R)$ 的窗内。$c_h$ 的导数用固定窗期望的商，$M$ 一致离开零，故代价仍为 $C V^2$。取体量按[近远比较](cascade.md#体量与有限图)即可。于是用温差 $R^{-12}$ 的差商和 $j\delta'>16$ 得到所需的导数误差。该步骤只用到原场读数的空间差分，不要求温度导数本身具有反射正性。

因 $s W(k)\le C/|k|$，$W(k)\le C/|k|^2$，平均后的 Fourier 积分分别多付 $C a^{-2}$、$C a^{-1}$。用 (4)，得
$$
     |H(x)|\le C_\epsilon R^{-2+\epsilon},\quad
     |\partial_\beta H(x)|\le C R^{-1-\sigma/2},\quad
     |\partial_\beta G_h(x)|\le C_\epsilon R^{-1/2+\epsilon}.
                                                                  \tag{5}
$$
第一、三式可按给定的 $\epsilon$ 再缩小 $\delta'$。此外由[变温横向核的极限](../../../ising-to-o-n/work/continuity/thermal-limit.md)，$G_h(x)\ge c/R$ 在所用紧集上一致。也可由[横向谱误差](inverse.md#结论)配合相同的短平均和连续 Yukawa 核得到。

现在将 (5) 对六个 $d$ 相加，用
$$
       L_h(x)/G_h(x)=6\beta c_h+
              \frac{\beta}{G_h(x)}\sum_{d} H_d(x)
$$
和商法则，即得 (1)。有限图上
$$
        \mathbb E_{E_x}K-\mathbb E_{C_x}K
                       =-\beta\partial_\beta\log(L_h(x)/G_h(x))
$$
由[标记副本公式 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md#普通自旋的两个局部读数)直接求导。先固定正场取体极限，再用 (1) 及[固定窗微分的撤场](local.md#从正场撤回)，$m,b_0$ 在 $J$ 上都严格离开零，得到 (2)。

## 剩余的端点问题

因此如果一个有序分支有有限右端，沿该分支逼近右端时，(2) 的逐温度极限的正部必须有无穷积分，见[右端的约束](stop.md#对假设中右端的约束)。本页控制了远点和真实温度导数交换时的误差，常数依赖有序紧区间，尚未控制该正部积分。
