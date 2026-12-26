# 在同一真空上同时比较两份切分的模能量

**原格定理，研究推导待复核。** 以[四个模群](../equality/compression.md#平面系统与条件互信息)的同一纯化作多次联合试验。保留其中一臂作外部测量。只要合并试验在**真空**中的方差趋零，条件互信息一致有界就足以消掉两份模能量的平均差，不要求它趋零。

## 一份矩阵的估计

取纯态 $\Omega$，系统为 $D A B X$，$D,A,B$ 逐个具有有限熵。各侧允许可分无穷维，记 $F=D A$，
$$
 g=I(A:B\mid D),\qquad
 U_C(t)=\rho_C^{it}\rho_{C^c}^{-it},\qquad
 d\nu(t)=\frac{\pi\,dt}{2\sinh^2(\pi t)}.
$$
密度幂在零谱取一。设 $K=\sum_i L_i^*M_i$ 为有限和，其中 $L_i$ 支在 $D$，$M_i$ 支在 $B$。两组各自都可不交换。记
$$
 \begin{aligned}
    f(t)&=\sum_i\langle L_i\Omega,
                 (U_D(t)U_F(-t)-1)M_i\Omega\rangle ,\\
    v(K)&=\|(K-\omega(K))\Omega\|+\|(K^*-\omega(K^*))\Omega\|.
 \end{aligned}
$$
则对任意 $\nu$ 测度有限的 Borel 集 $J$，
$$
 \boxed{\qquad
        \int_J |f|\,d\nu\le 2\|K\|g+v(K)\sqrt{g\,\nu(J)} .
        \qquad}                                                     \tag{1}
$$

取
$$
  w_0=\rho_D^{it}\rho_{BX}^{-it}\Omega,\qquad
  w_1=\rho_{DB}^{it}\rho_X^{-it}\Omega.
$$
[Huang 的有限矩阵证明](https://hexagonmath.org/pdf/2612.02399v2)第 22 章在最后用 Cauchy 不等式前，已给出
$$
                 \int\|w_0-w_1\|^2\,d\nu\le g .
$$
有限秩角落逼近与 [XY 的四切分](../equality/compression.md#平面系统与条件互信息)相同，两向量在各自所用的密度核上均无分量，直接用 Fatou 引理。$w_1$ 在 $DB$ 上的边缘恰为真空，因为只在 $X$ 及 $DB$ 上作用，而后者用自己的边缘虚幂。另一方面
$$
                  f(t)=\langle w_0,K w_0\rangle-\omega(K)
$$
由不交的两侧分别共轭和 Schmidt 展开得到。令 $q=w_0-w_1$，用 $K-\omega(K)$ 展开得
$$
                   |f(t)|\le 2\|K\|\|q\|^2+v(K)\|q\|.
$$
积分即得 (1)。在共同测量 $K$ 处保留方差，可使函数的一次项只付方差误差。

## 任意次模谱矩

沿一份自由超滤，将原格真空和向量放入同一 Hilbert 超积，采用[实图预解式](../equality/compression.md#只嵌入一次空间)。允许 $C$ 的实空间 $E_C$ 不是标准的，设
$$
   R_C=R_{E_C}(1),\qquad
   k_C=\frac{1}{2\pi}\log\frac{R_C}{1-R_C}
$$
在开单位区间作谱演算。端点的正负无穷谱尾按下述比较处理。若 $\eta=[L\Omega]$，$L$ 支在 $C$ 且一致有界，则
$$
                  \mu_\eta\{k_C<-\lambda\}
                          \le e^{-2\pi\lambda}\sup\|L\|^2 ,
                  \qquad\lambda>0.                                  \tag{2}
$$
事实上各格点在正 Schmidt 部分上，$\exp(-\pi k_C)$ 为模算子的平方根，作用于 $L\Omega$ 的范数至多 $\|L^*\Omega\|$。向量在补侧的零谱上无分量，另一侧的零谱只会产生正无穷。也可直接用实图中存在点对 $(L\Omega,L^*\Omega)$，在每个正谱区间上得出同一结论。以截点内的连续函数取极限即可。

若另有一个标准实空间 $E_W$，在其 Hilbert 空间内取向量 $\eta_0$，满足正实数 $s$ 上的比较
$$
 \langle\eta,R_{E_C}(s)\eta\rangle
                  \le \langle\eta_0,R_{E_W}(s)\eta_0\rangle ,
$$
则
$$
 \mu_\eta\{k_C>\lambda\}
       \le 2\mu_{\eta_0}\{k_W>\lambda/2\}
                         +2 e^{-\pi\lambda}\|\eta_0\|^2 .            \tag{3}
$$
取 $s=e^{-2\pi\lambda}$，在 $sR_{E_C}(s)$ 上左端这段谱的乘子至少为 $1/2$，右侧低于 $\lambda/2$ 的部分至多为 $e^{-\pi\lambda}$。由 (2)–(3) 得 $R_C$ 在 $\eta$ 上端点无质量，且只要右边有某个正阶绝对矩，左边也有该阶矩。特别，若 $E_W$ 来自包含楔，而内侧制备在相应推进群下光滑，则可用二阶矩。

## 条件信息有界时的平均导数

令 $n$ 标记试验表，每张表先沿格距取上述超极限，同表内用同一切分。允许沿一列 $n\to\infty$。设有 $n$ 个内侧制备 $\eta_i=[L_i\Omega]$，$L_i$ 支在 $D$ 且范数一致有界。要求

* $\limsup_n\lim_{\mathscr U}g<\infty$。
* $k_D,k_F$ 在各 $\eta_i$ 上均无无穷端点质量，且 $\|k_D\eta_i\|+\|k_F\eta_i\|\le C$，相同常数适用于所有表和所有 $i$。
* 任给 $\delta>0$，可取 $B$ 上的 $M_i$，使 $\sup\|M_i\|\le C_\delta$，$\|\eta_i-[M_i\Omega]\|\le\delta$，且
$$
         K_n=\frac1n\sum_i L_i^* M_i,\qquad
                   \lim_{n\to\infty}\lim_{\mathscr U}v(K_n)=0 .       \tag{4}
$$

则有
$$
 \boxed{\qquad
     \frac1n\sum_i \big(k_F[\eta_i]-k_D[\eta_i]\big)
                \longrightarrow0,\qquad
     k_C[\eta]=\langle\eta,k_C\eta\rangle .
     \qquad}                                                         \tag{5}
$$
这里每个括号均非负，由 $E_D\subset E_F$ 的图投影比较和对数的积分式。对每个固定 $\delta$，条件信息的界及外侧 $B$ 的选择可以依赖 $\delta$，只要 $D,F$ 及内侧制备不变。

为证 (5)，在 (1) 的 $K_n$ 中把 $M_i\Omega$ 换成 $L_i\Omega$ 读左侧。每个被换的向量引入的误差不超过
$$
  \|M_i\Omega-L_i\Omega\|\cdot
    \big(\|(U_D(-t)-1)L_i\Omega\|+\|(U_F(-t)-1)L_i\Omega\|\big).
$$
用[虚幂在紧集的一致极限](../equality/compression.md#压缩的模读数与虚幂)，格距取极限后该误差至多 $2\pi C\delta |t|$。这里只需要 $L_i\Omega$ 的模谱控制。换过的内积在超积中为
$$
 \langle e^{2\pi it k_D}\eta_i,e^{2\pi it k_F}\eta_i\rangle
                       -\|\eta_i\|^2
       =2\pi i t\big(k_F[\eta_i]-k_D[\eta_i]\big)+O_C(t^2).
$$
分别对两个纯增量作谱展开，再以两个一阶范数估计交叉项。

设 (5) 的均值为 $h_n$。取 $J=[s,1]$，$0<s<1$，先过格距极限后令 $n\to\infty$，由 (1) 和 (4) 得
$$
  2\pi(\limsup_n h_n-C\delta)\int_s^1 t\,d\nu(t)
      \le C'\int_s^1 t^2\,d\nu(t)
            +2\sup_n\limsup_{\mathscr U}\|K_n\|\,
                              \limsup_n\lim_{\mathscr U}g .
$$
右端对每个固定 $\delta$ 有界，左端积分在 $s\downarrow0$ 时发散。先送 $s$ 到零，最后才令 $\delta\downarrow0$。这避免了对高精度外侧制备的任何范数增长率要求。

还有一项有用的加强。在 (5) 下，
$$
   \frac1n\sum_i\int_0^\infty
       \langle\eta_i,(R_{E_F}(s)-R_{E_D}(s))\eta_i\rangle\,ds
                         \longrightarrow0 .                         \tag{6}
$$
左侧是 (5) 的 $2\pi$ 倍。被积式是同一两槽向量到两张图的投影差平方。在每个正紧区间上，任一项的导数由 $\|\eta_i\|^2/s^2$ 的两倍上盖，故固定 $s>0$ 的平均平方差也趋零。若目标是单个 $s$，不必控制趋于零的微观 Schmidt 值。
