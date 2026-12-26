# 两端同号词与中央实偏置的容量下界

**条件推导，待复核。** 取[球面真荷与实际净流](../current/sphere.md#结论)的临界 XY 约定。$Z=O_1$，共形因子可并入各腿。取两个互离紧壳 $U,V$，分别用概率底测度 $\mu,\nu$。各壳与点 $P,Q$ 互离。记 $S=(s_i)\in U^k$、$T=(t_j)\in V^k$，
$$
 \begin{aligned}
   p(S)&=\langle O_k(P)\prod_i\bar Z(s_i)\rangle,\qquad
   q(T)=\langle O_{-k}(Q)\prod_j Z(t_j)\rangle,\\
   n(S,T)&=\big\langle \prod_i Z(s_i)\prod_j\bar Z(t_j)
                                             \exp X(H)\big\rangle .
 \end{aligned}
$$
$H$ 为任意固定实净流窗，允许依赖 $k$。使用未除磁词的正积分。$P,Q$ 可在零和无穷远。每个 $k$ 先取连续律。$dS,dT$ 表两份底测度的乘积。设 $p_0=\int p\,dS,\ q_0=\int q\,dT$ 均正，$\alpha,\beta$ 分别为 $p/p_0,q/q_0$ 的**一腿概率**。同号腿各自对称。

## 结论

中央容量用两端边缘自身作底，
$$
  C_n(\alpha,\beta)=\inf_{a,b}
    \frac{\displaystyle\int n(S,T)\prod_i a(s_i)\prod_j b(t_j)
                                              d\alpha^k(S)d\beta^k(T)}
         {\displaystyle\exp\{k\alpha(\log a)+k\beta(\log b)\}} .
$$
$a,b$ 取正的有限阶梯函数即可。则
$$
   \boxed{\quad
     \int p(S)q(T)n(S,T)\,dS\,dT
       \ \ge\ \frac{e^{-2k}k^{2k}}{(k!)^2}
                           \ p_0 q_0 C_n(\alpha,\beta) .
      \quad}                                                       \tag{1}
$$
系数 $\asymp k^{-1}$。一端保留 $p$ 而在 $n$ 里直接放 $O_{-k}(Q)$，同理有系数 $e^{-k}k^k/k!$。若中央自身归一后一腿边缘等于 $\alpha,\beta$，则 $C_n=\int n\,d\alpha^k d\beta^k$，由 Jensen。更一般地对平均经验测度为 $\alpha,\beta$ 的任一概率 $\pi$，
$$
       \log C_n(\alpha,\beta)\ge
         \int\log n\,d\pi-D(\pi\Vert\alpha^k\otimes\beta^k).
                                                                    \tag{2}
$$
只需对每一对 $a,b$ 换测度，再用 Jensen。

## 两个变量的一次消去

给出所用的有限维 Gurvits 型不等式。称非负系数多项式右稳定，若全部变量实部为正时无零点。把变量分在左右两边，要求每个单项式的两侧总次数相等。选左右各一变量 $u,v$，多项式对二者各自至多一次，取 $\lambda>0$，作
$$
             \mathcal C_\lambda f
                    =\left.(1+\lambda\partial_u\partial_v) f
                                                   \right|_{u=v=0}.
$$
所得式仍右稳定或恒零，且保持平衡。确实先在所有变量实部严格正处，考察 $f(u+z,v+z)$，其根都严格在左半平面。若二次系数非零，常数项除以二次项为两根之积，不是负实数。因此加上 $\lambda\partial_u\partial_v f$ 不产生零点。再送 $u,v$ 到零，用 Hurwitz 即可。

固定其余变量为正实数，写 $f=A+Bu+Cv+Duv$。有 $BC\le AD$。将全部左变量乘 $-i$、右变量乘 $i$，因两侧次数相同，多项式不变。故左变量在上半平面、右变量在下半平面时无零点。其余变量取正实边值后仍如此。解 $u=-(A+Cv)/(B+Dv)$，当 $\Im v<0$ 时若 $BC>AD$ 就得 $\Im u>0$，矛盾。

给定非负指数表 $\gamma$，定义 $\operatorname{cap}_{\gamma} f=\inf_{x>0} f(x)x^{-\gamma}$。若 $u,v$ 权均为 $a\in[0,1]$，其余权为 $\gamma$，则
$$
         \operatorname{cap}_{\gamma}\mathcal C_\lambda f
           \ \ge\ \lambda^a a^a(1-a)^{1-a}
                                \operatorname{cap}_{(\gamma,a,a)}f .
                                                                    \tag{3}
$$
确实固定 $uv=t$ 时，内层下确界至多 $A+Dt+2\sqrt{BCt}\le(\sqrt A+\sqrt{Dt})^2$。除以 $t^a$ 优化，再用 $A+\lambda D\ge A^{1-a}(\lambda D)^a/[a^a(1-a)^{1-a}]$。退化系数由同一下确界极限处理，$0^0=1$。

## 由克隆消去得到阶乘

对任意变量 $z$，选 $M$ 不小于该变量次数。把 $z^j$ 换成 $M$ 个变量的第 $j$ 初等对称式除以 $\binom Mj$。这一极化保持右稳定。可逐次用
$$
               f(z)\longmapsto f(z)+(w-z)\partial_z f(z)/M
$$
拆出一个一次变量，剩余 $z$ 的允许次数减一。固定其它变量于右半平面，若 $f$ 的根为 $r_i$，则在 $\Re z>0$ 处，非恒定时
$$
        \Re(M f/f')=
         \Re\left(\frac1M\sum_i\frac1{z-r_i}\right)^{-1}
                                                      \ge\Re z .
$$
由 $\Re(1/(z-r_i))\ge(\Re z)|1/(z-r_i)|^2$ 和 Cauchy，次数不足 $M$ 时补零。故新根 $w=z-Mf/f'$ 不在右半平面。逐次操作给上述对称式。极化后将原权均分到 $M$ 个变量，容量保持，因固定几何均值时每个归一初等对称式不小于对应的均值幂。

对一对左右变量 $u,v$，分别极化，按相同编号作 $M$ 次 $\mathcal C_{M\lambda}$。在 $u^i v^j$ 上结果是
$$
           \mathbf1_{i=j}(M\lambda)^j/\binom Mj
                      \ \longrightarrow\ \mathbf1_{i=j}j!\lambda^j .
$$
若原来二者权均为 $a\ge0$，(3) 的下界乘子趋于 $e^{-a}(\lambda a)^a$。任意多对同时作此操作，最后常数的下界是原容量乘所有这些因子。每个有限多项式先作有限次消元再送 $M$，无无穷级数的稳定性要求。

## 两端同时放入

只须 $\mu,\nu$ 无原子，$p,q$ 非负可积，$n$ 有界，且各核在互异点给定。特别可取光滑薄壳或球面上存在这些读数的概率。$\alpha\ll\mu$，$p\,dS\ll\alpha^k$，因为删去任一腿的边缘密度为零之处不改变 $p\,dS$，余下的乘积底测度等价。外侧相同。对任一有限分割，删掉 $\alpha_i=0$ 或 $\beta_j=0$ 的胞，记
$$
        p(X)=\int p(S)\prod_l X_{i(s_l)}\,dS,\qquad
        q(Y)=\int q(T)\prod_l Y_{j(t_l)}\,dT .
$$
中央 $n(A,B)$ 用 $d\alpha^k\,d\beta^k$ 作底，对应插入 $\prod_l A_{i(s_l)} B_{j(t_l)}$。

在有限图，以 $P,Q$ 处的真格点角色先作计算。把三份积分中的底测度分别换成有限等权点表，且在每份积分内只保留各自**互异的编号**。三个点表可独立选择。端点只读 $k$ 次齐次多项式。中央先使用包含**所有次数**的多项式，
$$
  R(A,B)=\Big\langle e^{X(H)}
       \prod_{u\in\text{内表}}(1+c_u A_{i(u)} Z(u))
       \prod_{v\in\text{外表}}(1+c_v B_{j(v)}\bar Z(v))
                                                        \Big\rangle,
$$
$c_u,c_v$ 为底测度的点权。$R$ 的 $k,k$ 次项为 $n(A,B)/(k!)^2$。端多项式同样取一次因子，用固定点的真角色提供另一侧的 $k$ 荷，再乘 $k!$。

上述各多项式均为右稳定多项式的极限。具体按照[同号磁源的有限逼近](../../../ising-to-o-n/work/large-charge/uniformtilt.md#保留两侧的交错)，在自旋变量 $u_x$ 上每个有向项都是 $c u_x/u_y$，净流实偏置只把 $c$ 乘正数。每个指数换成 $(1+w/m)^m$，磁源的一次因子是 $1+c'u_x A$ 或 $1+c' B/u_x$，固定点只加单项式。清分母后抽常数系数，保持右稳定或零。真点归一均为正的数乘。中央 $R$ 中 $A,B$ 次数必相等。取固定的互异读数时，热力学和格距极限由[球面磁点与带源流](../current/harmonic.md#结论)给出，若有无穷远点可先换图。底测度的离散化可放在最后撤去。确实对可积核，各取独立同分布样本，按不重编号作平均，有限组系数可同时逼近相应积分。截到有界时，两个无共同编号的项独立，故方差趋零；未截尾的绝对期望误差由原核的尾控制。这样无需估计重合格点的高荷归一。

固定分割后中央 $n$ 的有界性也可直接说明。在有限格两份相同实偏置下，用[开迹交换](../../../ising-to-o-n/work/large-charge/dipole.md#输入和交换)与真空配对，差方向不带偏置，因为总偏置只在和方向。逐条抽出一对外腿得
$$
       n(S,T)\le n_{\rm vac}^{\,1-k}
                         \sum_\pi\prod_i n_1(s_i,t_{\pi(i)}).
$$
各一对跨壳，因而有固定磁点与流窗的一致界，$n_{\rm vac}\ge1$。同一个交换论证还说明有限份同号词与一枚真点的配对在互异处有正号。有界密度薄壳的可积性亦由[壳磁词](../current/overlap.md)给出。

于是 $p(X)q(Y)R(A,B)$ 右稳定，左边取 $(X,B)$，右边取 $(A,Y)$，每项平衡。将 $(X_i,A_i)$ 两者权同取 $k\alpha_i$，$\lambda_i=1/\alpha_i$，$(Y_j,B_j)$ 取 $k\beta_j$，$\lambda_j=1/\beta_j$。因为 $X,Y$ 各自总次数为 $k$，消元输出只读中央 $k,k$ 次项。原容量从下估时，也只保留这一层，非负系数使方向正确。这一步没有宣称 $n(A,B)$ 作为两组变量的联合多项式仍稳定。

令 $p_{\mathcal D},q_{\mathcal D}$ 为 $p\,dS,q\,dT$ 对 $\alpha^k,\beta^k$ 的密度按各腿所在胞取平均。汇总克隆因子并用 Jensen 取 $\operatorname{cap}_{k\alpha}p=p_0$、$\operatorname{cap}_{k\beta}q=q_0$，得到
$$
   \int p_{\mathcal D}q_{\mathcal D} n\,d\alpha^k d\beta^k
         \ \ge\ \frac{e^{-2k}k^{2k}}{(k!)^2}\,p_0q_0 C_n(\alpha,\beta).
$$
确实多重度 $m_i$ 的同一组 $S$ 有 $k!/\prod m_i!$ 种排列，消元乘 $\prod m_i!\alpha_i^{-m_i}$，恰消去一份 $k!$ 和各胞质量，$T$ 同理。各次数的逼近先传到固定分割。任一有限系数表只逐系数趋于极限时，对容量下界只需非负性与各个**正**的极限系数从下相对逼近即可。这里要传递的只是 $p,q,n$ 的有限组系数，中央多项式其它次数均已退出。

沿加细分割，$p_{\mathcal D},q_{\mathcal D}$ 分别在 $L^1$ 收敛，因变量互离其乘积也在 $L^1$ 收敛，得 (1)。一端版本把 $Y$ 去掉，中央只对反号固定点取真荷，按同号稳定性用 $p(X)R(A)$ 即可。只要求 $n$ 在所用边缘底下可积，因为
$$
        p\,dS\le p_0\frac{k^k}{k!}d\alpha^k
$$
给出 $p_{\mathcal D}$ 的一致上界。说明最后一式。由齐次稳定性，$p(1+tX)$ 在 $X\ge0$ 时所有根均为实负数，因为齐次性将上半平面无根转到右半平面无根，且系数实。按根的倒数作算术几何平均即得 $p(X)\le p_0(\alpha X)^k$。对任意矩形 $\prod E_i$，取 $X=\sum_i \mathbf1_{E_i}/\alpha(E_i)$，只保留各指标恰出现一次的项，便给所需矩形界，继而给测度界。

## 严格同一球面的两端合成

采用[真荷的球面重叠 (4)](../current/overlap.md#严格球面)和[独立转动给出的中央容量 (1)](../thermal/carousel.md)的共同假设，包括[固定形状管道](../thermal/finiteplate.md)所用的域旋转输入。置 $P=0,\ Q=\infty$。内球半径一，外球半径 $D=e^d>1$，底测度分别为概率面积 $\sigma_1,\sigma_D$。令 $H=\sqrt{k}\,F$，$F$ 为欧氏坐标中的实光滑紧支一形式，亦可取 $0<t<d$ 的紧支柱窗后按一形式送回欧氏空间。记
$$
        \mathcal J_k(F)=
            \int p(S)q(T)n(S,T)\,d\sigma_1^k(S)d\sigma_D^k(T).
$$
上式逐点共用 $S,T$。令
$$
    P_D(F)=\sup_{\operatorname{div}V=\sigma_1-\sigma_D}
          \left\{\int F\cdot V-a_*\int |V|^{3/2}\right\},
                     \qquad a_*=\frac{2}{3\sqrt{3c_*}} .
$$
则
$$
      \boxed{\quad
          \liminf_{k\to\infty} k^{-3/2}\log\mathcal J_k(F)
                                        \ge d l_*+P_D(F),
          \qquad l_*=\lim_k L_k/k^{3/2}.
        \quad}                                                     \tag{4}
$$
事实上 $p,q$ 在各自球面的同时旋转下不变，故 $\alpha=\sigma_1,\ \beta=\sigma_D$ **精确成立**。内外两端无外源，采用物理单位的普通磁点，按二点定标和缩放，
$$
             p_0=B_k,\qquad q_0=D^{L_k-k\Delta} B_k .
$$
内点的积分由严格球面的重叠定义，外点由反演和伸缩得到。$|\log B_k|\le Ck\log(2+k)$。均为可积的正核，具体也可用留正时间的球面反射 Cauchy、普通磁场 Wick 矩和 $2\Delta<2$ 从互异点积分得到。中央容量的定义现在正好是[两张球面权的下界](../thermal/carousel.md)左端，取对数并除以 $k^{3/2}$。该下界一致于任意正权，故可取下确界。将三项代入 (1)，系数只损失 $O(\log k)$ 的对数，得 (4)。若全部使用 $Z_c=r^\Delta Z$，外端的 $q_0$ 改为 $D^{L_k}B_k$，中央读数多 $D^{k\Delta}$，都不改变 (4)。

以柱窗读数时，取任意紧支于开段 $0<t<d$ 的光滑无散度场 $w$。用 $v_0=dt/(4\pi)$，将 $v_0+w$ 在柱段外延零，按共形流密度送回欧氏空间。两张边界的散度恰为 $\sigma_1-\sigma_D$，三半次积分不变。由 $4\pi a_*|v_0|^{3/2}=l_*$ 及每一截面的 $w_t$ 积分为零，(4) 右端至少为
$$
                 \int_{(0,d)\times S^2} F\cdot(v_0+w)\,dV
                                 - I(v_0+w),
$$
其中 $I$ 为[两点净流的相对费用 (2)](../current/flux.md#结论)，在此式的整柱上 $w$ 在段外为零，$v_0$ 仍为原常量。这是供两端比较使用的**共用标签积分**下界。

## 任意径向底的可选形式

内外两份底还可分别取均匀角度乘任意径向概率，支在趋于 $1,D$ 的两个半径各自 $o(k^{-1/2})$ 的邻域。保留 $p_0,q_0$ 正且有限。旋转给 $\alpha,\beta$ 各为均匀角乘一份径向概率，未要求这些新径向概率与原来相同。由于 (1) 中中央容量直接用这两份**新边缘**作底，[逐腿的径向厚度](../thermal/carousel.md#各腿的径向厚度)仍给
$$
       \liminf_k k^{-3/2}\log
         \frac{\int p q n\,dS\,dT}{p_0 q_0}\ge P_D(F).
$$
若选[原对数厚度 $k^{-4}$ 的磁壳](../current/overlap.md)，则 $\log(p_0 q_0)/k^{3/2}\to d l_*$，(4) 仍成立。任意底的一般式只使用相应端积分本身，不需额外控制一腿径向密度或其熵。
