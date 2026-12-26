# 一切指定荷及实偏移下的电流模长支配

**研究推导，待复核。** 任意有限铁磁 XY 图，可有外端固定到同一零角。给每边选取方向，写 $D_e\theta$ 为角差，$p$ 为任意内部整数荷，$t,A$ 为任意实边表。置
$$
    Z_p(t+\mathrm i A)=
      \int e^{\mathrm i p\cdot\theta}
         \exp\left(\sum_e J_e
                      \cos(D_e\theta+A_e-\mathrm i t_e)\right)d\theta .
$$
内部角按乘积 Haar 概率积分。$Z_p(t)$ 是有指定散度和实流偏移的正权和，$Z_0(\mathrm i A)>0$ 是无源实角配分。以下假定 $Z_p(t)>0$。

## 模长、协方差及整值读数

对所有 $p,t,A$ 同时有
$$
  \boxed{\qquad
      \left|\frac{Z_p(t+\mathrm i A)}{Z_p(t)}\right|
              \le\frac{Z_0(\mathrm i A)}{Z_0(0)} .
         \qquad}                                                     \tag{1}
$$
不要求相位来自梯度，也不要求处于小角区间。左边是有源正整数流在 $A$ 上的特征函数模。于是对任意实线性读数，按矩阵比较
$$
            \operatorname{Cov}_{p,t} I\succeq
                           \operatorname{Cov}_{0,0} I.               \tag{2}
$$
对任意有限组整系数的线性读数 $L I$ 及 $z\in\mathbb Z^k$，
$$
               \Pr_{p,t}(L I=z)\le \Pr_{0,0}(L I=0).                \tag{3}
$$
(2) 沿任意一维相位取模平方再比较二阶项即可，(3) 对 $A=L^{\mathsf T}\alpha$ 作 Fourier 反演，右端特征函数处处非负。两式都可将 $p$ 随机化成任意混合，(1) 同样允许这类正混合。

证明延用[外角的任意荷比较](../../continuity/order.md#正边界的极端性与四单位电荷)，同时加入**任意内部实流偏移**。对非负整数重数 $n$ 定义
$$
     B_n=\int e^{\mathrm i p\cdot x}
         \prod_e\cos(D_ex+A_e/2-\mathrm i t_e/2)^{n_e}dx,
        \qquad c_n=\prod_e(2J_e)^{n_e}/n_e! .
$$
在两份积分中用 $x+y,x-y$ 代替原角，保持 Haar 概率。由余弦和差公式，
$$
  Z_p(t+\mathrm i A) Z_0(0)=\sum_n c_n B_n^2,\qquad
  Z_p(t) Z_0(\mathrm i A)=\sum_n c_n |B_n|^2.
$$
第二式把有荷积分放在 $x-y$ 上，故 $y$ 的因子是共轭。所有级数在固定有限图绝对收敛，三角不等式即给 (1)。$p=0$ 时 (2) 是[无源 Hessian 下界](../../continuity/cumulant.md#四阶张量)。

## 倾斜传递中的一个真实时间缝

取[原时间键中点](flow.md)的归一传递 $P=P_{v,h}$，横截面有限，$v$ 任意实数，$h\ge0$，$Q_x$ 读中点 Fourier 基上 $x$ 处的时间键净荷。给任意相位表 $\phi$、正整数 $l,m$，令 $D_{l,m}(\phi)$ 是同一横截面和纵场、无偏移的 $l+m$ 张真实层自由时间柱中，在第 $l$ 至 $l+1$ 层之间加相位 $\phi$ 的负对数配分比。则下式逐个 Fourier 矩阵元成立，
$$
 \boxed{\qquad
   \left|\left(P^l e^{\mathrm i\sum_x\phi_x Q_x}P^m\right)_{a b}\right|
       \le e^{-D_{l,m}(\phi)} (P^{l+m})_{a b}.
  \qquad}                                                          \tag{4}
$$
事实上，时间中点作为两外端时，固定 Fourier 指标后，首、末各半段竖边只给确定的正因子，剩下就是这 $l+m$ 张完整层的积分，首尾给定整数荷 $a,-b$，中间竖边取实偏移 $v$。因此 (1) 的右端正好为 $e^{-D_{l,m}(\phi)}$。无场下总荷不合而矩阵元为零时左侧也为零。相同证明允许在整段中任意多条内边加相位，也允许中间加任意固定的磁单项式。后一情形右边的 $P^{l+m}$ 须改成带同一磁单项式的无缝核，$D_{l,m}$ 不变。

对逐元非负的 $P^{l+m}$ 用范数一，得左侧算子范数至多为 $e^{-D_{l,m}(\phi)}$。令 $\Pi_E=\mathbf1_{[0,E]}(-\log P)$，则
$$
        \|\Pi_E e^{\mathrm i\sum_x\phi_x Q_x}\Pi_E\|
                   \le e^{(l+m)E-D_{l,m}(\phi)}.                    \tag{5}
$$
只要 $h=0$，这里也可以改取任意固定荷 $p$ 的传递除以**本扇区**首值，并用本扇区的能带。从 (4) 的两端同时限制到 $p$，再将公共归一化改掉即可。因而对该扇区的首态，任一割面角移位的模都至多为同一无限时间柱真空的相应特征函数，取 $l,m\to\infty$ 即得。

## 净荷局部化的必要宽度

令 $Q=\sum_x Q_x$，$V_{l,m}$ 是上述无偏移有限柱中该切口净荷方差。常角 $\phi_x=s$ 时，切口左右的源可分别归组，采用[两端角下界](pick.md#混合导数)及周期性，得
$$
              D_{l,m}(s\mathbf1)\ge V_{l,m}(1-\cos s).
$$
令 $q\in\mathbb Z$，对 (4) 用一次 Fourier 反演，逐元有
$$
   0\le P^l\mathbf1_{Q=q} P^m
           \le\frac{C}{\sqrt{1+V_{l,m}}}\,P^{l+m} .
$$
特别，对任意有限整数集合 $E_0$，
$$
   \boxed{\qquad
    \|\mathbf1_{Q\in E_0}\Pi_E\|^2
       \le\frac{C |E_0|\,e^{2lE}}{\sqrt{1+V_{l,l}}} .
   \qquad}                                                         \tag{6}
$$
这里用 $m=l$ 后撤去两侧传递。若在至少相隔 $2l$ 步的多道缝上指定各自的净荷，给首尾留足 $l$ 步，则可从左到右逐段用逐元界，每道缝分别取得同样的衰减因子。

三维取 $\beta_\chi$，按[独立截盒](spread.md#降回真空及截盒)选 $r$ 使 $h^2 r^3 X_r\asymp1$ 且在该文小常数范围，取 $l\ge L_0 r$。在非零全格距假设和 $R/r\to\infty$ 时，$V_{l,l}\ge c (R/r)^2$，因为截盒都能置于此有限柱的内部。因此在所有实偏移上，只要 $E\le C/r$，取 $l=\lceil L_0 r\rceil$ 后，任一能带单位向量的净荷若有固定比例概率集中在某个整数集合上，该集合至少有 $c R/r$ 个元素。这一约束适用于任意线性组合，仍允许[大量互不相交的低能荷窗](packet.md)。
