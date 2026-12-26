# 库仑项与标量常模的精确变分

**研究推导，待复核。** 本页补上[固定格步极限](ultraviolet.md#条件高斯与共同常量)中唯一未定的常量。沿该页的任意聚点，已知树规范标量为 $Z=\phi+W$。以下令 $B=|W|^2$，$G_*=G(0)$，$t=e_f^2$，$V=n^3$。这里的 $W$ 是复常量，$V$ 是体积，带下标的 $V_e$ 是规范不变键读数。

## 正整数流表示

写 $y_x=\rho_x^2$，用复标量相位的归一积分。对每条键用
$$
         e^{r\cos v}=\sum_{j\in\mathbb Z} I_j(r)e^{ijv},
   \qquad
         I_j(r)=\sum_{k\ge0}
               \frac{(r/2)^{2k+|j|}}{k!(k+|j|)!}.
$$
按站点相位积分，整数键流 $J$ 散度为零。在规范场角积分中再要求它的三个绕数为零。用 $G_n$ 表示各键方向独立的周期标量 Laplace 逆，在零模取零。取一份正参考权重 $P_0$，归一化前为
$$
  \prod_x \left(e^{-(3+1/(2V)) y_x}\frac{dy_x}{2}\right)
       \prod_{e=(x,x')} I_{J_e}(\sqrt{y_x y_{x'}}),
       \qquad \operatorname{div}J=0,\quad \operatorname{wind}J=0 .   \tag{1}
$$
它是一个普通复梯度高斯加 $1/(2V)$ 站点二次势的零绕数部分。全绕数求和给通常有限高斯配分，故可归一。下面出现的空背景配分均取同样的站点测度。

实际模型的径向与傅里叶流联合权重 $P$，相对于 $P_0$ 的密度正比于
$$
\begin{aligned}
       &e^{-t A_n}\Theta_n(J),\\
       A_n&=H_n(J)+\sum_x(\kappa y_x^2+\mu_n y_x),\qquad
       H_n(J)=\tfrac12(J,G_n J),\\
       \mu_n&=\frac{d}{2t}-2\kappa\rho_f^2-\frac{1}{2tV}
                 \longrightarrow\mu,\qquad
             e^{-3tn/8}\le\Theta_n(J)\le1 .                         \tag{2}
\end{aligned}
$$

**规范积分。** 若流的绕数非零，沿某个方向改变一张横截面上所有穿面键的共同相位，规范权不变，整数流字符的积分为零。绕数为零的闭整数流可写作整数面链 $S$ 的边界，这是立方三环面的整数一同调。其相位为 $e^{i(S,F)}$，$F=db+2\pi m$。按整数周期 $k\in\mathbb Z^3$ 分组，$F$ 在各仿射空间
$$
                 F_k+\operatorname{im}d,\qquad
                 (F_k)_{x,ij}=2\pi k_{ij}/n^2
$$
上取同一倍数的 Lebesgue 测度，再乘 $e^{-\|F\|^2/(2t)}$。具体地，键 Haar 经 $d$ 的像是 $\operatorname{im}d$ 对其 $2\pi$ 整数格取商后的 Haar。给定一个像元的所有闭整数提升，在指定周期类中恰为该格的平移。每个周期类存在提升，例如每个分量可在固定两横坐标的柱上置单位整数。求和解开商空间即得所述测度，常数对 $k$ 一致。

高斯积分给 $e^{-t\|P_{\operatorname{im}d} S\|^2/2}$。逐个非零 Fourier 频率，$d^*S=J$，且 $d^*d$ 在横向键空间为 $\lambda(p) I$，故平方范数为 $(J,G_n J)$。余下周期和为一维因子之积，各因子形如
$$
       \frac{\sum_k e^{-2\pi^2 k^2/(tn)} e^{2\pi i k\alpha}}
            {\sum_k e^{-2\pi^2 k^2/(tn)}}
       =
       \frac{\sum_k e^{-tn(k-\alpha)^2/2}}
            {\sum_k e^{-tn k^2/2}} .
$$
等号由周期高斯的 Fourier 展开，取 $|\alpha|\le 1/2$。左边给上界一，右边用中心对称离散高斯的 Jensen 不等式给下界 $e^{-tn/8}$。这证明 (2)。所有角展开先在固定半径上绝对可和，去角后的绝对和按无背景跳跃的高斯上界和站点四次势可积。参考项另有正小质量，亦可这样求和。本页的整数键流只用于积分，与磁通流的定义不同。

## 参考态取指定模长

对每个 $\alpha\ge0$，构造概率律 $Q_{n,\alpha}$ 满足

$$
  D(Q_{n,\alpha}\Vert P_0)=O_\alpha(\log n),\qquad
 \begin{cases}
   V^{-1}\sum_x y_x\ \to 2G_*+\alpha,\\
   V^{-1}\sum_x y_x^2\ \to 8G_*^2+8G_*\alpha+\alpha^2 .
 \end{cases}                                                         \tag{3}
$$

两行均约束在确定宽度趋零的区间内。$D$ 为相对熵。此外会需要该律的局部角读数。

取普通无背景复梯度高斯加 $1/(2V)$ 站点二次势，记其概率律为 $\mathcal G_n$。两个分量独立，空间平均 $w$ 的两分量方差各为一，除去平均后的单分量协方差 $K_n$ 在非零频率为 $(\lambda(p)+1/V)^{-1}$，零频率为零。直接按三维频率壳求和，
$$
       K_n(0)\to G_*,\qquad
       V^{-1}\sum_x |K_n(x)|^2
          =V^{-2}\sum_{p\ne0}(\lambda(p)+1/V)^{-2}=O(n^{-2}).
$$
故 $V^{-1}\sum_x|K_n(x)|=O(n^{-1})$。给定有界的 $w$，用高斯配对，$V^{-1}\sum y$ 和 $V^{-1}\sum y^2$ 的条件方差均为 $O(n^{-1})$。因为每项中心化协方差至少有一条跨点的 $K_n$，其余因子一致有界。条件均值就是 (3) 右边将 $G_*,\alpha$ 换为 $K_n(0),|w|^2$。

取径向事件 $\mathcal E$，限制 (3) 两行在目标值的
$C_\alpha(n^{-1/8}+|K_n(0)-G_*|)$ 以内，另要求 $V^{-1}\sum y^4\le C_\alpha$。常数取充分大。在 $|w|^2\in[\alpha,\alpha+n^{-1/8}]$ 上，条件概率由上述方差界及八阶矩的 Markov 不等式至少为 $1/2$。因此 $\mathcal G_n(\mathcal E)\ge c_\alpha n^{-1/8}$。

令 $Q_{n,\alpha}=P_0(\,\cdot\mid\mathcal E)$。零绕数限制等价于对 $\theta\in[-\pi,\pi]^3$ 用归一 Lebesgue 积分并取平坦键角 $\theta_i/n$。这是因为整数流在各方向总和是对应绕数的 $n$ 倍。对 $\mathcal E$ 的积分同时限制 $|\theta|_\infty\le n^{-3}$，作用量相对无背景变化至多 $C_\alpha V n^{-4}$，用 $\sum_e \rho_x\rho_{x'}\le3\sum_x y_x$ 即得。故带 $\mathcal E$ 的零绕数配分除以普通高斯配分至少为 $c'_\alpha n^{-9-1/8}$。全部零绕数配分至多为普通高斯配分，由 (1) 的非负性。这证明 (3) 的熵界。

## 参考态的条件分布

为计算流的二次量，令 $\mathcal Q_{n,\alpha}$ 为上节带 $\mathcal E$ 及平坦角 $\theta_i/n$ 的复标量与 $\theta$ 的正联合律。它的径向边际就是 $Q_{n,\alpha}$ 的径向边际。相对于 $\mathcal G_n$ 与独立均匀 $\theta$ 的乘积律，其相对熵为 $o(V)$。配分的对数比至多 $O_\alpha(\log n)$，角变化的作用差在 $\mathcal E$ 上至多 $C_\alpha V/n$。

由平移不变性和 $\mathcal E$ 的八阶矩条件，每个站点八阶矩一致有界。任一局部聚点满足普通无质量梯度高斯的局部条件分布。证明如下。固定一个盒 $D$ 和有限个盒外测试点。在环面放置 $c_D V$ 量级个 $D$ 的平移副本，彼此至少隔开一层，并使每个盒相应的盒外测试点都留在所有副本之外。给定 $\theta$ 及全部副本外的标量，参考乘积律的内部条件分布按盒独立。由相对熵链式法则及对乘积参照的次可加性方向，
$$
  \sum_{D'}\mathbb E_{\mathcal Q}
   D\left(\mathcal Q(z_{D'}\mid\text{外部},\theta)
        \,\Vert\,\mathcal G_n(z_{D'}\mid\text{外部})\right)=o(V).
$$
这里左边至多为全相对熵，因为先取边际的各项之和比联合条件相对熵少一项非负的互信息。选其中一项趋零的副本，Pinsker 不等式可把该盒的条件律换成高斯核，代价趋零。测试外点随该盒一并平移，再用两律的周期平移不变性回到原盒。高斯条件核只读相邻层，在紧集上趋于零质量高斯核。传给所有上述局部测试即得断言。

由[调和尾域论证](ultraviolet.md#条件高斯与共同常量)，聚点为 $\phi+W_\alpha$。平移及一致八阶矩使 (3) 的两行分别给
$$
        \mathbb E|W_\alpha|^2=\alpha,\qquad
        \mathbb E|W_\alpha|^4=\alpha^2 .
$$
因此 $|W_\alpha|^2=\alpha$ 几乎必然，角由对称性均匀。所有局部四阶矩均收敛，平坦角在这些读数上趋于零。用这个带壳限制的参考态可以任意指定 $\alpha$，没有给原模型加入外源。

## 库仑能的局部极限

在实际模型及上述参考态中，分别在相应键角上加任意实源 $a_e$。先作角展开再对源求导，或直接在跳跃项内求导，给同一公式

$$
    \Gamma_{ee'}=\mathbb E J_e J_{e'}
          =\mathbf1_{e=e'}\,\mathbb E\operatorname{Re} V_e
                 -\mathbb E\big(\operatorname{Im}V_e
                                 \operatorname{Im}V_{e'}\big).        \tag{4}
$$

左边用正流律 $P$ 或 $Q_{n,\alpha}$，右边用对应的正场律。参考态的 $V_e$ 包含平坦角。径向约束与求导无关。式 (4) 以未中心化的二阶矩书写。由两侧正性、均匀矩和实对称性，$0\le\Gamma\le C I$。这步同时使用了闭 Maxwell 积分后的流权非负和原场权非负。

平移不变性给
$$
       \frac{\mathbb E H_n}{V}
             =\frac1{2V}\sum_{p\ne0}
                    \frac{\operatorname{tr}\widehat\Gamma(p)}{\lambda(p)} .
$$
小球 $|p|\le\delta$ 的贡献至多 $C\delta$，由同一三维频率壳估计。离零处的连续截断可用三角多项式逼近，只需 (4) 给出的局部矩收敛。因此在两个模型的局部极限中，库仑能密度由极限 $\Gamma$ 的同一 Fourier 积分给出。此处无需无限体积整数流本身的高阶紧性。

对 $Z=\phi+W$，相对于 $W=0$ 时，$\mathbb E\operatorname{Re}V_e$ 增加 $\mathbb E B$。把共同常量旋转到实轴，$\operatorname{Im} V_{(x,y)}$ 只比无常量时多 $\sqrt B(\phi_2(y)-\phi_2(x))$，交叉项为高斯奇矩。因此 $\Gamma$ 的改变量是
$$
           (\mathbb E B)(I-\nabla G\nabla^*) .
$$
零点之外括号内为秩二正交投影。对参考态同式将 $\mathbb E B$ 换为 $\alpha$。故

$$
       \lim\frac{\mathbb E_P H_n-\mathbb E_{Q_{n,\alpha}}H_n}{V}
                         =G_*(\mathbb E B-\alpha).                  \tag{5}
$$

## 最小化

由 (2) 的归一指数倾斜和相对熵非负，

$$
       \frac{\mathbb E_P A_n}{V}
       \le \frac{\mathbb E_{Q_{n,\alpha}} A_n}{V}
            +\frac{D(Q_{n,\alpha}\Vert P_0)}{tV}
            +\frac{3}{8n^2}.
$$
可直接把 $D(Q_{n,\alpha}\Vert P)$ 和 $D(P\Vert P_0)$ 展开相加。有限体积内相关能量均可积，由 (4) 和径向矩界可见。误差由 $tV/\log n\to\infty$ 趋零。用 (5) 及
$$
    \mathbb E |Z_0|^2=2G_*+\mathbb E B,\qquad
    \mathbb E |Z_0|^4=8G_*^2+8G_*\mathbb E B+\mathbb E B^2
$$
得到对每个 $\alpha\ge0$，

$$
   \mathbb E\,f(B)\le f(\alpha),\qquad
   f(s)=\kappa s^2+\big(\mu+(8\kappa+1)G_*\big)s .
$$

因 $\kappa>0$，$f$ 在非负半线上有唯一极小点。取该点为 $\alpha$，则 $B$ 几乎必然等于它。这就是[固定格步公式 (1)](ultraviolet.md#结论)。其中 $8\kappa G_*$ 来自两个实标量分量的四阶矩，另一个 $G_*$ 来自两个横向方向的库仑能。阈值给出反项首项与局部常模的关系，尚未单凭它确定共同反项的首项。
