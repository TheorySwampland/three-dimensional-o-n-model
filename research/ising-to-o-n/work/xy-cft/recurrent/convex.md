# 沿真实复返轨道的无漂移次调和判据

**研究推导，待复核。** 本页给出[正平均](average.md)以外的一条方法。它允许伸缩归一化相对于纯幂有很大的次幂起伏，保留原来选定的**同一份非高斯场**，不要求新的加权极限给非高斯样本。所需输入是一条关于二点的线性不等式。先给出只用格点经验表的无条件选取，再表述这条尚需推导的不等式。

## 两向同时控制振幅和整个历史

三维自由 XY 在 $\beta_\chi$，沿[全部前缀的磁场平移表](../../non-gaussianity/recurrence/window.md)取任一平稳经验极限 $\nu$，左移为 $T$，$h=\log 2$。用[高斯探针](../source.md#热核探针补回二点) $f_0$ 的第一分量方差一作为各个样本的单位。沿用[伸缩记号](average.md#结论及所需输入)，对样本 $\omega$ 写
$$
 \begin{aligned}
    B_s f(x)&=e^{-3s}f(e^{-s}x),\qquad
    b_\omega(s)=\|\Phi_\omega^1(B_s f_0)\|_2,\\
    \mu_\omega^s&=\operatorname{Law}(\Phi_\omega(B_s\cdot)/b_\omega(s)),
    \qquad w_\omega(s)=e^{q s} b_\omega(s)^2.
 \end{aligned}
$$
只取非高斯且 $1<p<2$ 的不变事件，$p=p(\omega)$ 是二点盒质量的两向共同指数，$q=3-p$。这件事有一致正概率，以下可把 $\nu$ 限制到该事件后重新归一。$T$ 保持 $q$，$\mu_{T^n\omega}=\mu_\omega^{nh}$。由伸缩的确切换元和两向指数，
$$
 w_\omega(nh+v)=w_\omega(nh) w_{T^n\omega}(v),\qquad
                  \log w_\omega(v)=o(|v|)\quad (v\to\pm\infty).         \tag{1}
$$

**选取。** 几乎每张这样的表同时满足以下结论。给定任意 $\eta>0$，有正反两列整数 $n_j\to\pm\infty$ 使
$$
 T^{n_j}\omega\to\omega,\qquad w_\omega(n_jh)\to1,\qquad
              w_\omega(n_jh+v)\le C_{\eta,\omega} e^{\eta|v|}
                                  \quad(v\in\mathbb R).               \tag{2}
$$
前两项同时是场律、全部磁矩和无额外归一的幂权场 $e^{q n_jh/2}\Phi_\omega(B_{n_jh}\cdot)$ 的复返。最后一项对整条实轴统一。可以在原经验表中加入其它平稳坐标。若将表限制到[平面磁迹的回看事件](../../non-gaussianity/recurrence/window.md#同时复返平面迹)中，返回时也可保持该事件。这里没有主张 (2) 的这些特别返回时刻仍有正密度。

**证明。** 在表空间乘实轴及其乘积测度 $\nu\otimes du$ 上作保测变换
$$
               S(\omega,u)=(T\omega,u+\log w_\omega(h)).
$$
该变换没有正测度游荡集。否则截到 $|u|\le M$ 得到测度 $d>0$ 的有限游荡集。取 $\epsilon<d/8$。由 (1) 取其中测度至少 $d/2$ 的部分，使从某个固定 $n_0$ 起对所有 $n\ge n_0$ 均有 $|\log w_\omega(nh)|\le\epsilon n$。该部分在第 $n_0$ 到 $N$ 次的像两两不交，都在高度 $[-M-\epsilon N,M+\epsilon N]$ 内。比较测度后送 $N\to\infty$ 得矛盾。逆向同样成立。于是每个有限测度集合内几乎处处两向返回无穷多次，否则取最后一次返回后不再返回的正测度子集就得到游荡集。

固定正有理数 $\eta$，令
$$
              A_l=\left\{\sup_{v\in\mathbb R}
                             w_\omega(v)e^{-\eta|v|}\le l\right\}.
$$
按有理 $v$ 取上确界已经足够。由 (1)，$A_l$ 的并有全测度。将其逐个与表空间的可数基开集相交，再乘实轴上的有界有理区间。对这些集合同时使用刚证的返回，按 Fubini 选点，可使基点收敛且高度差趋零，返回基点仍在同一个 $A_l$ 中。由 (1) 即得 (2)。任意实 $\eta>0$ 用更小的正有理数。与额外的固定可测事件相交亦同。

## 无漂移的正核

固定这样一张表。令 $N(s)\ge0$ 连续，$N(s)\le C w_\omega(s)$。取 $\rho$ 为实轴去零点上的非负测度，满足
$$
    \int v^2 e^{\delta|v|}\,d\rho(v)<\infty\quad(\delta>0),\qquad
    \operatorname{supp}\rho\not\subset l\mathbb Z
                                      \quad\text{对任意 }l>0 .          \tag{3}
$$
如果在分布意义下
$$
  \boxed{\quad \mathcal L N(s):=
     \int [N(s+v)-N(s)-vN'(s)]\,d\rho(v)\ge0,\quad}                   \tag{4}
$$
则 $N$ 恒定。也可将不等号反向。这一结论只需在这份场的所有实尺度上有 (4)，不对其它格距聚点作要求。

**证明。** 令
$$
        K(u)=\int_{uv>0,\ |v|>|u|} (|v|-|u|)\,d\rho(v),\qquad
        A(s)=\int_{\mathbb R} K(u)N(s+u)\,du .
$$
$K$ 非负，$\int K=\frac12\int v^2d\rho(v)$，有指数尾。由 (1)，$A$ 有限连续。带积分余项的 Taylor 公式给 $A''=\mathcal L N$，也可先把导数移到紧支光滑测试上再用 Fubini。故 $A$ 凸。用 (2) 取 $\eta<\delta$，得到 $A(n_jh)$ 在两端各有一列一致有界。实轴上的凸函数若有非零割线斜率，就向其中一端至少线性增长。故 $A$ 恒定。反向时 $A$ 非负且凹，直接为常数。

$K$ 在一个正长度区间上有严格正下界，$A$ 恒定因此给出 $N$ 在所有同长平移区间上的一致积分上界。故 $N$ 温和。用 Fourier 变换，$K$ 对应的乘子为
$$
           m(\xi)=\int\frac{1+\mathrm i\xi v-e^{\mathrm i\xi v}}{\xi^2}\,
                            d\rho(v)\qquad(\xi\ne0).
$$
这是 $\int e^{\mathrm i\xi u} K(u)du$；各阶导数有界，故分布换序合法。由 (3)，$\Re m(\xi)>0$ 于 $\xi\ne0$。$A$ 恒定遂给 $\widehat N$ 支撑于原点。于是 $N$ 是多项式，非负性及相同长度上的积分上界迫使它为常数。

## 一个角平均产生的具体核

取 $0<c<1$ 服从 $dc/(\pi\sqrt{c(1-c)})$，$z\in\mathbb R\setminus\{0\}$ 用 $dz/z^2$。以乘积测度按下式推前至非零 $v$，或将整个 $v$ 换成 $-v$，
$$
              v=\log|(1+(1-c)z)(1-cz)| .                              \tag{5}
$$
则 (3) 成立，而且
$$
                   \operatorname{pv}\int v\,\frac{dz}{z^2}=0         \tag{6}
$$
对每个 $c$ 成立，主值在 $z=0$ 按对称区间取。因而对光滑 $N$，(4) 的被积表达式可以写为 $N(s+v)-N(s)$ 的相同主值，或等价地先对 $z$ 和 $-z$ 配对。

在 $|z|\le1/4$，$v=(1-2c)z+O(z^2)$ 一致。在余处 $v_+\le2\log(1+|z|)$；对 $z>0$ 有 $v_-\le(\log|1-cz|)_-$。当 $|1-cz|<1/2$ 时，令 $u=cz$，权变为 $c\,du/u^2$，任意 $0<\delta<1/2$ 下所需负尾积分一致有限；另一端用 $1-c$。非离散支撑由 $0<c<1/4$ 时 $z=0$ 附近的导数即得。对 (6)，分开两个对数，各自作伸缩和反号后只需
$$
            \operatorname{pv}\int_{\mathbb R}
                            \log|1+z|\,\frac{dz}{z^2}=0 .
$$
在零和 $-1$ 两处作对称删除，分部积分时两端边项分别抵消到 $o(1)$，余下 $1/z-1/(1+z)$ 的主值为零。近零 $O(z^2)$ 一致，故还可作角平均。

## 应用于一次磁向量

取任意实时间实光滑紧支测试 $f$，置
$$
       N_f(s)=e^{qs}\|\phi^1(B_s f)\Omega\|^2 .
$$
以欧氏测试和实时间测试各自在其三维坐标中使用 $B_s$。正时间延拓及边值与正实伸缩相容，故
$$
              N_f(s)=w_\omega(s)\|\phi_{\mu_\omega^s}^1(f)
                                           \Omega_{\mu_\omega^s}\|^2.
$$
右侧范数在全部方差归一磁场聚点上有界，见[实时间读数的连续性](average.md#只有二点的平均)。所以 (2) 对所有固定测试够用。若 (4) 对时间反演下不变的每个这种 $f$ 成立，便有原场的无接触纯幂协方差
$$
                G(x,y)=C|x-y|^{-q}.                                  \tag{7}
$$
实际上可以用紧支 Gevrey 窗逼近 Schwartz 窗。取时间高斯、空间逼近点质量。按正频二点谱，令 $\sigma$ 为其能量坐标的推前，谱锥保证空间动量至多为能量，故高斯权下可用支配收敛。$N_f$ 恒定给
$$
             \int e^{-R^2 u^2}\,d\sigma(u)=C_1 R^{-q}\qquad(R>0).
$$
Laplace 变换单射性给 $d\sigma=C_2 u^{q-1}du$。在欧氏时间 $t>0$ 重新积分 $e^{-tu}$ 就得到轴向密度 $C_3 t^{-q}$。空间旋转和既有的无接触性给 (7)。

在 (7) 后，[角上界及一次实投影](../equality/mean.md)在相应的全磁词输入下推出同一非高斯场的共形性。这里起作用的是两向零漂移返回，未把加权平均的上极限与原来的非高斯场等同。若所需输入只有在某些特别的复返样本上成立，还须保证这样的样本可以同时取到 (2)，例如它们在平稳表上有正概率。
