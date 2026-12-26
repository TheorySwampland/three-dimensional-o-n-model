# 净流任意线性读数的加性噪声与逐份比较

研究推导，待复核。续[三个外荷的似然](likelihood.md)和[逐记录相位模界](signal.md)。允许同时取任意多项线性读数，每一项都可以带非零中心的高斯权或其正混合。任意一份记录的相位、外荷移位、协方差和真实总重数，均可与**所有记录取中心零**的同一张无荷图比较。每键的独立 Laplace 加性噪声由此只付与噪声率成正比的温度费用，常数不涉及记录的取值。

## 同一中心零的图

有限连通零场铁磁 XY 图。取 $0<J_e\le B$，用通常的有向 Taylor 箭头，记每边净数 $I_e$、两向总数 $N_e$。记
$$
   F_J(p,h)=\sum_{\partial n=p}
            e^{h\cdot n}\prod_e I_{|n_e|}(J_e)
$$
为中性整数外荷 $p$、实边表 $h$ 的配分。右侧单边 $I_j(J)$ 是 Bessel 函数。对有限多项实边表 $w_g$，给定每项的非零有限正测度 $\rho_g$ 于 $[0,\infty)$ 及实数 $y_g$。在配分内乘
$$
          \prod_g L_g(w_g\cdot n-y_g),\qquad
          L_g(a)=\int_{[0,\infty)} e^{-t a^2/2}\,d\rho_g(t).
$$
所得配分为 $F_y(p,h)$，对应概率期望为 $\mathbb E_{p,h,y}$。写 $\circ$ 代替记录下标 $y$ 表示各 $y_g=0$，置
$$
     \mathbb E_*=\mathbb E_{0,0,\circ},\quad
     D_*(A)=\mathbb E_* e^{\mathrm i A\cdot I},\quad
     \mathcal C_*=\mathbb E_* II^{\mathsf T}.
$$
对任意 $p,h,y$ 以及任意另一对 $q,k$ 和实相位 $A$，
$$
 \boxed{\begin{aligned}
    |\mathbb E_{p,h,y}e^{\mathrm i A\cdot I}|&\le D_*(A),\\
    \frac{\sqrt{F_y(p+q,h+k)F_y(p-q,h-k)}}{F_y(p,h)}
                       &\ge\frac{F_\circ(q,k)}{F_\circ(0,0)},\\
    \operatorname{Cov}_{p,h,y}(I)&\succeq \mathcal C_*,\\
                  \mathbb E_{p,h,y} N_e&\ge\mathbb E_* N_e .
 \end{aligned}}                                                       \tag{1}
$$
这里总数指产生原 Bessel 权的真实计数，因子 $L_g$ 仅按净数另行乘权。第一式中 $0<D_*(A)\le1$。举例来说，如果 $\int_{\mathbb R}L_g(a)\,da<\infty$，可直接报告 $w_g\cdot I$ 加密度正比于 $L_g$ 的独立噪声，按每份报告 $y$ 使用 (1)。读数可先后作出，每一项使用的方向和噪声律可以依已读结果决定，右侧用沿该份历史实际取的方向和测度。给定历史时，其余选择概率不再依赖流。

## 固定全部精度

先将 $\rho_g$ 取成点质量，记
$$
    T=\sum_g t_g w_g w_g^{\mathsf T},\qquad
    F_T(p,h)=\sum_{\partial n=p}
          e^{h\cdot n-n^{\mathsf T}T n/2}\prod_e I_{|n_e|}(J_e).
$$
记 $\mathbb E_T$ 为此图中无荷无实偏移的期望。给定 $t$ 后非零中心只需把 $h$ 改为 $h+\sum_g t_g y_g w_g$，另乘一个对各荷和实偏移都相同的因子。

以[桥时钟](holonomy.md#完整半径)的独立先验积分各边。固定时钟 $v$，使用内积矩阵 $\operatorname{diag}(-2\log v_e)+T$，它正定。在给定散度的整数流格上，[实偏移相位界 (3)](gaussian.md#整数高斯流的实偏移)仍成立。两列之和与差给定共同奇偶表后，权按两个相同的二次型分离即可。又有
$$
     \sqrt{F_{T,v}(p+q,h+k)F_{T,v}(p-q,h-k)}
           \ge F_{T,v}(p,h)\,\frac{F_{T,v}(q,k)}{F_{T,v}(0,0)}.
                                                                    \tag{2}
$$
证明与[两侧移荷 (3)](likelihood.md#任意实偏移与其两侧)相同。用散度 $p,q$ 的整数代表 $n_p,n_q$，配方时的两个位移向量是 $n_p-h^*$ 和 $n_q-k^*$，星号表示在所取内积中对应的向量。应用该处的 theta 核平方公式，配方产生的指数常数由平行四边形等式精确消去。无荷无偏移的相位比严格正，可由流格上的高斯 Poisson 求和得到，零维时为一。

对先验乘 $F_{T,v}(0,0)$ 后归一，所得时钟律满足格条件。事实上两个对数时钟的配分对数混合导数是 $\operatorname{Cov}(I_e^2,I_f^2)\ge0$。取独立真空流 $n,m$，写 $\sigma=n+m,\xi=n-m$，给定共同奇偶表后两列独立同律，两个平方差的乘积 $\sigma_e\sigma_f\xi_e\xi_f$ 的条件均值非负。相同方法给 $F_{T,v}(p,h)/F_{T,v}(0,0)$ 随 $v$ 不减，因只在第一份流上给荷和偏移以后，期望差是 $\mathbb E[\sigma_e\xi_e]\ge0$。无荷相位比则随 $v$ 不增，因在第一份乘 $e^{\mathrm i A\cdot n}$ 时每列给纯虚因子。故对 (2) 左侧用 Cauchy，右侧及相位界用正关联，得到 (1) 前两式在固定 $t$ 时成立。第一式对 $A$ 从原点沿任意实方向取二阶项得第三式。

为证末式，在散度分别为 $p,0$ 的两份真实箭头上，仅对第一份施加实偏移，两份同用 $T$。按[两列方向](../neutrality/euler.md#两套方向)合并出无向表和副本编号，给定后 $\sigma,\xi$ 在副本上的两列仍独立同律。确实二次型乘子分解为
$e^{-\sigma^{\mathsf T}T\sigma/4}e^{-\xi^{\mathsf T}T\xi/4}$，式中各列按真键求过方向和，实偏移则对两列各用一半。两份物理总数差是 $e$ 上逐副本相乘的 $\sum_{a\in e}\sigma_a\xi_a$，故期望非负。

## 把精度全部积分

以 $\prod_g d\rho_g(t_g)$ 为共同先验，定义中心零真空精度律 $\Lambda_*$ 的密度正比于 $F_T(0,0)$。这份律满足格条件。两个 $t_g,t_j$ 上的对数混合导数为
$$
        \tfrac14\operatorname{Cov}_T((w_g\cdot I)^2,(w_j\cdot I)^2)
                                                    \ge0 .
$$
用两列方向，把两个平方差分别写成 $(w_g\cdot\sigma)(w_g\cdot\xi)$ 和 $(w_j\cdot\sigma)(w_j\cdot\xi)$ 即可。连续参数版正关联也可直接以离散先验逼近，各配分及所用矩由有限图 Bessel 阶乘尾支配。

记 $\Lambda_{p,h,y}$ 为按实际外荷、偏移和记录给出精度的条件律。其密度相对 $\Lambda_*$ 关于各 $t_g$ 不增。确实对数密度偏导恰为
$$
    \frac12\left[\mathbb E_T(w_g\cdot I)^2
                  -\mathbb E_{p,h,y}\big[(w_g\cdot I-y_g)^2\mid t\big]\right]
                                                        \le0 ,
$$
所用的不等式正是固定 $t$ 时的**协方差**下界。所以 $\Lambda_{p,h,y}$ 受 $\Lambda_*$ 随机支配。

固定 $t$ 的无荷相位比随 $t$ 不减，$F_T(q,k)/F_T(0,0)$ 随 $t$ 不增。前者用两列真空方向乘相位后的纯虚平方，后者用固定 $t$ 的协方差下界。还有
$$
           -\partial_{t_g}\mathbb E_T N_e
              =\tfrac12\operatorname{Cov}_T(N_e,(w_g\cdot I)^2)
              =\tfrac14\mathbb E\sum_{a\in e}
                     \sigma_a\xi_a(w_g\cdot\sigma)(w_g\cdot\xi)\ge0
$$
其中末项使用两份独立真空的合计表。因此对相位界及计数界直接用随机序。对两侧移荷用 Cauchy 后，左侧除以 $F_y(p,h)$，下界是 $F_T(q,k)/F_T(0,0)$ 在 $\Lambda_{p,h,y}$ 下的均值。用随机序放低至 $\Lambda_*$ 下的均值即得 (1) 第二式。第三式仍取相位的二阶项。

## 每条键加独立 Laplace 噪声

在每条指定键上报告 $Y_e=I_e+\eta_e$，各 $\eta_e$ 独立，连续密度或整数概率质量正比于 $e^{-\delta_e |x|}$，$\delta_e>0$。也可不读一条键，按 $\delta_e=0$ 计。用
$$
       e^{-\delta |a|}
       =\int_0^\infty e^{-ta^2/2}\,
          \frac{\delta e^{-\delta^2/(2t)}}{\sqrt{2\pi}\,t^{3/2}}\,dt
$$
即是前述混合。若一键读多份，$\delta_e$ 取所用各率之和。令 $Q_q$ 表原图无实偏移、外荷 $q$ 下的整份报告律。存在只依赖 $B$ 的 $C$，令 $J'_e=J_e e^{-C\delta_e}$，则每份报告有
$$
 \boxed{\begin{aligned}
       |\mathbb E_{p,h}[e^{\mathrm i A\cdot I}\mid Y]|
                                      &\le D_{J'}(A),\\
       \frac{\sqrt{Q_{p+q}(Y)Q_{p-q}(Y)}}{Q_p(Y)}
                    &\ge \frac{G_J(p)G_{J'}(q)}
                          {\sqrt{G_J(p+q)G_J(p-q)}} .
 \end{aligned}}                                                       \tag{3}
$$
$D_{J'}$ 和 $G_{J'}$ 均为普通 XY 的真空相位比及外荷矩。事实上 (1) 的中心图是在 Bessel 净数权上乘 $\prod_e e^{-\delta_e|I_e|}$。对该图用[相位的绝对净数比较 (3)](signal.md#相位的单键响应)及[外荷的同一比较 (4)](binary.md#绝对净数的反向比较)。把 $\delta_e$ 从零增至目标，同时将键的对数强度从 $\log J'_e$ 按速度 $C$ 恢复至 $\log J_e$，中心图的相位比不增，荷矩不减。绝对值阻尼由对称 Poisson 相位跳逼近，见[噪声幅度](../erosion/phase.md#可加入的连续幅度)。第二式把原图归一常数还原即可，对连续报告读作密度。

两式也适用于任意逐键正似然 $a_e(n)$，只要该份报告上满足
$$
          a_e(n+1)+a_e(n-1)\le2\cosh(\delta_e)a_e(n)
                                     \qquad(n\in\mathbb Z).           \tag{4}
$$
确实固定 $\delta>0$，令 $b_n=2\cosh(\delta)a_n-a_{n-1}-a_{n+1}\ge0$。在越来越大的整数区间上对该差分算子用零边界逆。最大值原理给所得解不超过 $a$，增至
$$
               \frac1{2\sinh\delta}\sum_m b_m e^{-\delta|n-m|}.
$$
极限核可由解两侧的常系数递推得到。减去后只剩非负齐次解 $c_+ e^{\delta n}+c_-e^{-\delta n}$，在两端取极限知 $c_\pm\ge0$。齐次项也可由把 Laplace 中心移至两端并乘常数取得。于是对截断的正混合逐项用 (3) 的未归一式，分别用三角不等式和 Cauchy 合并。每个指数项的逼近都被其极限支配，且正解的增长至多为 $C_a e^{\delta|n|}$，故可送极限。$\delta=0$ 时非负凹序列只能为常数。若只知单步对数似然变化模至多 $\epsilon_e$，取 $\cosh\delta_e=e^{\epsilon_e}$ 即满足 (4)。

对于每项只涉及至多固定 $m$ 条键的 $w_g$，取各项独立 Laplace 噪声时，(3) 可将 $\delta_e$ 换成 $\sum_g\delta_g |(w_g)_e|$，常数还依赖 $m$。外荷一侧直接用[固定组绝对净数 (1)](../interface/twist.md#结论)。相位一侧把同一证明中的 $R,r,Q_e$ 换成[相位响应 (3)](signal.md#相位的单键响应)，该处的极化、单边绝对净数上界和 $\rho(v)\ge e^{-2mB}$ 完全满足组内积分所需的条件。

## 实心格点的两项后果

* 取[厚方环 (7)](../secondaxis/annulus.md#任意绕角)的正下密度二进尺度和任意 $\beta>\beta_\chi$。所有键各读一次，取统一的充分小正常数 $\delta$，使 $\beta e^{-C\delta}\ge\beta_\chi$。每份记录上任意外荷和实偏移下仍有 $|\mathbb E[e^{\mathrm i t W}\mid Y]|\le e^{-c(1-\cos t)}$，$W$ 是切口净数。这里每键加性噪声方差是与尺度无关的常数。由 (4) 还可读有界比值的任意逐键报告，条件是各相邻净数给每份报告的似然比及其倒数均充分接近一。
* 取[子层调温 (1)](onset.md#结论)的起始图，$p=0,\ q=x-y$。只在子层 $D$ 取 $\delta=C^{-1}\log(s_+/s)$。写 $\epsilon=1-G_{J'}(q)/G_J(q)$，有 $\epsilon\le C'R^{-\lambda_*}$。则每一份报告覆盖的对称外荷似然至少是真空的 $1-\epsilon$ 倍，逆向相对熵 $D(Q_0\Vert Q_q)\le-\log(1-\epsilon)$。对称性和 (3) 第二式即给结论。此处没有控制按一条指定键的热响应另行改权后的似然。
