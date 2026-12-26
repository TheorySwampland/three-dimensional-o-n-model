# 同一虚场驻点与根比的低频能量

研究推导，待复核。沿用[整盒复振幅](quadrature.md)的有序紧区间 $J$、二次幂边长 $L$ 和各项记号。$\phi$ 为单球面分量的特征函数，$q_j,p_j$ 分别为其第 $j$ 个正零点和正驻点。$r_j,u_j$ 是周期盒函数 $F$ 的相应位置，$H_j=D\log |F(u_j)|$，$D=\partial_\beta$。写
$$
       \lambda_n=4\pi^2|n|^2,\qquad v_n=\frac t{\rho\lambda_n},
       \qquad
       C_a(t)=d\sum_{0\ne n\in\mathbb Z^3}
                 \frac1{\lambda_n^a}\frac{v_n^2}{1+v_n^2}
                   \qquad(a=0,1).
$$
两者都在 $t>0$ 严格正。取 $j=j(L)$，$\pi j/L\to t>0$。定义第二个速度
$$
                         I_j=L D\log(r_j/r_1).
$$
它使用首根和一枚较高根，消去了二者共同的磁化项。

## 全体最近邻与低格频的区别

令 $k_n=2\pi n/L$，
$$
      W_n=\frac1V\left|\sum_x e^{\mathrm i k_n\cdot x}s_x\right|^2,
      \qquad \omega(k)=2\sum_{a=1}^3(1-\cos k_a).
$$
$W_n$ 在本页始终是该频率的平方读数。用给定 $R$ 的低频部分，定义
$$
       U_R=-\frac12\sum_{0<|n|\le R}\omega(k_n)W_n .
$$
完整最近邻能量 $U$ 是 $3V$ 加遍历全部代表频率的同一和。以点表示在原图指数中添 $s U_R$ 后对 $s$ 在零处求导，记 $H_{j,R}=\partial_s\log|F(u_j)|$，$I_{j,R}=L\partial_s\log(r_j/r_1)$。这是在同一张未改动的环面上读真实能量导数中的一部分。扰动方向不要求铁磁，基点根和驻点简单，局部求导合法。

有
$$
 \boxed{\begin{array}{c|cc}
      &\displaystyle\lim_{L\to\infty}
      &\displaystyle\lim_{R\to\infty}\lim_{L\to\infty}
        \\ \hline
        \text{驻点} & H_j\longrightarrow C_0(t)D\rho/\rho
                    &H_{j,R}\longrightarrow C_0(t)m^2/\rho\\[2pt]
        \text{根比} & I_j\longrightarrow C_1(t)D\rho/\rho^2
                    &I_{j,R}\longrightarrow C_1(t)m^2/\rho^2
 \end{array}}                                                       \tag{1}
$$
收敛在 $J$ 一致。右列先令 $L$ 增长，再增大 $R$，故只留物理频率趋于零的模式。两种读数都把刚度导数 $D\rho$ 精确换成磁化平方 $m^2$。还可以取同一条充分慢的 $R=R(L)\to\infty$ 使两式成立。这里**没有**将右列可和的极限核直接用于剩余频率。

## 全部能量

把[前线性多个根 (2)](envelope.md#序号到边长尺度)用于 $j/L$ 在严格正的紧区间的情形。由[整盒复振幅 (1)](quadrature.md#结论)，该处的位置、振幅和归一化导数展开均可连同任意固定阶 $D$ 求导，并有 $O(L^{-\eta})$ 误差。具体地，写 $f_L(z)=F(z/(Vm))$，在 $cL\le z\le C L$，
$$
       \frac{z^d f_L^{(b)}(z)}{2c_N}=
           \operatorname{Re}\!\left[
               \mathrm i^b e^{\mathrm i(z-\pi d/2)}
                       A_\rho(\mathrm i z/L)\right]+O_b(L^{-\eta}). \tag{2}
$$
对 $D$ 保持 $z$ 不动。证明时把[单球面端点展开 (4)](envelope.md#逐根识别)截到足够高的固定阶，方法相同，只须在两端多减去若干项 $w^{d-1+a}e^{-w}$。在 $|X_L|\le L/2$ 逐项代入 $z(1+X_L/L)$，相位外的光滑因子对 $X_L/L$ 再高阶展开，各项由整盒复振幅带 $t$ 导数的版本控制，除首项外多付至少 $1/L$。两次展开的余项在逐构形求温度导数后仍可压至任意负幂。因每次测度微分付至多 $C V$，显式微分至多付固定幂，用任意高固定阶的端点展开及整盒矩即可。截去部分用后一矩界。因 (2) 对所有固定 $b$ 成立，位置的导数由隐函数定理逐阶给出，分母有[相位定位](envelope.md#逐根识别)中的一致下界。

于是
$$
 \begin{aligned}
       H_j&=D\log B_\rho(p_j/L)+O(L^{-\eta}),\\
       I_j&=-\frac{L}{q_j}D\psi_\rho(q_j/L)
                              +D\psi_\rho'(0)+O(L^{-\eta}).
 \end{aligned}
$$
$B_\rho,\psi_\rho$ 是[振幅与连续相位 (1)](envelope.md)，$\psi_\rho'$ 仅对其自变量求导。第二行的首根用[小序号展开 (6)](envelope.md#较小序号的逐温度展开)。将 (1) 的级数逐项求导，即得本页 (1) 左列。

## 每个保留模式的整盒复振幅

固定 $n\ne0$。对有界实 $t$ 有
$$
 \boxed{\quad
   \mu_0\!\left[\frac{W_n}{L^2}e^{\mathrm i t X_L}\right]
     \longrightarrow
           A_\rho(\mathrm i t)
               \frac{(N-1)m^2}{\rho\lambda_n+\mathrm i t}.
      \quad}                                                       \tag{3}
$$
有某个幂次误差，带任意固定阶 $D,\partial_t$ 仍成立。只需给出[格频积分](quadrature.md)引入一枚模式后变化的部分。

先在该文 (3) 的中介场 $h=L^{-2-\theta}$，选固定分量及相位的一根 $Y_a$，在旋转积分中以
$$
       c zY(g)+vY_a,\qquad |v|\le1
$$
替代 $c zY(g)$。Taylor 估计可对整个线性组合添一个共同参数，$v$ 在单位复圆盘，仍用该文 (4)。一阶项为零，二阶项变成 $\frac12\mu(czY(g)+vY_a)^2$。两腿击中高频标记时的未变温估计不变，固定的 $Y_a$ 已在低格频表中，系数的欧氏范数只多常数。高斯路径尾部在 (2) 的粗上界中只多一个固定因子，必要时先放大二次项常数再选旋转角。回转弧上的二阶项实部至多多付 $C(1+|g|)$，仍由弧上负二次项吸收。实径向路径的新实部至多为 $C(1+|g_a|)$，因为 $Y_a$ 与其余低频正交。因此在实高斯积分下仍有维数无关的可积因子。此时按 $v$ 求二阶导数即插入 $Y_a^2$。对应[该文 (7)](quadrature.md#旋转积分路径)右端的乘积还要乘
$$
                        \frac{\sigma_a}{1+2\mathrm i t w_a\sigma_a}.
$$
确实高斯主项只需在第 $a$ 个坐标积分，留下 $\exp(v^2\sigma_a/(2+4\mathrm i t w_a\sigma_a))$。其余误差仍可用 Cauchy 处理，或先求两次导数再在原积分路径上估计。高频 Taylor 余项的估计容许多乘 $Y_a^2$，由 (2) 的矩及 Hölder，或预先再提高固定截断阶数。

固定 $n$ 后，$W_n/L^2$ 正好是该频率的所有实正余弦和分量的 $Y_a^2$ 之和除以二。先合成此**旋转不变量**，再按该文[从低频到严格零场](quadrature.md#从低频到严格零场)的步骤转回零场、换成 $X_L$。因每根横轴的 $\sigma_a\to m^2/(\rho\lambda_n)$，纵轴的趋零，$w_a=1$，且 $Z$ 换成 $X_L$ 时相位中的 $t$ 换为 $t/(2m^2)$，得到 (3)。此处 $Z$ 是该文 (3) 的中心化整盒模长平方。

## 驻点和根的不同取法

写 $S=\sum_x s_x^1$。对固定 $n$，由 (3) 以及 (2) 的同一端点展开，
$$
 \begin{aligned}
   \frac{\mu_0(W_n e^{\mathrm i u_j S})}{L^2 F(u_j)}
           &\longrightarrow
                \frac{(N-1)m^2}{\rho\lambda_n}\frac1{1+v_n^2},\\
   \frac{\mu_0(W_n e^{\mathrm i r_j S})}{L r_j F'(r_j)}
           &\longrightarrow
                  -\frac{(N-1)m^2}{\rho^2\lambda_n^2}
                                           \frac1{1+v_n^2}.
 \end{aligned}                                                      \tag{4}
$$
驻点处 $e^{\mathrm i(z-\pi d/2)}A_\rho(\mathrm i z/L)$ 渐近为实数，故取 $(1+\mathrm i v_n)^{-1}$ 的实部。根处相同的因子渐近纯虚，分母的导数另乘 $\mathrm i$，于是取 $-v_n/(1+v_n^2)$，再用 $L/z\to1/t$。两种取法的主振幅均离零有正下界。对首根，第二式取 $t=0$ 仍成立。可用[同盒首根的非零格频留数](orbit.md)，也可在有界 $z$ 处直接用 (3) 的一次 $t$ 导数。具体地，$\operatorname{Cov}_0(W_n/L^2,X_L)\to-(N-1)m^2/(\rho^2\lambda_n^2)$。将 $\phi(z(1+X_L/L))$ 展到一次，在首根处减去 $\mu_0 W_n$ 乘原配分，便得到第二式的 $t=0$ 版本。

零场有 $\mu_0 W_n/L^2\to (N-1)m^2/(\rho\lambda_n)$。代入
$$
 \begin{aligned}
  H_{j,R}
      &=\frac12\sum_{0<|n|\le R}\omega(k_n)
          \left[\mu_0 W_n-\frac{\mu_0(W_n e^{\mathrm i u_j S})}{F(u_j)}\right],\\
  I_{j,R}
      &=\frac L2\sum_{0<|n|\le R}\omega(k_n)
       \left[\frac{\mu_0(W_n e^{\mathrm i r_j S})}{r_j F'(r_j)}
             -\frac{\mu_0(W_n e^{\mathrm i r_1 S})}{r_1 F'(r_1)}\right],
 \end{aligned}
$$
用 $L^2\omega(k_n)\to\lambda_n$，先送 $L$ 再送 $R$ 即得 (1) 右列。特别地，**每个固定非零格频都给两个严格正的贡献**。将低频求和后的值从实际全能量减去，所剩的两式分别为
$$
               C_0(t)\frac{D\rho-m^2}\rho,\qquad
               C_1(t)\frac{D\rho-m^2}{\rho^2}.                     \tag{5}
$$

## 排除重入还须怎样的下界

取任一固定 $t>0$ 即可。若能在每个正紧温区给 (5) 第一项以可积的下界，限定在其中的有序温度上，就排除了有限右端。因为低频项严格正，$C_0(t)>0$ 为常数，有限右端却要求 $D\log\rho$ 的积分趋于负无穷。现有结果没有控制 (5) 的符号。特别地，不能从逐频极限的绝对可和性推断 (5) 为零，也不能把有序紧区间上的误差直接积分到端点。
