# 三球面上的有界截断与运动差

**固定共形聚点上的条件推导，待复核。** 取[短闭链的条件核检验](../rayleigh/atomic.md#单步和整段的假设)及[三球面上的短链](../rayleigh/group.md#逐样本的短链)。本页把补孔改成一次对三、四两种次数共同的链映射。于是两个端面可用同一份随机三余链读数。结合[真实场上的共形平均](action.md)，对整球积分可在扣掉同一随机常数后作有界截断，截断后有真实多项式矩，端面差的检测不变。没有取得逐点的三余链矩界。

## 条件和结论

固定[四余链](../comparison/star.md#循环与得分) $w$ 及[固定数目宏观块](../rayleigh/cone.md#固定分块和几何)的 $V,M,d$，令 $1<p\le2$ 满足
$$
   \|w\|_{p,\max}\le C N^C,\qquad
   \|\delta w\|_{p,\max;\, |S|\le d}\le C e^{-c N}.                 \tag{1}
$$
范数取上端实际边缘再对位置取最大值，$S$ 为孔与活动位置之并。假设[伸缩指数检验 R37 (1)](../rayleigh/atomic.md#单步和整段的假设)，仍只在[前缀附近的固定叶 (7)](../rayleigh/cone.md#使用的固定叶只需靠近某个前缀)使用。必要时将该前缀中允许少掉的数目增为 $d$。此检验还待证明。

取球面链参数 $L,R$ 是 $N$ 的充分大固定幂，$s_a=e^a/(LR)$，$0\le a\le\ell$，$\ell$ 固定。$h$ 是足够小的固定负幂。对固定 $O\in SO(3)$，写 $C_a^h$ 为[球面参数 (5)](../rayleigh/group.md#用单位四元数封口)上的离散三链，参数格点各自独立抽表，用 $\zeta$ 表这些私有数。记
$$
      C_a^h(\Phi,\zeta),\qquad
      \partial P_{0,\ell}^h=C_\ell^h(\Phi,\zeta')-C_0^h(\Phi,\zeta)
$$
为两端三链和相连的短四链的边界，$\zeta,\zeta'$ 独立，四链内部照原来的剖分独立补数。其它短路径也将用同一约定。

**结论。** 存在与 $\Phi,\zeta,\zeta'$ 独立的随机三余链 $\beta$，实数 $m=m(\beta,O)$，以及固定 $\eta>0$，令
$$
  B_a(\Phi,\zeta)=\langle C_a^h(\Phi,\zeta),\beta\rangle,\quad
  B_a^\flat=[B_a-m]_{-D}^{D},\qquad D=\exp(N^\eta).
$$
方括号表示截断到指定区间。则在全部随机性下，
$$
 \begin{aligned}
  \|B_a^\flat\|_p&\le C N^C,\qquad
    \Pr\{ B_a^\flat\ne B_a-m\}\le C e^{-c N^\eta},\\
 \big\|B_\ell^\flat(\Phi,\zeta')-B_0^\flat(\Phi,\zeta)
                    -\langle P_{0,\ell}^h,w\rangle\big\|_u
                &\le C_u e^{-c_u N^\eta}\qquad(1<u<p).
 \end{aligned}                                                     \tag{2}
$$
第一行对任意固定 $a$ 一致，第二行也可换成 $0$ 到任意 $a$ 的短链。给定足够大的固定共形参数紧集，亦可在第一端对真场作沿固定有界光滑路的共形运动，第二端取相应移动场，中间取同一路径对应的四链。此时两端所用的 $m,\beta,O$ 相同。只需该路有共同的有限阶光滑性界。

由[高带测试 (7)、(12)](../rayleigh/group.md#在北点读回维三值)，取所用有限组 $F$，$F_L=F(\Phi^{D_{1/L}})$，则
$$
    \int_{SO(3)} E\big[F_L\,(B_\ell^\flat-B_0^\flat)\big]\,dO
                  =\tfrac{\ell}{3}I_{j_3^B H}(F)+o(1).             \tag{3}
$$
$F_L$ 有一切固定矩，故 (2) 的降矩不影响 (3)。

## 三、四两种次数的共同补孔

设 $\mathfrak h$ 为从最后一位起按预定次序依次擦到中心的[乘积同伦](refine.md#一枚母块)，故 $\partial\mathfrak h+\mathfrak h\partial=1$ 在正次数。按[连续填孔](../relative/refill.md#同一个填孔算子)，$\partial=U-D_{\rm lo}$。记 $\pi_j$ 为只留下 $|S|=j$ 的链投影。$j=M,M-1,\ldots,d+1$ 依次取[共用一个锥顶值的随机算子](../rayleigh/accept.md#共同质量) $\mathcal K_j$，同一 $j$ 的所有面共享各自的取值，各套算子在开始前抽好，按次数从零到五构造，其它次数置零。令
$$
          T_j=1+\partial\mathcal K_j\pi_j+\mathcal K_j\pi_j\partial,
             \qquad T=T_{d+1}\cdots T_M .
$$
每个 $T_j$ 总与边界交换，无论抽样有无失败。对 $|S|\le d$ 的输入为恒等。对 $|S|\le j$ 的输入，位置 $|S|<j$ 保持不动，位置 $|S|=j$ 的项 $b$ 变成
$$
           U\mathcal K_j b+
                (1-D_{\rm lo}\mathcal K_j-\mathcal K_jD_{\rm lo})b .
$$
成功原子的后一项为零。此式没有对已经失败且 $|S|>j$ 的项作任何约定，直接按 $T_j$ 的定义作用即可。

对任意满上端四链 $P$ 有 $TP=P$，故
$$
          P=\partial T\mathfrak h P+ T\mathfrak h\partial P .
$$
定义 $\beta$ 为 $(T\mathfrak h)^*w$ 在三次的限制，得到逐样本等式
$$
       \langle P,w\rangle-\langle\partial P,\beta\rangle
                          =\langle T\mathfrak h P,\delta w\rangle . \tag{4}
$$
这里不要求 $P$ 本身闭合。$\beta$ 在每个固定 $N$ 只需在有限表上定义，未对异常输入付统一矩界。

将 (4) 用在上文的短路径上。对球面参数中的运动与伸缩端路径，均有
$$
         \|\langle P,w\rangle\|_p\le C N^C                           \tag{5}
$$
其中可将 (1) 的原指数略降后才定 $p$。确实离散链逐项只用同一个单纯形相邻顶点的表，每块各读一次。由[顶点密度估计 (11)](../rayleigh/group.md#逐样本的短链)以任意固定高矩上盖密度，再用 Hölder 及多项式项数即可。在共形运动中，参数作用从 $g D_{s_a} O$ 变为 $\gamma(u)g D_{s_a} O$，$\gamma$ 在固定紧集，故参数导数上盖只多固定常数，(11) 证明仍适用。路径分段时接点三链的赋值必须共用，两个最终端点可以独立。取中间细分宽度至多 $h$，长度短时最后一段可更短。

按[逐次提高阈值 (4)–(6)](../rayleigh/atomic.md#一阶误差不累乘密度)，存在固定 $\gamma_*>0$，使某事件 $\mathcal G_P$ 满足
$$
    \Pr(\mathcal G_P^c)\le e^{-N^{\gamma_*}},\qquad
   m_{p'}\big(E[\mathbf1_{\mathcal G_P}|T\mathfrak h P|]\big)
                         \le \exp(C N^{1/2}),\qquad p'=p/(p-1).
$$
事件取为从 $P$ 每枚原子及其 $\mathfrak h$ 输出出发，在上述取锥递归中均未失败。只在全成功分支计数时每层就是 $U\mathcal K_j$。原始未定位置在前缀外和原始活动四位，之后仍只按[固定叶的限制 (7)](../rayleigh/cone.md#使用的固定叶只需靠近某个前缀)增长。首次失败概率用该步以前的平均计数密度，故 (11) 对输入的任意固定阶矩已够。这一步使用短路径的原子计数，不使用边界闭合。

在 $\mathcal G_P$ 上，$T\mathfrak h P$ 只在 $|S|\le d$ 处非零。故由 (1) 和 (4)，进一步减小 $\gamma_*$ 后，
$$
      \Pr\left\{\left|\langle P,w\rangle
                      -\langle\partial P,\beta\rangle\right|
                             >e^{-c_1N}\right\}\le e^{-N^{\gamma_*}}
                                                                    \tag{6}
$$
于充分小的 $c_1>0$ 成立。这仍然只是单一预定路径的结论。

## 先截断再用谱隙

令 $g$ 为[共形平均 (1)](action.md#结论)的随机步。固定 $O,\beta$，以 $\Phi$ 和独立私有数 $\zeta$ 为底空间，取 $B_0$ 的中位数 $m$，可取分布函数的左分位点。对 $0<\eta<\gamma_*$，以同一常数 $m$ 把所有端点的读数截到 $[-D,D]$。走 $g$ 时使用分段光滑路径并独立重抽终点私有数。由 (5)–(6) 和截断的一致 Lipschitz 性，
$$
 E_{\beta,\Phi,\zeta,\zeta',g}
       |B_0^\flat(\Phi^g,\zeta')-B_0^\flat(\Phi,\zeta)|^p
                       \le C N^C+(2D)^p e^{-N^{\gamma_*}} .
$$
这里先对 $g$ 的给定参数及所选路径用 (6)，再积分参数。所有路径统一的只是概率上界，没有要求同一份 $\beta$ 在整族路径上一致成功。

对 $Z_\pm=((\pm B_0^\flat)_+)^{p/2}$，固定 $\beta,O$ 后零值概率至少一半，所以
$E Z_\pm^2\le2\operatorname{Var} Z_\pm$。由[二阶共形平均 (2)](action.md#结论)及 $p/2\le1$，
$$
    E_{\Phi,\zeta}|B_0^\flat|^p\le
     C E_{\Phi,\zeta,\zeta',g}
             |B_0^\flat(\Phi^g,\zeta')-B_0^\flat(\Phi,\zeta)|^p .
$$
再对 $\beta$ 平均，得到端点零的多项式矩。用同一份截断及 $0$ 到 $a$ 的短路径，再由 (5)–(6) 得到其余端点的矩。故任一端点被改动的概率至多 $C N^C D^{-p}$。

最后要把 (6) 升至 (2)，先取不等式中的好事件且两端都未截断，此时误差至多 $e^{-c_1N}$。补集的概率至多 $C e^{-c N^\eta}$，其上使用刚证的两份截断读数矩与 (5)，降至 $u<p$ 即可。这里从未在坏记录上取截断前端点的矩。

$\beta$ 对定位在三球面某一小片的单独项可能很大。因而 (2) 尚不能套用[单一局部核的两个端点相消 (10)](../rayleigh/group.md#在北点读回维三值)。若要由 (3) 得到零读数，仍须建立其中的局部控制或给出另一个端点消去。
