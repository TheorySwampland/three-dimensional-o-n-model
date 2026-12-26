# 平方倒数高斯极限中普通桥的分离时间标记

**研究推导，待复核。** 三维最近邻零场自由 XY，固定 $\beta_\chi$。这是[未删图长区间](flat.md#只有高斯场的长区间)中实际普通桥的时间问题。采用[高斯磁端的链公式](../../non-gaussianity/branch/chain.md#规范)的 $g(R),b(R),X,D,Z,U$，取磁场高斯的一个分离极限。假设
$$
      b(l)\le C(R/l)^2 b(R)\qquad (1\le l\le R) .
$$
即原来的近纪录指数取到二。由[近纪录的普通历史](../../non-gaussianity/twoplane/regular.md)，有 $g(l)\lesssim(R/l)^2g(R)$，分离极限有 $G(t)\lesssim t^{-2}$、$K(te_1)\lesssim t^{-4}$ 于 $0<t\le1$。不要求精确齐次，取普通磁窗的端点为两种实分量的线性组合，$D_i$ 为真实时间切口所用的实二荷分量。以下只处理分离点。

## 结论

按该文的可分质量空间、$Y_m(r)=e^{-mr}/r$、实对称核 $A_D(m,n)$ 的记号，有
$$
 \begin{aligned}
   \operatorname{cum}(X(a),X'(b),D_1(x_1),\ldots,D_k(x_k))
       &=\sum_{\pi\in\mathfrak S_k}
       e_X^{\mathsf T}Y(r_0) A_{D_{\pi(1)}} Y(r_1)
            \cdots A_{D_{\pi(k)}}Y(r_k)e_{X'},\\
    \int_{[0,M]^2}\|A_D(m,n)\|_{\rm HS}^2\,d\varrho(m)d\varrho(n)
       &\lesssim M^2,\qquad
    \int_{[0,M]}\|e_X(m)\|^2 d\varrho(m)\lesssim M
                                      \qquad(M\ge1).
 \end{aligned}                                                       \tag{1}
$$
$r_j$ 是 $a,x_{\pi(1)},\ldots,x_{\pi(k)},b$ 依次相邻的欧氏距离。特别，连接两个磁端并保留全部真实时间标记时，尚可用质量空间上的单条链。这里 $K$ 已径向，但不证明任意多个纯二荷标签共同旋转不变。指数二在[原有转角归纳](../../embedding/association/harmonic-complete.md#任意位置的二荷与连续空间旋转)的中间两个插入上恰会达到频率四，不能直接沿用该归纳。

## 正谱的角扇区

用[两标签的有限角轨道](../../embedding/association/harmonic-orbit.md)及[局域高斯交换子](../../non-gaussianity/branch/bracket.md)的构造。它们在指数二给全部词的温和实时间边界、完整闭前锥谱、局域交换和共同词域。每个固定词在同时洛伦兹变换下的线性张成有限维，对任一固定坐标推进 $\Lambda_s$ 是有限个 $e^{js}$ 的线性组合，$j$ 为整数。具体由欧氏角的有限 Fourier 级数把常系数微分方程带到边界，见[有限轨道证明 (3)](../../embedding/association/harmonic-orbit.md#带到实时间)。原始词的 $j$ 为四的倍数，因为相应坐标面的实角有周期 $\pi/2$。这里说的是分布等式。

取任一实二荷分量 $D$。它的实时间二点谱为闭前锥内正测度 $\nu$，由正深度 $1/M$ 处的轴值，
$$
                   \nu\{p^0\le M\}\lesssim M^4 \quad(M\ge1).
$$
在锥顶无原子，由[真空方向唯一](../../embedding/association/harmonic-limit.md#反射空间与谱)及场已中心化。对空间旋转群平均得到 $\bar\nu$。有 $\nu\le C\bar\nu$，因为对非负测试，空间转动读数是非负三角多项式，最高频率有固定上界，故每一 Fourier 系数受常数项控制。特别每条非零光线均为 $\nu$ 的零测集。

若紧集 $B$ 上 $p^0+p^1\ge c>0$，则 $s\to+\infty$ 时 $\Lambda_s B$ 落在能量至多 $C_B e^s$，空间方向宽度至多 $C_B e^{-s}$ 的扇区，取推进符号使 $p^0+p^1$ 乘 $e^s$。于是
$$
                      \nu(\Lambda_s B)\lesssim_B e^{3s}.
$$
对支在该区域内的固定光滑测试，这排除 $e^{js}$ 中 $j\ge4$ 的各项。各项本身都是有限多份推进测度的线性组合，故不会只支在例外光线上。负向同理。两个坐标推进及其生成的连通洛伦兹群都保持 $\nu$。内部旋转及共轭给出两种实分量的全部二点协变性。返回正深度得径向 $K$。

## 最多两枚二荷时的全部混合词

先取原磁场为高斯场族 $\mathcal X$。下一节将逐次扩大它。每阶段都满足下列性质。

1. 全部高斯槽均来自[交换子线性空间](../../non-gaussianity/branch/bracket.md#实时间上的结论) $\mathfrak v$，逐场自伴，彼此及与两种 $D$ 类空局域。它们的共同真空矩在同时洛伦兹变换下不变。
2. 含任意有限个这些槽与原始槽的词仍为温和分布，满足平移谱条件，同时推进时是一组有限个 $e^{js}$ 的线性组合。

原始阶段的第一项用磁高斯和磁二点的标量谱。给定这两项，含 $\mathcal X$ 及至多两个 $D$ 的词都在同时洛伦兹变换下不变。这里先在全部测试支撑两两类空分离时证明。取实测试，设 $B$ 为所有高斯槽的乘积，$A$ 为一个二荷槽。下标 $s$ 表示把每个测试同时推进，不预设有在整个词域实现推进的酉算子。因各算符在此相互交换，
$$
       \|A_s B_s^l\Omega\|^2
             \le\|A_s\Omega\|\,\|A_s B_s^{2l}\Omega\|,\qquad
       \|A_s B_s^l\Omega\|^2
             \le\|A_s^2\Omega\|\,\|B_s^{2l}\Omega\|
                              \qquad(l\ge1).
$$
第一式反复用任意次，最后用第二式。右侧只有 $\|A_s^2\Omega\|$ 可能随 $s$ 增长，至多是固定指数增长，反复开根使其指数任意小。故对每个 $\epsilon>0$，
$$
                \|A_s B_s\Omega\|\le C_\epsilon e^{\epsilon|s|}.
$$
另一枚二荷放到左向量，只须用其不变的二点范数。一枚或零枚的情形更直接。由第二项的有限指数和，所有非零模消失。对原词与变换词的差逐相邻位移用单侧谱边界唯一性，就将此非空开集上的等式延至全体实时间词。两坐标推进即够。

## 只在下一层一粒子空间上作推进

采用[一根腿的推进](../../non-gaussianity/branch/boost.md)的
$\mathfrak h_1=\overline{\mathfrak v\Omega}$、二粒子投影 $Q_2$ 和 $\Gamma_D=\sqrt2 Q_2 D(0)\Omega$。在有界能量切片该向量有意义，满足
$$
      \|\mathbf1_{E_1+E_2\le M}\Gamma_D\|^2\lesssim M^4
                                 \qquad(M\ge1).                     \tag{2}
$$
平移保持各粒子层，故只用二点正谱即可。取一枚 $X\in\mathcal X$，第一腿投到 $\mathfrak h_X=\overline{\{X(f)\Omega\}}$，写作 $\Gamma_{X,D}$。令 $\mathcal L$ 为 $\mathcal X$ 的一粒子向量及全部
$$
                 [X'(u),D'(y)]\Omega,\qquad X'\in\mathcal X
$$
经联合测试后的闭线性张成。它包含在 $\mathfrak h_1$ 中。由上一节至多两个 $D$ 的结论，这些向量上有同时作用于各测试的酉洛伦兹表示，与平移按通常方式交织。因为其 Gram 矩只用到两枚 $D$，零范数关系被保持。$\mathfrak h_X$ 是其不变子空间。

第一腿落在 $\mathfrak h_X$ 后，第二腿实际在 $\mathcal L$ 内，且 $\Gamma_{X,D}$ 在这两腿共同推进下不变。为免调用整空间的洛伦兹作用，说明这两个断言。向量分布
$$
                   [X(y+\xi),D(y)]\Omega                            \tag{3}
$$
的 $\xi$ 频率取 $e^{-{\rm i}p\cdot\xi}$、$p$ 在正能锥且离开零的一段。此时最右为 $X$ 的项由谱条件消失。余项与任意 $V\Omega,\ V\in\mathfrak v$ 的配对就是[第一腿收缩 (7)](../../non-gaussianity/branch/boost.md#对一根腿应用快度引理)，第二腿带共同平移 $\mathcal T(y)$。这是因为 $X$ 与 $V$ 的对易子为常数，$\langle D\rangle=0$。同一推导可保留任意 $y$ 测试，即在第二腿乘其平移 Fourier 乘子，不必先令该乘子为一。由于 (3) 已在 $\mathfrak h_1$ 中，由稠密性识别向量。选择第一腿任意这种频率测试及第二腿任意有界能量截断时，这些收缩都在 $\mathcal L$ 中，并依 (3) 的协变性按第二腿变换。第一腿的标量质量壳测度在原点无原子，以上测试在每个有界能量带稠密，便得两项断言。

仍令紧动量片 $B$ 满足 $p^0+p^1\ge c>0$。取第二腿能量至多 $L$ 的向量 $\psi=V\Omega$，以
$B_\psi(p)=\langle\psi,\Gamma_{X,D}(p;\cdot)\rangle$ 表第一腿的质量壳系数。将[平分推进 (8)](../../non-gaussianity/branch/boost.md#对一根腿应用快度引理)再限制角宽，得
$$
 \begin{aligned}
      \int_B |B_\psi(\Lambda_s p)|^2\,d\mu_X\,d\sigma_m
        &\le\|\psi\|^2
            \|(\mathbf1_{\Lambda_s B}\otimes\mathbf1_{E_2\le L})
                                      \Gamma_{X,D}\|^2\\
        &\lesssim_{B,L,\psi} e^{3s/2}\qquad(s\to+\infty).
 \end{aligned}                                                       \tag{4}
$$
确实共同施加 $\Lambda_{-s/2}$ 后，两腿总能量至多 $C e^{s/2}$，而第一腿在宽 $C e^{-s/2}$ 的空间方向扇区内。总范数平方在同时空间旋转下不变，所以 (2) 还可乘此扇区的相对角宽。对负向推进取 $p^0-p^1\ge c$ 即可。

由[复快度引理 (5)](../../non-gaussianity/branch/boost.md#一个复快度引理)，$B_\psi(\Lambda_s p)$ 是 $e^{js}$ 的有限和。引理只用类空局域、两种成序的相反单边谱和温和性，两者的证明同原文 (6)–(7)。现在 $3/2<2$，故 (4) 排除所有非零整数模。例外光线在每个质量壳均为零测集。对有界能量的 $V\Omega$ 用共同平移截断得到稠密族，切片后两根坐标推进的生成元均为零。第一腿的系数于是只依赖质量，即
$$
                  \Gamma_{X,D}(m,\mathbf p\,;\,\cdot)
                                    =a_{X,D}(m\,;\,\cdot).         \tag{5}
$$

## 扩大高斯场族及返回欧氏链

由 (5) 及类空域上的单边谱唯一性，[反向等式 (9)](../../non-gaussianity/branch/boost.md#对一根腿应用快度引理)成立。故可用[一枚交换子生成新场](../../non-gaussianity/branch/module.md)。这里核实其协变性要求。

* (3) 对 $\xi$ 的独立洛伦兹不变性先在真空向量上由 (5) 给出，在算符上用[零向量引理](../../non-gaussianity/branch/module.md#升到词域的零向量)。该引理只用高斯交换代数。于是用任一质量平方的光滑紧支测试 $h$，按该文 (1) 定义 $Y_h$。Jacobi 恒等式和 $\xi$ 方向的独立不变性给出新场与所有二荷的类空局域性。其证明只用 (2) 的多项式增长、锥顶无原子及 (5)，见[两重交换](../../non-gaussianity/branch/module.md#独立推进与-jacobi-恒等式)。与已有高斯场的局域性同样用 Jacobi 恒等式。
* 新场取值仍属于 $\mathfrak v$，测试向量属于 $\mathcal L$。由 $\mathcal L$ 上的同时推进和相对变量的独立不变性，$Y_h$ 的测试向量按标量变换。故与同批及旧高斯场的全部二点同时不变，联合高斯给出全矩不变。将新场在任意词中展开为 (3) 的相对变量涂抹时，按独立不变性，可把共同推进也施加在相对变量上而保持涂抹函数原样。因而原来的有限指数和性质仍成立。平移谱条件由共同词域上的平移表示给出。这验证了前述归纳的两项性质。

最后按[共同一粒子空间](../../non-gaussianity/branch/chain.md#构造共同的一粒子空间)取各级可数稠密族。第一腿投到这份高斯族后第二腿也在其内，用所有 $h$ 的积分及平移截断即知。实结构、核的对称性和 (1) 的两项壳界由该文二粒子投影及 $K(te_1)\lesssim t^{-4},\ G(t)\lesssim t^{-2}$ 得到。随后[实时间的链](../../non-gaussianity/branch/chain.md#实时间的链)只用独立推进、标量高斯槽的质量分解、锥谱和增长至多多项式的质量核。返回正深度时，每条链的每条边在严格欧氏时间室都有正长度，质量积分绝对收敛。于是得到 (1)。这一步没有对无时间间隙的链积分使用 Hilbert–Schmidt 界。
