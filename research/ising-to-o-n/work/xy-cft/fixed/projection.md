# 一枚时间轴窗的一个实投影系数

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 的任一磁场聚点，分量二点为 $C\delta_{ij}|x-y|^{-2\Delta}$，$C>0$，没有接触项，$1/2<\Delta<3/2$。不要求高阶矩的伸缩律。[单窗因果反卷积](../modular/causal.md)在 $1/2<\Delta<1$ 已给出此类判据。这里改用同一实半轴上的分数次导数，给出投影常数并延至 $\Delta\ge1$，以便接[未知谱的单窗判据](outer.md)。证明只用时间轴的一次谱和过去锥实空间的平移包含。**无需全词锥标准，无需模对数，也不需要极限磁场已经不动。**

## 单个数

在开过去锥 $V^-=\{(t,y):t+|y|<0\}$ 上，记全体形式自伴光滑磁词真空向量的实闭包为 $E$，第一分量实一次空间为 $E_1$。$p$ 表对实内积的正交投影，$\langle\cdot,\cdot\rangle$ 的第二槽线性。选取一枚非零非负实光滑时间窗 $g$，紧支在 $(-\infty,0)$。置
$$
  \xi=\int g(t)\phi^1(t,0)\Omega\,dt,\quad
  \alpha=\Delta-1/2,\quad
  b=\sqrt{\pi C/\Gamma(2\Delta)},\qquad
  y(t)=\frac{b\Gamma(1+\alpha)}\pi
           \int_{-\infty}^0\frac{g(s)}{(t-s)^{1+\alpha}}ds
                                  \quad(t>0).
$$
一次窗由空间近似单位核给出，见[一次空间公式 (2)](word.md#一次空间的双曲时间)。有
$$
     q_*:=\|p_{E_1} i\xi\|^2
                =\|\xi\|^2-\int_0^\infty y(t)^2dt .
$$
若
$$
 \boxed{\quad
     |\Im\langle\xi,P\Omega\rangle|^2
                            \le q_*\|P\Omega\|^2
     \quad\text{对每个支在 }V^-\text{ 内的形式自伴磁词多项式 }P,
 \quad}                                                             \tag{1}
$$
则该场的全部磁矩共形，场律伸缩协变。这是 $\|p_E i\xi\|^2=\|p_{E_1}i\xi\|^2$ 的等价写法，因投影系数的下界由包含给出。只须在各词长上用一张稠密表。谱和二点中的 $C$ 使用同一个分量。可选 $g$ 为[轴窗二点检验](axis.md#只读时间轴的试验)的非负窗向严格过去的任一平移。原窗用一枚非负非零光滑窗的两种宽度的自相关相加即可。

## 两个半轴恰好正交

记 $\mathcal A$ 为第一分量全部时间轴窗的复闭张成。用 $\widehat f(E)=\int f(t)e^{itE}dt$。由[轴谱](../modular/axis.md#时间轴谱)，
$$
       \|\xi_f\|^2=\frac C{\Gamma(2\Delta)}
                         \int_0^\infty E^{2\alpha}|\widehat f(E)|^2dE,
               \qquad \xi_f=\int f(t)\phi^1(t,0)\Omega\,dt .
$$
定义 $\mathcal A$ 到 $L^2(\mathbb R,dt;\mathbb R)$ 的实等距 $U$，在正频率上规定
$$
              \widehat{U\xi_f}(E)=b(iE)^\alpha\widehat f(E),
                    \qquad E>0,                                    \tag{2}
$$
负半轴以 Hermitian 对称补足，复幂取主值。Plancherel 公式给等距，时间平移对应通常的实平移，乘 $i$ 对应频率乘 $i\operatorname{sgn}E$。

设 $A_-$ 为过去时间轴实窗的实闭包。则
$$
      U A_-=L^2(\mathbb R_-;\mathbb R),\qquad
      U\overline{\{ i e^{-i\pi\Delta}\xi_f :
                           f\in C_c^\infty(\mathbb R_+;\mathbb R)\}}
                    =L^2(\mathbb R_+;\mathbb R).                    \tag{3}
$$
确实过去实窗在整根频轴上的乘子为 $(iE)^\alpha$，未来一项则为 $(-iE)^\alpha$，因 $i e^{-i\pi\Delta}=e^{-i\pi\alpha}$。后者的支撑性可先对 $\epsilon>0$ 使用 $(\epsilon-iE)^{\alpha-1}$，即与
$$
              \mathbf1_{t>0} e^{-\epsilon t} t^{-\alpha}/\Gamma(1-\alpha)
$$
卷积，再作用 $\epsilon+\partial_t$，最后在二次范数送 $\epsilon\downarrow0$。为得满性，对任意正时间实光滑紧支 $h$，先将 $\widehat h$ 乘 $(\epsilon-iE)^{-\alpha}$。得到的实窗仍支在正半轴内，是 Schwartz 窗，由上述同类卷积即可验证。可在该半轴内光滑截断再恢复。乘回 $(-iE)^\alpha$ 并令 $\epsilon\downarrow0$，由模至多一和逐点收敛得到 $h$。过去半轴取时间反演即可。这同时给 $U$ 的满性。

由二点的类时相位，$e^{-i\pi\Delta}\xi_f$ 对每个未来实窗 $f$ 属于 $E_1$ 的辛补，即与 $E_1$ 配对虚部为零。这可在严格分离的类时点直接取[式 (3) 的二点边值](word.md#一次空间的双曲时间)，再涂抹。故 (3) 的第二块与 $E_1$ 实正交，第一块已包含在 $E_1$ 中。这说明 $p_{E_1}$ 限到 $\mathcal A$ 正好是 $U$ 坐标中的负半轴截断，尽管 $E_1$ 本身允许离开轴的实窗。

在正时间 $t$，$U i\xi$ 等于开头的 $y(t)$。确实在 (2) 乘 $i\operatorname{sgn} E$，加 $e^{-\epsilon|E|}$ 后作 Fourier 反演。在 $t-s>0$ 处，正半轴给
$$
     \frac b\pi\Re\frac{i e^{i\pi\alpha/2}\Gamma(1+\alpha)}
                         {(\epsilon+i(t-s))^{1+\alpha}},
$$
并已计入负半轴的共轭。送 $\epsilon\downarrow0$ 得所称核，因 $g$ 支在严格过去，分母有正余量。于是得到 $q_*$ 的公式。

## 余项的全部未来平移

将 $y$ 在负时间置零。它在 $L^1\cap L^2$ 内，且
$$
        y(t)=\int_0^\infty e^{-rt}d\nu(r)\quad(t>0),\qquad
        d\nu(r)=\frac b\pi r^\alpha
                          \int_{-\infty}^0 g(s)e^{rs}ds\,dr .
$$
$\nu$ 为有限正测度，在任一严格正频段有正质量，$\int r^{-1}d\nu<\infty$。在闭上半平面有
$$
        h(z)=\widehat y(z)=\int\frac{d\nu(r)}{r-iz},
                   \qquad |h(z)|\ge\frac{c_g}{1+|z|}.                \tag{4}
$$
所有被积数的实部为正，虚部同号，故和的模至少为模的和乘 $1/\sqrt2$。仅取 $1\le r\le2$ 即得下界。

断言 $y(t-u)$，$u\ge0$ 的实闭张成为整个正半轴的实 $L^2$。给定整数阶任意的光滑紧支实 $f$，支在正时间，$\widehat f(z)/h(z)$ 在开上半平面全纯，闭半平面连续，且一致快降，由 (4) 及分部积分可见。它在边界的逆 Fourier 变换 $k$ 是实 $L^2$ 函数，支在 $[0,\infty)$，对负时间向上闭合大半圆即可。于是 $f=k*y$。用正时间紧支 $L^1\cap L^2$ 实核在 $L^2$ 中逼近 $k$，因 $y\in L^1$ 仍有卷积的 $L^2$ 收敛。每个这样的卷积都在所称实闭张成内，证明断言。

## 传至磁词

(1) 给 $p_E i\xi=p_{E_1} i\xi$，因嵌套实投影的平方范数差就是投影差的平方范数。故 $U^{-1}y$ 与 $E$ 实正交。$E$ 在每个过去平移下保持在自身内，因而对 $U^{-1}y$ 作任意未来平移仍实正交。由刚证断言和 (3)，$e^{-i\pi\Delta}\xi_f$ 对每一枚未来实窗都落入 $E$ 的辛补。

同样允许把轴起点平移入未来锥。取趋于锥尖的正时间近似单位窗，再将它的起点移到任一严格未来点，便在该点得到与每一过去锥光滑磁词配对的相位。此处点值存在，因固定词的真空向量有任意阶时间能量矩，一次点腿的能带范数只有多项式增长，见[单窗相位的最后一步](word.md#同一枚轴窗的取等)。把过去锥尖平移到单位双锥的上端点，得到[单外腿检验 (1)](../modular/phase.md#一枚外腿)。由[全部指数的光锥薄层删除](word.md#允许删去光锥薄层)和[全词传递](word.md#同一枚轴窗的取等)，即得本页结论。

因此在[整段平静的全列判据](word.md#全列选择只用一个轴窗)中，纯幂二点上的全词角上界可以直接换成本页 (1)。取过去锥的递增双锥穷竭时，只要每个小双锥的全词实投影不超过同一个 $q_*$ 即足够。不要求将模能量在整个过去锥上取极限。本页没有从原格角势直接证明 (1)。
