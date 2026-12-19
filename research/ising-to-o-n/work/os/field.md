# 临界 XY 的欧氏场与 Wightman 重构

## 结论和前提

取三维最近邻零场 XY，先作自由边界热力学极限，再取格距趋零。下文先在自由磁化率发散阈值 $\beta_\chi$ 论证，它与指数衰减阈值相同。由[磁化阈值的谱扩展](../infrared/sharpness/extension.md)，结论同时适用于任何 $\beta_\chi\le\beta\le\beta_m$，包括自发磁化阈值本身。此处不假定两个阈值相等。以下使用[两尺度估计](../infrared/scale.md) 的 (1)、(2)、(4)、(7) 和[配对聚簇](cluster.md) 的 (1)、(2)。二点归一固定为

$$
 g(x)=\mathbb E(s_0\cdot s_x),\quad G(x)=g(x)/2,\qquad
 X_n=\sum_{|x|_\infty\le n}g(x),\quad
 \Phi_a^j(f)=\frac{\sum_x f(ax)s_x^j}{\sqrt{n^3 X_n}},
 \qquad n=\lfloor 1/a\rfloor,\quad 0<a\le 1.
$$

主要结论如下。

* 任意 $a\downarrow0$ 的序列都有子列在 $\mathcal S'(\mathbb R^3;\mathbb R^2)$ 的强对偶拓扑下依律收敛。每个极限居中、非零、内部 $O(2)$ 和空间欧氏不变，所有分量的联合 Schwartz 矩收敛。**每个非零的有符号实 Schwartz 探针**在每个极限的方差为正，可沿原子列同时改用所有探针的方差单位。
* 所有这样的极限满足反射正性、包含碰撞项的全阶矩界和全 Schwartz 聚簇。限制到碰撞处平坦的测试后满足 OS II 正向重构的增长条件，有确定的 $2+1$ 维 Wightman 分布族。固定此极限的 Schwinger 数据，重构才有此唯一性。
* 存在一列趋零格距，其场极限的**反射二点矩严格为正**，因此重构的二点分布非零。这一列可取为 (7) 纪录尺度的任何收敛子列，且极限不含接触质量。若 (7) 的小尺度控制可证对所有尺度成立，这个结论也适用于所有场极限。本文目前未以此为前提断言每个非零随机场都给非零 Wightman 理论。
* 即使一般子列的二点测度有接触项，三阶及以上的**连通**矩均无对角质量。任何非高斯的极限必产生非高斯的 Wightman 数据。纯接触二点只给高斯白噪声，重构场为零。下文给出不依赖全尺度下比界的判别。
* 对任意正的确定性标量归一化，若沿给定格距序列已弱收敛到非零场，则同序列的所有联合矩收敛，并可逐探针正比例改用方差单位。这里没有比较不同格距序列的场律。

本论证引用 [Qiu, arXiv:2612.26587v1, Theorem 1.1](https://arxiv.org/pdf/2612.26587v1#page=3) 的连续场旋转定理。该预印本 Theorem 1.2(i) 本身已覆盖任意有限 $\beta$ 的零场自由 XY、整数倒数格距、局部分布拓扑的紧性、非零性、旋转及混合矩收敛。下文区分强对偶选择、整体聚簇和重构非零性，不将后两项归于该文。

## 一致矩和强对偶选择

写 $w(x)=(1+|x|^2)^{-2}$、$p(f)=\sup |f|/w$。把格点分成边长 $n$ 的不交块 $nk+[0,n)^3$，$k\in\mathbb Z^3$。同块两点位移在半径 $n$ 的立方体内，故该块以 $\Phi_a$ 单位求和的单分量方差至多 $1/2$。不同块用 Cauchy–Schwarz。块上 $\sup w(ax)\le C(1+|k|)^{-4}$ 一致可和，$na\in(1/2,1]$，二点项非负，于是 $\mathbb E\Phi_a^j(w)^2\le C$。利用单分量 Wick 上界，对 $m\ge1$ 有

$$
 \mathbb E|\Phi_a^j(f)|^{2m}\le(2m-1)!!\,C^m p(f)^{2m}.
 \tag{1}
$$

这是实测试估计，先对有限支撑证明，再绝对收敛取极限。分量的有限线性组合可用三角不等式。每个固定的实线性组合有一致的次高斯尾和整的矩母函数。向量的有限维分布由矩决定。

为明确强拓扑，取三维归一 Hermite 基 $h_k$，$k\in\mathbb N^3$，$\lambda_k=1+|k|_1$。Schwartz 拓扑由谐振子阶数给出，故存在固定 $m,C$ 使 $p(h_k)\le C\lambda_k^m$。也可用 $H^2\hookrightarrow L^\infty$ 作用在 $(1+|x|^2)^2h_k$ 上，经升降算符逐次估计。取 $b>m+3/2$，由 (1) 得

$$
 \sup_a\mathbb E\sum_{j,k}\lambda_k^{-2b}|\Phi_a^j(h_k)|^2<\infty .
$$

这个 Hilbert 空间的有界球在指数 $b+1$ 的负阶空间中相对紧，因有限模截断误差一致趋零。每个格距的场由这些坐标恢复，按 Hermite 级数连续嵌入强 Schwartz 对偶，强连续性来自对测试有界集的一致正阶范数界。Markov 和可分 Hilbert 空间的 Prokhorov 定理给出所需强对偶收敛子列。任何原已弱收敛的子列上，(1) 与 Hölder 给出每个有限混合矩的一致可积性，故混合矩在该子列本身收敛。

## 任意有符号测试的方差下界

先取 $\beta<\beta_\chi$。用 [频率比较与 Fejér 核](../infrared/scale.md) 的记号 $F_\beta(t)=\widehat g_\beta(te_1)$，$X_{n,\beta}\asymp F_\beta(1/n)$，$F_\beta$ 递减且 $t^2F_\beta(t)$ 递增。故对 $|q|_1\le\pi/2$，

$$
 \widehat g_\beta(q)\ge\tfrac14 F_\beta(|q|_1)
 \ge c\,X_{n,\beta}/(1+n^2|q|^2).
$$

以此下界代入格点 Parseval 公式，限于 $q=a\xi$、$|\xi|\le L$。固定 $a$ 且 $a\sqrt 3L\le\pi/2$ 时，先令 $\beta\uparrow\beta_\chi$，左边方差的格点双和由 $|g_\beta|\le1$ 支配，右边只需有限和 $X_{n,\beta}$ 的左连续性。分母始终用临界 $X_n$。得到

$$
 \mathbb E|\Phi_a^j(f)|^2
 \ge\frac{c}{(na)^3}\int_{|\xi|\le L}
 \frac{|a^3\sum_x f(ax)e^{iax\cdot\xi}|^2}{1+(na)^2 |\xi|^2}
 \frac{d\xi}{(2\pi)^3}.
$$

格距趋零后用 Riemann 和及 Fatou，再令 $L\to\infty$。对任一极限 $\Phi$，

$$
 \mathbb E|\Phi^j(f)|^2\ge c\int
 \frac{|\widehat f(\xi)|^2}{1+|\xi|^2}\frac{d\xi}{(2\pi)^3}.
 \tag{2}
$$

若固定目标温度在 $\beta_\chi$ 与 $\beta_m$ 之间，改用[离轴谱代表](../infrared/sharpness/extension.md)给出的 $\widehat g(q)\ge c X_n/(1+n^2|q|^2)$（低频几乎处处）。该态谱测度绝对连续，故相同 Parseval 下界直接成立。对 $\beta_m$ 取下侧温度极限，仍只需格点双和的绝对支配、有限和左连续性。一致上界和纪录尺度也由同一扩展与[两尺度估计](../infrared/scale.md)得到。其余步骤无须绝对可和的近似态。

两分量零交叉协方差，故对非零向量测试也成立。此结论甚至对 $\liminf_{a\downarrow0}$ 有效。它阻止方差归一退化，单独并不阻止白噪声。

## 对称、联合矩与增长

零场自由态的存在、唯一自由穷竭极限和格点对称见[两尺度估计](../infrared/scale.md)。对穿过原点的坐标面和面对角面，最近邻键不会跨过面而不触面。有限反射对称自由盒中，给定面上自旋后两侧条件独立且镜像同律，反射二次型为条件期望的平方模的均值。先取热力学极限，再对紧支撑半空间测试的有界连续柱函数取格距极限，得到整个向量场的反射正性。有限柱函数在半空间生成的 $L^2$ 中稠密，故可作有界可测扩展。任意平移可用格点平移逼近，测试函数误差在 $p$ 下趋零，由 (1) 即可。于是有任意平移和有符号坐标置换不变性，以及所有平移过的上述反射面。由 (1)，紧集支撑下 $\|\Phi^j(f)\|_p\le C_K\sqrt p\|f\|_\infty$（此处下标 $p$ 是概率矩次数）。故 Qiu Theorem 1.1 的假设对**同一个向量场**成立。结论为空间 $O(3)$ 不变和所有分离构形上的实解析矩密度，内部 $O(2)$ 不变性直接由格点传递。

对分量列表 $c$ 的 $k$ 点联合测试 $H$，写 $S_{a,c}$ 为对应加权格点矩测度。分量单项式期望非负，由 [配对聚簇](cluster.md) 的 (2) 可用 Wick 和控制。另一方面

$$
 |H(x_1,\ldots,x_k)|\le
 Q_{4k}(H)\prod_{i=1}^k w(x_i),
 \qquad Q_p(H)\ge \sup_x(1+\textstyle\sum_i |x_i|^2)^{p/2}|H(x)|.
$$

$Q_p$ 可直接取 OS II 的含至多 $p$ 阶坐标导数的半范数。故

$$
 |S_{a,c}(H)|\le (k-1)!!\, C^{k/2}\,Q_{4k}(H) \quad(k\text{ 偶}),
 \qquad S_{a,c}=0\quad(k\text{ 奇}).
 \tag{3}
$$

乘积测试稠密和一致界给出沿同一子列所有联合 Schwartz 测试的收敛。极限测度 $S_c$ 为正 Radon 测度，在乘积测试上就是该场的混合矩。单位阶数为零时 $S_0=1$。把 (3) 的指数常数吸收到 $A(k!)^\gamma$ 中，得 OS II 式 (4.1)，不限于乘积测试。若把各分量标签一并放入测试并求和，最多多出 $2^k$，同样可吸收。

在严格有序正时间区域内部支撑的任意 Schwartz 联合测试上，反射正性也可直接由格点推出。将各阶格点多重和视为正时间自旋函数，相同的反射平方模不等式适用。先截断格点求和，固定格距时绝对收敛去掉截断，再用联合矩收敛取极限。由此覆盖不同分量、不同阶之间的交叉项。置换、复共轭和归一化同样传递。

## 全 Schwartz 聚簇

给定两组联合测试 $H,K$，分量列表任取，记 $T_v$ 为同时平移第二组全部变量。用 [配对聚簇](cluster.md) 式 (1)，在格点上取绝对值后把 $H,T_vK$ 分别用 $Q_{6|A|}(H)\prod_{i\in A}\langle x_i\rangle^{-6}$ 和 $Q_{6|B|}(K)\prod_{i\in B}\langle x_i-v\rangle^{-6}$ 控制。这里 $\langle x\rangle=(1+|x|^2)^{1/2}$。每个配对的各条边求和因而完全分离。

平移后的权重上一致块估计仍成立，只需以离 $v$ 最近的格点为块划分的基点。组内边总量一致有界。令 $D=|v|_\infty\ge 8$。对跨组边，若任一端离自己的中心至少 $D/4$，其权重多给出 $C D^{-2}$，余下的 $w$ 用块估计和 Cauchy–Schwarz。否则两端格点距离至少 $D/(2a)$，由两尺度估计 (1) 得 $G(x-y)\le C X_n/(D n^3)$。两端权重各自求和至多 $Cn^3$，再除 $n^3 X_n$，每条跨组边代价至多 $C/D$。格距极限后得到

$$
 |S_{A\sqcup B}(H\otimes T_vK)-S_A(H)S_B(K)|
 \le C_{A,B}\,Q_{6|A|}(H) Q_{6|B|}(K) (1+|v|)^{-b}.
 \tag{4}
$$

两组奇数阶时 $b=1$，两组偶数阶时 $b=2$，奇偶不同或有一组为空时左侧恒零。结论对所有时空方向一致，不要求联合测试平坦。因此限制到平坦测试也满足完整的 Schwartz 聚簇条件。

## 重构与非退化性

采用 [Osterwalder–Schrader II, §IV.1 的 $E'\to R'$ 定理](https://doi.org/10.1007/BF01608978)，保留其对 [OS I](https://doi.org/10.1007/BF01645738) 的增长条件修正。上面核验了 E0、欧氏不变、正时间反射正性、对称、聚簇和 (4.1)。先将完整矩分布限制到碰撞处平坦的测试，取得的是这个极限场本身的 Schwinger 数据。正向定理给出同一组数据的管域全纯延拓和温和 Wightman 边界值，满足谱条件、正性、局域性、协变性、真空聚簇及 Wightman 增长界。用 Wightman 重构得到带唯一真空的场理论。

逐个实投影均直接满足单一厄米标量的定理。对联合两分量，用有限个玻色标量的同一重构，分量是内部标签，时空旋转在这些标签上恒等。具体地，OS 半空间向量取所有有限分量词及其联合测试的有限和，内积对两个词用反序反射的共轭词与右词拼接，所需的整块正性已在上文证明。在 OS II 按有序时间变量做解析延拓和边界值估计时固定分量词，置换时标签与自变量同移，统一估计为 (3)。有限标签求和只引入可吸收的指数因子。涉及正性的 Hilbert 空间步骤始终使用这个共同内积。因此得到混合 Wightman 数据，内部 $O(2)$ 在公共 Hilbert 空间上由不变的正性内积实现。这里没有把分别重构的两个投影当成联合重构，亦未将现有的单标量 Lean 形式化说成已经覆盖了多分量。

重构在固定的 Schwinger 数据下唯一。格点中心性给 $W_1=0$。在[纪录尺度](../infrared/scale.md) (7) 上，任取 $f\ge0$ 非零、光滑紧支撑在正时间内部，$\vartheta$ 为时间反射。$f$ 与 $\vartheta f$ 支撑的格点间距至多 $Ln$，某个固定 $L$ 即可，故

$$
 \liminf_{n\to\infty\text{ 沿纪录尺度}} \mathbb E[\Phi_{1/n}^1(\vartheta f)\Phi_{1/n}^1(f)]
 \ge \lim_{n\to\infty}\frac{c_L}{2n^6}
    \left(\sum_x f(x/n)\right)^2
 =\frac{c_L}{2}\left(\int f\right)^2>0.
$$

因此任一这样的收敛子列保留正的 OS 一场向量范数。反射配对位于严格有序时间区域，必要时作共同时间平移，$W_2=0$ 会由解析边界值的唯一性迫使该配对为零。故 $W_2\ne0$。这给出了**一次选择格距，再对所有探针成立**的非零 QFT 结论。

## 接触质量与连通矩

记单分量二点正测度为 $C(dx,dy)$。同时平移不变使它有分解 $C(dx,dy)=dx\,\rho(d(y-x))$，其中 $\rho$ 是正 Radon 测度，可写成 $q\delta_0+\rho_*$，$\rho_*\{0\}=0$。这是对位移固定在任一有界 Borel 集后使用 Haar 唯一性。不同分量二点矩为零。对纪录尺度，(7) 的 $X_s/X_n\le C s/n$ 使每个紧集上 $|x-y|_\infty\le\delta$ 管的质量至多 $C_K(\delta+1/n)$，故 $q=0$。

一般尺度无需先知道 $q=0$。由[格点配对控制](cluster.md) 式 (1)、(2)在联合 Schwartz 测试上取极限，有如下正测度支配

$$
 0\le S_{c}\le\sum_{P\text{ 同色}} C_P,\qquad
 |S_{A\sqcup B}-S_A\otimes S_B|\le\sum_{P\in\mathcal P_\times(A,B)} C_P,
 \qquad C_P=\bigotimes_{ij\in P}C(dx_i,dx_j).
 \tag{5}
$$

绝对值为测度全变差。独立边乘积的收敛可先在乘积测试上取极限，再用局部质量界和稠密性。对任意 $i\ne j$，若 $P$ 中 $i,j$ 不是同一条边，则 $C_P$ 在 $D_{ij}=\{x_i=x_j\}$ 上质量为零。事实上这两条边各有一个独立的 Lebesgue 中心坐标。由 (5) 取 $A=\{i,j\}$、$B$ 为其余所有标签，跨组配对不可能含 $ij$，故

$$
 S_{A\sqcup B}|_{D_{ij}}=(S_A\otimes S_B)|_{D_{ij}}.
 \tag{6}
$$

设 $U_c$ 为按所有分拆定义的连通矩测度。对阶数归纳，在矩的分拆展开中，若 $i,j$ 分属不同块，该项在 $D_{ij}$ 上为零，因每块由有限个独立边测度支配。若同属一个小于总阶、阶数至少三的块，归纳假设使该项为零。剩下含二元块 $\{i,j\}$ 的项恰合成 (6) 右边，故 $U_c|_{D_{ij}}=0$ 对所有 $|c|\ge3$ 成立。此证明允许二点白噪声项，也允许多重碰撞。

若 $\rho_*=0$，由 (5) 全部正阶偶数矩支撑在碰撞集上。高阶连通矩既支撑于该集合又不给它质量，只能为零。由 (1) 的矩确定性，极限是两个独立分量、同强度 $q>0$ 的白噪声。重构使用的平坦测试使所有正阶 Schwinger 分布消失，得到零场。若 $\rho_*\ne0$，正测度与空间旋转给出某对正时间测试的正反射配对。具体可把非零支撑位移旋转到时间轴，取时间为该位移一半处的小球上的非负凸起，反射后用 $dx\,\rho$ 的乘积形式积分。因此 $W_2\ne0$。这是对任一给定子列的精确判别。

## 全尺度非退化的等价条件

对本节的连续立方体写 $Q_t=[-t,t]^3$。在变换 $(x,y)\mapsto(x,y-x)$ 下，单分量格点协方差正好为

$$
 \left(n^{-3}\sum_{x\in\mathbb Z^3}\delta_{ax}\right)
 \otimes\rho_a,\qquad
 \rho_a=\frac{1}{2X_n}\sum_{z\in\mathbb Z^3}g(z)\delta_{az}.
$$

左因子趋于 Lebesgue 测度，故沿场收敛序列 $\rho_a\to\rho$ 为局部弱收敛，取左因子上的一个积分非零的固定紧支撑测试即可。$\rho$ 在原点外有实解析密度，因联合密度可由平移不变性写成位移的解析函数。每个 $t>0$ 有 $\rho(\partial Q_t)=0$。由单调夹逼，沿该序列

$$
 \rho(Q_1)=\tfrac12,\qquad
 \frac{X_{\lfloor tn\rfloor}}{X_n}\longrightarrow 2\rho(Q_t)
 \quad (t>0).
 \tag{7}
$$

这里用到 $an\to1$。在任意紧的正 $t$ 区间上收敛一致，因为左侧单调、右侧连续。

下述五个条件等价。

1. 规范场没有白噪声子列极限。
2. 每个规范场极限的 Wightman 二点分布非零。
3. $\limsup_{n\to\infty} X_{\lfloor n/2\rfloor}/X_n<1$。
4. 存在 $C<\infty,\alpha>0$ 使 $X_r/X_n\le C(r/n)^\alpha$ 对所有整数 $1\le r\le n$ 成立。
5. 每个规范场极限的二点测度都无接触质量。

前两条等价已证。若第 3 条失败，可选比值趋于 $1$ 的半径，再取格距 $1/n$ 上的收敛子列。由 (7)，极限在 $Q_1\setminus Q_{1/2}$ 内部的密度消失。原点外密度的实解析性与连通性迫使它处处消失，得到纯白噪声，故第 1 条蕴含第 3 条。第 3 条迭代向下取半并把有限小尺度并入常数即得第 4 条。从第 4 条取 (7) 的极限再令 $t\downarrow0$，得到第 5 条。第 5 条与 $\rho(Q_1)=1/2$ 合用推出第 1 条。特别地，[四阶判据](gaussian.md) 中排除所有高斯子列的任何证明也会给出某个正幂下比界。

## 归一化量词

设沿任意序列 $a\downarrow0$，$b_a\Phi_a$ 弱收敛到非零场 $\Psi$，其中 $b_a>0$ 为确定数，无连续性要求。取固定实非零测试 $f$。由 (2) 的有限格距下极限和 (1) 的四阶界，Paley–Zygmund 给 $\mathbb P(|\Phi_a^1(f)|>c_f)\ge d_f>0$ 对小格距成立。若 $b_a$ 无界，沿发散子列该测试失去紧性。若沿某子列 $b_a\to0$，则 (1) 使每个坐标测试在极限中为零，与 $\Psi$ 非零矛盾。因此 $b_a$ 最终上下有界且远离零，全混合矩一致可积并沿**原给定序列**收敛。取 $b_a$ 的任一正聚点 $b$，该极限 $\Psi$ 是某个上述极限的 $b$ 倍，结论中与尺度无关的性质都保留。

还有更强的确定性结论。由 (7)，若 $\rho_\Psi$ 是 $\Psi$ 的单分量协方差位移测度，每个这样的聚点必满足 $b^2=2\rho_\Psi(Q_1)$。因 $b$ 为正，整个序列 $b_a$ 于是趋于同一个常数，$\Phi_a$ 在**原序列**上也收敛到 $\Psi/b$。这一步使用了盒归一化本身携带的局部质量约束。

设 $f$ 为任意固定非零实测试，$j$ 为任一指定分量。$\nu_f=\|\Psi^j(f)\|_2>0$。于是

$$
 \frac{\Phi_a}{\|\Phi_a^j(f)\|_2}
 =\frac{b_a\Phi_a}{\|b_a\Phi_a^j(f)\|_2}\ \Longrightarrow\ \frac{\Psi}{\nu_f}
$$

且各阶矩同列收敛。Wightman 第 $k$ 阶乘 $\nu_f^{-k}$。对于固定参考探针的方差归一化，任一其他正标量归一沿某列有非零弱极限时，参考场沿该列自动收敛。若参考场的全格距唯一性另有证明，此即推出其他任意非零子列极限为参考场的唯一正倍数。这里只给量词转换。

## 与 Ising I 的对应

以下比较采用 [Ising I 公开证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/tree/f339630163792719524599b8a05268244be3bf3a/IsingI) 和[公开的场论定义](https://github.com/TheoryLandscape/three-dimensional-ising-model/blob/0ba07c4ef6e8796826458b18cc4a89f8ba87ed48/QFTModel/Ising3D/QuantumFieldTheory/Definition.lean)。

* `IsingI/Universal.lean` 的 `every_subsequential_limit_is_qft` 保留给定格距、任意正单位和已知非零弱极限，结论含同列混合矩收敛及非零重构。`IsingI/CommonUnits.lean` 的单位变换对应上节的后选择测试。
* `IsingI/UniversalOS.lean` 的 `properRotation_of_selection` 利用滑动红外、分离点旋转和全阶无对角质量。`IsingI/UniversalCluster.lean` 中 `universalPolynomialCluster` 先做截断再移去截断。本证明用 Qiu 的碰撞旋转结论及跨组配对直接给出 (4)。二者都在固定的极限上工作。
* `IsingI/Contact.lean` 的 `exists_linear_susceptibility_modulus` 与 `IsingI/PositivePair.lean` 的 `hasPositiveReflectedPairing` 用全尺度下比界排除纯接触。本证明的 (6) 先把高阶**连通**接触剔除，未把二点接触也剔除。
* `QFTModel/Ising3D/QuantumFieldTheory/Definition.lean` 的 `IsWightmanReconstruction` 包含正反射配对与 $W_2\ne0$。单标量重构的精确增长半范数见 `QFTInfra/Foundation/TestFunction.lean` 的 `growthSeminorm`、`QFTInfra/OsterwalderSchraderAxiom/LinearGrowth.lean` 的 `OriginalGrowth`。正向重构使用上引 OS II §IV.1。
