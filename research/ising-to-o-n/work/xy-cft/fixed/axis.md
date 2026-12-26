# 从一个轴窗得到包括接触质量的严格单调量

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$，取任意方差单位磁场聚点 $P$，$S_s$ 表示[实时间为 $s$ 的归一伸缩](past.md#整段取等与纯不动场)，此处实时间指对数格距参数。下面构造在全部磁场聚点上取值于 $[0,2]$ 的同一个连续函数 $D$。若 $P$ 上有[单窗角偏差](../recurrent/angular.md#一个轴上的读数)的逐倍率上界，则
$$
               s\longmapsto D(S_s P)\quad\text{不减} .                \tag{1}
$$
除以下两种情况外，它在每个非退化区间都严格增加。

* $P$ 为纯白噪声，此时 $D=0$。
* $P$ 的分量二点无接触且为 $C|x-y|^{-q}$，此时 $1\le q<3$，$D=3-q$。

不需要轨道复返、原格或连续场的严格幂界、两端已有对数指数，亦不需要先在全部聚点上构造实时间有界场代数。含任意正比例接触项及非零分离二点的场属于严格增加的情形。结合[两次选择](order.md)可用此结论代替对每个取等场证明完整伸缩。纯幂二点场还须处理高阶。轴窗上界本身尚未由原格证明。

## 只读时间轴的试验

写单分量位移测度为 $C$，用[质量平方谱表示 (3)–(4)](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)及[轴谱](../modular/axis.md#时间轴谱)，取常数约定
$$
 C(dx)=c_0\delta_0(dx)+\frac1{4\pi|x|}\int e^{-\sqrt\lambda |x|}\,d\mu(\lambda)\,dx,
 \quad
 d\sigma(E)=\frac1{4\pi}\mu([0,E^2])\,dE .
$$
因此 $\int(1+\lambda)^{-1}d\mu<\infty$，$\sigma([0,L])\le C_P(L+L^3)$，接触项不进入 $\sigma$。若 $\sigma=0$，则由[接触分解](../../os/field.md#接触质量与连通矩)为纯白噪声，下文的 $D$ 直接给零。其余情形取一枚实偶光滑紧支时间窗 $g$，支于 $(-R,R)$，$\widehat g$ 在实轴处处正，可取[两份自相关之和](../recurrent/outer.md#记号和结论)。写
$$
 g_s(t)=e^{-s}g(e^{-s}t),\quad \xi_s(E)=\widehat g(e^sE),\quad
 N(s)=\|\xi_s\|^2_{L^2(\sigma)},\quad
 \mathcal E_s=\int E|\xi_s(E)|^2d\sigma(E).
$$
区间 $(-a,b)$ 内实光滑紧支时间窗的 Fourier 像有实闭张成 $A(a,b)$。它在轴一次空间中标准。复稠密性由单边谱解析唯一性，实分离性由一次双锥空间的类空补。轴窗可先以空间近似单位核逼近，因谱锥和 $\sigma$ 的累计界。所有这些步骤只用二点。$k_A$ 为[实图模形式](../recurrent/average.md#结论及所需输入)。

固定 $(0,1)$ 上的概率 $\gamma$，例如反正弦分布。假定对每个实 $s$，取某个 $Y>R$ 和 $m\to\infty$ 的某列，令
$$
       a=e^s m,\qquad b=e^s((m+Y)/c-m),
$$
有
$$
 \liminf_m\int_{(0,1)}
     \frac{k_{A(a,b)}(\xi_s)-ab\mathcal E_s/(a+b)}{N(s)}
                           \,d\gamma(c)\le0 .                         \tag{2}
$$
$Y$ 和列可依赖 $s$，$g,\gamma$ 共用。亦可对伸缩轨道上的每个场只验 $s=0$。这一变换同时按同倍数改变两尖、时间窗和 $Y$，以 $N$ 除去磁单位。反正弦分布时，可用[仿射角排序的双锥上界](../equality/angle.md#任意正能二点的上下界)先对有小空间厚度的磁向量作比较。若该上界在每个固定 $a$ 都成立，对每个固定双锥先送空间厚度至零，实图读数用下半连续性和 Fatou 即可，再用轴空间包含于双锥。若上界只在依赖空间厚度的某列 $a\to\infty$ 上成立，则不能直接如此换序。

## 不定标的试轨道

令 $\zeta$ 在闭上半带 $0\le\Im\zeta\le\pi$，$z=e^\zeta$。用[分部估计的记号](../recurrent/axis.md#闭带上的逐点界)，
$$
  m_z(u)=\frac{(bz+a)u+ab(z-1)}{(z-1)u+az+b},\quad
  C_z=\frac{az+b}{a+b},\quad D_z=\frac{z-1}{a+b},\quad
  h=\frac{|z|}{(|C_z|+|D_z|)^2}.
$$
这次不用任何候选幂。对每个实紧支光滑窗 $f$ 考虑
$$
   T(\zeta)=\cosh(\zeta/4)^{-8},\qquad
   x_f(\zeta,E)=T(\zeta)\int f(u)e^{i E m_z(u)}du .                   \tag{3}
$$
当窗支在 $(-a,b)$ 内，指数的模至多一。在开带用 $1/m_z'(u)=(C_z+D_z u)^2/z$ 对 $u$ 重复分部，得到
$$
  |x_f(\zeta,E)|\le C_{f,j}|T(\zeta)|(1+Eh)^{-j},\qquad j\ge0 .
$$
上边极点至多一个，去掉该点后逐点有边值，无负幂因子，故支配收敛给闭带连续性。对 $a+b\ge1$ 有 $h^{-1}\lesssim e^{|\Re\zeta|}$。由累计谱界与 $|T|\lesssim e^{-2|\Re\zeta|}$，
$$
          \|x_f(\zeta)\|^2\lesssim_f
           |T|^2(h^{-1}+h^{-3})\lesssim_f e^{-|\Re\zeta|}.            \tag{4}
$$
因而开带向量全纯，底边属于 $A(a,b)$。对 $f=g_s$，$T(0)=1,T'(0)=0$，原点的导数配对虚部为 $ab\mathcal E_s/(a+b)+O_s((a+b)^{-1})$。确实时间偶性消去一次项，二次项含因子 $(a+b)^{-1}$。

固定 $c\in(0,1)$，则 $a,b\to\infty$，$a/(a+b)\to c$。在两条边上去掉共同实时间平移 $m_z(0)$ 后，测试的 Fourier 变量分别趋于 $e^v E$ 和 $-e^v E$，其中
$$
           v=\log\frac{|z|}{(1-c+cz)^2} .
$$
只须略去上边至多一个例外点。$t=\Re\zeta=0$ 附近底边的平方范数及其前两阶导数有一致界和相应收敛，因为去平移后时间坐标正是 $zu/(C_z(C_z+D_z u))$，对 $a+b$ 足够大在固定窗上各阶导数有界，关于 $u$ 的导数离零，频率的高次幂可由分部吸收。此处一致界还允许 $c$ 变化。故将 (3) 用在[模形式带下界](../modular/strip.md#命题)，仅用 $f=g_s$ 就给出 (2) 的被积函数对 $m,c$ 的统一下界。其余实窗只在固定 $c$ 送两尖趋于无穷时使用。

## 对数角下界不再需要两端指数

按[原解析权](../recurrent/outer.md#两条边界的实部)的约定，用**下半带**的两条边写 $\zeta=t,t-i\pi$，分别以 $d\tau=dt/\sinh^2(t/2),dt/\cosh^2(t/2)$ 积分。定义 $\rho$ 为 $d\tau\,d\gamma(c)/4$ 在 $v$ 上的推前，舍去零点。用[角核的主值和二阶矩](../recurrent/convex.md#一个角平均产生的具体核)，写
$$
    \mathcal L F(s)=\int [F(s+v)-F(s)-v F'(s)]d\rho(v).
$$
在 $F=\log N$ 时，$\mathcal L F$ 可先允许 $-\infty$，因 $N(s+v)\le C_s(e^{-v}+e^{-3v})$ 且 $N$ 正且光滑。由 (2) 有
$$
         \boxed{\qquad \mathcal L\log N(s)\ge0,\qquad
          \sigma\text{ 非纯幂时严格大于零}.\qquad}                  \tag{5}
$$
这里纯幂表示 $d\sigma(E)=C E^{q-1}dE$。下面说明如何改动[原证明 (3)–(5)](../recurrent/outer.md#以实窗实现复乘子)，以处理谱隙、快速衰减或二点接触。

固定 $s,c$，令 $\beta=N(s+v)/N(s)$，$P_s=\int|\widehat g(e^sE)|^2\psi(e^sE)d\sigma(E)/N(s)$，$\psi\in C_c^\infty((0,\infty);\mathbb R)$。用原证明的整函数 $H,V$，在闭双带有界且原点为零，及实参数 $u$。试向量组合用 $U=e^H$ 和 $uUV$ 的实、虚两部分，依次作用于 $g_s$、它的 Hilbert 变换伴窗、频带 $\psi$ 乘出的窗和相应伴窗，所有 $x_f$ 一律换成 (3)。按原文先固定紧支逼近，送 $a,b\to\infty$ 后再送窗逼近。最后这一步对 $i\tanh(nE)$ 正则化的伴窗，Fourier 模和至多两阶对数导数有统一的任意多项式衰减。在两条边上 $e^{-v}\le e^{|t|}$，所以 (4) 同样控制极限换元后的范数，底边原点附近可减去一次项。上边伴窗的符号反转正给下半带的实部。

除去导数中的主平移并除以 $N(s)$ 后，向量带下界变成 $1/(8\pi)$ 乘下式的 $d\tau$ 积分，
$$
    1+2\Re H-B e^{2\Re H}
       +2u[P_s-B e^{2\Re H}P_{s+v}]\Re V
       -u^2 B e^{2\Re H}\,\|\psi\|_\infty^2 |V|^2 ,
       \qquad B=\beta |T|^2.                                       \tag{6}
$$
其中 $T$ 的底边和上边模在换成下半带后不变。取 $\Re H=-\tfrac12\log B$。严谨地，先在底边零点附近保持该值不变，其余地方乘取值在 $[0,1]$ 的紧支光滑截断，上边极点邻域截去。对固定截断用[实部的全轴逼近](../recurrent/outer.md#两条边界的实部)。送截断趋一时，$B e^{2\Re H}\le1+B$，由 (4) 的极限界 $B\le C_s e^{-|t|}$，且 $2\Re H$ 的负部受 $[\log B]_+$ 支配。故对底边原点外用 Fatou 即足够，右端允许 $+\infty$。底边原点只须取一致二阶余项。

此时第一项组为 $-\log\beta-2\log|T|$。$\int\log |T|\,d\tau=0$。确实 $\log T$ 在闭带有解析分支，原点值和导数为零，两端至多线性增长。将其用指数送到下半平面，对 $\log T(\log z)/(z-1)^2$ 沿边界积分，大小圆弧分别为 $O(R^{-1}\log R)$ 和 $O(r|\log r|)$，原点对应的 $z=1$ 可去。取实部即得。故固定角的下界恰为原文的对数项加频带变分项。

最后由 (4) 后的统一下界对角积分用 Fatou。只取 $u=0$ 就得 (5) 的非严格式，并排除 $\mathcal L\log N=-\infty$。若 $\sigma$ 非纯幂，则对任意 $s$ 总有 $\psi$ 使 $P_{s+v}$ 不恒等于 $P_s$。否则由 $|\widehat g|>0$，每一伸缩的谱均正比于原谱，连续乘法方程迫使谱为纯幂。按[原频带变分](../recurrent/angular.md#频带的正差)，在 $\gamma$ 支撑中的一点取 $V$，使 $\int(P_s-P_{s+v})\Re V\,d\tau\ne0$。此项随 $c$ 连续，因 $P_s$ 有界光滑，底边原点处两因子均为 $O(t)$。取足够小的同号 $u$，在一个正测度角邻域中使用改进，其余用 $u=0$。这证明严格式。

## 把接触质量放回同一个读数

令
$$
      a(x)=\int_x^\infty |\widehat g(y)|^2dy,\qquad
      B_0=\int_0^\infty x a(x)dx,\qquad
      H(x)=B_0^{-1}\int_0^x y a(y)dy .
$$
定义
$$
 \begin{aligned}
    M_P(s)&=c_0+\frac{4\pi}{B_0}\int_{-\infty}^{s}e^{3w}N(w)\,dw\\
          &=c_0+\int\frac{H(e^s\sqrt\lambda)}{\lambda}\,d\mu(\lambda),
                    \qquad L_P(s)=\log M_P(s).                      \tag{7}
 \end{aligned}
$$
第二行由 $N(w)=e^{-w}\int a(e^w\sqrt\lambda)d\mu/(4\pi)$ 得到，在 $\lambda=0$ 取连续值。由于 $H(x)\asymp\min(x^2,1)$、$H(\infty)=1$，(7) 有限正。由 $a$ 递减，
$$
    0\le L_P'\le2,\qquad |L_P''|\le C_g.
$$
后一式用 $|(x\partial_x)^2H|\lesssim H$ 即得。三项 $M_P,M_P',M_P''$ 对 $P,s$ 联合连续。具体地，在质量参数的单点紧化上使用
$$
       (1+\lambda)^{-1}d\mu(\lambda)+c_0\delta_\infty .
$$
这份有限测度的总量由球内二点质量一致控制，因 (7) 在 $s=0$ 的权与 Yukawa 核在单位球内的积分可比。对任意聚点列，其弱极限由二点唯一决定，理由是归一 Yukawa 核 $(1+\lambda)e^{-\sqrt\lambda|x|}/(4\pi|x|)$ 在 $\lambda\to\infty$ 时趋于点质量，有限部分用分离轴值的 Laplace 唯一性。再用 $H(\infty)=1$ 及正阶对数导数在无穷点趋零，便得连续性。这里接触项与无穷质量处的归一完全相同。

**断言。** $\mathcal L L_P(s)\ge0$，除开头两种情形外处处严格。若 $\sigma\ne0$，先将 (7) 的第一行改为 $c_0+(4\pi/B_0)\int_{-T}^0 e^{3(s+u)}N(s+u)\,du$。对此正和取对数，$\mathcal L$ 的值至少是各项对数的 $\mathcal L$ 值按它们在 $s$ 处所占比例的平均。事实上对 $s+v$ 与 $s$ 的比用对数凹性，减去的导数正是按相同比例的平均。仿射的 $3(s+u)$ 项无贡献。积分可先限于 $\epsilon<|v|<R'$，再取极限。$s+u$ 在紧段内，靠零的二阶差一致可积，余处正部由 $\log N$ 的线性上界和紧段内的下界一致控制，(5) 排除了负无穷，故反向 Fatou 给出所需下界。

令 $T\to\infty$，截断正和及其前两阶导数局部一致收敛，因为只比 (7) 少 $M_P(s-T)-c_0$ 及其导数，这些量由谱表示趋零。又截断值不超过 $M_P$，故对数差的正部在尾区有共同可积上盖，再用反向 Fatou 可保留下界。若 $\sigma$ 非纯幂，只在 $-1\le u\le0$ 上保留 (5) 的严格正贡献即足够。若 $\sigma$ 为纯幂，则由谱密度递增及 (7) 有 $1\le q<3$，$M_P=c_0+C'e^{(3-q)s}$。当 $c_0>0$ 其对数严格凸，故 $\mathcal L L_P>0$。若 $c_0=0$ 则 $L_P$ 仿射。纯白噪声时 $L_P$ 恒定。断言得证。

## 连续的标量

用[正核分解](../recurrent/convex.md#无漂移的正核)的
$$
    K(u)=\int_{uv>0,\ |v|>|u|}(|v|-|u|)\,d\rho(v),\qquad
    D(P)=\frac{\int K(u)L_P'(u)\,du}{\int K(u)\,du}.
$$
$K\ge0$，总量有限正。由前面的连续性和有界性，$D$ 在所有聚点上连续。伸缩后 (7) 变成 $M_P(s+\cdot)$ 乘同一正常数，直接对二点位移测度换元即可，故
$$
          \frac{d}{ds}D(S_sP)=
                 \frac{\mathcal L L_P(s)}{\int K(u)\,du}.
$$
这证明 (1) 和严格性。特别地，同一场若有两向相同的盒质量对数指数，则其 $L_P(s)$ 在两端有相同线性斜率，因为 $M_P(s)$ 与半径 $e^s$ 球内质量双边可比。$K$ 平均后的 $L_P$ 凸且与原函数相差有界倍数的常量，故只能是仿射。此时 (2) 已强制纯幂或纯白噪声，无须先作振幅复返选择。

对一般场，(1) 容许两个不同幂之间的有向过渡。仅凭一个轴窗的上界，本页未宣称每一点已经是不动场。
