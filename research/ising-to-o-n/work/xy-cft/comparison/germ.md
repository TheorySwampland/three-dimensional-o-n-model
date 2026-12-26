# 平面芽的每个有界乘子都在原磁网内

**研究推导，待复核。** 固定三维自由 XY 在 $\beta_\chi$ 的任一方差单位磁聚点。以 $M$ 表由实时间局部磁窗生成的原磁网，$\mathcal G$ 表完整零面芽，$\mathcal G_K$ 表有界闭面矩形 $K$ 的局部芽，均按[面芽与整面](../fixed/sheet.md#整面与局部记录)读取。时间生成元 $H$ 非负，磁 Hilbert 空间是 $L^2(\mathcal G)$。对任一包含 $\{0\}\times K$ 的时空开集 $O$，有
$$
  \boxed{\qquad
        M_F\in M(O) \qquad
        (F\in L^\infty(\mathcal G_K)).
        \qquad}                                                     \tag{1}
$$
$M_F$ 表逐点相乘。不要求 W、零面芽由等时线性磁迹生成或已有双锥对偶。下面对 **$M(O)$ 的全体对易代数** 作检验。关键是报告数关于厚度至多多项式，而复时间矩形的两条短边对中部的调和测度指数小。

## 等时线性窗与板的读法

等时平面上光滑紧支实磁窗 $g$ 的乘子 $B(g)$ 的酉群在原磁网中局域。使用[等时群和一端能量界](../action/plane.md#一端能量控制)的全格部分。[原格两侧幂](../twoleg/design.md#单步的原格输入)给局部上界 $C|x-y|^{-2d_+}$，$d_+<3/4$，大距离用 $d_->1/2$，故同层的配对核可积，异层时间行和至多 $C_g(1+h^{-1})$。该处 (1)、(2) 的证明逐字给
$$
 B(g)(1+H)^{-1}\ \text{有界},\qquad
      \phi(\chi\otimes g)\xi
          =\int\chi(t)e^{itH}B(g)e^{-itH}\xi\,dt
                         \quad(\xi\in\mathcal D_\infty).
$$
$\mathcal D_\infty$ 为光滑能量域。先取 Gevrey 窗，令实时间 $\chi$ 在原点趋于单位质量。等式右侧强趋 $B(g)\xi$。两端留正热隙的欧氏磁多项式制备属于该域，并由同层磁矩的高斯上盖成为 $B(g)$ 的稠密解析向量域，见[等时谱投影](../copy/signal.md)的论证。故这是算子核心，实时间自伴磁窗强预解趋于 $B(g)$。光滑空间窗用 Gevrey 紧内逼近，再在欧氏二阶中传指数乘子即可。特别，支撑在 $K$ 的充分小固定邻域内的这类酉，对 $|x|\le a$ 与 $e^{-ixH}V e^{ixH}$ 交换，这里 $V\in M(O)'$，$a>0$ 固定足够小。

写 $\tau_t$ 为欧氏时间平移。对 $[-2s,2s]$ 板内的有界读数 $W$，定义
$$
       \langle u,L_s(W)v\rangle
                 =E[\overline{\tau_{-2s}u}\,W\,(\tau_{2s}v)] .
$$
$\|L_s(W)\|\le\|W\|_\infty$。等时平面乘子 $U_j$ 分别位于 $-s\le t_1<\cdots<t_m\le s$ 时，由完整面芽的 Markov 性，
$$
       L_s\Big(\prod_j\tau_{t_j} U_j\Big)
          =e^{-(2s+t_1)H}U_1 e^{-(t_2-t_1)H}
                        \cdots U_m e^{-(2s-t_m)H}.                  \tag{2}
$$
同一字母在左侧表示随机变量，在右侧表示乘法。如果 $\|W_s\|_\infty\le1$ 且 $W_s\to F$ 于欧氏二阶，则 $L_s(W_s)\to M_F$ 弱算子成立，先用有界 $u,v$ 和欧氏平移强连续即可。

## 有代价控制的薄板逼近

取 $|F|\le1$。使用[薄报告表](../pulse/thin.md)，将两色拆为实坐标，写
$$
             Y=S+N,\qquad S_i=\Phi(f_i),\qquad
            n\le C_K s^{-5},\qquad E|S|^2\le C_K s^{-5}.
$$
$N$ 为独立标准高斯。令 $F'= \tau_{2s}F$。两个读数分属该页 (1) 的两端，故
$$
     |E[(F-E[F\mid Y])\overline{F'}]|\le C e^{-c/s}.
$$
用 $\|F-F'\|_2\to0$ 即得 $\|F-E[F\mid Y]\|_2\to0$。取 $g_s(y)$ 为预测的一个有界版本，截在 $|y|\le s^{-5}$，截断误差由二阶矩趋零。先对私有噪声平均，得
$$
 W_s=(g_s*\gamma_n)(S)=\int e^{i\lambda\cdot S}\,d\mu_s(\lambda),
 \qquad d\mu_s=(2\pi)^{-n}\widehat g_s(\lambda)
                               e^{-|\lambda|^2/2}\,d\lambda .
$$
$\gamma_n$ 是标准高斯密度。于是 $|W_s|\le1$，$\|W_s-F\|_2\to0$，且
$$
             \log(2+\|\mu_s\|_{\rm TV})
                     \lesssim 1+n\log(1/s) .                        \tag{3}
$$
确实 $\|\widehat g_s\|_\infty\le (2s^{-5})^n$。对每个固定 $s$，还可将全部 $S_i$ 按时间作同一张细分的 Riemann 和，空间仍取光滑窗。由等时矩的连续性在二阶中逼近，选到卷积后的额外误差至多 $s$。这不改 (3) 和上确界一。以下仍写 $W_s$，其积分中的每个指数是 (2) 中等时酉的乘积，不计乘积长度。

## 在相邻时刻穿过对易代数的一枚算子

固定单位向量 $\xi,\eta\in\mathbf1_{[0,E]}(H)\mathcal H$，固定 $V\in M(O)'$，$\|V\|\le1$。对复参数 $z$ 的矩形
$$
                      |\Re z|\le2s,\qquad|\Im z|\le a
$$
先对每个 $\lambda$ 在 (2) 的 $t_j\le\Re z\le t_{j+1}$ 间，把热步替换成
$$
             e^{-(z-t_j)H} V e^{-(t_{j+1}-z)H}.
$$
首尾区间也用此规则，补 $t_0=-2s,t_{m+1}=2s$。取 $\xi,\eta$ 间矩阵元。各段模至多一，在共同边上给出相同的值。因为 $z=t_j+ix$ 时只须交换 $U_j$ 和 $V_x=e^{-ixH}V e^{ixH}$，而所有窗都在 $K$ 的 $s$ 邻域内。按 Morera 定理可拼成一个全纯函数。用 (3) 的测度积分得到 $G_s(z)$，在矩形内全纯、闭矩形上连续，且
$$
 \begin{aligned}
        |G_s|&\le\|\mu_s\|_{\rm TV},\\
        G_s(-2s+ix)&=\langle\xi,V_x L_s(W_s)\eta\rangle,\\
        G_s(2s+ix)&=\langle\xi,L_s(W_s)V_x\eta\rangle .
 \end{aligned}                                                       \tag{4}
$$
特别两长边模至多一，无需在每一内段上取得同样的界。

令 $b=\pi/(8s)$。短边调和测度之和可由
$$
          \frac{\sqrt 2\,\cos(b\Re z)\cosh(b\Im z)}{\cosh(ba)}
$$
上盖。它在两条短边至少一，在长边非负且调和。应用于 $\log|G_s|$，由 (3) 知 $|\Im z|\le a/2$ 时 $|G_s(z)|\le1+o(1)$。在实宽 $4s$、虚高 $2\sqrt s$ 的同心矩形上作围道积分，由两条短边贡献得
$$
    \left|\frac1{2\sqrt s}\int_{-\sqrt s}^{\sqrt s}
         [G_s(2s+ix)-G_s(-2s+ix)]\,dx\right|=O(\sqrt s).
$$
由 $V_x\eta$ 和 $V_x^*\xi$ 的连续性及 (4) 的长边界，平均可以换成 $x=0$，误差 $o(1)$。这证明了
$$
          \langle\xi,[L_s(W_s),V]\eta\rangle\to0 .
$$
令 $s\downarrow0$，再用有限能量向量稠密及双对易定理即得 (1)。在最后的解析论证中不需要对 $\xi,\eta$ 作能量截断，对所有固定向量都适用。

因此局部零面芽的整个有界乘子代数，已在每个任意薄的实时间邻域的原磁代数内。尚未由此证明同区的任意量子读数都能这样实现。
