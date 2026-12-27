# 三次底荷在向外大盒中的平均振幅

**研究推导待复核。** 三维临界自由 XY，取一份伸缩不动磁聚点 $P$ 及其一枚底能 $d_\chi=3$ 的非平凡物理荷。在[两端真壁](../pairball/wall.md)的同一原格列上工作，令 $\mathop{\rm Lim}$ 表依次送格距、缩点、远点的共同迭代超滤极限。本页不要求各指标对应的中间场伸缩不动。只要求下文的两份分位数输入，及所引真壁与混合估计的共同极限。母盒不局限于中心一点，须让内点在几乎整个母盒中均匀移动。

## 结论

沿用真壁记号，母壁 $S_R=\partial Q_R$，$Q_R=[-R,R]^3$ 取最大模，原点正插入 $Z_\epsilon$、远点 $Y$、外端权 $G_R=R^{-3}E[Y\mid S_R]$。固定 $0<\lambda<1$，写
$$
 \begin{aligned}
   F_R(w)&=R^3 E[Z_\epsilon(w)\mid S_R],\\
   F_R^\lambda&=\frac{1}{|Q_{\lambda R}|}
                             \int_{Q_{\lambda R}} F_R(w)\,d^3 w ,
       &d\mu_R^\lambda&=F_R^\lambda G_R\,dp .
 \end{aligned}
$$
$p$ 为原格真律，$\lambda=0$ 时只取 $w=0$。物理坐标可取整到最近格点，积分按每一格代表的体积计算。所有半径可限于正有理数，$\lambda$ 可限于有理数。每次只使用有限个固定尺度。

设同一份正数 $M$ 可随原格及迭代指标改变，满足
$$
      \mathop{\rm Lim}\mu_R^0\{F_R^0\ge M\}\ge1/2\quad(R\ge1),\qquad
      \mathop{\rm Lim}\mu_1^0\{F_1^0\le 2M\}\ge1/2 .                \tag{1}
$$
在[微小整轨的临界中位数 (8)](../pairball/median.md#在行内取中位数)中，取该处 $\xi=1/4$ 并以其中下确界的 $3/4$ 作本页 $M$，即满足 (1)。该用法在格距与缩点之间另取行超滤极限，允许按该文的时间选择和共同点制备比较。

下证存在 $0<a_*<\infty$，使
$$
 \boxed{\quad
    \lim_{\lambda\uparrow1}\limsup_{R\to\infty}
       \mathop{\rm Lim}\mu_R^\lambda
          \left\{\left|\frac{F_R^\lambda}{M}-a_*^{-1}\right|
                                    >\epsilon\right\}=0
                     \qquad(\epsilon>0).
       \quad}                                                      \tag{2}
$$
这里 (1) 要求的只是**中心**的下、上分位数。结论则是**近满盒平均**的集中。极限次序不可任意互换。特别没有假定按真实格距变动的测试在共形反演下不变。

## 任意严格内点的混合式

给 $0\le\theta<1$，$Q_s(z)$ 严格在 $Q_R$ 内，令 $F_{s,z}^\theta$ 是小盒随中心平移的同一份平均。置
$$
              d\Pi_z=(R/s)^3 F_{s,z}^\theta G_R\,dp .
$$
以下固定 $|z|_\infty\le\lambda R$，$s/R$ 对 $1-\lambda$ 充分小。各 $\mu_R^\lambda,\Pi_z$ 的总质量均趋一，且
$$
 \begin{aligned}
       E F_R^\lambda+E G_R&\longrightarrow0,\\
   \limsup \big|\Pi_z(a_z b)-\mu_s^\theta(a)\Pi_z(b)\big|
                       &\le C_{\lambda,\theta}(s/R)^\kappa.
 \end{aligned}                                                      \tag{3}
$$
$a,b$ 是小壁、母壁的模至多一测试，$a_z$ 随小壁平移。$\kappa>0$ 取[两壁混合 (1)](../pairball/mix.md#结论)的数，右端常数与 $s,R$ 无关。上极限按共同迭代，允许每个测试随原格变化。

说明原混合式对此几何的使用。下列论证也说明不必在一个超滤中预先交不可数个测试条件。

* 内点在严格内盒移动，给定该点与母壁之间的余量，以余量的小固定倍先切出一点所在的小方盒。[点场真壁 (5)](../fixed/board.md#从真空一腿到整张原格壁)及[一次切盒](../stress/trim.md#一步截断)给
  $$
           F_R^\lambda\le C_\lambda v_R^{(\lambda')},
                 \qquad\lambda<\lambda'<1 ,
  $$
  其中 $v_R^{(\lambda')}$ 是在半径 $\lambda'R$ 处内删的壁密度。这是先将点换成小盒预测，再切穿过 $\lambda'R$ 的边使两端独立，用固定正距的删边比较。该界按本质上确界的迭代上极限读，切口可取 $\lambda'=(1+\lambda)/2$。因此外删权 $u_R^{(1+\delta)}$，任意固定 $\delta>0$，都给 $E u_R^{(1+\delta)} F_R^\lambda\le C_{\lambda,\delta}$，由[两切口的同点乘积 (4)](../smoothing/collar.md#两次拆边的同点相乘)得到。单点的真均值趋零及总质量趋一仍按[真壁 (3)](../pairball/wall.md#两端)计算，因为移出的点到远点的距离除以远点距离仍趋一。对同一壁上相距至多 $\delta R$ 的两内点，在离边至少 $(1-\lambda)R$ 时有
  $$
        \limsup E\big[u_R |F_R(w)-F_R(w')|\big]
                                   \le C_\lambda\delta .           \tag{4}
  $$
  先给两点用半径 $c_\lambda R$ 的共同小壁，按[移位的单镜传递 (5)](../pairball/wall.md#移动一个端点)在此壁估差，再切出该壁的四倍盒。$\delta$ 大时分开估计即可。这里 $u_R$ 是通常四倍盒外删权。同一证明适用于任意固定正隙的外删。可沿任意变动位置列先抽出紧内极限，用同一位移估计传回。故 $F_R^\lambda$ 可在这些一阶界下由固定有限和任意逼近。各点原格均为平移同一制备。
* 以 $W=s^{-3}F_s^\theta a$ 作中心读数，$m_s(W)\le C_\theta s^{-3}$。先取 $0\le a\le1$。在[整面展开 (2)](../pairball/radial.md#结论)的 $\rho=Bs$ 处，$\eta_t(W)$ 按角序介于零和平均后的正制备向量之间，$t\ge\rho$。后者全在同一荷内，因平移与正热步都逐荷作用，故[只留同一物理荷](../pairball/mix.md#在任一子事件上只留同一物理荷)的论证不变。最低系数为 $\mathop{\rm Lim}\mu_s^\theta(a)$，用同页以固定距离外点替代 $Y$ 的证明即可。特别 $a=1$ 时系数为一。故 $D_0=s^{-3} F_s^\theta(a-\mu_s^\theta(a))$ 保留额外的 $\kappa$ 次衰减。按该文的[外壁余项 (6)](../pairball/mix.md#真实外壁上的余项)在 $r=(1-\lambda)R/32$ 处切出以 $z$ 为中心的四倍 $r$ 盒，得到 (3)，常数至多多付依赖 $\lambda,\theta$ 的固定因子。对复测试分成实虚部、正负部。每一固定比例上的位置一致性也可直接按任意位置列抽取，因为小壁及其测试可平移回原点，最后一刀对全部这些位置有共同余量。

## 把小盒铺至母盒的大部分

置 $A_s^\theta=M/F_s^\theta$，分母为零处可取无穷。给任意 $K>0$，母壁测试 $0\le b\le1$ 且在 $F_R^\lambda=0$ 上取零。则
$$
 \boxed{\quad
   \mathop{\rm Lim} E[M G_R b]\ \ge\,
           \lambda^3
              \big(\mathop{\rm Lim}\mu_s^\theta(A_s^\theta\wedge K)\big)
              \big(\mathop{\rm Lim}\mu_R^\lambda(b)\big)
              -C_{\lambda,\theta} K (s/R)^\kappa .
       \quad}                                                      \tag{5}
$$
左侧可为无穷。$\lambda>0$，$\kappa$ 有必要时降到至多一。这个系数在 $\lambda\uparrow1$ 时趋于一，下面保留取得它的体积计算。

取小盒中心为步距 $2(1+\delta)s$ 的立方网点，$0<\delta<1$。给整网一个在基本胞内均匀的平移，只保留 $Q_{\lambda R}$ 内的中心。每个选中小壁取
$$
             D_z=\{F_{s,z}^\theta>1\},\qquad
        D_z^*=D_z\setminus\bigcup_{z'\ne z}D_{z'} .
$$
在 $\Pi_z$ 下，$D_z^*$ 的质量趋一。确实 $D_z^c$ 至多付 $(R/s)^3 E G_R$。每个 $D_{z'}$ 在真律下概率趋零。对 $z,z'$ 两小壁与母壁同时作[三壁比较](../smoothing/collar.md#环带和估计)，两小壁用外删因子 $u^{(1+\delta/2)}$，母壁用在半径 $(1+\lambda)R/2$ 的内删因子。只须 $s/R$ 充分小，三切口均有正隙。原格证明用固定比例分片，对这里的几何亦适用。第一小壁的 $F_{s,z}^\theta$ 由上节控制，母壁的 $G_R\le C u_R$ 由[远点强对偶 (6)](../pairball/exterior.md#作为内壁上的强对偶界)控制，各自与所乘删边权有共同一阶界。第二小壁的 $D_{z'}$ 用[有限自由盒反向一致可积 (1)](../smoothing/box.md#定理)即趋零。此步可依赖 $\delta$ 及 $R/s$，因在同一固定网格上先取迭代极限，且上述常数及小量对整网平移一致。

原格上用 $a=A_s^\theta\wedge K$，则 $F_{s,z}^\theta a_z\le M$。由 $D_z^*$ 互斥，
$$
        E[M G_R b]\ \ge\,
           (s/R)^3\sum_z \Pi_z(a_z b\mathbf1_{D_z^*}).
$$
平均平移。右侧的和变成 $(2(1+\delta)s)^{-3}$ 乘对 $Q_{\lambda R}$ 的积分。撤掉 $D_z^*$ 并用 (3) 后，得到的主项为
$$
   \frac{\lambda^3}{(1+\delta)^3}\mu_s^\theta(a)
           \frac{1}{|Q_{\lambda R}|}\int_{Q_{\lambda R}}\Pi_z(b)\,d^3z .
$$
余项的迭代上界为 $C_{\lambda,\theta}K(s/R)^\kappa$，不含 $\delta$。用真壁分隔，小壁的平均内点还原后，积分中只是原来的 $z$ 再加一枚 $Q_{\theta s}$ 的均匀位移。将其改成原来均匀的 $z$，总变差至多 $C_\lambda s/R$，而单点的总质量有共同上界。故平均恰为 $\mu_R^\lambda(b)$ 加 $O_\lambda(s/R)$。取整仅多一个趋零项。此处所有积分均可先在格上作，取极限时用上一节的一致误差。最后送 $\delta\downarrow0$，证得 (5)。

## 共同常数的选取

在紧化区间 $[0,\infty]$ 上令 $\nu_R^\lambda$ 为 $A_R^\lambda$ 在 $\mu_R^\lambda$ 下的分布极限。因总质量趋一，这是概率。定义
$$
       a(R,\lambda)=\int x\,d\nu_R^\lambda(x),\qquad
       a_*=\sup_{R\ge1,\ 0\le\lambda<1}a(R,\lambda).
$$
这里的均值先截断再取迭代极限，最后放开截断。只在前述共同尺度集上取上确界。由 (1)，$a_*\ge a(1,0)\ge1/4$。

取固定极小 $\lambda_0>0$，按 (4) 及 $G_R\le C u_R$，
$$
    \limsup E[G_R|F_R^{\lambda_0}-F_R^0|]
                                    \le C\lambda_0 .
$$
故由 (1)，在 $\mu_R^{\lambda_0}$ 下 $A_R^{\lambda_0}\le2$ 的质量下极限至少 $1/4$，所有 $R\ge1$ 同样成立。确实在 $\{F_R^0\ge M,\ F_R^{\lambda_0}< M/2\}$ 上，$F_R^0$ 至多为差的两倍。对 (5) 用 $b=\mathbf1_{\{A_R^{\lambda_0}\le2\}}$，左边至多二乘对应质量。固定 $s,\theta,K$ 送 $R\to\infty$，再送 $K\to\infty$，得 $a_*\le 2/\lambda_0^3$。

固定 $\lambda>0$。取支在 $[0,\infty)$ 紧集内的连续 $0\le g\le1$，用 $b=g(A_R^\lambda)$ 得
$$
 \int xg(x)\,d\nu_R^\lambda(x)
       \ge \lambda^3
             \left(\int(x\wedge K)\,d\nu_s^\theta(x)\right)
             \int g\,d\nu_R^\lambda
                 - C_{\lambda,\theta}K (s/R)^\kappa .
$$
先固定任意 $s,\theta,K$，让 $R\to\infty$，沿任意弱收敛子列读极限。再放开这三个参数，该极限分布必支在 $[\lambda^3 a_*,\infty]$。因此
$$
     \lim_{R\to\infty}
          \int(\lambda^3a_*-x)_+\,d\nu_R^\lambda(x)=0 .
$$
同时所有分布的均值至多 $a_*$，所以
$$
   \limsup_{R\to\infty}\int |x-a_*|\,d\nu_R^\lambda(x)
                          \le 2(1-\lambda^3)a_* .
$$
令 $\lambda\uparrow1$，并在 $a_*>0$ 附近取倒数，即得 (2)。从极限分布返回原测试时可将固定误差门槛稍缩，以连续函数上盖所求事件。此步不要求未截断的 $A_R^\lambda$ 在每列原格上具有一致一阶尾。

本结论使用一份实际非负内点标记的平均。它没有将整个壁的 $M$ 看成磁导数的倒数，也没有将近满盒平均换成单点。后者在球图上通常会带位置依赖的正权。
