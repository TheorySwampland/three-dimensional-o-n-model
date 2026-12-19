# 正场指数长度的温度变化只由最低质量的原子控制

在三维最近邻 XY 上固定齐次纵场 $h>0$，改变逆温度 $a$。全格读数均取自由盒极限。置
$$
 K_a(x)=\langle\sin\theta_0\sin\theta_x\rangle_{a,h},\qquad
 \chi_a=M_a(h)/h=\sum_xK_a(x),\qquad
 \xi_a^2=\frac{1}{2\chi_a}\sum_x x_1^2 K_a(x).
$$
按[平面谱表示](../lee/goldstone.md)记
$$
 \frac1{\chi_a}\sum_{x_1=j}K_a(x)
 =\int\frac{1-e^{-E}}{1+e^{-E}}e^{-E|j|}\,d\pi_a(E).
$$
$\pi_a$ 是概率，$E=\infty$ 允许零步质量。写 $m_a$ 为谱的本性下确界，也是[横向质量](length.md)。令
$$
 L_a=\frac1{2(\cosh m_a-1)},\qquad
 P_a=\pi_a(\{m_a\}),\qquad
 \rho_a=h^2\chi_a\xi_a^2 .
$$
$L_a$ 是离散色散给出的指数长度平方，$P_a$ 是其谱原子占磁化率的比例，允许为零。

## 有限区间估计

对任意 $0<b<c<\infty$ 有
$$
 \boxed{\begin{aligned}
 L_c-L_b&\le\int_b^c (6L_a+1)\chi_a P_a\,da,\\
 \log(L_c/L_b)&\le\int_b^c (6+1/L_a)\chi_a P_a\,da .
 \end{aligned}}                                                       \tag{1}
$$
不要求 $m_a$ 关于逆温度单调。如果 $L_c>L_b$，则沿该温度区间有正测度的一组 $a$ 使横向轴谱底有原子。特别地，$a$ 在固定正紧区间内、$0<h\le1$ 时，
$$
 \boxed{\quad
 L_c-L_b\le C\int_b^c \chi_a\xi_a^2\,da
        \le C(c-b)\chi_c\xi_c^2 .
 \quad}                                                               \tag{2}
$$
因为 $L_a P_a\le\xi_a^2$，$1/L_a$ 一致有界，而 $h^2\chi_a\xi_a^2=\rho_a$ 由[相位曲率单调性](../lee/phase/rayleigh.md)随 $a$ 不减。后一结论在有限盒取每个场点为一个标签，给它速度 $x_1$，曲率除以体积后取极限即可。$1/L_a$ 的界可由直线轴路读得。每次削弱的配分比至少 $e^{-6c-1}$，直路各走一步到一个新点，故 $K_a(j e_1)\ge c_1 c_2^j$，其中 $c_1,c_2>0$ 只依赖所给紧区间。

这给出[正场二阶矩的温度估计](thermal.md)以外的一个尺度。若 $L_c/\xi_c^2$ 很大，要使指数长度平方缩短一半，逆温度降幅必须至少为 $c_0 L_c/(\chi_c\xi_c^2)$，超过 $1/\chi_c$ 的倍数也很大。式 (1) 还能保留实际的谱权，在谱下缘只有连续谱的区间，它禁止指数长度增加。

## 取高阶矩前先取全格

用变量 $u=2(\cosh z-1)$ 定义 $w_n(j)$ 为 $\cosh(jz)$ 的 $u^n$ 系数。它们是非负的，$w_0=1$，对 $n\ge1$ 有
$$
 w_n(j)=\frac{|j|}{2n}\binom{|j|+n-1}{2n-1},
$$
不足阶取零。这由 $2\cosh(z)\cosh(jz)=\cosh((j+1)z)+\cosh((j-1)z)$ 递推。写
$$
 B_n(a)=\sum_x K_a(x) w_n(x_1)
   =\chi_a\int \ell(E)^n\,d\pi_a(E),\qquad
 \ell(E)=\frac{1}{2(\cosh E-1)} .
$$
第二式由双边几何和的母函数 $1/(1-u\ell(E))$ 给出。特别 $B_0=\chi_a$，$B_1=\chi_a\xi_a^2$，$\lim_{n\to\infty} B_n^{1/n}=L_a$。各式中 $\ell(\infty)=0$。

先在有限自由立方盒 $\Lambda$ 上改用
$$
 B_n^\Lambda(a)=\frac1{|\Lambda|}\sum_{x,y\in\Lambda}
               K_a^\Lambda(x,y)w_n(y_1-x_1).
$$
固定 $n\ge1$，盒边足够长时此数严格正。[双端导数界 (1)](derivative.md)给
$$
 \partial_a B_n^\Lambda(a)
 \le D_n^\Lambda(a):=\frac1{|\Lambda|}\sum_{x,y\in\Lambda}
   \sum_{i\sim j}^{\rm 有向}
  K_a^\Lambda(x,i) K_a^\Lambda(j,y) w_n(y_1-x_1).
$$
这里保留了标记边两侧的**实际正场核**。按[吸收过程](absorption.md)，对各固定 $h>0$，$a\in[b,c]$ 时在所有自由盒上一致有指数尾，因为磁化至多一。每个固定有限点组远离边界时，核是两个余弦期望的差，其极限可分别用增边夹逼。于是先固定相对位移、再用指数尾，体积平均给
$$
 B_n^\Lambda\longrightarrow B_n,\qquad
 D_n^\Lambda\longrightarrow
 D_n=6\sum_{i+j=n}B_i B_j+\sum_{i+j=n-1}B_i B_j.                    \tag{3}
$$
确实，全格两核卷积的双向指数母函数为两核母函数的乘积，再乘标记步的 $4+2\cosh z=6+u$。取 $u^n$ 系数即得右式。对固定 $n$，分母 $B_n^\Lambda$ 在整个区间上一致离零，取足够大盒中正比例起点并保留 $n$ 步直路即可。故分别先对 $(B_n^\Lambda)^{1/n}$ 与 $n^{-1}\log B_n^\Lambda$ 在 $[b,c]$ 积分，再按 (3) 取极限，得到
$$
 B_n(c)^{1/n}-B_n(b)^{1/n}
  \le\int_b^c B_n^{1/n}\frac{D_n}{nB_n}\,da,\qquad
 \frac1n\log\frac{B_n(c)}{B_n(b)}
  \le\int_b^c \frac{D_n}{nB_n}\,da .                              \tag{4}
$$
无需在收敛圆周上微分全格母函数。

## 两核卷积提取谱原子

固定 $a$，$B_n$ 是非负测度的矩，故对数凸，$B_{n-1}/B_n\downarrow1/L_a$。有
$$
 \lim_{n\to\infty}\frac1{nB_n}\sum_{j=0}^n B_jB_{n-j}
    =\chi_a P_a .                                                     \tag{5}
$$
一方面 $B_j/L_a^j\downarrow\chi_a P_a$，且 $B_{n-j}/B_n\ge L_a^{-j}$，逐项给出相应下界。另一方面，对固定 $d$ 及 $d\le j\le n-d$，对数凸给 $B_j B_{n-j}\le B_d B_{n-d}$，其除以 $B_n$ 后极限是 $B_d/L_a^d$。余下至多 $2d$ 项各除以 $B_n$ 后至多 $B_0$。先让 $n$ 趋于无穷，后让 $d$ 趋于无穷，证得 (5)，其中包括 $P_a=0$。

对 (3) 的第二个卷积用 $n-1$ 取代 $n$，再乘 $B_{n-1}/B_n$，得
$$
 \frac{D_n}{nB_n}\longrightarrow (6+1/L_a)\chi_a P_a .
$$
固定 $h$ 时，$B_0\le1/h$，$B_1$ 由一步直路有下界，故 $B_{n-1}/B_n\le B_0/B_1$ 一致有界。用 $B_jB_{n-j}\le B_0B_n$ 可支配两个卷积，$B_n^{1/n}$ 也由固定场的指数尾一致控制。可测性来自有限图极限及 (5)。在 (4) 取极限即得 (1)。

## 临界纪录的推论

现在令 $c=\beta_\chi$，$T=\mathcal T_R=\max_{j\le R}\mathcal T_j$ 取题设自由侧壁及全固定端柱的充分大纪录。若
$$
 R\rho_c(h)\le c_* T
$$
且 $0<h\le1$，取模型常数 $c_*>0$ 充分小，则 $m_c(h)\le C/R$。这是因为[纪录归约](../lee/spectrum.md)给 $g_c(C_1/R)\ge c_1 T/R^3$，而[正场屏蔽](length.md)在 $m_c\ge 2C_1/R$ 时给 $g_c(C_1/R)\le C_2\rho_c/R^2$。于是 $L_c\ge c_2 R^2$。对任意 $b\in[c/2,c]$，若 $L_b<c_2R^2/2$，必要条件为
$$
 \boxed{\quad
 \int_b^c (6L_a+1)\chi_a P_a\,da\ge c_2 R^2/2 .
 \quad}                                                               \tag{6}
$$
因而存在一致的 $c_3>0$ 使
$$
 0\le c-b\le \min\{c/2,\ c_3R^2/(\chi_c\xi_c^2)\}
 \quad\Longrightarrow\quad
 m_{\rm ax}(b)\le m_b(h)\le C/R .                                    \tag{7}
$$
首个不等式来自 $2K_b\le G_{b,0}$，$m_{\rm ax}$ 为零场全格轴向质量。若 $Q_c=hM_c\xi_c^3$ 一致有界，取 $hM_c=(a_0 T/R)^3$ 且 $a_0$ 充分小，则 $R\rho_c\le c_*T$，$\xi_c\le C R/T$。因此 (7) 允许的正场温度宽度至少为 $c_4T^2/\chi_c$，仍与 $c/2$ 取小。这里 $h\to0$ 用到[临界纪录的次线性](proof.md)。式 (6) 比只追踪零场能隙多保留了不同逆温度下真实正场谱原子的必要贡献，未获得对它的反向小量估计。

(1)–(2) 本身也适用于有序温度。临界性只在纪录的格点归约和最后的应用中使用。以上始终先固定正场及有限阶，送自由盒穷竭，再送阶数趋于无穷，最后才允许按临界尺度选场。
