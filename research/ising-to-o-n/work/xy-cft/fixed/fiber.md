# 调和入口在保球轨道内的局部高矩

**研究推导，待复核。** 沿用[整个保球群的低次矩](power.md#结论)及[径向能量 (1)](dirichlet.md#结论)。将 $L^2(q)$ 除以 $W$ 改写为 $L^2(\rho)$，$u=v/W$。记
$$
       B_a=\xi_a^\omega/W,\qquad d\mu=u^2d\rho,\qquad
             \mathsf G=SO_0(3,1),\quad \mathsf K=SO(3).
$$
$\omega$ 为[极小系](station.md#结论)中真壁端值为零的任一固定样本。以下 $U_g$ 只指 $\rho$ 图的保测复合作用。令 $dk$ 取 $\mathsf K$ 上概率 Haar。

## 结论

对几乎每个 $a>0$ 及 $\rho$ 几乎每个 $x$，
$$
           g\longmapsto U_g B_a(x)
                    \ \in L^r_{\mathrm{loc}}(\mathsf G)
                              \qquad(1\le r<6/5).                   \tag{1}
$$
在球心旋转上可用更高的指数。对每个 $2/3<p<1$，$1\le r<3p/2$，
$$
       \sup_{\omega,b_0}\int_{b_0}^{b_0+1}db\int
        \left(\int_\mathsf K (U_k B_{\exp b}/u)^r\,dk\right)^{p/r}
                                                          d\mu
                                                <\infty.           \tag{2}
$$
这使得 $\overline B_a=\int_\mathsf K U_k B_a\,dk$ 有意义，且对**每个** $a>0$ 几乎处处有限。还有
$$
           \sup_{\omega,a>0}
                  \int(\overline B_a/u)^p\,d\mu<\infty
                                                \quad(0<p<1).       \tag{3}
$$
任取 $\mathsf K$ 的紧性本身不能推出这些结论，因为输入只有低于一次的矩。这里也没有对整个非紧群取得无权一阶积分。

## 由一次能量控制轨道内的幂

令 $G$ 为 $\mathsf K$ 或 $\mathsf G$，维数 $m$ 分别为三或六。任一紧集 $E\subset G$，$2<l<2m/(m-1)$，对本荷向量 $w$ 有
$$
         \int\left(\int_E |U_g w(x)|^l dg\right)^{2/l}d\rho(x)
                             \le C_{E,l}\langle w,(D+1)w\rangle .
                                                                    \tag{4}
$$
给出证明。按[保球群的生成元](weight.md#积分与保测变换)和[升降元的带界](../copy/cylinder.md#生成元)，每个固定实生成元 $A$ 有
$\|A w\|\le C\|(1+D)w\|$。先在有限带验证，旋转生成元按自旋不超过能量估计，升降项各在不同输入能量上正交。一般情形用闭性。因而沿紧群段两点距离 $h\le1$，
$$
                \|(U_g-U_{g'})w\|_2^2
                                \le C h\langle w,(1+D)w\rangle .
$$
确实先在 $D\le1/h$ 上积分生成元，余项用酉性即可，这里取局部光滑坐标中的距离。

用有限张坐标图和光滑紧支截断，把每片的 $U_gw$ 看成 $\mathbb R^m$ 上的二阶向量函数 $V$。对 $m(1/2-1/l)<s<1/2$，上式使
$$
      \int_{\mathbb R^m}\frac{dy}{|y|^{m+2s}}
           \int_{\mathbb R^m}\|V(z+y)-V(z)\|_2^2 dz
                             \le C_s\langle w,(D+1)w\rangle .
$$
按 Plancherel 等式，左侧就是常数倍的 $\int |\zeta|^{2s}\|\widehat V(\zeta)\|_2^2 d\zeta$。比例由对 $|e^{i\zeta\cdot y}-1|^2$ 积分并伸缩得到。逐 $x$ 把 Fourier 变量分成单位球和二幂环。半径约 $R\ge1$ 的一片逆变换以上确界估计付 $C R^{m/2}$ 乘该片的 Fourier 二阶范数，二阶估计无需倍率。故 $l$ 次范数只付 $C R^{m(1/2-1/l)}$。求和时用带 $R^s$ 权的 Cauchy，再对 $x$ 积分即证 (4)。

## 先作旋转平均

给 $f(1,b)=B_{\exp b}/u$，应用 (4) 于 $w=u f(1,b)^{p/2}$。因 $u$ 为旋转标量，可直接在 (4) 中取 $l=2r/p$，这正满足 $2<l<3$。取 $E=\mathsf K$ 并对 $b$ 积分，用[径向能量 (1)](dirichlet.md#结论)的恒等元版本和低次矩上界，得 (2)。

令 $M_p(b)=\int (\overline B_{\exp b}/u)^p d\mu$。旋转群与 $P_s$ 对易，故按[入口公式 (2)](power.md#结论)，
$$
          P_s(\overline B_{\exp b}/u)=
                          e^{3s}\overline B_{\exp(b-s)}/u .
$$
即使允许无穷值，先用非负二阶截幅再递增即可。因此凹性给 $M_p(b)\le e^{3ps}M_p(b-s)$。对 $0<s<1$ 积分，代入 (2) 的 $r=1$ 版本即得 $2/3<p<1$ 的 (3)，较小的 $p$ 由概率测度下的幂比较得到。

## 非紧群的有限片

给定 $1\le r<6/5$，选 $0<p<1$ 使 $2<2r/p<12/5$。由[径向能量 (1)](dirichlet.md#结论)和 Fubini，对几乎每个 $a>0$，再对 Haar 几乎每个 $g_0\in\mathsf G$，有
$$
            w_0=u^{1-p/2}(U_{g_0}B_a)^{p/2}
                             \quad\text{具有有限径向能量}.
$$
在好群元中选可数稠密一族。对每个这样的 $g_0$ 用 (4) 及可数紧穷竭，再将积分变量右乘 $g_0^{-1}$。得到对 $\rho$ 几乎每个 $x$，所有这些 $g_0$ 同时满足
$$
       g\longmapsto
         (U_{g g_0^{-1}}u(x))^{(1-p/2)2r/p}
                                 |U_g B_a(x)|^r
                       \quad\text{局部一阶可积}.
$$

按[正底点位置的解析版本 (3)](../pairball/concentration.md#单份不变事件域上的解析半径)，每份这样的 $x$ 可再去掉零集，使 $h\mapsto U_h u(x)$ 有连续非负版本。它在一些非空开集内严格正，因按 Haar 的积分为一。对每个 $g$，稠密性给一枚 $g_0$ 使上述权在 $g$ 的一份邻域内有正下界。有限覆盖给出 (1)，指数可先取趋于 $6/5$ 的可数一列。这里未把 $\mathsf G$ 的局部高矩直接限制到零 Haar 测度的旋转子群，(2) 另用恒等元的能量结论。
