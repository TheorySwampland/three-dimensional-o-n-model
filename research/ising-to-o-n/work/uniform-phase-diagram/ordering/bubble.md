# 从横向平方和到状态方程和局部读数

取[全温区的记号](power.md)，三维最近邻，$3\le N<\infty$，逆温度在正紧区间。写 $M=M_\beta(h)$，$m=M_\beta(0)$，$a(h)=\nu_{\beta,h}(X_0^2-Y_0^2)$。以下为研究证明，待复核。

## 结论

对 $0<h\le1$，
$$
 \boxed{\begin{aligned}
   |a(h)-a(0)|&\le C h^{1/36}M^{19/36},\\
   m=0\quad&\Longrightarrow\quad M\le C h^{1/125},\\
   m_\beta=0\quad&\Longrightarrow\quad
                   m_{\beta'}\le C|\beta'-\beta|^{3/314}.
 \end{aligned}}                                                      \tag{1}
$$
配合[圆周的 $1/33$](circle.md)，后两项可对每个有限 $N\ge2$ 使用这里的共同指数。变温两端没有次序要求。每个零磁化点都可以取，包括磁化起点。没有假设温度单调性。

令 $z$ 为任意 $N-2$ 根正交横轴的投影，$F$ 为直径 $l$ 窗内关于 $z$ 的光滑读数，每个二阶偏导绝对值至多一。则
$$
 \boxed{\begin{aligned}
   |\nu_{\beta,h}F-\nu_{\beta,0}F| &\le C e^{Cl} h^{1/36}M^{19/36},\\
   |\nu_{\beta',0}F-\nu_{\beta,0}F| &\le C e^{Cl}|\beta'-\beta|^{1/30}.
 \end{aligned}}                                                      \tag{2}
$$
常数只依赖 $N$ 和逆温范围。这次把直径固定，得到比[与间距无关的估计 (3)](power.md#一可见投影的定量比较)更大的幂次。

## 一　正场周期图上的横向平方和

取边长 $L$ 的偶周期立方体，$V=L^3$，用 $\mu,M_L,G_L(x)$ 记其概率、纵磁化及单色横向二点。令 $\chi=M_L/h$。有
$$
             h\sum_x G_L(x)^2
                \le C\sqrt{hM_L}+\frac{M_L^2}{hV} .                 \tag{3}
$$
确实零频率是 $\widehat G_L(0)=\chi$，由非负性所有 Fourier 系数绝对值至多 $\chi$。在非零频率由[周期高斯支配 (5)](../ordered/torus.md#二块与全图之差)，$\widehat G_L(p)\le C|p|^{-2}$，以原点为中心取基本域。这一步在齐次场中只用平移差，常数不依赖磁化。对 $0<|p|\le\chi^{-1/2}$ 用 $\chi^2$，其余非零频率用 $C|p|^{-4}$，分壳求和除以 $V$ 后至多 $C\sqrt\chi$。当截止低于最小频率时第二种求和至多 $CL\le C'\sqrt\chi$。乘 $h$、补上零频率即得 (3)。

共同反号下取 $F$ 的偶部不改期望。令 $B$ 是该偶部的所有平移之和，按[固定窗式 (1)](../arm/local.md#结论)有
$$
         \limsup_{L\to\infty} V^{-1}\operatorname{Var}_\mu B
                     \le C e^{Cl}h^{-1}(h M)^{1/18} .                \tag{4}
$$
先在每个固定正场取体极限，(3) 右侧第二项消去。

## 二　导数和积分

由[正场键能式 (1)](../arm/thermal.md#结论)及纵横协方差比较，全部键能之和及纵磁化之和的方差各除以 $V$ 后，分别至多为 $C h^{-2/3}$ 和 $M_L/h$。用 (4)、平移不变性和协方差 Cauchy 得
$$
 \begin{aligned}
     \limsup_{L\to\infty}|\partial_h\mu F|
            &\le C e^{Cl} h^{-35/36} M^{19/36},\\
     \limsup_{L\to\infty}|\partial_\beta\mu F|
            &\le C e^{Cl} h^{-29/36} M^{1/36}.
 \end{aligned}
$$
在正场紧区间有限图同步有可积的一致上界，由 (3) 即得。因此可在有限图先积分，再送体极限。随场积分时把 $M$ 换成上端值，最后将下端送零，得 (2) 首项。变温时取两端共同正场 $h=|\beta'-\beta|^{6/5}$，直接用 $M\le1$，加上两份撤场误差，即得 (2) 末项。温差大于一时由 Taylor 估计偶部与常数项之差即可。

取 $F=Y_0^2/2$，用 $a(h)=1-N\nu_{\beta,h}Y_0^2$，得到 (1) 首项。若 $m=0$，有 $a(0)=0$，而 $a(h)\ge M^4$，见[单点谐波 (4)](modulus.md#二两枚腿都能到达场)。故 $M^{125/36}\le C h^{1/36}$。最后用[温度比较 (3)](../arm/thermal.md#三温度方向)，代入 $\alpha=1/125$ 即得 (1) 末项。

特别地，在[投影压强](../center/pressure.md)、[整盒耦合](../center/hamming.md)、[自由柱小场](../center/finite.md#在自由柱中可加入多大的场)及[长路的压强代价](length-cost.md)中，只用磁化幂界的地方现可取 $\alpha=1/125,\ \theta=1/126$。这些替换不改变原来关于图、分量数和相的其它要求。
