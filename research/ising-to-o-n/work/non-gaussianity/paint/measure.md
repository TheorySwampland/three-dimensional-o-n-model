# 两条布朗桥交集上的随机测度

**研究推导，待复核。** 给两条独立三维布朗路径，在它们的交集上放一份正测度。若每个小球的二阶矩满足正确的幂上界，则即使允许另有随机性，这份测度本身也几乎必然对交点局部时间绝对连续。这里只需二阶幂为四，少任意正幂都不能照用下述论证。

## 设定

用[牛顿平台](../saturation/zero.md#牛顿平台)的 $\alpha>0$ 和 $G(x)=1/|x|$，距离为欧氏距离。设 $B$ 的生成元为 $\Delta/(4\pi\alpha)$。对非负非零光滑紧支窗 $g,h$ 取下列测度并除以总质量 $Z=\int g G h$，
$$
     \frac1\alpha\int g(y)\,dy\int_0^\infty
                \mathbb E_y[h(B_t)\,\cdot\,]\,dt .
$$
$Gh$ 表卷积。观察 $B$ 到 $t$ 为止，$L$ 是实际占用时间，$X=\operatorname{supp}L$ 是路径的像。第二份独立桥记撇号，窗可以不同。$J$ 是两份占用测度的交点局部时间。所有结论在固定紧区上使用。

若另一随机局部有限正测度 $M$ 几乎必然支于 $X\cap X'$，且对某个 $p>1$ 有
$$
             \mathbb E M(B(x,a))^p\le C a^{p+2},
                           \qquad 0<a<1,                              \tag{1}
$$
其中球心在任意给定紧区，常数可随紧区，则
$$
 \boxed{\quad
        M(dx)=H(\omega,x)J(dx)\quad\text{几乎必然},\qquad
        \mathbb E\int_K H^p\,dJ<\infty
                \quad\text{对每个紧集 }K .
       \quad}                                                         \tag{2}
$$
允许 $M$ 用整个概率空间 $\Omega$ 上的其它随机量。若 (1) 对一组 $p$ 成立，(2) 中用同一份 $H\ge0$。此式不保证 $H$ 是轨迹的函数或为常数。

## 交点局部时间

由热核积分 $\int_0^\infty p_s(y,x)\,ds=\alpha G(y-x)$ 及 Markov 性，$L$ 的一、二阶矩密度为
$$
       \ell(x)=\frac{\alpha}{Z}(Gg)(x)(Gh)(x),\qquad
       k(x,y)=\frac{\alpha^2}{Z} G(x-y)
           \big[(Gg)(x)(Gh)(y)+(Gg)(y)(Gh)(x)\big].
$$
二阶密度在有界盒上平方可积。取二进盒上的平均 $P_b$，则
$$
                       (P_b L)(x)(P_b L')(x)\,dx
$$
对任意连续紧支测试在二阶范数中有极限 $J$。确实对两种盒径 $b,c$ 作交叉矩，各桥给出 $(P_b\otimes P_c) k$，二者分别在位置二阶范数趋于相应密度，故得到 Cauchy 性。取可数稠密测试及盒质量的共同几乎处处子列即得正测度，和[交点局部时间](../symmetric/palm.md#两份图的同点相遇)一致。特别 $\mathbb E J(dx)=\ell(x)\ell'(x)\,dx$。

记 $v\ge0$ 光滑紧支，$G_v$ 是由
$$
     \alpha G_v(y,x)\,dx =
             \int_0^\infty\mathbb E_y
             [e^{-\int_0^t v(B_s)\,ds}\mathbf1_{\{B_t\in dx\}}]\,dt
$$
给出的对称核。把指数与一之差在时长上积分并用 Markov 性，有 $G_v=G-\alpha G v G_v$，对称性由热核分段倒读。$0\le G_v\le G$，且 $G-G_v$ 一致有界，由紧支上 $|x-y|^{-1}$ 的局部平方可积性及 Cauchy 即得。用卷积式可取离开对角连续的版本。带 $e^{-L(v)}$ 的一阶密度为 $\ell_v=\alpha(G_v g)(G_v h)/Z$，故
$$
         \mathbb E[e^{-L(v)-L'(w)}J(dx)]=\ell_v(x)\ell'_w(x)\,dx .    \tag{3}
$$

## 两条路径同时命中小球

记 $D_a(x)=\mathbf1_{\{\operatorname{dist}(x,X)\le a\}}$ 及
$$
                U_a(dx)=\alpha^2 a^{-2}D_a(x) D'_a(x)\,dx.
$$
对每个连续紧支 $\phi$ 有
$$
                        U_a(\phi)\rightharpoonup J(\phi)
                            \quad\text{于 }L^2(\Omega).              \tag{4}
$$
先证有界性。由 $a/|y-x|$ 的球外调和性，从 $y$ 命中闭球的概率至多 $\min(1,a/|y-x|)$，可在外层大球停止再放大。命中后积分至真实终点，所余终端权至多 $\|Gh\|_\infty$。由起窗积分及按首次命中两球的次序用强 Markov 得
$$
  \mathbb E D_a(x)\lesssim a,\qquad
  \mathbb E D_a(x)D_a(y)\lesssim a\,\min(1,a/|x-y|).
$$
第二式在球心距离小于 $4a$ 时直接用第一式。对两条桥相乘可得 $U_a(\phi)$ 的二阶范数有界。

令 $\tau$ 为自由布朗运动首次进入闭球的时刻，$A_\tau=\int_0^\tau v(B_s)ds$。从球外 $y$ 出发，
$$
   G_v(y,x)=\mathbb E_y[e^{-A_\tau}G_v(B_\tau,x);\tau<\infty] .
$$
可先对内球中的连续逼近单位用强 Markov 性，再缩至球心。球面上 $G_v(\cdot,x)=a^{-1}+O(1)$，故从球外起算的 $\mathbb E_y[e^{-A_\tau};\tau<\infty]/a$ 趋于 $G_v(y,x)$，受 $G(y-x)$ 控制。起窗在球内的质量为 $O(a^3)$。于是
$$
  \frac{\alpha}{a}\mathbb E[e^{-L(v)}D_a(x)]
    = \frac{\alpha}{aZ}\int g(y)
        \mathbb E_y[e^{-A_\tau}(G_v h)(B_\tau);\tau<\infty]\,dy
    \ \longrightarrow\ \ell_v(x).
$$
两桥相乘再积分，给 (4) 在所有测试 $e^{-L(v)-L'(w)}$ 下的极限，使用 (3)。这些测试的线性包在 $\sigma(L,L')$ 的二阶空间稠密，因为含常数、乘法封闭且生成此信息。$U_a$ 和 $J$ 都只用这份信息，故对 $\Omega$ 中任意二阶读数先取条件期望即得 (4)。特别可以保留依赖 $M$ 的有界读数。

## 从小球矩到整份随机测度

取 $q=p/(p-1)$。先用 $F(\omega,x)$ 为有限个有界随机变量乘连续紧支函数之和，支在固定紧区。以球平均平滑 $M$，若 $M(B(x,a))>0$，则两条路径都命中闭球。于是
$$
 \begin{aligned}
  \left|\mathbb E\int F(\omega,x)
                      \frac{M(B(x,a))}{|B(0,a)|}\,dx\right|
   &\lesssim
       \left(\int_{K}\frac{\mathbb E M(B(x,a))^p}{a^{p+2}}dx\right)^{1/p}
       \left(\mathbb E\int |F|^q dU_a\right)^{1/q}.
 \end{aligned}
$$
这里 $K$ 取支撑的固定紧邻域。$a$ 的次数相合，因为 $(p+2)/p+2/q=3$。由 (1) 和连续测试，左侧趋于 $|\mathbb E\int F\,dM|$。在有界区间用多项式一致逼近 $|\,\cdot\,|^q$，由 (4) 第二因子趋于 $J$ 对应的范数。故在 $\mathbb P(d\omega)J_\omega(dx)$ 上用 $L^q$ 的对偶得 $H\in L^p$，乘积测试决定联合测度。再用可数个连续空间测试和所有有界随机变量，得几乎必然的测度等式。穷竭紧区即得 (2)。
