# 从一个方向的格点 Ward 缺损到全格距极限

## 目的和范围

本节把三维 XY 自由态的唯一性和共形性化为**同一个标量微分缺损的两条条件**。每个正偶数阶只需一种荷序、一个坐标方向和任意一个非空分离开片。无需预先证明两网格收敛、已知标度维数或排除所有白噪声子列。下文给出条件的充要性，以及一个更强但只需检查一次的充分条件。目前没有完成临界格点上这些条件的估计。

固定[欧氏场与重构](../os/field.md)中的任一温度及同一个零外场自由态。使用其中已列出的紧性、矩界、任一非零测试方差的下界、接触测度分解、至少一列非零反射配对及 $c n\le X_n\le C n^2$。使用的空间旋转与分离点实解析输入为 [Qiu，定理 1.1](https://arxiv.org/pdf/2612.26587v1#page=3)。不假设不同临界阈值相等。

取 $p\in C_c^\infty(\mathbb R^3,\mathbb R)$ 非零，$a>0$ 足够小。定义

$$
S_a^j(f)=a^3\sum_{x\in\mathbb Z^3} f(ax)s_x^j,\quad
b(a)=\|S_a^1(p)\|_2,\quad
\Phi_a^j=S_a^j/b(a),\qquad
d_a=\frac{a b'(a)}{b(a)}.
$$

特别地 $b(a)^2\asymp a^3 X_{\lfloor1/a\rfloor}$。这与盒归一场相差一个随格距变化但双侧有界的正数。以 $D_0=x\cdot\nabla+3$ 表示作用于单个测试的算子。有精确等式

$$
d_a=\mathbb E[\Phi_a^1(p)\Phi_a^1(D_0p)]. \tag{1}
$$

因此无需对数据先拟合指数。测试紧支撑保证在正格距的每个小邻域只涉及有限格点。由一致矩界，$d_a$ 及其任意固定阶对数格距导数一致有界。

写 $\Phi_a^\pm=\Phi_a^1\pm i\Phi_a^2$。对 $n=2k$，在前 $k$ 个位置取 $+$，其余位置取 $-$。记相应的联合矩分布为 $M_{n,a}$，即在 $F=\prod f_i$ 上取对应场乘积的期望，或直接用联合测试加权格点和。取一个单位坐标向量 $e$，定义

$$
\begin{aligned}
P&=\sum_i e\cdot\nabla_i,\\
\mathcal D_d&=\sum_i (x_i\cdot\nabla_i+3-d),\\
\mathcal K_d&=\sum_i\left[(2(e\cdot x_i)x_i-|x_i|^2e)\cdot\nabla_i
                      +2(3-d)(e\cdot x_i)\right],\\
A_{n,a}(F)&=M_{n,a}(\mathcal K_{d_a}F).
\end{aligned}
$$

$A$ 是特殊共形变换在测试函数上的无穷小缺损。它涉及所有自旋外腿的原始矩，没有插入应力张量。取每阶一个非空开集 $\mathcal U_n$，其内所有 $x_i$ 两两不同，例如任意一组分离且按时间有序的小球的乘积。测试可限于该开片内可数稠密的光滑紧支撑乘积测试及有限线性组合。谈及稠密时，支撑先限于片内的紧集，再依次穷竭。

## 一个格点恒等式

对固定测试以及每个 $L\ge1$，

$$
a\partial_a M_{n,a}(F)
=M_{n,a}(\mathcal D_{d_a}F)
=-\tfrac12 A_{n,a}(P F)+O_{F,L}(a^L). \tag{2}
$$

第一步直接微分。第二步用 $[P,\mathcal K_d]=2\mathcal D_d$。格点仅在共同平移 $a e$ 后精确不变，不过 $t\mapsto M_{n,a}(G(\cdot+t e))$ 是 $a$ 周期光滑函数，此处平移作用于所有点。对 $G=\mathcal K_{d_a}F$，在 $0\le t\le a$ 上的各阶导数由一致矩测度界一致有界。任一正阶导数在该周期积分为零，用均值差估计逐阶可知其上确界至多是下一阶上确界的 $a$ 倍。因此 $M_{n,a}(P \mathcal K_{d_a}F)=O_{F,L}(a^L)$。这里没有格点连续平移假设。

## 判据

以下两条合起来等价于方差归一的全格距弱极限存在并为共形协变场。共形协变在此包括同一维数的分布律标度协变及所有分离矩的相似、反演变换律，二点系数先不固定。令 $a_j=2^{-j}$。

* 对每个 $n$、$F\in C_c^\infty(\mathcal U_n)$，有符号级数
  $$
  \sum_{j\ge j_0}\int_{a_{j+1}}^{a_j} A_{n,a}(P F)\,\frac{da}{a} \tag{3}
  $$
  收敛。只要求分块积分的部分和有极限，允许不同尺度抵消。
* 对每个上述 $n,F$，有
  $$
  A_{n,a_j}(F)\longrightarrow 0. \tag{4}
  $$

一个只需单项检查的充分条件是，对每个上述 $n,F$，**有符号**广义积分 $\int_0^{a_{j_0}} A_{n,a}(F)\,da/a$ 存在。它作用于 $PF$ 给出 (3)。由一致矩界及 (1)，$t\mapsto A_{n,e^{-t}}(F)$ 一阶导数有界。若函数值未趋于零，取实部或虚部，可找到固定长度的小区间使积分绝对值有统一正下界，与广义积分的 Cauchy 条件矛盾，故有 (4)。这里要求广义积分沿任意实下限收敛，单看二进端点不能应用这一论证。

### 第一步，二进网格唯一

由 (2) 和 (3)，每个 $M_{n,a_j}(F)$ 有极限。此时不能将所有 $a$ 范围的收敛视为已知。先从二进网格任取两个弱极限。分离矩密度实解析，在 $\mathcal U_n$ 中相同，故在连通的三维有序分离构形空间上相同。任意其他同数正负荷的次序由换位得到。全局 $SO(2)$ 旋转使不平衡荷数的矩为零。换回实分量即得所有分离矩一致。

两个极限的单分量协方差至多相差 $q\,dx\,\delta_x(dy)$。两者在 $p$ 上方差均为 $1$，故 $q\int p^2=0$，从而 $q=0$。由[连通矩的接触分解](../os/field.md)，三阶及以上连通矩均不给对角集质量。在分离开集上，两个极限的连通矩由相同的普通矩确定，因而在全空间相同。矩确定性给出同一向量场律。由紧性得整个二进序列收敛，记极限为 $\Phi$。各阶联合矩同列收敛。

### 第二步，排除接触质量

写 $B_r f(x)=r^3 f(rx)$。精确地，

$$
\Phi_{ra}^j(f)=\frac{\Phi_a^j(B_r f)}{\|\Phi_a^1(B_r p)\|_2}. \tag{5}
$$

若 $a$ 取二进序列而 $r$ 在紧正区间上趋于 $r_0$，则分母趋于严格正的 $\|\Phi^1(B_{r_0} p)\|_2$，分子联合趋于对应极限，由矩界对变化测试的连续性即得。取 $r=2$ 知 $\Phi$ 在 $B_2$ 下按律变为某个正倍数 $c\Phi$。位移协方差测度 $\rho$ 满足 $2^3\rho(E/2)=c^2\rho(E)$。若 $\rho$ 有原点质量，则 $c^2=2^3$。这会使每个有限半径球与其半径减半的球质量相同，故 $\rho$ 仅有原点质量，$\Phi$ 为白噪声。

每个格距都能写成 $r a_j$，$1\le r<2$。若二进极限为白噪声，由 (5) 所有序列的所有弱极限都只能是同一方差归一白噪声。这同已有的正反射配对纪录尺度矛盾。故 $\rho$ 没有接触质量，且分离二点函数不恒零。配对测度控制还保证所有普通高阶矩都不给对角集质量。

### 第三步，从一条 Ward 缺损到全部相似变换和反演

由 (1)，$d_{a_j}\to\Delta=\mathbb E[\Phi^1(p)\Phi^1(D_0p)]$。将 (4) 传入二进极限，分离密度 $K_n$ 在开片内满足

$$
\sum_i\left[(2(e\cdot x_i)x_i-|x_i|^2 e)\cdot\nabla_i+2\Delta(e\cdot x_i)\right]K_n=0 . \tag{6}
$$

解析延拓和换位给出全体分离构形、全体分量。在空间坐标置换下得到其他两个方向的恒等式，再线性推广至任意方向。将 (6) 与共同平移生成元取交换子，同向得

$$
\sum_i (x_i\cdot\nabla_i+\Delta)K_n=0 ,
$$

异向得旋转生成元。故无需预先假设场有同一标度维数。沿有限变换积分得相似协变，反射来自格点对称。

对 $F_t(x)=(x-t|x|^2e)/(1-2t e\cdot x+t^2|x|^2)$，其速度为 (6) 的向量场。当轨道避开极点，积分给出

$$
K_n((F_t(x_i))_i)
=\prod_i (1-2t e\cdot x_i+t^2 |x_i|^2)^\Delta K_n((x_i)_i).
$$

取不平行于任一非零 $x_i$ 的单位向量 $e$，$T_e$ 为平移 $e$，$R_e$ 为反射过 $e^\perp$。由 $T_e F_1 T_e(x)=R_e x/|x|^2$，所需路径均无极点，得到反演律。二点函数为 $\mathbb E\Phi^i(x)\Phi^j(y)=\delta_{ij}C|x-y|^{-2\Delta}$，$C>0$。无接触质量使矩密度的变换律对全体紧支撑测试成立，再由矩确定性得到场律在 $B_r$ 下变为 $r^\Delta\Phi$。

### 第四步，全格距、分类与二点读数

任取趋零格距序列，写成 $r a_j$ 后对 $r$ 取收敛子列。(5) 和第三步使该子列的极限仍为 $\Phi$。因此全格距收敛，并且

$$
\frac{b(ra)}{b(a)}\to r^\Delta
$$

在正 $r$ 的紧集上一致。取参考归一 $z(a)=1/(\sqrt C b(a))$ 乘 $S_a$，分量二点系数变成一。若任一确定性的正 $w(a)$ 使 $w(a_i) S_{a_i}$ 沿某列弱收敛到非零场，则 $w(a_i)/z(a_i)$ 先由紧性与非零性得上下有界且远离零。任何正聚点给出该极限作为参考场的倍数，由 $p$ 上方差知该倍数唯一。故比值在**原列**趋于此正数。对应重构的 $n$ 点分布乘该数的 $n$ 次方，维数不变。此处未预设竞争极限的矩收敛。

以 $g(x)=\mathbb E(s_0\cdot s_x)$，$X_R=\sum_{|x|_\infty\le R}g(x)$。由协方差位移测度收敛和球边界零质量，

$$
\frac{X_{\lfloor t R\rfloor}}{X_{\lfloor R\rfloor}}\to t^{3-2\Delta}\qquad(t>0).
$$

结合 $R\lesssim X_R\lesssim R^2$ 可知 $1/2\le\Delta\le1$。这里没有 Ising II 较严格的端点排除。由 [Qiu，§6 的离散导数界 (28)](https://arxiv.org/pdf/2612.26587v1#page=23)，$n^3 g(\lfloor n x\rfloor)/X_n$ 在每个避开原点的紧集上有一致界和 $O(|x-y|+1/n)$ 的等度连续模。其各子列极限由位移测度唯一确定。因 $n=\lfloor R\rfloor$ 和 $R$ 仅差有界量，结合方差单位的有界比较得到

$$
\frac{g(\lfloor R x\rfloor)}{2 b(1/R)^2}\to C|x|^{-2\Delta},\qquad
\frac{g(\lfloor R x\rfloor)}{g(\lfloor R\rfloor e_1)}\to |x|^{-2\Delta}
$$

均在避开原点的紧集上一致。因而格点所有方向的对数斜率为 $-2\Delta$。纯幂律振幅的存在有额外的**精确判据**

$$
\lim_{R\to\infty}R^{2\Delta}g(\lfloor R\rfloor e_1)\in(0,\infty)
\quad\Longleftrightarrow\quad
\int_0^{a_0}(d_a-\Delta)\frac{da}{a}\ \text{收敛}.
$$

这只是对 $\log[b(a)/a^\Delta]$ 积分，正则变化本身并不给出这个判据的右端。

### 必要性

若全格距方差归一极限为共形场，二进子列当然收敛。(2) 立即给 (3)。标度协变使 $\|\Phi^1(B_rp)\|_2=r^\Delta$，在 $r=1$ 处微分得到 (1) 的极限为 $\Delta$，特殊共形协变给 (4)。由此可见 (3) 与对应的局部二进矩收敛本质等价，(2) 的价值在于将它与共形性写成同一缺损的两个测量，不能把 (3) 本身当作已取得收敛速率。

## 与 Ising II 的对照

除另行注明外，以下均指 [Ising II 固定版本](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/tree/f339630163792719524599b8a05268244be3bf3a/UniqueCFT)。

* [Model/Local](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/unique-cft-lean/output/UniqueCFT/Model/Local.lean)（见开发仓库，未收入上述版本）的二进判据将收敛、标度协变和每个高偶数阶一个局部时向 Ward 恒等式列为前件。这里把二阶也纳入同一测量，经平移交换子恢复标度律，允许在开始时不知道 $\Delta$。
* [Limit/TwoMesh/Fixed](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Limit/TwoMesh/Fixed.lean) 中二进整列加三倍的固定性已足够。(5) 给出直接的紧区间证明。[Limit/Classification](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Limit/Classification.lean) 中的竞争单位结论只要已有非零全弱极限，维数和 Wightman 分类再用标度律与重构。
* [Lattice/TwoPoint/Full](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/TwoPoint/Full.lean) 区分逐点比值与渐近振幅。上面得到的局部一致比值、统一对数斜率和额外振幅判据也适用于 Ising。
* 一般 $O(N)$ 可逐分量词应用 (1)–(6)，需要相同的紧性、解析性与接触控制。XY 只需一种中性荷序的简化依赖 $SO(2)$ 的一维复特征标。对 $N>2$ 不能省去全部其他张量分量。
