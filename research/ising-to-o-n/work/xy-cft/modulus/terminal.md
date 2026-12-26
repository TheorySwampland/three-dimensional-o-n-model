# 终端热算子在加权一次嵌入上的压缩

**研究推导，待复核。** 在三维零场自由 XY 于 $\beta_\chi$ 取 [W](../normalization.md)。取[外楔交的半径](../atlas/causal.md)，$H=\mathsf M^2/4$，$Q=R^2$，在一次半径上相应为 $H_1,Q_1=r^2$。$d=\Delta-1/2$，$J$ 表示一次嵌入，$\mathfrak u$ 为解析向量，$\ell(T)=1-\|\mathfrak u(iT)\|^2$。一次高斯 $g(r)=c_d e^{-r^2}$ 按 $r^{2d-1}dr$ 归一，$v=Jg$，$\delta=Q_1[g]-Q[v]$。记 $\eta,\rho$ 为[外整锥的贴边联合律](../atlas/spectrum.md)，$\sigma$ 为标准化形状。本文先给出[磁高斯的大半径极限](../weakform/coefficient.md#大半径端的归一极限)的向量近似，再读终端热算子。

## 加权嵌入和有限参数的亏损

对 $x\ge0$ 置
$$
             B_x=e^{xQ}J e^{-xQ_1},\qquad
             G(x)=1-\|B_xg\|^2 .
$$
这是收缩，因同阈值谱序给出递增函数的二次型比较，可先截断 $e^{2xQ}$ 再取极限。设 $\theta=x/(1+x)$。则
$$
 \boxed{\begin{aligned}
        \|B_xg\|^2&=(1-\theta)^d\|e^{\theta Q}v\|^2,\\
        G(x)&\asymp_d\frac{x}{1+x}\,\ell(1+x),\\
        G(x)&=2\delta x+O_d(\delta x^2)\qquad(0\le x\le1/2).
 \end{aligned}}                                                      \tag{1}
$$
第一式由伸缩。对 $n\ge1$ 置
$$
          d_n=1-\|R^n v\|^2/\|R_1^n g\|^2 .
$$
按[高斯矩的角频率计算](../weakform/coefficient.md#大半径端的归一极限)，$d_n$ 是 $1-\|\mathfrak u(t+in)\|^2$ 的一个概率平均，$t$ 二阶矩为 $n+d$，且
$$
             G(x)=(1-\theta)^d\sum_{n\ge1}
                                    \frac{(d)_n}{n!}\theta^n d_n .
$$
Schwarz–Pick 在 $t+in,in$ 两点给
$$
      \frac{c}{1+t^2/n^2}\ell(n)
       \le 1-\|\mathfrak u(t+in)\|^2
       \le C(1+t^2/n^2)\ell(n) .
$$
故 $d_n\asymp\ell(n)$，并有 $d_1=2\delta/d$。由[全部高度的单向比较](monotone.md#结论)及竖直 Schwarz–Pick，对 $L=1+x$，
$$
              d_n\le C_d(1+n/L)\ell(L).
$$
给上述级数补上 $n=0$ 的概率权，均值为 $dx$，非零概率为 $1-L^{-d}\le C_d x/L$。得到 (1) 第二行的上界。$x\le1$ 时下界只用第一项，且 $d_n\le C_d n\delta$ 给最后一行。$x\ge1$ 时，级数中 $L\le n\le2L$ 的概率至少为 $c_d>0$，由 $(d)_n/n!\asymp_d n^{d-1}$ 和 $\theta=1-1/L$ 即得。这一段 $\ell(n)\ge c\ell(L)$，证明余下下界。这里 $dx$ 指 $d$ 与 $x$ 的乘积。

## 在正半径上的向量近似

把 $B_x$ 输出的正半径部分按 $r^{2d-1}dr$ 读取，即由[对数半径的重数表示](../atlas/causal.md#有方向的嵌入)乘回 $r^{-d}$。在零半径上将下式的近似向量补为零。则
$$
 \boxed{\quad
      \big\|B_x g-
           g(r)\,\mathfrak u\big(i[1+2(1+x)r^2]\big)\big\|
                \le C_d \sqrt{\ell(1+x)}\,(1+x)^{-d/2}
                                         \qquad(x\ge0).
        \quad}                                                       \tag{2}
$$

令 $T=2(1+x)r^2$。先看 $T\ge1$。在 $\log r$ 处，$B_xg$ 除以 $g(r)$ 即取解析乘子作用于下述输入后在原点的值，
$$
            h_T(s)=\exp\left(ds-\tfrac T2(e^{2s}-1)\right)
                                          \qquad(s\ge0).
$$
只给出右半轴，因为因果嵌入使左侧改变不影响右侧。取偶延拓，则 $h_T$ 在整线 $H^1$ 中，乘子输出也连续，可从右侧取零点的值。原始整线高斯在平移、除常数后同样为 $H^1$，故该处可精确替换。对 $e^{-T|s|}$ 的相应输出在零点为 $\mathfrak u(iT)$，由 Poisson 公式即得。

将 $s$ 换成 $z/T$，有
$$
       \|h_T(\cdot/T)-e^{-|\cdot|}\|_{H^1(\mathbb R)}
                                  \le C_d/T .
$$
确实在 $z\ge0$，$h_T(z/T)\le e^{-(1-d)z}$。在 $0\le z\le T$，指数差至多 $C_d(z+z^2)/T$，导数的系数差至多 $C_d(1+z)/T$。在 $z>T$，用 $e^{2z/T}\exp[-T(e^{2z/T}-1)/2]$ 的指数小尾即可，具体可把指数中的一半吸收 $e^{2z/T}$，其余连同 $e^{dz/T}$ 至多为 $C_de^{-(1/2-d)z}$。两函数在零点相等，故取其乘子输出之差在零点的值时可从乘子中减去 $\mathfrak u(iT)$。按[Poisson 方差](../atlas/causal.md#质量差与零半径)的高度 $T$ 版本，
$$
     \int_{\mathbb R}
       \|\mathfrak u(Ts)-\mathfrak u(iT)\|^2\frac{ds}{\pi(1+s^2)}
                                       \le\ell(T) .
$$
Fourier 反演加 Cauchy 给归一输出的误差至多 $C_d\sqrt{\ell(T)}/T$。另由同一方差和两个 Poisson 核的比，
$$
   \|\mathfrak u(i(T+1))-\mathfrak u(iT)\|
                       \le C\sqrt{\ell(T)}/T\qquad(T\ge1) .
$$
现在 $\ell(T)\le C_d(1+r^2)\ell(1+x)$，用[单向比较](monotone.md)及竖直 Schwarz–Pick。将平方误差对 $|g|^2r^{2d-1}dr$ 积分，以 $T$ 换元，得到 $C_d(1+x)^{-d}\ell(1+x)$，因为 $\int_1^\infty T^{d-3}(1+T)dT<\infty$。

若 $T<1$，先比较常向量 $\mathfrak u(i)$。写 $J_0 f=\mathfrak u(i) f$，零半径补为零。由同一方差及[零半径的实边表示](../atlas/causal.md#有方向的嵌入)，$\|(J-J_0)g\|\le C_d\sqrt{\ell(1)}$，因为 $g$ 的对数半径 Fourier 模平方由 $C_d/(1+t^2)$ 控制。用伸缩，
$$
         \|(J-J_0)e^{-xQ_1}g\|
                  \le C_d(1+x)^{-d/2}\sqrt{\ell(1)} .
$$
在该小半径区域及零端，$e^{xQ}$ 至多为 $e^{1/2}$，而 $e^{xQ}J_0e^{-xQ_1}g=J_0g$。另外 $0<T<1$ 时 $\|\mathfrak u(i(T+1))-\mathfrak u(i)\|\le C\sqrt{\ell(1)}$，该区域的高斯平方质量为 $O_d((1+x)^{-d})$。合用 $\ell(1)\le C_d\ell(1+x)$ 完成 (2)。

## 两个倍率和一份形状读数

对任意一次向量 $f,h$，$c,c'>0$，连续形状函数 $F$，有
$$
 \boxed{\quad
     \lim_{x\to\infty}\langle B_{cx}f,F(\sigma)B_{c'x}h\rangle
          =\langle f,h\rangle
               \int F(\sigma)e^{i\lambda\log(c'/c)}d\rho(\sigma,\lambda).
       \quad}                                                       \tag{3}
$$
对 $g$ 的所有伸缩，由 (2) 可把 $B_{cx}g$ 换成 $g(r)\mathfrak u(2icxr^2)$，误差趋零。确实伸缩只给 $1+2(1+cx)r^2$ 中与 $x$ 无关的项改变，在每个 $r>0$ 上换成 $2cxr^2$ 的误差由解析向量的 Cauchy 导数界趋零，且可支配收敛。高斯伸缩族稠密，由收缩性可对所有 $f$ 作同一替换。再在每个 $r>0$ 应用[联合极限 (3)](../atlas/spectrum.md#结论)，用 $|f(r)h(r)|$ 支配即得。特别 $B_x^*B_x$ 弱趋 $\rho(1)1$。一般没有得到 $B_x$ 本身强收敛。

## 终端热算子

在[外楔交的正向热步](../weakform/outward.md#端点与实时间积分)中，取 $b>0$，
$$
    F_b(s)=e^{Q/(be^s)}e^{-b(e^s-1)H}e^{-Q/b},\qquad
    Y_\infty(b)=\lim_{s\to\infty}F_b(s)^*F_b(s) .
$$
极限按强算子读，由乘法律和收缩性，正算子单调递减。记 $S_s^1$ 为一次伸缩，$\tau_s=1-e^{-s}$。则
$$
 \boxed{\begin{aligned}
       F_b(s) B_{1/b}&=B_{e^{-s}/b} S_s^1 e^{-b\tau_s H_1},\\
       B_{1/b}^*Y_\infty(b)B_{1/b}&=\rho(1)e^{-2bH_1}.
 \end{aligned}}                                                      \tag{4}
$$
第一行用一次恒等式
$$
      e^{-b(e^s-1)H_1} e^{-Q_1/b}
          =e^{-Q_1/(be^s)} S_s^1 e^{-b\tau_s H_1},
$$
它在高斯族上直接配方，所有算子有界，故由稠密性成立。经 $J$ 后左乘增长权，定义域由 $B_x$ 的收缩性给出。由 $B_{e^{-s}/b} S_s^1=S_s B_{e^s/b}$ 及 (3)，第二行即得。还可在第一行所得输出内积的两槽之间放入 $F(\sigma)$，右侧极限的 $\rho(1)$ 相应换成 $\int Fd\rho$。两份 $B$ 的参数都随 $s$ 增长后才能应用 (3)，不能把外面的 $B_{e^{-s}/b}$ 直接当成 $J$ 作用于变化中的输入。

## 物理模共轭的同一系数

在[整锥的终端表示](../weakform/terminal.md#单一终端)中，以 $s_0$ 表外整锥的标准投影，$j$ 为在标准部分的模共轭，余部补零，$j_1$ 为一次整过去锥的模共轭，$B_\infty=K_\infty+D$ 为[整锥模偏移](../weakform/offset.md)。则在全物理一次空间上，
$$
             j\iota=e^{-\pi B_\infty}s_0\iota\, j_1,\qquad
             \iota^*j\iota=\rho(1)j_1 .                            \tag{5}
$$
确实 $e^{-\pi B_\infty}s_0\iota$ 是有界线性算子，其平方范数在每个一次单位向量上均为
$\int e^{-2\pi\lambda}d\eta=\eta(1)$，由[联合谱压缩及详细平衡](../atlas/spectrum.md#两个切面的归一)。对一次过去锥内实向量 $w$，$s_0\iota w$ 在标准部分的实空间中，故
$$
    j\iota w=e^{-\pi K_\infty}s_0\iota w
             =e^{-\pi B_\infty}s_0\iota e^{\pi D_1}w
             =e^{-\pi B_\infty}s_0\iota j_1 w ,
$$
其中 $D_1$ 是一次伸缩生成元，两个指数按联合谱读。两边反线性且有界，实空间的复张成稠密，得第一式。再压缩，由 $\int e^{-\pi\lambda}d\eta=\rho(1)$ 得第二式。这项计算没有假定模共轭保持一次空间。
