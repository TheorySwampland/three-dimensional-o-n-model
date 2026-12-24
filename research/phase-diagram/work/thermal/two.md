# 双倍电荷的两点比较与块内磁化

取三维最近邻单位球面，$N=3,4$，$\beta$ 在开正轴的紧区间 $J$。齐次场 $hX$，$0<h\le1$。研究推导，待复核。

## 结论

写 $a(h)=\nu_h(X_0^2-Z_0^2)$，$Z$ 为任意横轴。场 $s$ 的体磁化为 $M(s)$，$M(0)=m$。对 $0\le l\le h$，有
$$
 \boxed{\qquad
    0\le M(h)-M(l)
         \le C\left((a(h)-a(l))^{1/32}+h^{1/24}\right).
    \qquad}                                                        \tag{1}
$$
于是由[横向平方的场连续模 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)，
$$
 \boxed{\begin{aligned}
      0\le M(h)-m &\le C h^{1/1152}M(h)^{19/1152},\\
      |m_{\beta'}^{2834/2883}-m_\beta^{2834/2883}|
           &\le C |\beta'-\beta|^{1/961}.
     \end{aligned}}                                                 \tag{2}
$$
第一式在两端都靠近有序集边界时仍有统一常数。零磁化点另有[更强的状态方程](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)。本页对三、四分量改进[只改变角场](probe.md)的全温区结果。

## 同时在两个点用反对称差

先取有限图上的两组逐边有序圆周耦合 $J^0\le J^1$，固定零角点为 $o$，轴向场作为连到 $o$ 的边。两张图附带读数的半径也满足 $0\le r_i^0\le r_i^1\le1$。以 $s=0,1$ 表示图，用实际半径写 $X_i=r_i^s\cos\theta_i$、$Z_i=r_i^s\sin\theta_i$。记
$$
 \begin{aligned}
    g_i^s&=\langle X_i\rangle_s, &
    b_i^s&=\langle X_i^2-Z_i^2\rangle_s,\\
    K_{ij}^s&=\langle Z_iZ_j\rangle_s, &
    P_{ij}^s&=\langle X_iX_j+Z_iZ_j\rangle_s, &
    B_{ij}^s&=P_{ij}^s-2K_{ij}^s.
 \end{aligned}
$$
差记为 $\Delta$，上标 $1$ 减去上标 $0$。除 $K$ 外，列出的量及其增量都非负。$K$ 自身也非负。

用[混合场 Gram 表示 (4) 的证明](segment.md#两张有序圆周图)，以 $q_i=\delta_i-\delta_o$ 作中性荷。取
$$
                   W_i= v_{2q_i}-v_{-2q_i}.
$$
给角差、角和余弦及二倍角余弦的无半径读数各加帽。所有 $\pm2q_i$ 属于同一奇偶类，故
$$
     \tfrac12\langle W_i,W_j\rangle
        =\widehat B_{ij}^1\widehat P_{ij}^0
                     -\widehat P_{ij}^1\widehat B_{ij}^0,
        \qquad
     \tfrac12\|W_i\|^2=\Delta\widehat b_i.
$$
两点各乘 $r_i^0 r_i^1$，因 $(r_i^0r_i^1)^2\Delta\widehat b_i\le\Delta b_i$，得
$$
      \boxed{\qquad
       2\big|K_{ij}^0P_{ij}^1-K_{ij}^1 P_{ij}^0\big|
                                    \le \sqrt{\Delta b_i\Delta b_j}.
       \qquad}                                                      \tag{3}
$$
还保留了左边取绝对值之前的半正定性。

略去二点下标，记 $D=\sqrt{\Delta b_i\Delta b_j}/2$。因为
$$
       K^0P^1-K^1P^0=K^1\Delta P-P^1\Delta K
$$
以及 $K^0\le P^0\le P^1$，得到
$$
          (\Delta K)_-\le\sqrt D,\qquad
                K^1\Delta P\le D+(\Delta K)_+.                     \tag{4}
$$
第一项在 $P^1>0$ 时取 $P^1,D/P^1$ 的较小者，另一情形直接。对 $K$ 的负增量，不需要关于传播距离或条件磁化的任何下界。

## 在真实半径表上

取偶周期盒，先令 $l>0$。在 $l,h$ 两场下取 $XZ$ 平面半径表，按[半径的随机序](frequency.md#三维模型的实际撤场)作有序耦合，图角强度为 $\beta r_i^s r_j^s$，场为 $l r_i^0,h r_i^1$。用全格平移平均耦合。记
$$
      \delta_L=\mathbb E\Delta b_i=a_L(h)-a_L(l) .
$$
有
$$
                  \mathbb E K_{ij}^1\le\mathbb E K_{ij}^0 .
$$
事实上物理场沿 $X$，$Z$ 的二点等于平面外任意另一根横轴的二点。平面外块的半径在这份耦合中下降，给定半径的实际平面外坐标二点在 $N=3$ 是无场 Ising 的二点，在 $N=4$ 是无场圆周点积的二分之一。两者都随各自块的半径非降。于是由 (4)，对任意位移，
$$
    \mathbb E |\Delta K_{ij}|\le C\sqrt{\delta_L},\qquad
           \mathbb E[K_{ij}^1\Delta P_{ij}]\le C\sqrt{\delta_L}.     \tag{5}
$$

写 $d_i=g_i^1-g_i^0\ge0$。由[纵横比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，
$$
        d_i d_j\le g_i^1g_j^1-g_i^0g_j^0
                       \le \Delta P_{ij}+2 K_{ij}^0 .
$$
对条件核在[式 (2)](segment.md#条件横向二点的九次矩)取 $p=2$，一阶矩与四阶矩插值得
$$
        \mathbb E (K_{ij}^s)^2
             \le C (\mathbb E K_{ij}^s)^{4/3} .
$$
所以在固定两场及固定格点 $i,j$ 下，令 $L\to\infty$，用[两点的全温区界](../../../ising-to-o-n/work/continuity/maximal.md)，有
$$
   \limsup_L\mathbb E[d_i d_j K_{ij}^1]
       \le C\sqrt{\delta}+C(1+|i-j|)^{-4/3},
                  \qquad \delta=a(h)-a(l).                          \tag{6}
$$
这里两点界只需用于横向坐标，亦可直接将非负横向二点在块上求和后用高斯支配及轴向反射单调。

## 局部转动的下界

在高场的角图取边长 $R\ge1$ 的块 $Q$，假定 $L\ge8R$。取实表 $f$ 在 $Q$ 为一，在同心三倍块外为零，在零一之间且逐步差至多 $C/R$。在固定半径下对 $\sum_{i\in Q}d_i Z_i$ 作转动分部，$D=\sum_j f_j\partial_{\theta_j}$，$H$ 为角权的对数，得
$$
 \left(\sum_{i\in Q}d_i g_i^1\right)^2
       \le \left(\sum_{i,j\in Q}d_i d_j K_{ij}^1\right)
                   \langle(D H)^2\rangle_1,\qquad
        \langle(D H)^2\rangle_1=-\langle D^2 H\rangle_1
                                 \le C(R+hR^3).
$$
格边按 $\beta(f_i-f_j)^2$ 计，点场按 $h f_i^2$ 计。这一步 $d_i$ 可同时依赖两张半径表。若 $R\le h^{-1/2}$，先对耦合平均、再取体极限，按 $d_i g_i^1\ge d_i^2$ 及 (6) 有
$$
   (M(h)-M(l))^4\le
     C R\left(\sqrt\delta+ R^{-4/3}\right).
$$
取 $R$ 为 $\min(\delta^{-3/8},h^{-1/2})$ 的整数部分，调整小尺度常数。零增量时取第二项，得 (1)，送 $l\downarrow0$ 亦然。

## 指数

代入横向平方的场连续模，并用 $M(h)\ge c h$，即得 (2) 的第一式。后一下界可从一枚 $X$ 标签只接本点场腿的配对得到，局部配分比有一致正下界。

设 $d=|\beta'-\beta|\le1$，$m_0=\max(m_\beta,m_{\beta'})>0$，取
$$
          h=(d\,m_0^{1/2-19/1152})^{1152/961}.
$$
若正场两磁化均至多 $2m_0$，由[真实场的变温估计 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)得
$$
 |m_\beta-m_{\beta'}|
       \le C(\sqrt{m_0}\,d h^{-5/6}+h^{1/1152}m_0^{19/1152})
       = C d^{1/961}m_0^{49/2883}.
$$
若其一超过 $2m_0$，(2) 第一式在该磁化上给 $m_0^{1-19/1152}\le C h^{1/1152}$，同样得末式上界。对 $0<q\le1$ 和 $0\le x\le y$，$y^q-x^q\le y^{q-1}(y-x)$，故有陈式的幂次温度界。
