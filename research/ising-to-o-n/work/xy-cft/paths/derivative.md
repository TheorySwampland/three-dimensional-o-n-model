# 不经真壳的共形导数位置界

**研究推导，待复核。** 用[真实空间漂移](motion.md)的 W 和小实参数 $t$，固定有界域的同一张逐点白报告表
$$
                      Y=b\Phi_t+W,\qquad U=2+\|b\|_\infty.
$$
$\Phi_t$ 为特殊共形运动，$\mu_t=p_t\gamma$ 为实际报告律。两根单位取 $G(x)=|x|^{-q}$，$q=2\Delta$。令 $m_t(x)=E_t[\Phi_t(x)\mid Y]$，任意一次参数导数均在固定报告值下求取。$D_Y^k$ 表所有报告方向的高斯导数，取 Hilbert–Schmidt 范数，含 $k=0$。

## 结论

任取固定整数 $j\ge1$、$k\ge0$、$2\le p<\infty$ 及 $0<\eta<D_2-q$，有
$$
 \boxed{\qquad
   \|D_Y^k\partial_t^j m_t\|_{
          C^{1,1/2+\eta}(\text{位置};L^p(\mu_t;\mathrm{HS}))}
                                    \le C_{p,j,k,\eta} U^C .
     \qquad}                                                        \tag{1}
$$
允许改成先在固定紧集取样本 Hölder 范数再取 $p$ 阶矩。特别当 $b=I$ 于报告域时，$j=1,k=0$ 就是[得分的指定位置梯度](../gradient/point.md)。这里对每个固定阶导数可用相同的空间指数。常数只按盒径和报告强度的多项式增长。与[真实环带公式](../gradient/annulus.md)的范围不同，这里不要求标准柱曲率或真壳插入，但大盒幂次没有控制到 $7/2$。

## 从各自的真实律保留空间差

在包含所有有关位置和报告域的固定盒上定义
$$
 \begin{aligned}
   r_t(x)&=m_t(x)-\int G(x-z)b(z)^* n_t(dz),\\
   n_t&=E_t[W\mid Y]=Y-bm_t .
 \end{aligned}
$$
由二点共形，$G$ 与 $t$ 无关。$r_t$ 恰为[噪声补偿](noise.md)的共形拉回。确实换元 $y=g_t x$ 后报告权变为 $\Omega_t(x)^{\Delta-3/2}b(x)$，$n_t$ 作白噪声的酉推前，在积分中用
$G(x-z)=\Omega_t(x)^\Delta\Omega_t(z)^\Delta G(g_t x-g_t z)$
即可。截断函数取成在所有位置差上等于一。

取 $3/2+\eta<s_1<s_0<3/2+D_2-q$。对 $|v|\le h\le1$ 用 $\Delta_v^2$ 表位置的二阶差，则
$$
                     \|\Delta_v^2 r_t(x)\|_{L^p(\mu_t)}
                                    \le C_p U^C h^{s_0}
$$
在全部实参数和任意固定矩阶上一致。$r_t(x)$ 和 $m_t(x)$ 本身均有不带 $h$ 的上界。后者也可直接用[真实点预测](../concentration/pointwise.md)。

应用[实参数插值 (4)–(5)](motion.md#对小事件作任意阶实参数插值)，先取 $Q_t=p_t\Delta_v^2 r_t(x)$，再取 $p_t r_t(x)$ 及 $p_t m_t(x)$。所需的高阶 $L^1(\gamma)$ 上界具体如下。对 $p_t m_t(x)$ 及 $p_t$，[点核粗界及实轴截断](../gradient/point.md#在小概率事件上比较两个参数)给所有固定阶导数的 $C_l U^{C_l}$。$p_t r_t$ 还需要它们对确定核 $G b^* b$ 的积分及
$$
                     p_t\int G(x-z)b(z)^*Y(dz).
$$
前者用 $G$ 在有界域可积，后者对固定位置是密度乘确定的线性高斯函数，由[各阶真实密度比 (6)](motion.md#对小事件作任意阶实参数插值)及实际报告二阶矩直接控制每个固定阶。核有一致二阶范数，因为 $2q<3$。这也说明以上各量可在纯噪声的任意固定阶范数中微分，此时容许固定 $U$ 的指数常数。

于是任意 $j\ge0$ 都有
$$
 \begin{aligned}
     \|p_t^{-1}\partial_t^j(p_t\Delta_v^2 r_t(x))\|_{L^p(\mu_t)}
                       &\le C U^C h^{s_1},\\
     \|p_t^{-1}\partial_t^j(p_t r_t(x))\|_{L^p(\mu_t)}
       +\|p_t^{-1}\partial_t^j(p_t m_t(x))\|_{L^p(\mu_t)}
                       &\le C U^C .
 \end{aligned}                                                       \tag{2}
$$
由于 $p_t$ 与测试点无关，差分可交换到商的外侧。

## 两倍精度同时保留补偿

令 $Y_*=\sqrt2 b\Phi_t+W_*$，用星号表示强表上的对应量。取另一份独立标准白噪声 $\xi$，实现 $Y=(Y_*+\xi)/\sqrt2$，记 $\mathcal P_t$ 为从 $Y_*$ 到 $Y$ 的条件预测。有
$$
          \mathcal P_t m_{t,*}=m_t,\qquad
          \mathcal P_t r_{t,*}=r_t .                               \tag{3}
$$
第二式来自 $\mathcal P_t n_{t,*}=n_t/\sqrt2$，因为 $W_*$ 与 $\xi$ 可交换且 $W=(W_*+\xi)/\sqrt2$。这样没有在求数据导数时重新引入一份低正则度的核。

密度连同分子均按同一高斯降级，故 $Q_t$ 取 (2) 中任一分子或 $p_t$ 时，
$$
                \frac{\partial_t^j Q_t}{p_t}
                    =\mathcal P_t\left(
                         \frac{\partial_t^j Q_{t,*}}{p_{t,*}}\right).
                                                                    \tag{4}
$$
降级与 $t$ 无关。各阶 $D_Y^k$ 按[两份噪声及 Hermite 收缩](../gradient/fisher.md#两份高斯噪声)给
$$
       \|D_Y^k\mathcal P_t Z\|_{\rm HS}
             \le D_k(Y)\left(\mathcal P_t |Z|^2\right)^{1/2},
                 \qquad \|D_k\|_{L^p(\mu_t)}\le C_{k,p}U^C .
$$
该证明中给定 $Y$ 后，$\sqrt2Y_*-Y$ 是后验信号加一份独立噪声。任一阶 Hermite 张量的条件二阶矩在**单位系数张量方向上**由有限阶后验信号矩的 Hilbert 范数控制，这些范数由[自由腿估计](local.md#每个自由磁腿的体积幂)给出。这里先用有限坐标。完整表时对 (4) 的分子和密度在强表、弱表分别取相同子空间的高斯投影，这仍是同一降级。强表投影后的比值是强表原比值的真实条件期望，各阶矩界不增。取递增投影后，纯噪声混沌阶乘尾允许在每个固定 $U$ 下传递数据导数，逆密度矩按 Jensen。故 (2) 的每一项及[密度比](motion.md#对小事件作任意阶实参数插值)加上任意固定阶数据导数后仍有原幂次。

## 去掉补偿

由乘积法则，对 $j$ 归纳，再用各固定阶真实矩的 Hölder，不改变 (2) 中的空间幂即得
$$
     \|\Delta_v^2 D_Y^k\partial_t^j r_t(x)\|_{L^p(\mu_t;\mathrm{HS})}
                      \le C U^C h^{s_1}
$$
以及 $D_Y^k\partial_t^j m_t(x)$ 的逐点 $C U^C$ 上界。又因为 $G$ 不变，固定报告值且 $j\ge1$ 时
$$
          \partial_t^j m_t
                    =\partial_t^j r_t-G*(b^* b\,\partial_t^j m_t).
$$
对数据导数也相同。对卷积只用逐点上界及
$$
              \int_{\text{固定有界集}}
                            |\Delta_v^2 G(z)|\,dz\le C h^{3-q},
$$
在 $|z|\le4h$ 用绝对值，余处用两阶导数即可。$3-q>3/2+\delta$ 其中 $\delta=D_2-q$，故所需幂保留。由二阶差在 $1<s_1<2$ 时的二进差商求和得到一阶导数及 $s_1-1$ 阶梯度模量，即证 (1)。再取足够高的矩阶，空间连续性定理给样本版本。

这个论证对双腿间距小的地方只用一根的空间平均和另一根的位置二阶积分。整个观测区域没有裁剪。补偿之所以能在末步消去，在于无源二点对**每个实参数**已经共形，故仅改变报告值、不改变参数时的梯度不能直接套用 (1)。
