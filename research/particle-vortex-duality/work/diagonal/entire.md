# 固定格距有序角的全部混合矩

**研究推导，待复核。** 由[热核交换子](schur.md#结论)加强[固定层长波高斯律](variance.md)。仅取同一个充分细的格距和同一个有序普通质量。未对格距趋零宣称同一指数矩界。

## 去掉不变投影

以 $M_b=\Pi Z^b$ 表 $Z^b$ 的普通不变投影。$g$ 为任意实有限支撑站表，格步长度作单位。则
$$
       E\exp\left\{ s\left|\sum_x g_x(Z_x^b-M_b)\right|\right\}
          \le4\exp\left(C(1+e^{b^2/c})s^2(g,G_{\rm lat}g)\right),
                         \quad s\ge0 .                              \tag{1}
$$
先在偶正方环面上取 $G_n$ 为均值零的正 Laplace 逆。对站表 $h$，把[梯度界 (1)](schur.md#结论)中的 $u$ 取为 $D G_n h$ 乘任意实数，得到
$$
 E \exp\{s\sum_x h_x(F(\theta_x)-\bar F)\}
             \le \exp\{C(1+e^{b^2/c})s^2(h,G_n h)\},
$$
其中 $\bar F$ 是环面平均。为避免依赖环面平均的极限，在 $h$ 取
$g-(\sum g_x)\mathbf1_{D_\ell}/|D_\ell|$，
$D_\ell$ 为边长 $\ell$ 的普通格盒。此时均值项为零。先固定 $\ell$ 送周期，$G_n$ 在固定距离上趋于 $G_{\rm lat}$，随后 $\ell\to\infty$。盒平均的 Green 能量至多 $C/\ell$，交叉项由 Cauchy–Schwarz 消去，左侧用[角投影](../lattice/ergodic.md#带荷不变空间)及固定 $g$ 时的有界性。取实虚两分量的两个符号并用 $|z|\le\sqrt2\max\{|\operatorname{Re}z|,|\operatorname{Im}z|\}$，得到 (1)。该估计本身不需要 $M_b\ne0$。

## 固定层的角源与实际磁通源

在[相位选择](ray.md#结论)的有序普通质量下，$M_b=\sqrt{m_b}U_b$，$\sqrt{m_b}>0$。取 $g_x=r^{-5/2}f(x/r)$，$f$ 实光滑紧支。则 $(g,G_{\rm lat}g)$ 一致有界，由 $G_{\rm lat}(x)\le C/(1+|x|)$ 按壳求和即可。对 $\sum g_x(Z_x^b-M_b)$ 乘 $\bar U_b$ 不改绝对值。因此[固定格距两侧比较](compare.md#三种次序)的 $\Psi_{b,r}$ 以及同样定标的中心化实部都有逐窗一致的全部指数矩。常数可依赖 $c,b,m_b$。$J_r(h)$ 由 Poisson 式次高斯。于是任意固定有限组这些角、边量实际联合律的高斯长波收敛带**任意固定阶混合矩**，矩母函数在复参数紧集上一致收敛。

在固定 GG 层，因 $\mathscr D_r(h)$ 就是 $J_r$ 的线性指数乘显式二次项，得到
$$
 \boxed{\quad
   \lim_{r\to\infty} E\exp\!\left(i\sum_b \Psi_{b,r}(f_b)\right)
                                    \mathscr D_r(h)
      =\exp\{-\alpha_N(f,G f)/2
                      -i(\nabla G f,h)-\|P_T h\|_2^2/2\}.
         \quad}                                                    \tag{2}
$$
$f=\sum b f_b$，$\alpha_N=c_e^2w\,\lambda_{\epsilon,t}$。等式对任意给定有限组角窗与流窗的**全部复系数**在紧集上一致，任意混合偏导同时收敛。各二次型按双线性延拓。这里用的是有序角方向，实际磁通通过完整的扭转权读出。

[单位外荷的有穷和](assembly.md#结论)在固定 GG 层也有相同的整体延拓结论。此处胞为单点，各乘子形如 $1+i u_x$，其中 $|u_x|\le C r^{-5/2}$ 对固定复系数紧集成立，且 $\sum|u_x|^2\le C r^{-2}$。故
$$
                   \prod_x(1+i u_x)
                 =\exp(i\sum_x u_x+O(r^{-2})).
$$
由 (1) 的一致指数矩，误差乘扭转权后仍可去掉。若对 XY 用[任意有界局部读数的矩界](../../../ising-to-o-n/work/continuity/factorial.md)，同一单位荷多项式在零角参数处的任意固定阶角导数及流导数也可传递。具体对每阶展开上式对数，二阶以上各固定阶系数为 $O(r^{-2})$，余项乘角窗固定次矩及任意固定复流窗响应仍趋零。XY 还可对单位角用[实背景行列式界](../../../ising-to-o-n/work/continuity/spin-wave.md#齐向态的协方差)得到全部复角参数的局部一致收敛。

以上加强不自动传给先去格距的次序。在 (1) 中 $c=c_e^2\epsilon$，而相位定标又除以 $\sqrt{m_b}$。因而连续 GG 的第二次角导数目前另用[实倾斜的比较](real.md)。
