# 整张时间薄板中的整体能量

**条件定理，研究推导待复核。** 取[局部平移的应力积分](charge.md)中的 W、H、(P)，或 W 和 U。令 $H_0$ 为磁场的物理时间生成元，$M$ 为[原磁场局域代数](../modular/local.md)。任一 $\delta>0$ 有
$$
            \boxed{\qquad
             M\big(\{(t,y):|t|<\delta\}\big)
                       =\mathcal L(\mathcal H).
             \qquad}                                                \tag{1}
$$
该式对任意紧支光滑类空图 $t=b(y)$ 的同宽邻域亦成立，即 $b\in C_c^\infty(\mathbb R^2)$、$|\nabla b|<1$ 时把 $|t|$ 换成 $|t-b(y)|$。还可把邻域换成包含下面所用通量支撑的开集。证明中所有时间平移酉都在该薄板上由应力的有界算子生成。这里只得到整个空间的等式，未得[有限双锥的时间片条件](../energy/diamond.md#从一点到任意薄的时间片)。

## 固定时间窗的真空费用

取 $g\in C_c^\infty(\mathbb R)$ 实，$\int g=1$，支撑在 $(-\delta,\delta)$，取 $\chi\in C_c^\infty(\mathbb R^2)$ 实，在原点的邻域恒一，写
$$
      \chi_R(y)=\chi(y/R),\qquad
      Q_R=\int g(t)\chi_R(y)T_{00}(t,y)\,dt\,d^2y .
$$
采用[带迹应力二点式 (3)](../separated/curl.md#带迹应力的二点分离与严格自旋二信号)中的 $A,B$。这两项是带迹应力自己的二点系数，非磁四点中的 $B$。对每个固定非负整数 $k$，
$$
 \boxed{\qquad
   \lim_{R\to\infty}\frac{R^2}{\log R}
                      \|(1+H_0)^k Q_R\Omega\|^2
       =\frac{A+4 B}{768\pi}
                         \int_{\mathbb R^2}|p|^4|\widehat\chi(p)|^2\,d^2p .
        \qquad}                                                     \tag{2}
$$
Fourier 变换在正变换中不带 $2\pi$ 因子。尤其不需要把时间窗扩大到盒半径。

确实，写 $r^2=\tau^2+|y|^2,\ \tau>0$。直接微分有
$$
    \Delta_y^2 r^{-2}
          =64r^{-6}-384\tau^2r^{-8}+384\tau^4r^{-10}.
$$
代到欧氏二点，得到
$$
   \langle T^E_{00}(\tau,y)T^E_{00}(0)\rangle
                   =\frac{A+4B}{384}\Delta_y^2 r^{-2}.
$$
而
$$
           r^{-2}=\frac1{2\pi}
               \int_{E>|p|}e^{-\tau E+i p\cdot y}
                       \frac{dE\,d^2p}{\sqrt{E^2-|p|^2}} .
$$
先取 $y=0$ 积分即得常数，纯虚 $y$ 且 $|\Im y|<\tau$ 时由实 Lorentz 变换得到，再延拓至实 $y$。由于[时间指标因子](wightman.md#时间约定和能量块)在两个 $00$ 上共为一，谱密度就是右端密度乘 $(A+4B)|p|^4/384$。所用正热隙等式唯一决定真空谱，不涉及给欧氏二点在重合处另添分布。

因此 (2) 左端取极限前，等于
$$
 \frac{A+4B}{768\pi}
   \int |p|^4|\widehat\chi(p)|^2
           \frac{J_k(|p|/R)}{\log R}\,d^2p,\qquad
 J_k(s)=\int_s^\infty
         \frac{(1+E)^{2k}|\widehat g(E)|^2}
                                        {\sqrt{E^2-s^2}}\,dE .
$$
当 $s\downarrow0$，$J_k(s)=\log(1/s)+O_k(1)$。在 $E\le1$ 以一替换分子，只损失 $O_k(E)$，主项积分是 $\operatorname{arcosh}(1/s)$。$s$ 远离零时由快速衰减有一致界。按 $|\log |p||$ 的可积性及 $\widehat\chi$ 的快降得到 (2)。

## 在磁词核心上逼近

对任意紧支光滑磁词 $X=X_1\cdots X_j$，固定 $g$ 后，在足够大的 $R$ 上[平移交换式 (1)](charge.md#实时间局部平移的应力积分)给
$$
              (Q_R-H_0)X\Omega=X Q_R\Omega .
$$
右边按 $\mathcal D_\infty$ 每份图范数趋零，因 $X$ 在该域上连续，且有 (2)。这些磁词的线性张成为 $H_0$ 的核心，由[光滑能量域的稠密性](../modular/local.md#两端留白)得到。特别 $Q_R$ 在该核心上收敛到 $H_0$。

再考虑图 $b$。定义
$$
   Q_R^{\,b}=\int g(t-b(y))\chi_R(y)
    \left(T_{00}(t,y)+\sum_{j=1}^2(\partial_j b)T_{j0}(t,y)\right)
                                   dt\,d^2y .
$$
当 $R$ 足够大时，它与 $Q_R$ 在 $\mathcal D_\infty$ 上相等。事实上令 $G'=g$，$G$ 在负无穷远为零。将
$\partial_t T_{00}-\sum_j\partial_jT_{j0}=0$
对紧支光滑函数 $G(t-b(y))-G(t)$ 测试即可，因 $\chi_R$ 在其空间支撑上恒为一。故所需通量也可完全支在弯曲的薄板中。

## 从从属的闭算子得到时间平移群

用 $S$ 表上文的任一种薄板。按[同区从属](affiliation.md)，$Q_R^{\,b}$ 在 $\mathcal D_\infty$ 上的闭包 $A_R$ 是从属于 $M(S)$ 的闭对称算子。允许 $b=0$。令
$$
       F_{R,n}=\mathbf1_{[0,n]}(|A_R|),\qquad
       D_{R,n}=\tfrac12\big(A_R F_{R,n}+(A_R F_{R,n})^*\big).
$$
这是 $M(S)$ 中的有界自伴算子。对每个 $\psi\in\mathcal D_\infty$，先固定 $R$ 送 $n$，则
$D_{R,n}\psi\to Q_R^{\,b}\psi$，因第二项在此域上等于 $F_{R,n}A_R\psi$。在磁词中选取可数的 $H_0$ 核心，沿整数 $R$ 用对角法选 $n(R)$，使 $D_R=D_{R,n(R)}$ 在此核心收敛到 $H_0$。于是 $D_R$ 强预解收敛到 $H_0$。具体只须在稠密的 $(H_0\pm i)$ 核心像上应用预解式恒等式及其范数界。故全部时间平移 $e^{itH_0}$ 均在 $M(S)$ 内。上述操作没有要求 $A_R$ 本身自伴。

在平板情形，任意紧支磁测试可用时间分割写成有限个薄板内测试的时间平移之和。各测试的磁场因而从属于 $M(S)$，在公共核心上求和即得所有磁测试的指数也在其中。可先选阶 $\sigma\in(1,1/\Delta)$ 的 Gevrey 分割，求和的本质自伴性及磁代数生成用[联合整向量](../modular/local.md#联合整向量)。对图 $b$，各点附近同样可把一个足够小的开球沿时间移进所给薄板，在紧集上只需有限个球。故 $M(S)$ 包含所有局域磁代数。

为说明全局代数的不可约性，若 $V$ 与所有局域磁代数交换，则也与刚得到的时间平移酉交换。零能量空间只有真空，因谱锥使零能量同时有零动量，且[真空唯一](../../os/field.md)。所以 $V\Omega$ 是 $\Omega$ 的常数倍，由真空循环得 $V$ 为标量。这证明 (1) 及其所述变体。

仅用尺度计数会给两个空间维度上的体积费用。这里决定整体时间片的是二点中全部四次导数都能放在空间截断上。若把大半径改成固定半径，(2) 不再提供一个趋零的真空向量，局部问题仍需其它方法。
