# 缓慢转角只用一份真自旋时的配对消失

**原格推导，待复核。** 在[真实白噪声的正则性](derivative.md)的条件下，设 W、H。将转角的单位格差放到两个终端的后验磁化差之间，所得整个三维和趋零。保留一侧的实际真自旋也如此。随后把真实相对转角的守恒式分成三项，可分清哪一项尚未得到相同的估计。

## 转角矩阵和终端

令 $r\to\infty$，$D$ 为某个固定光滑函数 $\eta(x/r)$ 乘旋转生成元 $J_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ 的逐点块对角矩阵。$\eta$ 在内端邻域为一，在远端邻域为零，变化域有界。$B$ 为最近邻耦合矩阵，$B_{ij}=\beta_\chi I_2$ 在邻边上，其余为零。令
$$
                    K=B D-D B .
$$
$K$ 是对称矩阵，支撑在转角变化区的边上，逐点对角块为零。在厚度与直径为 $r$ 固定倍数的中间区域读独立白噪声
$$
         Y_i=b s_i+Z_i,\qquad b=\chi_r^{-1/2}.
$$
要求这个区域包含 $K$ 的全部支撑。读数可以扩展到其它位置。两端真记录 $T$ 与 $K$ 的支撑相距至少 $c r$。取任意两个给定 $Y$ 后二阶范数至多一的实或复终端函数 $F,G$，用双线性配对
$$
           a_i(F)=\operatorname{Cov}(F,s_i\mid Y).
$$
以下三个量可以先取后验单位球上的上确界。对任意固定 $1\le p<\infty$ 有
$$
 \boxed{\begin{aligned}
    b^{-1}\left\|\|K a(F)\|_{\ell^2}\right\|_p
          +\| a(F)^{\mathsf T}K a(G)\|_p &\le C_p r g_r^2,\\
         \|s^{\mathsf T} K a(F)\|_p &\le C_{p,\epsilon}
                          r^{\,\max(1-2\Delta,\,1/2-\Delta-\kappa)
                                        +\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
$\kappa$ 用[原格的选择](derivative.md#记号和结论)。两行都有严格幂降。在第一行的一侧也可用给定 $Y$ 或再给一端后的均值，它的 $\ell^2$ 范数在支撑上为 $O_{L^p}(b^{-1})$。对 $K$ 所作用的一侧则须有正则性。

## 格差及分档

将 $K$ 所见的位置用固定个有远端余量的小盒覆盖，半径与 $r$ 可比。在每只小盒用[扣除线性项后的格差 (1)](derivative.md#记号和结论)，测量强度的固定倍数可放进其中的 $A_j$。取 $\alpha=1/2+\kappa<1$。对 $a=a(F)$，有
$$
  (Ka)_i=J_0\left[
             a_i\sum_{j\sim i}\beta_\chi(\eta_j-\eta_i)
               +\sum_{j\sim i}\beta_\chi(\eta_j-\eta_i)(a_j-a_i)
          \right],\qquad \eta_i=\eta(i/r).
$$
因此 $W_i=r^2(Ka)_i/g_r$ 在每点的全部固定阶矩有界，且
$\|W_i-W_j\|_p\le C_p(|i-j|_\infty/r)^\alpha$。用到了第一项系数为二阶格差。对 $O(r^3)$ 个点取二阶和即得 (1) 首项。另一侧 $a(G)$ 用同样的零阶估计与 Cauchy 即可。

对第二行，给每个小盒取一张边长 $l\asymp r$ 的二幂立方网，下面逐次平分，最后到单格。可把小盒预先选成这样一组互不相交的网格立方体。$P_h$ 是边长 $h$ 胞上的空间平均，$Q_h=P_h-P_{2h}$。有
$$
 \begin{aligned}
      \|(Q_h W)_i\|_p&\le C_p(h/r)^\alpha,\\
      \|(Q_h s)_i\|_p &\le C_p g_h .
 \end{aligned}
$$
后式用正窗的[实色 Wick 配对](../../os/cluster.md)和二点盒和，第一档平均 $P_l$ 同样用 $g_l$。位置空间上的不同档互相正交，无需报告与真样本独立。于是
$$
      \|s^{\mathsf T} K a(F)\|_p
          \le C_p r g_r^2
               \left(1+\sum_{h<l}(h/r)^\alpha g_h/g_r\right).
$$
用 $g_h/g_r\le C_\epsilon(r/h)^{\Delta+\epsilon}$ 和 $g_r=r^{-\Delta+o(1)}$ 得 (1)。

## 同一表的转角等式

现在 $F$ 只读内端，$G$ 只读外端，且都事前选好，模至多一。$F$ 在内端整体转动时乘 $e^{\mathrm i n\theta}$，$n$ 为非零整数。只在中间区域读上述 $Y$。记
$$
      f=E[F\mid Y],\qquad g=E[G\mid Y],\qquad
                          C=E[FG\mid Y]-fg .
$$
在矩阵乘法中把 $Y,Z$ 延到必要位置，不在支撑上的值任意。则有精确式
$$
 \boxed{\qquad
       -\mathrm i n E C
         = E[a(F)^{\mathsf T}K a(G)]
                  +\frac{1}{2b^2}E[C\,Y^{\mathsf T} K Y].
       \qquad}                                                      \tag{2}
$$
具体给真自旋及报告一起按 $\eta$ 转角。给定真自旋的高斯核不变，原作用的一阶变化是 $\tfrac12s^{\mathsf T}K s$。把 $(F-f)(G-g)$ 插入再微分，涉及 $f,g$ 本身导数的项因条件中心化为零，故
$$
       -\mathrm i n E C=\tfrac12 E[(F-f)(G-g)s^{\mathsf T}K s].
$$
该式可直接在固定转角的积分换元后求导，$F$ 只须有指定整体荷，$G$ 不必可微。

写 $p$ 为 $Y$ 的纯噪声参考密度。对任一终端读数 $H$，$pE[H\mid Y]$ 的二阶导数为 $b^2 pE[Hss^{\mathsf T}\mid Y]$。对 $H=FG,F,G,1$ 四项分别乘 $1,-g,-f,fg$ 后相加，按乘积求导得到
$$
          b^2 p E[(F-f)(G-g)ss^{\mathsf T}\mid Y]
               =\nabla^2(p C)+p(\nabla f\nabla g^{\mathsf T}
                                  +\nabla g\nabla f^{\mathsf T}).
$$
用 $\nabla f=b a(F)$、$\nabla g=b a(G)$，再对 $\nabla^2(p C)$ 用纯噪声分部积分，$\operatorname{Tr}K=0$，即得 (2)。

将 $Y=bs+Z$ 展开，中间的混合项还满足
$$
 \left|b^{-1}E[C\,s^{\mathsf T} K Z]\right|
        =\left|E[s^{\mathsf T} K a((F-f)(G-g))]\right|
                              \longrightarrow0 .                   \tag{3}
$$
直接对 $Z$ 分部积分，因为 $\nabla C=b a((F-f)(G-g))$，再用 (1)。于是 (2) 中首项和混合项都已消失，尚余 $E[C\,s^{\mathsf T} K s]$ 及 $b^{-2}E[C\,Z^{\mathsf T} K Z]$ 两项。后一项的两枚噪声来自同一张实际表。没有证明可将这两个自配对一同略去。
