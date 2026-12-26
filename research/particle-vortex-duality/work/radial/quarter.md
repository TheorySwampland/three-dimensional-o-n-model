# 用楔的四分之一转动控制小双锥的径向能量

**研究推导，待复核。** 取[共形磁场 M](template.md)，$1/2<\Delta<1$。记 $\mathcal H$ 为以欧氏 $\tau>0$ 作准备的磁反射空间，$H$ 为正时间转移生成元。用[强局域磁代数](../../../ising-to-o-n/work/xy-cft/modular/local.md)的实时间实现，在开集 $O$ 内各形式自伴磁多项式作用于真空的实闭包记为 $E(O)$。设实时间为 $t$，空间坐标为 $(y,x)$。记
$$
 W=\{y>|t|\},\qquad O_r=\{|t|+\sqrt{y^2+x^2}<r\},\qquad 0<r<1 .
$$
单位球的磁径向空间记为 $\mathcal H_{\rm rad}$，伸缩用 $u^D$。把上半空间等距送到单位球的标量共形推前记为 $C$，取
$$
 c(\tau,y,x)=
 \left(1-\frac{2(\tau+1)}{(\tau+1)^2+y^2+x^2},
    \frac{2y}{(\tau+1)^2+y^2+x^2},
    \frac{2x}{(\tau+1)^2+y^2+x^2}\right).
$$
此处 $c(1,0,0)=0$，该点的微分为 $I/2$。下文所有推前对磁点都含局部倍率的 $\Delta$ 次幂，等距性由相应反射共轭给出。

## 结论

有
$$
  \boxed{\quad
   \big\|\big((2-r)/r\big)^D C e^{-H}v\big\|\le\|v\|,
                          \qquad v\in E(O_r).
  \quad}                                                           \tag{1}
$$
更一般地，记 $e^{isK}$ 为右楔的实 Lorentz 推进，$U_r$ 为下节的共形酉。则
$$
 \big\|\big((2-r)/r\big)^D C e^{-H}v\big\|
       \le \|e^{-\pi K/2}U_r^{-1} v\|
 \qquad\big(U_r^{-1}v\in\operatorname{Dom}e^{-\pi K/2}\big).
 \tag{2}
$$
$K$ 的符号使 $t\mapsto t\cosh s+y\sinh s$。证明只处理磁场。用它估计另一个场的投影，仍须知道投影落在什么实空间或满足什么角上界，见[法向流判据](normal.md)。

## 四分之一转动的图核心

取正欧氏时间、$y>0$ 内有限个互异磁点的准备向量 $[F]$，令 $\mathcal A$ 为它们的复线性包。用
$$
 R_u(\tau,y,x)=(\tau\cos u+y\sin u,\ y\cos u-\tau\sin u,\ x).
$$
则
$$
      e^{-uK}[F]=[R_u F],\qquad 0\le u\le\pi/2 .                   \tag{3}
$$
说明向量及其定义域。分离磁核实解析，见[格点解析图](../../../ising-to-o-n/work/ward/flux/chart.md)和[正向重构](../../../ising-to-o-n/work/os/time.md)。在 $\tau>0$ 的互异点列，反射平方的两组位置可分别改变，故准备向量按范数实解析。具体地，标量核的 Cauchy 估计给其泰勒系数向量的平方范数至多 $C^{2|\alpha|+2}$，可用自内积展开检验向量级数。先令各 $\tau$ 互异。由洛伦兹协变及正能量管域，$e^{isK}[F]$ 在小实 $s$ 上由 $R_{-is}F$ 的复化给出。此式也可用[实磁词的逐带延拓](../../../ising-to-o-n/work/xy-cft/modular/local.md#两端留白)，因原时间 $t=i\tau$，每个相邻虚时间差在同一推进下仍严格类时。两种全纯芽在 $s=0$ 相同。投到 $K$ 的任一有界谱带后，$e^{-uK}$ 在带上整解析，沿整条 $[0,\pi/2]$ 用实解析唯一性得到 (3) 的投影式。整个路径上各点始终有严格正欧氏时间。放大谱带即给定义域和 (3)。相等时间用原向量与终点向量的连续性及闭性取得。对每个给定词，区间还可向两端延长一点。

$\mathcal A$ 在 $\mathcal H$ 中稠密，因与其正交的向量同任意互异正时间点词的配对按实解析唯一性为零，随后用[点词稠密性](../../../ising-to-o-n/work/xy-cft/modular/local.md#两端留白)。它也是 $T=e^{-\pi K/2}$ 的图核心。设 $u$ 在图内积中正交于 $\mathcal A$。对每个 $v\in\mathcal A$，小实 $s$ 有 $e^{-sK}v\in\mathcal A$，由 (3) 及端点余量得 $z\mapsto e^{-zK}v$ 在实部近零的竖带内图范数全纯。故 $\langle u,e^{itK}v\rangle+\langle Tu,e^{itK}Tv\rangle=0$ 对全部实 $t$ 成立。Fourier 唯一性给复谱测度 $(1+e^{-\pi k})\langle u,E_K(dk)v\rangle=0$，它是有限测度。于是 $u\perp v$，证得核心。

只取两磁点的反对称组合 $A$ 时同一论证给出在其闭复张成 $\mathcal H_2$ 中的图核心。该空间约化 $K$，因为实推进对严格有序欧氏点词的作用是上述复化，在小参数下落在同一闭复空间；任意实推进由保持在管域中的实解析延拓得到。也可由 (3) 及各向量的局部全纯性直接得到不变性。共形推前 $U_r$ 及热半群同样保持这份空间。

## 上半空间中的因子分解

取将上半空间保到自身的实 Möbius 变换
$$
  g_r(\tau,y,x)=\left(\frac{2r\tau}{d},
                 r-\frac{2r(y+1)}{d},\frac{2rx}{d}\right),
      \qquad d=(y+1)^2+x^2+\tau^2 .
$$
记 $U_r$ 为其酉推前。另记 $T_a$ 为沿正欧氏时间平移 $a$，$L_\lambda$ 为全坐标乘 $\lambda$，$I$ 为关于原点的单位球反演。$T_a$ 作用为 $e^{-aH}$，$I$ 和 $L_\lambda$ 酉实现，故 $I T_{r/2} I$ 给出收缩。令
$$
     \rho=\frac{r}{2-r},\qquad \lambda=\frac{2}{r(2-r)},
           \qquad b_r=g_r R_{\pi/2} g_r^{-1}.
$$
有几何恒等式
$$
 T_1=(c^{-1}L_\rho c)\,(I T_{r/2} I)\, L_\lambda\, b_r .
 \tag{4}
$$
在时间轴上，$b_r$ 的作用为 $t'\mapsto(t'+r)/(1-t'/r)$，$IT_{r/2}I$ 的作用为 $t'\mapsto t'/(1+r t'/2)$，$c^{-1} L_\rho c$ 的作用为 $t'\mapsto(t'+1-r)/(1+(1-r)t')$。相乘得 $t'+1$。为检查横向作用，可取 $w=y+i\tau$，在 $x=0$ 平面有 $g_r(w)=r(w-1)/(w+1)$、$R_{\pi/2}(w)=iw$。从而 $b_r$ 为时间轴的分式变换在各含该轴平面中的保角延拓。具体地，$b_r$ 在 $x=0$ 上全纯、沿垂直此平面的微分为正倍率，故与由时间平移、伸缩及 $I$ 组成的同一轴向分式延拓相同。亦可直接代入上面各三维公式。作用于 $g_r$ 像下的第一象限时，各中间点的欧氏时间始终为正。

在 $v\in U_r\mathcal A$ 上，由 (3) 把 (4) 实现为
$$
   C e^{-H}v=\rho^D C\, U(I)e^{-rH/2}U(I)\, U(L_\lambda)\,
                   U_r e^{-\pi K/2} U_r^{-1}v .                   \tag{5}
$$
左侧有界，右侧最后的无界算子有上节的图核心，其余均为收缩。故等式延至 (2) 指定的定义域。$\rho^D$ 单射，用其在值域上的逆即得 (2)。这里没有把无界因子拆开后在全空间任意交换。

## 实双锥的读法

[磁楔的模几何](../../../ising-to-o-n/work/xy-cft/action/pair.md#有序词的实闭包)给 $\|e^{-\pi K}u\|=\|u\|$ 于 $u\in E(W)$。于是谱 Cauchy–Schwarz 给 $\|e^{-\pi K/2}u\|\le\|u\|$。只须再说明
$$
                         U_r E(W)=E(O_r).                           \tag{6}
$$
这里不要求双锥对偶。$g_r$ 令 $\tau=-it$ 后把 $W$ 双射到 $O_r$。例如令 $d_M=(1+y)^2+x^2-t^2$，则像点满足
$$
      r^2+{t'}^2-{y'}^2-{x'}^2=4r^2y/d_M,
                \qquad t'=2rt/d_M .
$$
结合原点附近的取向和逆分式公式可得所述区域。$g_r$ 是空间方向的特殊共形变换
$$
     h_s(X)=\frac{X+s|X|^2 e_y}{1+2sy+s^2|X|^2},\quad s=1,
$$
随后伸缩 $2r$、沿 $y$ 平移 $-r$。在 $0\le s\le1$，实时间换元 $|X|^2=y^2+x^2-t^2$ 的分母在楔内恒正。

给出在这条路径上通过实时间边值的理由。任一互异正欧氏点词 $u$ 在 $U(h_s)$ 下按范数光滑，记反自伴生成元为 $Y$。在严格有序的正时间磁词上，$\langle-Yu,[F]\rangle=\langle u,Y[F]\rangle$ 右侧就是对各点作 $h_s$ 在零处的推前微分。微分系数是坐标多项式，整个恒等式随有序时间延拓到正能量管域，再按[逐带边值](../../../ising-to-o-n/work/xy-cft/modular/local.md#两端留白)回到实时间。因而对每个实时间紧支光滑窗词的真空向量 $\Psi(F)$，
$$
         \langle-Yu,\Psi(F)\rangle
             =\left\langle u,\left.\frac d{ds}\Psi((h_s)_*F)
                                               \right|_{s=0}\right\rangle .
$$
右侧微分在真空向量范数中存在，平方用 Wightman 分布的连续性。将 $u,F$ 同时换成 $U(h_s)u,(h_s)_*F$，可用正时间点词的同一公式，左侧和右侧相加的导数使 $\langle U(h_s)u,\Psi((h_s)_*F)\rangle$ 恒定。稠密性给推前协变。实时间窗保持实，逆映射对每个紧支同样可用，故与实平移、伸缩一起给 (6)。代回 (2) 得 (1)。
