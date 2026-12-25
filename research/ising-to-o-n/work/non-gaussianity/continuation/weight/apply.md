# 从格点二荷到带场振幅的预测误差

**研究推导，待复核。** 取[本组临界设定](README.md#临界设定与量词)的 W、可积二荷纪录及磁链共同子列，$N\ge3$。在所用有限偶周期图上把一枚非负磁窗读数记为
$$
             M=\sum_i f_i \sqrt2\,s_i^1,\qquad \mathbb E M^2=1,
             \quad \eta^4=1-\mathbb E M^4/3 .
$$
这里的 $f_i$ 已含格点单位。考虑两种取法。

* 固定非负非零光滑紧支体窗按[磁窗单位](../report/recover.md)采样，再按该图的单轴标准差归一。
* 固定宏观立方体内，单实色协方差矩阵的正主特征向量作窗，再按标准差归一。这正是[双层极点](../planes/pressure.md#假设与尺度)的主磁读数，那里把常数乘在自旋上。

令全图 $a_i=\sum_{j=1}^k(s_i^j)^2$，$1\le k<N$。记 $\mathbb P_t$ 为物理律乘 $e^{tM}/\mathbb E e^{tM}$，$\pi_t$ 为 $a$ 的边缘。设 $t\to\infty$，取下列范围
$$
        \begin{cases}
          \eta t=O(1), & N=3,4,\\
          \eta t^2\to0, & N\ge5 .
        \end{cases}                                                  \tag{1}
$$
则
$$
       \boxed{\qquad
          \mathbb E_t\operatorname{Var}_t(M\mid a)\longrightarrow0 .
              \qquad}                                               \tag{2}
$$
即使只给出一根正交轴的绝对值也成立，取 $k=N-1$。这比[固定场后的两块预测](../../longitudinal/learn.md#线性预测只读一项)允许更强的同时极限。这里不声称其 $O(t^{-2})$ 误差也在同时极限下保持。

## 主窗的收敛

在连续记号中将 $R^3\sqrt{g_R} f_i$ 视为边长 $R^{-1}$ 的小格常值函数。两种取法均在固定大盒的 $L^2$ 中收敛到某个 $F\ge0$，$G(F,F)=1$。给出第二种取法的理由。格子核 $G_{\rm lat}(i-j)/g_R$ 分片常值化，作为积分算子时使用各格体积 $R^{-3}$。它在立方体上以算子范数收敛到核 $G$。事实上离对角各点收敛由[分离位置的极限](../../arrival/point.md#磁窗与点槽的共同极限)及[磁链](../../tensor/apply.md#结论)，并有统一上界。近对角用[普通增长](../../twoplane/regular.md#结论)取 $3/2<\rho'<3$，距离小于 $\epsilon$ 的行和在上极限至多 $C\epsilon^{3-\rho'}$，用 Schur 检验。边界截成格盒的误差可在远对角用平方积分处理。周期近似可以在每个固定格距上取到使算子误差任意小。

极限紧算子最大特征值为正且简单。确实核严格正，变号的最大化向量换绝对值会严格提高 Rayleigh 商，而两枚正最大向量不能正交。故正主向量及二次型归一都收敛。任意两个非负窗的差还可被逐点绝对差控制，后者磁方差由上述算子范数上控，固定高阶矩由同色磁矩界控制。因此光滑磁测试的联合矩收敛可以传到 $F$，包括和固定多个光滑张量的混合矩，用 Hölder 及[张量矩界](../../polar/uniform.md#平滑张量的矩)。特别 $\eta\to0$。$p=G F$ 在任何紧区连续有正下界，因 $G$ 局部平方可积、平移在局部二次范数连续且核严格正。

## 系数及实际观测

取任一非负光滑紧支 $v$，按
$$
 Q_j=\frac1{R^3 b_R}\sum_i v(i/R)(s_i^1+\mathrm i s_i^j)^2,
                \qquad j>1
$$
使用[中等场](middle.md)的单个 $Q$。零场各固定矩有界，且
$$
            B_*=\alpha\int v p^2,\qquad
            L_*=2\alpha^2 G(vp,vp) .                               \tag{3}
$$
这里 $B_*=\lim\mathbb E[Q_j M^2]$，$L_*=\lim\operatorname{Cov}(|Q_j|^2,M^2)/2$。由[二荷分解](../report/recover.md#所用的联合极限)，沿 $M$ 平移高斯场时第一轴增加 $tp$，故实部均值增加 $\alpha t^2\int vp^2/2$，实部、虚部的方差各增加 $\alpha^2t^2 G(vp,vp)$。只取零场至二阶导数即得 (3)，未在变化的场强下直接使用固定场极限。

由[中等场 (1)](middle.md#结论)及[极点尺度](pole.md)，每个 $Q_j$ 在 (1) 下有
$$
 \limsup\left\| M^\circ-t^{-1}(\Re Q_j)^\circ\right\|_{L^2(\mathbb P_t)}^2
              \le G(F-\alpha vp,F-\alpha vp) .                     \tag{4}
$$
圈号指减去带场真实均值。现在将 $j$ 组合为
$$
    D(v)=\sum_{j=2}^N c_j\Re Q_j,\qquad
    c_j=-1\quad(2\le j\le k),\qquad
      c_j=k/(N-k)\quad(j>k).
$$
此时 $\sum_{j=2}^N c_j=1$ 且
$$
        D(v)=\frac1{R^3 b_R}
                 \sum_i v(i/R)\frac{Na_i-k}{N-k} .
$$
故以 $D(v)^\circ/t$ 作预测，误差范数的上极限至多是 (4) 右边平方根乘 $\sum_j |c_j|$。取固定紧区内的非负光滑测试逼近 $F/(\alpha p)$ 于 $L^2$，由局部有界性得到 (2)。窗逼近在极限外进行，没有随 $t$ 变化的光滑性假设。

## 任意分量在更强场下的一条下界

即使对 $N\ge5$，若只要求 $t\to\infty,\ \eta t\le C$，也有固定 $\delta,c>0$ 使
$$
            \liminf\pi_t\{D(v)\ge c t^2\}\ge\delta                 \tag{5}
$$
对每个固定非负非零测试 $v$ 成立。实际上各 $Q_j$ 均值相同，且[同号交错](middle.md#二荷插入的低次部分)给 $\mathbb E_t D(v)\ge t^2 B(0)/(2(1+C^2)^2)$。由[非负读数](../../armmass/imaginary.md#两种非负性)及零场二荷矩，$\mathbb E_t D(v)^2=O(t^4)$。对正部用 Cauchy 即得。另一方面对任意固定 $m$，(5) 的事件在 $\pi_0$ 下概率为 $O_m(t^{-m})$，用零场高矩。因此对每个固定 $A$，
$$
         \liminf\pi_t\left\{\frac{d\pi_t}{d\pi_0}>t^A\right\}
                         \ge\delta .
$$
这一步只给正概率，未将 (2) 在一般分量推广到极点尺度。
