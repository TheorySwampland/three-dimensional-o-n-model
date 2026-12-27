# 一端逐行积分的两侧真面估计

**研究推导，待复核。** 取[两侧间的一枚二荷](../flux/bridge.md#结论)的三维最近邻零场球面、固定有限整数 $N\ge3$、偶周期磁化率端点及该温度的周期极限。用 $3/2<\rho<2$ 的宽二荷纪录，不要求 W。以下给两侧一份共同的附加变量。两端读数在全体变量上的矩指数可以都很接近一。所用的额外条件是一端对附加变量取上确界，另一端对它积分后有高矩。

## 结论

沿第一格轴取时间，$P$ 是[整层 Markov 转移](../../ising-ii/plane.md#整层-markov-性)，$\pi$ 是层边缘。取任意概率空间 $(\mathcal Y,\gamma)$，$f_0(\xi,y),g_0(\xi,y)$ 是一层及附加变量的实函数。复数可分开。固定 $1<a<2,\ b>1,\ A>a/(a-1)$，设
$$
     |f_0(\xi,y)|\le F_0(\xi),\qquad
     \|F_0\|_a\le1,\quad \|g_0\|_{L^b(\pi\otimes\gamma)}\le1,\quad
               \left\|\int |g_0|\,d\gamma\right\|_{A}\le1 .
$$
$P$ 只作用于层变量 $\xi$。令 $d\ge c R$，取 $f=P^d f_0,\ g=P^d g_0$，写
$$
             H(\xi)=\int f(\xi,y)g(\xi,y)\,d\gamma(y).
$$
取零时层的横向格点 $v\in\mathbb Z^2$，$Q_v$ 为该处下列任一读数，
$$
    Q_v=\sqrt{2/g_R}\,s^j_v\qquad\text{或}\qquad
    Q_v=s_v^\top T s_v/b_R,\quad
                    T=T^\top,\quad\operatorname{tr}T=0,\quad
                    \|T\|_{\rm HS}\le1.
$$
则
$$
   \boxed{\qquad
      |\langle Q_v,H\rangle_\pi|\le C .
      \qquad}                                                       \tag{1}
$$
横向位置改为 $v/R$ 时，左侧取绝对值前的配对有一致有界的全纯插值，定义在 $|\operatorname{Im} z|_\infty<c'$。常数只依赖上面固定的指数、间隙、模型与纪录常数。两端的时间距离可不等，只须把多余的转移先作收缩。

特别地，给定右侧距离 $d$ 处的层变量，把左侧距离 $d$ 处的有号核 $g_0$ 连同中间一枚 $Q_v$ 作条件期望，记作 $g_1(\xi,y)$。由对偶和 (1)，
$$
          \left\|\int |g_1|\,d\gamma\right\|_{a/(a-1)}
                             \le C .                               \tag{2}
$$
对偶测试恰是取 $f_0=F_0\operatorname{sgn}(g_1)$。因此若输入的逐行积分有全部固定阶矩，输出仍如此。反复使用时还须维持全体变量上的某个 $b>1$ 阶矩，见[分层插入](interleave.md)。

## 转移差及权

把 $g_0$ 分成正负两部，以下设 $g_0\ge0$。令 $F=P^d F_0,\ G=\int g\,d\gamma$。取 $1<r<a$ 使 $r/a+1/A<1$。乘积空间上的积分以下简记为 $\int$。有小量 $\zeta>0$ 使
$$
          \int (1+F)^{r+\zeta}(1+g)^{1+\zeta}\le C .               \tag{3}
$$
确实若先取指数对 $(r',1)$，其中 $r<r'<a$ 且 $r'/a+1/A<1$，积分掉 $y$ 后用 $G$ 的 $A$ 阶矩即可。再与 $(0,b)$ 插值。$F,g$ 分别换成固定有限份转移或横移的和也成立，条件只用范数。

令 $D_s=I-P^s$，$1\le s\le d$。取充分小的 $\eta>0$，有
$$
 \begin{aligned}
    \int |D_s f|(1+F)^{r-1}(1+g)&\le C s/d,\\
    \int |D_s g|(1+F)^r(1+g)^\eta&\le C s/d .
 \end{aligned}                                                      \tag{4}
$$
先用 $D_s^m$ 替代 $D_s$。由[正自伴转移的差 (3)](../flux/bridge.md#已转移的两个函数)把 $d$ 步拆成 $m$ 段，在第一行用 $a$ 阶、第二行用 $b$ 阶，得未乘权时 $C_m(s/d)^m$ 的范数上界。若 $d<2m$ 直接放宽常数。对乘权后的被积函数，由 (3) 在某个 $1+\delta$ 阶一致有界，因为差的模可用有限份转移之和从上支配。另一方面在某个固定小的正阶仍有 $C_m(s/d)^m$ 的界，由 Hölder 把权与差分开即可。两处所用阶数无须随 $m$ 改动。因此一次积分有 $C_m(s/d)^{m\delta'}$ 的界，$\delta'>0$ 与 $m$ 无关。取 $m\delta'>1$，保留 (4) 中的固定权，按
$$
       D_{2s}^j=2^jD_s^j+\sum_{l=j+1}^{2j}c_{jl}D_s^l
$$
由高次向下递推。各个 $j\ge2$ 都可保留同一个严格介于 $1$ 与 $\min(2,m\delta')$ 之间的幂，$j=1$ 得 (4)。这里对 $m$ 至 $2m$ 的所有阶先用直接估计。

## 乘积的时间差

对任意 $0<\lambda<1$ 存在 $u>1$ 使
$$
                         \|D_s H\|_u\le C_\lambda (s/d)^\lambda .
                                                                    \tag{5}
$$
在平稳转移的时刻 $0,s$ 上用撇表示第二处，积分包括两处的联合律及同一份 $\gamma$。展开乘积的一阶差，两个单差项的一次界由 (4) 给出。只须估计
$\int |f'-f|\,|g'-g|$。

对 $1<p<2$，$\phi_p(x)=|x|^p$ 的凸余项有
$$
        \phi_p(z)-\phi_p(x)-\phi_p'(x)(z-x)
          \ge c_p (z-x)^2(|x|+|z|)^{p-2} .
$$
两数都为零时右侧读作零。取 $p=r$ 乘 $g$，第一差换边后由 (4) 有
$$
 \begin{aligned}
 c_r\int g\,\frac{|f'-f|^2}{(|f|+|f'|)^{2-r}}
    &\le\int [g\phi_r'(f)D_s f-\phi_r(f)D_s g]\le C s/d .
 \end{aligned}
$$
可把 $g$ 换成 $g+g'$ 并改常数。对 $g$ 则取 $p=1+\eta$，乘 $w=(1+F)^{2-r}$。得到
$$
 c_p\int w\,\frac{|g'-g|^2}{(g+g')^{2-p}}
       \le\int [w\phi_p'(g)D_s g-g^p D_s w]\le C s/d .
$$
第一项仍用 (4)。第二项因凹性有 $-D_s w\le (2-r)|D_s F|$，且 $\|D_s F\|_a\lesssim s/d$。令 $a'=a/(a-1)$，只要 $\eta$ 足够小，$\|\int g^p\,d\gamma\|_{a'}\le C$。确实取 $p=(1-\theta)+\theta b$，逐行用 $G^{1-\theta}(\int g^b\,d\gamma)^\theta$，并令 $(1-\theta)/A+\theta<1/a'$。这一步使用了逐行条件。以上各式可先截断原函数再取极限。

由于 $g\ge0$，有
$$
 \left(\frac{|g'-g|^2}{g+g'}\right)^p
                   \le\frac{|g'-g|^2}{(g+g')^{2-p}} .
$$
将上一行带 $w$ 的积分再用 Hölder，$w'$ 同理，得
$$
  \int (w+w')\frac{|g'-g|^2}{g+g'} \lesssim (s/d)^{1/p}.
$$
配上 $f$ 的凸余项用 Cauchy，因 $(|f|+|f'|)^{2-r}\le w+w'$，乘积差的一次界为 $C(s/d)^{(1+1/p)/2}$。令 $p$ 充分接近一，再用 $|H|\le FG$ 的某个高于一次的矩插值，即得 (5)。

## 层内高频

按 $\pi$ 上的两维横移作平滑二进分频，令 $H_j$ 为频率 $|\xi|_\infty\asymp 2^j/R$ 的一块，$j=0$ 容许频率到零，最后一块到整个格点频域。可令所有卷积核的一次范数一致有界。将 $u>1$ 适当缩小，有
$$
                    \|H_j\|_u\le C e^{-c_1 2^j} .                 \tag{6}
$$
具体取光滑偶截断 $\chi$，在 $|\xi|_\infty\le 1/4$ 等于一，在 $|\xi|_\infty\ge1/2$ 消失。从 $\chi(R\xi)$ 起逐次将自变量折半，至 $\chi(\xi)$ 再补到一，相邻作差。对 $j\ge 4$ 分别将 $f,g$ 截到 $\chi(2^{3-j}R\xi)$，两低频部分的乘积不贡献第 $j$ 块。确实在两个横移变量上，卷积核的联合 Fourier 乘子是两个低通乘子乘以和频上的第 $j$ 块，恒为零。卷积核绝对可和，故对有界函数展开即可，一般函数用截断及 (3)。

由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，去掉低频再配 $P^d$ 的二阶算子范数至多 $C e^{-c_2 2^j}$。在一次及无穷次上有常数界，故在 $a,b$ 两个指数上同有指数下降。每个保留的乘积至少含一个这样的高频因子。低频或高频卷积取模后仍满足 (3) 的假设，只须以核的绝对值卷积各包络。因此每一乘积在某个高于一次的阶数一致有界，在某个小正阶有指数下降。插值再积去 $y$ 得 (6)。

取 $\rho-1<\lambda'<\lambda<1$。由 (5)、(6) 两种界取几何平均，得
$$
              \|D_s H_j\|_u\le C e^{-c_3 2^j}(s/d)^{\lambda'} .
                                                                    \tag{7}
$$

## 取回原位置

只需将 $d$ 取在 $c'R$ 到 $R$ 之间，多余部分事先转移。设 $Q_\omega=\sum_v\omega_v Q_v$，$\omega$ 支在直径 $R$ 内。对充分大的固定 $p$，$0\le s\le d$，
$$
         \|P^s Q_\omega\|_p\lesssim
                 R\|\omega\|_2 \left(\frac R{1\vee s}\right)^{\rho-1}.
                                                                    \tag{8}
$$
二荷用[单层实权 (2)](layer.md#单层内的实权)，含该处同层的原始矩。磁点在 $s=0$ 已可去掉最后的因子，因[普通核上界](../twoplane/regular.md#结论)在二维方片的行和为 $O(R^2)$，取权的绝对值，再用[单轴高斯矩界](../../phase-diagram/charge.md)。

对 $\langle Q_v,H_j\rangle$，可把 $Q_v$ 换成同频带宽松一倍的光滑截断。对实的 $z=v/R$，这个卷积核是乘子 $\chi_j^*(\xi)e^{\mathrm i R z\cdot\xi}$ 的逆变换，$\chi_j^*$ 在第 $j$ 块等于一，也可以仅作低通。对触及格点频域边界的最末块，在 $\mathbb R^2$ 上取紧支、按 $2\pi\mathbb Z^2$ 周期化为一的光滑乘子，便在格点处还原恒等算子。对复 $z$ 用同一积分。所得权 $\omega(z)$ 满足
$$
       \sum_{B}\|\mathbf1_B\omega(z)\|_2
               \le C (2^j/R)\exp(C 2^j|\operatorname{Im}z|_\infty),
$$
$B$ 遍历直径至多 $R$、边长可比于 $R$ 的平铺方片。确实放缩 Fourier 积分再作六次分部，逐点界是右边的指数乘
$C(2^j/R)^2(1+2^j |v'-R\operatorname{Re}z|/R)^{-6}$，$v'$ 为权的位置。虚部带来的多项式并入稍大的指数。

取最大二幂 $D\le d$。将配对写成
$$
   \langle P^D Q_\omega,H_j\rangle+
   \langle Q_\omega,D_1 H_j\rangle+
       \sum_{s=1,2,4,\ldots<D}\langle P^s Q_\omega,D_s H_j\rangle .
$$
取 $p\ge u/(u-1)$。由 (6) 至 (8) 和 $\lambda'>\rho-1$，各项合计在充分小固定条带中至多 $C 2^j e^{-c_4 2^j}$。求和得 (1) 及全纯插值。这一步用高频下降取回一枚真格点，避免把单张平面的解析收缩误用作两端任意联合读数的上界。
