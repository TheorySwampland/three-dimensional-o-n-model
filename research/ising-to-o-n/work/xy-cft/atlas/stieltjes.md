# 四点外腿的 Stieltjes 分布与类时区

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 取任一分离磁矩极限。用[原格抛物面支撑](parabola.md)及[真格热核](laplace.md)将一枚外腿写成显式 Stieltjes 变换。以下证明变换可逆，给出类时跳跃的实分布。这里的支撑和表示不要求 W，最后讨论的共形响应才使用伸缩律。

## 活动平方边

三枚等时内点在单位圆上，记作 $Y=(n_1,n_2,n_3)$，互异。设 $T$ 为其闭三角形，$\lambda_i(y)$ 为 $y$ 的仿射重心坐标，
$$
                \sum_i\lambda_i=1,\qquad y=\sum_i\lambda_i n_i .
$$
用 $\nu$ 表示[极限辅助分布 (6)](parabola.md#结论)，平移最后一坐标为 $r=v-1$。则 $\operatorname{supp}\nu\subset T\times[0,\infty)$。三个活动平方边 $d_j=D-2a\cdot n_j$ 决定一对 $D\in\mathbb C,a\in\mathbb C^2$。写 $\ell_d(y)=D-2a\cdot y=\sum_j d_j\lambda_j(y)$。只要某个 $h$ 满足 $\Re h>0,\ \min_j\Re(hd_j)>0$，便有
$$
           \boxed{\quad
                 \widehat S(d;Y)
                        =\left\langle\nu,\frac1{r+\ell_d(y)}\right\rangle .
                \quad}                                             \tag{1}
$$
左侧为[单值延拓](laplace.md#识别欧氏值与粘合)。当 $D=1+t^2+|a|^2$，$a$ 实且 $t>0$，就是欧氏点 $(t,a)$ 与内表的四点函数。支持三角形不含有序条件，所有实分量均用同一公式，分布随标签而异，没有断言正性。

## 无穷尾的含义

(1) 用光滑双倍壳求和。在足够大的壳 $v\asymp M^2$ 上，用固定光滑轮廓 $\chi(v/M^2)$，分母在 $v\ge|y|^2$ 上的模至少 $c M^2$。对紧参数及各固定阶参数导数，
$$
     \left|\left\langle\nu,\frac{\chi(v/M^2)}{r+\ell_d(y)}
                                      \right\rangle\right|
                                                      \le C M^{-1}. \tag{2}
$$
原格 $\nu_R$ 在同一区域也成立。证明时回到 $(y,b)$，$v=|y|^2+b^2$。缩放全部变量 $M$ 倍，测试的每一阶导数在缩放后都至多 $C_j M^{-2}$，故其 Fourier 变换在频率模 $E_*$ 处至多 $C_N M(1+M E_*)^{-N}$。由[质量余弦公式](parabola.md#真格读法)和[原格低带 (1)](laplace.md#真格公式)，
$$
                  \int M E_* (1+M E_*)^{-N}\,|d\mu_R|
                                              \le C M^{-1} .
$$
有界部分只需在分布支撑的一个邻域内使用光滑分母。截断不依赖壳的具体选择，因为最外有界比例的过渡部分有同一界。

同样的估计可用于
$$
                \int_0^\infty h\,e^{-u h (r+\ell_d)}\,du .
$$
在大壳上，缩放后被积测试的任意固定阶导数至多 $C_j e^{-c u M^2}$。先积分 $u$ 再对 Fourier 绝对值求和仍给 (2) 的上界，因分部积分可以逐 $u$ 作。在有界部分由[真格复热核的开半平面条件](laplace.md#真格公式)，配对也可交换。代入该文的无截断极限，取 $z=D-1$，得 (1)。

## 从类时跳跃反解

固定 $x\in\mathbb R^2$，定义
$$
                 \nu_x=((y,r)\mapsto r-2x\cdot y)_*\nu .
$$
推前在紧支测试上无穷远不出问题。在 $s+1+|x|^2>0$ 上，
$$
         \boxed{\quad
               \nu_x(s)=-\frac1\pi
                   \Im W(\sqrt{s+1+|x|^2},x;Y) .
                \quad}                                             \tag{3}
$$
$W$ 为外腿在最左的极限实时间配对，未假设其为普通函数。按[斜切面公式 (7)](parabola.md#一张斜切面)换元即得，时间正根远离零时右侧是分布拉回。也可以从 (1) 取 $D=-s+i0$，上半平面的边值在分布意义为
$$
          \left\langle\nu,\operatorname{pv}
                      \frac1{r-2x\cdot y-s}\right\rangle
                                      -i\pi\nu_x(s) .
$$
第一项对 $s$ 测试后再与 $\nu$ 配对，有界段用光滑卷积，尾按 (2)。当 $s>\max_j(-2x\cdot n_j)$ 且有 W 时，(3) 是[严格类时区的实解析函数](../mirror/spacelike.md#由实伸缩排除高频方向)。

特别地，(1) 可逆。若左侧在任意实开片上为零，由解析性在实 $x$、$\Im D>0$ 上恒零，故所有 $\nu_x=0$。也可先在实 $x$ 小区域，再用下式局部恢复。置
$$
                  m_\alpha=\int_T y^\alpha\,d_y\nu,\qquad j=|\alpha| .
$$
这里积分为对 $y$ 的分布配对。由 (3) 对 $x$ 的测试参数求导，
$$
                  \partial_s^j m_\alpha(s)
                    =2^{-j}\left.\partial_x^\alpha\nu_x(s)\right|_{x=0}.
                                                                    \tag{4}
$$
支在 $[0,\infty)$ 的分布由其第 $j$ 导数唯一决定，因为差只能是在整个实线上的多项式。所有 $m_\alpha$ 确定 $\nu$，这是因为每次先对 $s$ 用紧支光滑函数配对，所余 $y$ 分布紧支，Fourier 变换为整函数。该唯一性证明也适用于任一在相同支撑上、满足 (2) 及其参数导数估计的实分布。

## 实际共形响应

设有[非零全列极限 W](../normalization.md)，磁腿维数为 $\Delta$。记
$$
                     \mathcal E\nu=\partial_r(r\nu)-(1-\Delta)\nu .
$$
逐腿同倍活动平方边的响应恰为
$$
 \begin{aligned}
       (\Delta+p\partial_p)\widehat S(pd;Y)
        &=\left\langle\nu,
                \frac{\Delta r-(1-\Delta)p\ell_d}{(r+p\ell_d)^2}
             \right\rangle\\
        &=\left\langle\mathcal E\nu,\frac1{r+p\ell_d}\right\rangle ,
                     \qquad p>0,\qquad d_i>0 .                     \tag{5}
 \end{aligned}
$$
分部积分的无穷远截断误差有 (2) 的同一 $O(M^{-1})$ 上界，因为 $r\partial_r$ 作用在大壳截断后仍有相同的缩放界。于是 $\mathcal E\nu$ 也可用刚才的可逆性。特别地，(5) 对一片开集的 $d$ 在 $p=1$ 消失，当且仅当某个支在 $T$ 的分布 $\sigma$ 满足
$$
                       \nu(y,r)=\sigma(y)\,r_+^{-\Delta}.            \tag{6}
$$
确实在 $r>0$ 上由常微分方程 $\partial_r(r^\Delta\nu)=0$ 得 (6)，且 $0<\Delta<1$ 保证右边在零处可积并满足方程。差若支在 $r=0$，逐阶 $\partial_r^j\delta_0$ 上 $\mathcal E$ 的乘数为 $\Delta-1-j\ne0$。代回 (1) 时，可先对有界 $y$ 配对后再积分，得到
$$
          \widehat S(d;Y)=\frac{\pi}{\sin\pi\Delta}
                         \left\langle\sigma,\ell_d(y)^{-\Delta}
                         \right\rangle .
$$
此处为固定内表的等价式。若所有内三角形及活动腿满足，按[外接球的逐腿响应](ray.md#一族四点)即为四点共形律。以上未证 $\mathcal E\nu=0$，也未预设类时跳跃的相位。
