# 截点与占用互奇，交量所见的秩跨度严格超过平方根尺度

**研究推导，待复核。** 用[连续秩](../arrival/root.md#用磁质量标秩)的三维最近邻球面、偶周期磁化率端点、固定有限整数 $N\ge3$、W、可积二荷牛顿纪录及记号。以下在该页任一连续极限内工作。$f,g$ 非负光滑紧支且不恒为零，$\operatorname{supp} f\Subset U=\{g>0\}$。本页只用一次截点下的联合律；单轴高斯对照须同样留意。

## 结论

$\mu$ 是选中磁块的正测度，$M(dy,dt)$ 是空间和连续秩的联合测度，$M(g,dt)=\mu(g)\,dt$。记
$$
   \widehat M(dy,dt)=\frac{g(y)}{\mu(g)}M(dy,dt),\qquad
                 \nu(dz,dt)=L_t(dz)\,dt .
$$
$L_t$ 是用[同一块的前后两段](../plateau/permutation.md#同一块两段的交量)得到的连续桥占用，采用 $G(z)=1/|z|$、生成元 $\Delta/(4\pi)$。有
$$
             \boxed{\qquad M\perp\nu\quad\text{在 } U\times[0,1]
                                  \text{ 上几乎处处成立。}\qquad}    \tag{1}
$$
特别对几乎每个 $t$，截点的条件位置分布与同一时刻的占用互奇。下文不要求截点位置在给定秩后是点质量。

令 $\eta$ 是固定光滑、非负、紧支、对称的近似单位母窗。取 $r=2^{-j}$，写 $\eta_r=r^{-3}\eta(\cdot/r)$。在样本给定后定义正测度
$$
    dQ_r=2\,\mathbf1_{\{a\le t<b\}}\,
           \eta_r(z-y)\eta_r(z-y')\, M(dy,da)M(dy',db)\,dz\,dt .
$$
投到 $(z,t)$ 是
$$
        H_r(t,z)\,dz\,dt,\qquad
              H_r=2(\eta_r*\mu_{\le t})(\eta_r*\mu_{>t}).
$$
由[各秩同时的交量 (1)](../arrival/root.md#各秩同时的交量)，它在 $U\times[0,1]$ 上几乎处处按局部弱拓扑收敛到 $\nu$。对每个紧集 $K\Subset U$ 有某个 $\delta>0$，
$$
 \boxed{\qquad
       \mathbb E Q_r\{z\in K,\ b-a\le r^{1/2-\delta}\}
                                      \lesssim r^\delta .
              \qquad}                                               \tag{2}
$$
所以在这份交量下，半径 $r$ 的两枚近点所给的秩跨度，比 $\sqrt r$ 严格大一个幂次。这里没有取得与 $r$ 无关的正跨度。

## 一枚端点和一个内时刻

取非负径向光滑 $v$，支在 $1<|x|<2$，令 $c=\int G v>0$。写 $r_k=2^{-k}$ 和
$$
              A_n(z,L)=\frac1n\sum_{k=1}^{n}r_k^{-2}
                                \int v((w-z)/r_k)\,dL(w).
$$
在 $\widehat M$ 下它几乎处处趋于 $c$，在 $\nu$ 下几乎处处趋于 $2c$。对每个固定 $\epsilon>0$，两种偏差的均值有指数界
$$
 \begin{aligned}
   \mathbb E\!\int \mathbf1_{\{|A_n(y,L_t)-c|>\epsilon\}}
                         \widehat M(dy,dt)
                          &\le C_\epsilon e^{-c_\epsilon n},\\
   \mathbb E\!\int_K\!\int_0^1\mathbf1_{\{|A_n(z,L_t)-2c|>\epsilon\}}
                          L_t(dz)\,dt
                          &\le C_{K,\epsilon} e^{-c_\epsilon n}.
 \end{aligned}                                                       \tag{3}
$$
上式中第二个积分指 $(z,t)\in K\times[0,1]$。因此用紧集穷竭和 Borel–Cantelli 即得 (1)。

为核对 (3)，在给定 $z$ 后，取从 $z$ 出发到非负非零光滑紧支权 $h$ 的参考桥，即在布朗运动上按 $h(B_s)ds/(G*h)(z)$ 选停时标记，取到 $s$ 的路径。$\widehat M$ 下截点位置为桥端，反向以 $h=f$ 用该表示，$z$ 的密度为 $g(z)(G*f)(z)/G(f,g)$。$\nu$ 下标记的是一次内部时间，位置密度为 $(G*f)(z)(G*g)(z)/G(f,g)$，两段在给定 $z$ 下为相互独立的从 $z$ 到 $f$ 和到 $g$ 的参考桥。上述各式只用[一次截点联合律 (6)](../plateau/permutation.md#普通磁端取样)及热核的对称性和半群性质。故只须证明一条上述参考桥的估计，位置 $z$ 限于固定紧集。

把出发点移到原点，令
$$
     V_n(x)=\sum_{k=1}^n r_k^{-2}v(x/r_k),\qquad
                        \phi_n=G*V_n.
$$
由径向壳势，$\phi_n(0)=nc$，对 $x\ne0$ 有
$$
  0\le\phi_n(x)\le C(1+\log_+(1/|x|)),\qquad
  |\nabla\phi_n(x)|^2\le C\,b_n(x),\qquad
        b_n(x)=\min\{r_n^{-2},|x|^{-2},|x|^{-4}\}.
$$
事实上内壳之外一份壳在距离 $|x|$ 的势为常数乘 $r_k/|x|$，其余外壳在内区为常数。壳内导数至多 $C/r_k$。由 Itô 公式
$$
          \int_0^s V_n(B_u)\,du
                       =nc-\phi_n(B_s)+N_s,\qquad
          [N]_s=(2\pi)^{-1}\int_0^s |\nabla\phi_n(B_u)|^2du .
$$

给固定 $0<p<1$，置 $W=1+(|x|^2+r_n^2)^{-p/2}$。直接求导有
$$
    -\Delta W=p[(1-p)|x|^2+3r_n^2]
                          (|x|^2+r_n^2)^{-p/2-2}\ge c_p b_n W .
$$
因此 $e^{a\int_0^s b_n(B_u)du}W(B_s)$ 对某个固定 $a>0$ 为正超鞅，由局部化和 Fatou 即可。因 $W\ge1$，上式给
$\mathbb E_0 e^{a\int_0^\infty b_n(B_u)du}\le 1+2^{np}$。取足够大固定 $C'$，$[N]_\infty>C'n$ 的概率指数小。对停在该二次变差的鞅用正、负两方向的指数超鞅，得到
$$
            \Pr_0\{\sup_s|N_s|>\epsilon n/2\}
                              \lesssim_\epsilon e^{-c_\epsilon n}.
$$
转到参考桥时用 $\int_0^\infty h(z+B_s)ds$ 的二阶矩一致有界，这由两时刻的热核积分至多为 $2\|G*h\|_\infty^2$。分母 $(G*h)(z)$ 在所用紧集有正下界。终点的分布密度为 $G(x)h(z+x)/(G*h)(z)$，故 $\phi_n(B_s)>\epsilon n/2$ 的桥概率也指数小。至此证明 (3)。

## 随机测试和时间模量

固定若干依次略扩大的紧区，都紧含于 $U$。光滑截断 $\chi$ 在所需区恒一，支撑在稍大区。取一个包含这些支撑的有界周期盒，用其普通 Sobolev 空间。对每个有限 $p\ge1$ 有
$$
   \left\|\sup_{t}\|\chi(H_r(t)-L_t)\|_{H^{-2}}\right\|_p
      \lesssim_p r^{3/8},\qquad
   \left\|\sup_{t\ne s}
            \frac{\|\chi(L_t-L_s)\|_{H^{-2}}}{|t-s|^{3/8}}\right\|_p
        \lesssim_p1.                                                 \tag{4}
$$
这里 $H_r$ 与空间 Lebesgue 测度相乘后作为分布。为证，对 $\chi$ 乘任意模至多一的确定测试，[各秩交量 (2)](../arrival/root.md#各秩同时的交量)的 $L^p(\Pr\times dt)$ 误差至多 $C_p\sqrt r$，只用同一支撑和一致上界。其证明中高斯平方的误差用两点距离至多 $Cr$ 和其余位置分开，只对协方差核作 Taylor 展开；块外符号用同一个非负包络。故可逐个取周期盒 Fourier 测试，按 $(1+|k|^2)^{-2}$ 求和。Minkowski 用于平方和后得到相同的 $H^{-2}$ 界，先取 $p\ge2$。

又 $H_r(t)$ 在所用紧区作为测度，其时间 Lipschitz 常数的 $p$ 次范数至多 $C_{p,\zeta} r^{-1/2-\zeta}$，$\zeta>0$ 任取。确实两段扩缩质量至多 $C\mu(g)|t-s|$，另一段的平滑高度用 $\mu=(Y^+-Y^-)/2$ 及[端态密度矩](../arrival/root.md#用磁质量标秩)，对高斯场在 $r$ 网格小盒取 Sobolev 上确界，再取足够高阶矩即可。此界也给 $H^{-2}$ 的 Lipschitz 常数。于是对 $H_r-H_{r/2}$，把任一时刻与长度 $r$ 的区间平均比较，取 $p$ 充分大和 $\zeta<1/8$，上确界的 $p$ 次范数为 $O_p(r^{3/8})$。沿二进尺度求和，并取 $r\asymp |t-s|$ 作比较，得到 (4)。具体求时间上确界时可对 $r^{-3/8}\sup_t\|\chi(H_r-H_{r/2})\|_{H^{-2}}$ 先用严格优于 $3/8$ 的指数，再按所有 $r$ 求和；时间 Lipschitz 项同样如此。这保证右边的随机常数也有给定矩。因 $L_0=0$，还得 $\sup_t L_t(K)$ 有所有固定阶矩。

取 $n=\lfloor j/100\rfloor$，$r=2^{-j}$。以下只考虑充分大 $j$，使 $n\ge1$。在 $K$ 上使用 $A_n$ 时可以把 $k$ 的起始下标改成一个足够大的固定 $k_0$，以使全部壳位于上述稍大区。相应地使用 $k_0,\ldots,k_0+n-1$ 共 $n$ 项，(3) 保持成立。由 (4) 可取有所有固定阶矩的随机常数 $B\ge1$，使
$$
 \begin{aligned}
   |A_n(z,L_t)-A_n(y,L_a)|
                    &\le C B\, 2^{4n}(|z-y|+|t-a|^{3/8}),\\
   \|\chi_0(\cdot)\,w(A_n(\cdot,L_t))\|_{H^2}
                    &\le C B^2\, 2^{6n},
 \end{aligned}                                                       \tag{5}
$$
$z,y$ 在 $K$ 的一小邻域，$\chi_0$ 是该邻域内的固定光滑截断，$w$ 是有界光滑函数且前两阶导数有界。第一式的时间变化用壳测试的 $H^2$ 范数，空间变化用总质量及一阶导数。第二式用总质量和链式法则。上界的系数可依赖 $k_0$。

## 除去小秩差

取 $w$ 在 $(-\infty,7c/4]$ 为一，在 $[15c/8,\infty)$ 为零，取值在 $[0,1]$。将 (5) 的第二行配给 (4)，再用 (3)，得
$$
 \begin{aligned}
   \mathbb E\!\int_{K\times[0,1]}
        \mathbf1_{\{A_n(z,L_t)\le7c/4\}} H_r(t,z)\,dz\,dt
     &\lesssim e^{-c_1 n}+r^{3/8}2^{6n}.
 \end{aligned}                                                       \tag{6}
$$
$\chi_0$ 可取非负，在 $K$ 为一，必要时扩大 (3) 中的紧集。任意 $0<\delta_0<1/16$，在 $|z-y|\le C r$、$a\le t\le b$、$b-a\le r^{1/2-\delta_0}$ 时，(5) 的第一式右边至多 $C' B r^{1/10}$。对于 $B>r^{-1/20}$ 的事件，所有 $Q_r$ 在 $K$ 上的质量有统一二阶矩，由 (4) 即得，故在该事件上只需 $O(r)$ 的均值费用。除去此事件与 (6)，必有
$$
                           A_n(y,L_a)>3c/2 .
$$

先对 $t$ 积分，再对 $z$ 积分，并以 $b-a$ 的上界代替跨度。于是余下质量的期望至多
$$
      C r^{-\delta_0}\,
      \mathbb E \int_{K'\times[0,1]}
         \mathbf1_{\{A_n(y,L_a)>3c/2\}}\,
          r^{-5/2}\mu(B(y,C'r))\,M(dy,da)
              \lesssim r^{-\delta_0}e^{-c_2 n},                      \tag{7}
$$
其中 $K'\Subset U$ 略大于 $K$。最后一步把 $M$ 换成 $\mu(g)\widehat M/g$，用 (3) 的第一行和 Hölder。需要的每个固定阶矩
$$
       \mathbb E\!\int_{K'\times[0,1]}
               [r^{-5/2}\mu(B(y,C'r))]^{2p}\widehat M(dy,da)
                         \lesssim_{K',p}1
$$
与[根点矩 (5)](../arrival/germ.md#根处两段的交量)完全同样。这里先把秩积分掉，选根和截点的两枚窗交换后，选块概率不变，故一枚作为截点的位置可以按根计算。直接在格点要求整份 $2p+2$ 腿同块，由所有块偶次占点的高斯磁矩上控，也得此界。无须交换全序。$\mu(g)$ 的固定阶矩同样有界。

先取足够小的 $\delta_0$ 使 (7) 右端仍按 $r$ 的正幂衰减，最后把 $\delta$ 取为更小正数使 (6)、(7) 的上界都至多 $C r^\delta$，同时只缩小要估计的事件。这证明 (2)。
