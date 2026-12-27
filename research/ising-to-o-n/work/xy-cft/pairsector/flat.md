# 用轴上的应力迹排除平静轨道内的过渡

**研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取任一归一磁聚点 $P$。记 $S_sP$ 为伸缩 $e^s$ 后重作归一的场，$\delta=\alpha-z$ 为[直臂缺额](../surplus/rigid.md)。本页把[物理网的角比较](../surplus/rigid.md#从实际双锥到所有轴窗)作用在**应力迹**上。用[有界轨道的无漂移核](../recurrent/convex.md#无漂移的正核)、[每一磁聚点的守恒应力](../pulse/trace.md)、[同区从属](../pulse/domain.md)及[迹的判据](orbit.md#迹的单个正数)。不假设 W。

## 结论

令 $E=\{P:\delta(S_tP)=0\ \forall t\in\mathbb R\}$。则
$$
             \boxed{\quad
                 E=\{P:P\text{ 是共形不动场}\}.
                 \quad}                                             \tag{1}
$$
特别是在 $E$ 中不可能有两个不同共形场之间的伸缩过渡，即使原先允许两端的磁维数不同。

更抽象地，若在单个 $P$ 上有下文 (2) 的全部轴迹上界，且轨道闭包中有一枚共形聚点，则 $P$ 本身共形。这个轨道闭包条件在这里自动成立，由[任意伸缩不变概率的支集](../surplus/rigid.md#结论)对正向经验分布的任一弱极限使用即可。以下在 $E$ 上取得 (2) 时，同时使用射线等式和全部半径的圆盘四角关系。只在趋零的一列半径取等给射线等式，还未得到所需的全部圆盘关系。

## 实时间的轴迹上界

记 $\theta=\operatorname{tr}T=-3\Theta$，采用实时间的自伴标量约定。对实偶 $f\in C_c^\infty((-r_0,r_0))$，置
$$
   \xi_f=\theta(f\otimes\delta_0)\Omega,\qquad
           \mathcal E_f=\langle\xi_f,H\xi_f\rangle .
$$
此处 $\delta_0$ 是两维空间点。对过去尖端 $(-a,0)$、未来尖端 $(b,0)$ 的开双锥，用物理网的实闭空间 $M_{a,b}$ 和[模读数](../modular/strip.md#命题) $k_{M_{a,b}}$。所用上界是对所有 $a,Y>r_0$ 有
$$
 \int_Y^\infty k_{M_{a,b}}(\xi_f)\,
           \frac{\sqrt{a+Y}\,db}{\pi(a+b)\sqrt{b-Y}}
               \le \frac{a+Y}{2}\,\mathcal E_f .                   \tag{2}
$$
下文也允许右边加随 $a\to\infty$ 趋零的误差，每个固定窗可各自选 $Y$ 和序列。

说明在 $E$ 上为什么有 (2)。先将 $\delta_0$ 换为小空间光滑实窗，取严格内支撑。由[同区从属](../pulse/domain.md)，所得向量在原磁网相应的自伴实闭空间中。具体地，对称涂抹的闭包以谱截断其绝对值，得同代数内的有界算子。在真空上算子及伴随都趋于原自伴形式的真空向量，取实部即可。由[连通开区压缩](../fixed/lift.md#连通开区的单次压缩)，这枚向量在物理双锥的实闭空间中。外楔上的模对数绝对一阶矩有限，因为物理楔模酉在磁空间上实现 Lorentz 推进，标量对光滑紧支测试可在真空范数中微分。所有常数剖面的平移截锥也有模对数绝对一阶矩，正适用[真实局部向量](../armmotion/moment.md#真实局部向量)的两项条件，即局部 Tomita 图和 Poincaré 光滑性。因此[整份角排序证明](../surplus/rigid.md)从该文 (3) 到 (2) 原样成立。那一段只用共同的实内部向量、楔模上界及能量均值，不使用一次磁谱。具体地，$P\in E$ 给[射线等式 (2)](../surplus/ray.md#射线与半径)和[全部半径的圆盘四角 (8)](../armmotion/end.md#从稠密半径到任意角区)，合用这两项才由[有界角剖面](../fixed/ceiling.md)及[两块抛物线的传递](../fixed/height.md)得到所需角表。

用 $d\sigma(\omega)$ 记 $\theta$ 的真空二点正频谱推到能量轴上的测度，约定
$$
       \|\xi_f\|^2=\int_0^\infty |\widehat f(\omega)|^2\,d\sigma(\omega),
       \qquad\widehat f(\omega)=\int f(u)e^{i\omega u}\,du .
$$
有聚点一致的支配
$$
                      d\sigma(\omega)\le C\omega^5\,d\omega .        \tag{3}
$$
确实
$\int e^{-r\omega}d\sigma(\omega)=r^{-6} A(S_{\log r}P)$，故 $\sigma([0,L])\le C L^6$，特别无原点原子。真空谱为闭未来锥上的 Lorentz 不变正测度。按[质量分解的轴谱公式](../fixed/axis.md#只读时间轴的试验)，其能量密度非减。这里不使用磁场的欧氏二点在原点可积。只在实时间谱上按质量平方分解，各质量面的不变测度为 $d^2p/(2\sqrt{m^2+|p|^2})$ 乘常数，对零质量开锥也一样；推到能量恰为 $\mathbf1_{\omega>m}d\omega$ 乘常数。故由 $[L,2L]$ 上的积分上界得 (3)。时间窗光滑及谱锥现给空间窗缩点时向量和能量半幂的强收敛。用[实图预解形式](../recurrent/average.md#结论及所需输入)的下半连续及 Fatou 即得 (2)。同样每个实轴窗在区间 $(-a,b)$ 内都有 $M_{a,b}$ 中的真空向量，下面底边用到的变形窗也在内。

## 整个三次权的解析试向量

固定实偶 $g$ 光滑紧支。写 $g_s(u)=e^{-s}g(e^{-s}u)$，定义
$$
              N(s)=\|\xi_{g_s}\|^2,\qquad
              F(s)=e^{6s}N(s).
$$
由 (3) 及 Fourier 窗的迅速下降，$F$ 及各固定阶导数在整轴有界。取 $f=g_s$，固定 $s$，令 $a,Y$ 满足上节的支撑条件。按[轴上的 Möbius 轨道](../fixed/axis.md#不定标的试轨道)记
$$
    r(u)=\frac{a+u}{b-u},\qquad m_z(u)=\frac{b z r(u)-a}{1+z r(u)},
          \qquad z=e^\zeta,\quad 0\le\Im\zeta\le\pi .
$$
视轴真空向量为 $L^2(d\sigma)$ 中的频率函数。在开带令
$$
   X(\zeta,\omega)=\int f(u)\,m_z'(u)^3 e^{i\omega m_z(u)}\,du ,
                \qquad m_z'=\partial_u m_z .                      \tag{4}
$$
底边上 $X(t)$ 是实轴窗的向量，因 $m_z$ 保持区间，$X(0)=\xi_f$。这里的三次只作几何试验，没有预设应力在共形群下的变换律。

说明 (4) 在闭带强连续、开带全纯，且范数一致有界。先用较大的谱 $\omega^5d\omega$，改看
$$
       Y(\zeta,\omega)
              =\int f(u)\,(z r'(u))^3 e^{i\omega z r(u)}\,du .
$$
两份开带曲线的所有 Gram 完全相同。确实频率积分给 $5![-i(w-\bar w')]^{-6}$，而
$w\mapsto(bw-a)/(1+w)$ 的两端三次导数权恰使该核不变。换到坐标 $r$，$Y$ 是
$z^3\int h(r)e^{i\omega z r}dr$，$h$ 光滑紧支于正半轴。因此全闭带上能量积分收敛，分部积分给任意阶 $(1+|z|\omega)^{-1}$ 衰减，范数与 $|z|$ 无关。特别强连续到两条边。由 Gram 等式 $X$ 也是这样，开带全纯亦可直接从 (4) 得到。在底边和上边不遇支撑内极点时，边值即通常积分，按固定频率逐点取极限即可。底边范数在 $\omega^5d\omega$ 下与 $t$ 无关，值为 $\|\widehat f\|_{L^2(\omega^5d\omega)}$；上边按 $h$ 实亦同。故经 (3) 转回实际谱后两条边的上界还与 $a,b$ 无关。这种作法避开了把中心点的三次权孤立提到积分号外所带来的上边极点。

## 只留下无漂移二阶差

对 (4) 用[模能量带下界 (1)](../modular/strip.md#命题)。原点导数一项为
$$
 \Im\langle X(0),X'(0)\rangle
            =\frac{ab}{a+b}\mathcal E_f+O_f((a+b)^{-1}).           \tag{5}
$$
事实上 $\partial_t m_{e^t}(u)|_{0}=(a+u)(b-u)/(a+b)$。对一次项及导数权的相应常数项，实偶 $f$ 的 Fourier 变换为实，故其虚部为零。余下二次项及其导数都带 $(a+b)^{-1}$，用 (3) 即得。

写 $c=(a+Y)/(a+b)$，(2) 的角概率变为
$d\gamma(c)=dc/(\pi\sqrt{c(1-c)})$。固定 $0<c<1$，令 $a\to\infty$。在底边 $z=e^t$ 及上边 $z=-e^t$，除至多一个上边 $t$ 外，有
$$
   m_z(u)-m_z(0)\longrightarrow
             \frac{zu}{(1-c+cz)^2},\qquad
              v=\log\frac{|z|}{(1-c+cz)^2}.
$$
这是在固定支撑内的光滑收敛，导数不为零。去掉共同平移后对 $u$ 分部积分，故
$$
        \|X(\zeta)\|^2\longrightarrow e^{6v}N(s+v)
                                    =e^{-6s}F(s+v).
$$
上边的反向只在实 Fourier 窗上取共轭并多一个整体符号。底边 $|t|\le1$ 的去平移公式及其前两阶 $t$ 导数对所有 $c$ 和充分大的 $a$ 一致有界，且 $u$ 导数有一致严格正下界。这由
$$
 m_z(u)-m_z(0)=
       \frac{zu}{C_z(C_z+D_z u)},\qquad
        C_z=\frac{az+b}{a+b},\qquad D_z=\frac{z-1}{a+b}
$$
直接可见。于是底边在原点将 $t,-t$ 配对，二阶余项一致；其余地方用上节两边的统一范数界。

按 $d\gamma$ 平均 (5)，主项距 $(a+Y)\mathcal E_f/2$ 仅差 $Y^2\mathcal E_f/(2(a+Y))$。因此由 (2) 及上述支配收敛，
$$
       \mathcal L F(s)
        :=\int [F(s+v)-F(s)-v F'(s)]\,d\rho(v)\ \ge 0 ,            \tag{6}
$$
其中 $\rho$ 是两条边 $d\gamma\,dt/(4\sinh^2(t/2))$ 及
$d\gamma\,dt/(4\cosh^2(t/2))$ 在 $v$ 下的推前，忽略零点。这里 $v$ 的主值均值为零，$\rho$ 有有限二阶矩及非离散支撑，见[具体角核 (5)–(6)](../recurrent/convex.md#一个角平均产生的具体核)。具体换元为
$$
       h=\frac{z-1}{1-c+cz},\qquad
       v=\log|(1+(1-c)h)(1-ch)|,\qquad
       \frac{|dz|}{(z-1)^2}=\frac{|dh|}{h^2}.
$$
两条边合并覆盖整根实轴，主值原点的对称截断只相差二阶位移，极限不变。

由[无漂移的正核](../recurrent/convex.md#无漂移的正核)，有界的 $F$ 满足 (6) 必为常数。确实
$K(u)=\int_{uv>0,\ |v|>|u|}(|v|-|u|)d\rho(v)$ 是正可积核，$K*F$ 按 $F(s+u)$ 的方向取积时二阶导数为 $\mathcal L F$，故为有界凸函数，必为常数。其 Fourier 乘子在每个非零频率均有严格正实部，故 $F$ 恒定。

## 用一个共形聚点定常数

取 $s_j$ 使 $S_{s_j}P$ 趋于一个共形场。由[连续迹判据 (6)–(7)](orbit.md#迹的单个正数)，$A(S_{s_j}P)\to0$。令 $d\sigma_s$ 为 $e^{6s}d\sigma$ 经 $\omega\mapsto e^s\omega$ 的推前，它仍满足 (3)，并且
$$
           F(s)=\int|\widehat g(\omega)|^2d\sigma_s(\omega),\qquad
           \int e^{-\omega}d\sigma_s(\omega)=A(S_sP).
$$
故 $F(s_j)\to0$。固定频段用后一式，尾部用 (3) 和窗衰减。于是 $F(0)=0$。取非零实偶 $g$，其 Fourier 变换在实轴上只有孤立零点，由 (3) 必有 $\sigma=0$。再次用迹判据即得 $P$ 共形不动。

反向每个不动场给单点伸缩不变概率，故由[直臂平衡](../surplus/ray.md#去掉例外半径)属于 $E$，完成 (1)。本页没有证明每个原格磁聚点都在 $E$，也未将两个不同取等场认同。
