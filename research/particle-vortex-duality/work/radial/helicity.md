# 零空间动量给全自旋的椭球系数权

**条件定理，研究推导待复核。** 取 M 和 (S)，$1/2<\Delta<1$。用[伸缩平均的逐初级系数](harmonic.md#结论)，[归一的自旋初级方向](orbit.md)以及[法向二点振幅](ladder.md#角系数的一致累计界) $C_{d,l}$。这里给出一项比该页 (3) 更强的界。它可将[时间空区](cylinder.md#结论)中的系数增长幂降低。

## 结论

对 $d>l+1$，有
$$
   \boxed{\begin{aligned}
         |a_{d,l}|^2 &\le\pi C_{d,l}\,w_{d,l},\\
 w_{d,l}
   &=\frac{4\sqrt\pi\,4^d c_{d,l}^2}{l(l+1)(d-2)}
                   \frac{\Gamma(d-1/2)}{\Gamma(d)}
                   \frac{\Gamma((d-l)/2)}{\Gamma((d-1-l)/2)}
                   \frac{\Gamma((d+l+1)/2)}{\Gamma((d+l)/2)} .
           \end{aligned}}                                         \tag{1}
$$
$l=1$ 时恰为[自旋一的权](descendant.md#结论)，在 $d=2$ 取连续值 $16\pi B_J$。$l>1,d=l+1$ 时 $a_{d,l}=0$，见[短表示的散度](harmonic.md#先按初级分开)。特别在所有这些位置有
$$
             w_{d,l}\le C\frac{4^d c_{d,l}^2\sqrt{d-l}}{d l^2},
                                                               \tag{2}
$$
短表示 $l>1$ 的权取零即可。这里用 $\Gamma(x+1/2)/\Gamma(x)\le\sqrt x$，由 Cauchy 即得。并未要求 $d-l$ 一致远离一。

## 一个切向分量

令 $e$ 为时间方向，$a$ 是一个固定空间单位向量，$\ell=l(l+1)$。在混合二点取流的切向 $a$ 分量，磁初级取
$$
                U=\left.\partial_{n,a} O^{d,l}(n)\right|_{n=e},
                    \qquad \|U\|^2=\ell/2 .
$$
初级含 $l-1$ 枚时间指标且 $l$ 奇，因此在时间反射下为偶。取插入点差 $y=(t,p)$，此节 $p\in\mathbb R^2$ 是空间位置，$t>0$，记 $N=y/|y|$，$x=N\cdot e$。只作空间角平均，$\langle N_a^2\rangle=(1-x^2)/2$，且对幂 $r^{-s}$ 的空间积分用
$$
            \int_{\mathbb R^2} |y|^{-s} f(x)\,d^2p
                         =2\pi t^{2-s}\int_0^1 x^{s-3} f(x)dx .
$$

由[首项 (4)](harmonic.md#先按初级分开)除去 $-4\pi c_{d,l}$，在 $n=e$ 求上述导数，流取 $a$ 分量。除位置的 $-d-2$ 次幂及系数 $-K_{d,l}/(4\pi c_{d,l})$ 外，角平均为
$$
   \begin{aligned}
      W(x)&=\tfrac12\left((1-x^2)P_l'(x)
           -\frac d\ell\big((1+x^2)P'_l(x)-x(1-x^2)P''_l(x)\big)\right)\\
          &=\tfrac12\left((1-d/\ell)(1-x^2)P'_l(x)-d xP_l(x)\right).
   \end{aligned}
$$
$U$ 的自二点则由两端方向在 $e$ 的一次导数得到，对
$P_l(n\cdot I(N)n')$ 求导后再角平均，除 $|y|^{-2d}$ 之外为
$$
   \begin{aligned}
       V(x)&=x^2 P_l'(1-2x^2)+2 x^2(1-x^2)P_l''(1-2x^2)\\
           &=(1-x^2)P_l'(2x^2-1)+\tfrac\ell2 P_l(2x^2-1).
   \end{aligned}
$$
两式都只用 Legendre 方程，第二式另用 $l$ 奇。流的自二点 $C_{d,l} I(y)|y|^{-4}$ 在同一分量的角平均则为 $C_{d,l} x^2|y|^{-4}$。

## 角积分与正谱

记
$$
     I=\int_0^1 x^{d-1} W(x)dx,
            \qquad J=\int_0^1 x^{2d-3} V(x)dx .
$$
则
$$
 \begin{aligned}
      I&=-\frac{(d-l)(d+l+1)}{2d}\int_0^1 x^d P_l(x)dx
        =-\frac{\sqrt\pi\,\Gamma(d)}
                   {2^d\Gamma((d-l)/2)\Gamma((d+l+1)/2)},\\
      J&=\frac{\ell(d-1)}{4(d-2)}\int_0^1 z^{d-2}P_l(2z-1)dz
        =\frac{\ell(d-1)}{4(d-2)}
                  \frac{\Gamma(d-1)^2}{\Gamma(d+l)\Gamma(d-1-l)} .
 \end{aligned}                                                     \tag{3}
$$
第一行用 $((1-x^2)P'_l)'=-\ell P_l$，乘 $x^d$ 分部积分。第二行换 $z=x^2$，设 $Q(z)=P_l(2z-1)$，用 $(z(1-z)Q')'=-\ell Q$，乘 $z^{d-2}$ 分部积分。两行最后分别用 Rodrigues 公式
$P_l(x)=(2^l l!)^{-1}\partial_x^l(x^2-1)^l$ 和 $Q(z)=(l!)^{-1}\partial_z^l(z^2-z)^l$，再作 Beta 积分。$d>l+1$ 使端点项全为零。

零空间动量的三份正时间核因而为
$$
       \frac\pi2 C_{d,l} t^{-2},
           \qquad -\frac{K_{d,l}}{2c_{d,l}} I t^{-d},
            \qquad 2\pi J t^{-(2d-2)} .
$$
它们在每个严格时间隙的空间积分绝对收敛，故空间 Fourier 变换在零点连续。取任意有限个正高度的反射 Gram，再将空间动量集中到零，这些矩阵核仍正。以 $t^{-b}=\int_0^\infty e^{-tE}E^{b-1}dE/\Gamma(b)$ 表示，谱矩阵逐能量半正定。确实可先乘固定的 $e^{-2t_0E}$ 保证全变差有限，再用 $e^{-E}$ 的多项式逼近紧能量窗，反射 Gram 正性给出结论。故
$$
           K_{d,l}^2\le 4\pi^2 c_{d,l}^2 C_{d,l}\,
                                \frac{J\,\Gamma(d)^2}{I^2\Gamma(2d-2)} .
$$
代入[角系数定标](harmonic.md#排除其它角项)
$a_{d,l}=-2^{d-1}H_{d-2}(1)K_{d,l}/\ell$ 与[超几何级数在一处的值](average.md#一个横向频率)，再对 $\Gamma(2d-2),\Gamma(d+l),\Gamma(d-1-l)$ 分别用倍乘公式即为 (1)。

## 对所有自旋同时求和

对 $D_0\ge2$，以下和限 $D_0\le d<2D_0$，所有 $l$。由 (2) 和[三参数运动 (1)](orbit.md#结论)，
$$
                   \sum l^2 w_{d,l}\le C D_0^{4\Delta-2}.
$$
另有
$$
         \sum l w_{d,l}\le C D_0^{4\Delta-5/2},\qquad
         \sum w_{d,l}\le C D_0^{4\Delta-3}\log(2D_0).
                                                               \tag{4}
$$
确实 $l>\sqrt{D_0}$ 的部分直接用上一式。$l\le\sqrt{D_0}$ 时，[虚平移角平均 (1)](angular.md)及 (2) 给每个 $l$ 上 $\sum_d w_{d,l}\le C D_0^{4\Delta-3}/l$。求和得 (4)。

用 $\sum C_{d,l}<\infty$ 在每个二进段作 Cauchy，各式得到严格小量，
$$
   \boxed{\begin{aligned}
              \sum l|a_{d,l}| &=o(D_0^{2\Delta-1}),\\
              \sum \sqrt l |a_{d,l}| &=o(D_0^{2\Delta-5/4}),\\
              \sum |a_{d,l}| &=o(D_0^{2\Delta-3/2}\sqrt{\log(2D_0)}).
             \end{aligned}}                                        \tag{5}
$$
于是 $\Delta<3/4$ 时全部 $a_{d,l}$ 绝对可和。此时可将[余弦等式 (3)](cylinder.md#结论)对 $v$ 从零积分，得到普通连续函数的一致级数
$$
              \sum_{d,l} a_{d,l}\cos((d-3/2)t) P_l(v)
                         =v\cos(t/2),
               \qquad |v|\le\cos t,\quad |t|\le\pi/2 .
$$
先在严格开区用正实部阻尼，$P_l(0)=0$，然后由 $|P_l|\le1$ 一致撤去阻尼，最后取边界。若 $\Delta<5/8$，(5) 第二行还使原余弦等式在每个 $v$ 的内紧段上绝对一致收敛，无需先对 $v$ 作一次积分。

## 两个判据的改进

* 在[只数全部维数的判据 (1)](density.md#两份条件)中，$2\Delta-1/4$ 可以换成 $p=2\Delta-5/4$，除 $\Delta=5/8$ 时用任意 $p>0$。这是 (5) 第二行和 $P'_l(0)=O(\sqrt l)$ 的应用。若 $p<0$，按二进求尾得到 $o(D_0^p)$，使用[余弦空区的第二种情形](density.md#一个有空区的余弦展开)。若 $p=0$，用任意小的正数避开该端点即可。
* 在[高自旋数列](ladder.md#条件与结论)的一行，$\eta\ge0$ 即可，不需要 $\eta>2\Delta-5/4$。确实由 (5) 第一行，所用的 $1+\alpha>2\Delta-1$ 总成立。单独作[逐层消去](ladder.md#逐层消去无界的自旋)时这一步也适用于 $1/2<\Delta<1$。若再用该页最后的圆盘边值或自旋一的绝对尾，仍取 $\Delta<3/4$。
