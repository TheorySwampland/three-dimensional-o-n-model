# 时钟先验的严格似然比与无需删键的输送

研究推导，待复核。续[所有键上的高斯净流记录](gaussian.md)。证明原图单边时钟先验的对数密度混合偏导处处严格为正。由此可选一个固定正精度函数，使给定高斯方向记录后所用的变换时钟，其无场参考律随机支配一次小幅降温后的原时钟。下面不需要另标一批硬删边，因而也能用于点积倒数和反向相对熵。

## 单边的严格性

记 $p_J(u)$ 为[单边时钟先验](../xy/clockpower.md#角时间的单边先验)的密度。取时长 $1/J$、两端半径为一的平面 Brownian 路，沿路积分半径负二次幂得 $\tau$，$u=e^{-\tau/2}$。则 $p$ 在 $J>0,0<u<1$ 严格正且光滑，且
$$
            \boxed{\qquad
                  \partial_J\partial_u\log p_J(u)>0 .
                 \qquad}                                           \tag{1}
$$

置 $x=\log J$，记 $g(x,t)$ 为 $\tau$ 的密度。由[一维首次到达时间](../xy/clockpower.md#一维的首次到达时间)，$\tau$ 是从 $x$ 出发、生成元
$$
         \mathcal L=\tfrac12\partial_x^2+b(x)\partial_x,\qquad
               b(x)=\partial_x\log I_0(e^x)
$$
的扩散到达正无穷的时间。$g$ 的正性及时间方向光滑性见[选择正精度函数](gaussian.md#选择正精度函数)。先说明
$$
                   \partial_t g=\mathcal L g                         \tag{2}
$$
以及对初点也光滑。对任意 $x$ 的紧区间，固定 $\log z$ 高于其上端。记 $T$ 为首达 $\log z$ 的时间。沿用所引证明的 $H_\nu$，$\nu=\sqrt{-2\mathrm i s}$ 取非负实部，则
$$
         \mathbb E_x e^{\mathrm i s T}
           =\frac{H_\nu(e^x)/I_0(e^x)}{H_\nu(z)/I_0(z)} .
$$
分母对每个实 $s$ 非零。否则仍可将 $H_\nu(e^x)/I_0(e^x)$ 乘 $e^{\mathrm i s t}$ 停在 $T$，由有界性推出所有更小初点处分子均为零，与级数首项矛盾。对大 $|s|$，分子任意固定阶 $x$ 导数的上界是 $C_m(1+|\nu|)^m e^{x\operatorname{Re}\nu}$，分母模至少是 $c_z z^{\operatorname{Re}\nu}$，都由同一绝对收敛级数得到。再乘从 $\log z$ 出发的爆炸时间特征函数，其模至多为一。因此 Fourier 反演可任意次对初点和时间求导。对初点的生成元作用给特征函数乘 $-\mathrm i s$，这就证明 (2)。

由已知的单调似然比，$w=\partial_x\partial_t \log g\le0$。写 $L=\log g$，对
$L_t=L_{xx}/2+L_x^2/2+b L_x$ 求两次导数得
$$
         w_t=w_{xx}/2+(L_x+b)w_x+(L_{xx}+b')w .
$$
若有一点 $(x_0,t_0)$ 取零，则在所有 $x\in\mathbb R,0<t<t_0$ 上均为零。确实在任一紧区间内部及任一正时间起点用强极值原理即可。也可从 $x_0$ 起用漂移为 $(L_x+b)(x,t_0-s)$ 的扩散，停在离开紧区间或首达所取较早时刻。把 $w(x,t_0-s)$ 乘以零阶项积分的正指数，按 Itô 公式得有界停时鞅。其非正终值均值为零，而留在区间内到任一内部开集都有正概率。放大区间得所述结论。

这将给出 $g(x,t)=a_1(x)a_2(t)$ 于 $0<t<t_0$，从而在 $\tau<t_0$ 条件下时间分布与初点无关。但当 $x\to\infty$，$\tau$ 依概率趋零，由其 Laplace 变换 $I_\nu(e^x)/I_0(e^x)\to1$ 即知。与 $g$ 严格正矛盾。因此 $w<0$，由 $p_J(u)=2g(\log J,-2\log u)/u$ 得 (1)。

## 全图输送

取有限无自环图，$a\le J_e\le B$，$a>0$。用 $P_J$ 表普通无源图的完整时钟律，其相对独立先验的密度正比于
$$
                      Z_u(0)=\sum_{\partial n=0}\prod_e u_e^{n_e^2}.
$$
存在光滑函数 $f:(0,1)\to(0,1]$ 和 $\lambda_0>0$，只依赖 $a,B$，使对每张确定的 $0\le\lambda_e\le\lambda_0$，有
$$
 \boxed{\qquad
       u\sim P_J,\quad v_e=u_e\exp[-\lambda_e f(u_e)/2]
                \quad\Longrightarrow\quad
         \operatorname{Law}(v)\succeq P_{J-\lambda}.
       \qquad}                                                      \tag{3}
$$
按坐标逐一比较的随机序。特别可在任意一批键之外取 $\lambda_e=0$。

为选择 $f$，先看一条边，写 $t=\lambda_e$，$v=u e^{-t f(u)/2}$，要求 $|f'|\le1$，并取 $t\le\min(a/2,1/2)$。则 $u\mapsto v$ 是 $(0,1)$ 上递增到自身的微分同胚。以 $u$ 为自变量，变换后整表密度相对于 $P_{J-\lambda}$ 的比值正比于
$$
            \frac{Z_u(0)}{Z_v(0)}
                 \prod_e\frac{p_{J_e}(u_e)}
                   {p_{J_e-\lambda_e}(v_e)v'_e(u_e)} .
$$
其中单键先验原始同坐标的增益有
$$
    \partial_u\log\frac{p_J(u)}{p_{J-t}(u)}
             \ge t\,m(u),\quad
    m(u)=\min_{a/2\le s\le B}\partial_s\partial_u\log p_s(u)>0.
$$
其余取对数后关于 $u$ 的导数，从下有
$$
                   -t\,K(u)(|f(u)|+|f'(u)|+|f''(u)|)               \tag{4}
$$
的界，$K$ 在内紧区间有界且仅用 $a,B$。对
$\log p_{J-t}(u)-\log p_{J-t}(v)-\log v'(u)$ 用均值定理即可，所用先验导数只在 $[u/2,u]$。对配分比，记 $\mu_e(u)$ 为 $Z_u(0)$ 下的 $n_e^2$ 均值，由[整数高斯流的格条件](../xy/cable.md#整数高斯流的两个平方公式)，$\mu_e(u)\ge\mu_e(v)$。故
$$
     \partial_{u_e}\log\frac{Z_u(0)}{Z_v(0)}
          =\frac{\mu_e(u)-\mu_e(v)}{u_e}
                    +\frac{t f'(u_e)}2\mu_e(v)
          \ge-\frac{t |f'(u_e)|}2\sum_{n\in\mathbb Z} n^2 u_e^{n^2}.
$$
这里最后的上界如[时钟方差的删边比较](gaussian.md#改变先验后比较整张表)。

现在取局部有限的非负光滑紧支撑函数族，其和在 $(0,1)$ 上处处正。第 $j$ 项乘足够小的正常数，使它及前两阶导数的绝对值和在本支撑上不超过
$2^{-j}\min(1,m(u)/(2+2K(u)))$。取和得 $f$，则 (4) 可由先验增益吸收。密度比随每个 $u_e$ 不减，因而也随每个 $v_e$ 不减。参考律 $P_{J-\lambda}$ 有格条件，故得 (3)。

(3) 也直接给[高斯记录 (1)](gaussian.md#结论)的一阶矩上界，其中 $J-C\lambda$ 可换成 $J-\lambda$，精度函数按本页选取。这里的 $\lambda$ 为强度的绝对差值，未把适用的正精度函数定量为时钟的指定幂次。
