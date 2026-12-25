# 固定自由态的归一化、标度和格点磁迹

取三维最近邻零场铁磁 XY，固定自由盒在 $\beta_\chi$ 的热力学极限。此处 $\beta_\chi$ 只由自由磁化率定义。使用[非高斯子列定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L17)及其[归一化与四窗定义](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Definition.lean#L40)。以下为研究推导。没有假设磁化起点与此阈值相等。

记 $G(x)=\mathbb E(s_0\cdot s_x)$，$X_n=\sum_{|x|_\infty\le n}G(x)$，每个分量的核是 $G/2$。固定非零实 Schwartz 函数 $p$，设
$$
 S_a(f)=a^3\sum_{x\in\mathbb Z^3}f(ax)s_x,\qquad
 b(a)=\|S_a^1(p)\|_2,\qquad \Phi_a=S_a/b(a),\quad
 B_r f(x)=r^3 f(rx).
$$
[欧氏紧性与接触分解](../os/field.md)给出 $b(a)^2\asymp a^3 X_{\lfloor 1/a\rfloor}$，任意趋零格距有同时按律及全矩收敛的子列，每个聚点在每个非零实标量测试上各分量方差严格正。盒单位 $1/\sqrt{n^3X_n}$ 直接乘格点和，与上式的换算包含 $a^3$。记 $\mathcal C$ 为 $\Phi_a$ 的场律聚点集，按强 Schwartz 对偶的弱分布极限理解。

## 只需要哪一种唯一性

以下条件等价。

1. 某个确定性正函数 $z(a)$ 使 $z(a)S_a$ 在全体实格距趋零时弱收敛到非零律。
2. $\mathcal C$ 为单点。
3. 任意两种确定性正标量、任意两列趋零格距给出的非零弱极限只差一个正常数倍。
4. 固定一条已知非高斯子列所得的非零场 $Y$，每个方差归一聚点均为 $Y$ 的正倍数。

这里甚至可将第 3 条中允许的正归一化限为同一个函数 $1/b(a)$。单点时记极限为 $\Phi$。若 $w(a_i)S_{a_i}\Rightarrow Y'\ne0$，则在这条**原序列**上
$$
 w(a_i)b(a_i)\longrightarrow c=\|Y'^{,1}(p)\|_2\in(0,\infty),
 \qquad Y'\overset{\rm law}=c\Phi .                                      \tag{1}
$$
无需先验要求 $Y'$ 的矩收敛或重构非零。

事实上，沿任一有非零弱极限的序列，标量 $w(a_i)b(a_i)$ 不可能有趋零的子列，由方差单位的紧性即知。若有趋无穷的子列，反过来用原收敛列的紧性将推出方差单位的场趋零，也矛盾。所以可选出标量及方差单位场同时收敛的子列。每个所得极限 $Y'=c\Psi$，$\Psi\in\mathcal C$，都有 $\|Y'^{,1}(p)\|_2=c$，从而原列标量收敛，$\Phi_{a_i}\Rightarrow Y'/c$。这也将全矩收敛传给原列。对第 1 条沿任意格距列应用此论证即得第 2 条。其余蕴涵由紧性、(1) 和固定的单位方差得到。盒归一非高斯子列可如此换元，故 $\Phi$ 非高斯，任一单位自旋方向的任意四个非零非负 Schwartz 窗有严格负的四阶累积量，四窗亏损沿**全格距**趋于严格正数。Wightman 重构有非零二点和非零截断四点，(1) 的 $n$ 点重构乘 $c^n$。

还有一种表面上较弱的前件。只看一套连续变化的单位 $1/b(a)$，若聚点不超过可数多个，已经足够。对任一实向量紧支测试 $f$，$a\mapsto\mathbb E\cos\Phi_a(f)$ 在小正格距上连续，其聚值集为闭区间。可数迫使它为单点。中心反号对称和特征泛函确定场律。用可数稠密测试逐个要求该区间内点空也够。**固定一套无紧性保证的任意单位**下“非零聚点至多一个”没有上述含义，例如将单位取得过小可以没有非零聚点。

## 标度和指数

精确换元为
$$
 \Phi_{ra}(f)=\Phi_a(B_r f)/\|\Phi_a^1(B_r p)\|_2.                       \tag{2}
$$
在等价条件下，$b(ra)/b(a)\to c(r)=\|\Phi^1(B_r p)\|_2>0$。测试的紧族一致矩界给正 $r$ 的紧区间上一致收敛。连续乘法方程给 $c(r)=r^\Delta$，$\Phi(B_r\,\cdot)\overset{\rm law}=r^\Delta\Phi$。只在一条子列上知道同一归一化在所有固定倍率下回到自身，也能这样得到该子列场的伸缩律，但不能使用以下依赖全列的格点迭代。

记 $d(a)=a b'(a)/b(a)$。微分落在测试上，$d(a)=\mathbb E[\Phi_a^1(p)\Phi_a^1((3+x\cdot\nabla)p)]\to\Delta$。一般地，$r\mapsto b(ra)/b(a)$ 在正紧区间上以 $C^\infty$ 收敛，因对平方的每阶微分仍是有限项磁矩。故 $d$ 的所有正阶对数导数趋零。由 $b(a)=a^{\Delta+o(1)}$ 和 [严格上幂](../large-charge/magneticpower.md)、[无界的三半次振幅](../large-charge/strictendpoint.md)，
$$
 X_R=R^{3-2\Delta+o(1)},\qquad
 \boxed{\quad 1/2<\Delta\le3/4.\quad}                                 \tag{3}
$$
严格上幂给 $2\Delta\ge1+\varepsilon$，$\limsup R^{-3/2} X_R=\infty$ 只排除 $\Delta>3/4$。到此仅用所链的格点幂界，先保留右端等号，以下 (4) 不用严格上界。

平移、旋转和伸缩给出分量协方差 $\delta_{ij}C_p |x-y|^{-2\Delta}$，其中
$$
 C_p^{-1}=\int p(x)p(y)|x-y|^{-2\Delta}\,dx\,dy.
$$
原点质量的伸缩指数应为 $3/2$，故不存在。配对上界排除全部矩的接触质量。[分离磁核解析图](../ward/flux/chart.md)给出避开对角的局部一致极限及各固定阶格点差商极限。特别有
$$
 \frac{G(\lfloor R x\rfloor)}{2 b(1/R)^2}\longrightarrow C_p|x|^{-2\Delta},\qquad
 \frac{X_{\lfloor tR\rfloor}}{X_{\lfloor R\rfloor}}\longrightarrow t^{3-2\Delta}.        \tag{4}
$$
第二式用二点位移测度，立方边界质量为零。用 $1/(\sqrt{C_p}b(a))$ 乘 $S_a$ 即得单分量二点系数为一。由 (4)，纯幂非零有限振幅另需且只需 $\int_0^{a_0}(d(a)-\Delta)\,da/a$ 有有限值，见[格距微分](../ising-ii/mesh.md)。

## 全列给出的严格改进

在同一非零全格距弱极限假设下，(3) 可由[互补正端的比较](endpoint/strict.md)加强成
$$
                 1/2<\Delta<3/4,\qquad
                 3/2<3-2\Delta<2 .
$$
这一步依赖 XY 同号点裂及两副本的有色展开，未用反演律。先用 (3)–(4) 及[同号融合](endpoint/fusion.md)证明等号将迫使两枚同号腿点裂非零。再由[有限最高荷](endpoint/degree.md)、[互补端的整除](kelvin/exclusion.md)及[临界重叠估计](endpoint/closing.md)排除。因而 (4) 第一式的分片常数式还在局部 $L^2$ 收敛，左端可在固定球上由 $C(1+|x|^{-q})$ 支配，取 $2\Delta<q<3/2$。所有二阶以上同号点裂的反射态均为零。这里先取连续极限再碰撞，没有把同一格点的高次谐波直接等同于点裂。

## 由格点直接取低维磁迹

取紧支有限有符号测度 $\sigma$，满足 $|\sigma|(B(x,u))\le K u^s$，$0<u\le1$，$s>2\Delta$。将每个位置舍入到距离至多 $Ca$ 的任一格点 $\pi_a x\in a\mathbb Z^3$，取可测选择。则
$$
 T_a(\sigma)=b(a)^{-1}\int s_{\pi_a x/a}\,d\sigma(x)
   \quad\Longrightarrow\quad \Phi(\sigma).                            \tag{5}
$$
右边是光滑化的均方极限。任意有限族这样的测度与体磁场联合收敛，含全部混合矩。特别包含任意方向平面、光滑紧曲面片的有界面密度，在坐标平面上可直接用单层格点。这里不需要任何额外的平面归一化。

证明如下。固定 $2\Delta<q<s$。由 (4) 的二进倍率迭代及位置单调性，在每个固定有界域上
$$
 b(a)^{-2}G((\pi_a x-\pi'_a y)/a)
       \le C_q (|x-y|+a)^{-q}.                                      \tag{6}
$$
具体地，$b(2a)^2/b(a)^2\le2^q$ 对充分小 $a$ 成立，逐次换到格距与 $a/|x-y|$ 同阶，(4) 及紧倍率有界性控制终项。若该终项格距不够小，直接用 $G\le1$ 和 $b(a)^{-2}\le C a^{-q}$。这里 $\pi'_a$ 允许另一种舍入。两种舍入在非对角给出同一极限。

将 $\sigma$ 卷积非负光滑紧支概率核 $\rho_\epsilon$，球质量上界保持一致。对它和原测度任意一对，(6) 在 $|x-y|\le\delta$ 的绝对积分至多 $C\delta^{s-q}$。远处先取 $a\downarrow0$ 再取 $\epsilon\downarrow0$，由此
$$
 \lim_{\epsilon\downarrow0}\limsup_{a\downarrow0}
   \|T_a(\sigma)-T_a(\rho_\epsilon*\sigma)\|_2=0 .
$$
固定光滑密度时，任选舍入与标准立方格胞的差用两份交叉二点取极限即得均方趋零。标准格胞与中心 Riemann 和之差由光滑性和二点一致界消失。极限核同样给出连续场的均方 Cauchy 性，证得 (5)。用绝对测度及逐颜色 Wick 上界给任意固定阶的一致矩界，故有全矩结论。[复返场的磁迹论证](../non-gaussianity/recurrence/trace.md)遂给非零非负平面窗的任意同向四窗严格亏损。该文只先从连续场取迹，这里用全列正则变化处理了原格单层可能多出的短距方差。

## 与共形性的边界

以上条件等价于**唯一非零标度极限，允许正常数倍**。二点已经满足反演律。四点及更高阶的反演律仍须证明。在 [Ising II 的归一化归约](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ea85914555057/research/unique-cft-lean/output/UniqueCFT/Model/Uniqueness.lean#L29)中，由尺度极限得到共形核调用了[观测路径估计](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ea85914555057/research/unique-cft-lean/output/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)。其中来自格点的外场屏蔽和局部奇偶估计不能从 (1)–(6) 直接引用到连续自旋。
