# 两个格点检验下的唯一共形极限

**条件定理，研究推导待复核。** 模型为三维最近邻铁磁 XY 在自由磁化率端点 $\beta_\chi$ 的全格自由态。取自由盒热力学极限之后再变格距。这里把 [Ising II 的唯一共形极限](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Comparator/Unique.lean#L13)的归一化、尺度作用和竞争极限论证用于整个实二分量场。格点比较另用 XY 的荷源、双副本和空间镜奇性。结论不需要 $\beta_\chi=\beta_{\rm ord}$。

## 两个输入

用[高斯探针的方差单位和两个荷源](source.md)，记 $\lambda_{a,j}(f,g)$ 为第 $j$ 个负实根的负倒数，由大到小排，重根计重数，不足补零。$f,g$ 分别是正荷和负荷的任意非负光滑紧支窗。这里每个窗都用同一套格距单位。

* **收敛。** 对每对 $f,g$，只要求 $\lambda_{a,1}(f,g)$ 在 $a\downarrow0$ 时有极限。若无根取零。用第一项先确定下文的 $\Delta$。
* **反演。** 对支在原点之外的 $f,g$，令 $If(x)=|x|^{2\Delta-6}f(x/|x|^2)$。只要求
$$
        \lambda_{a,1}(If,Ig)-\lambda_{a,1}(f,g)\longrightarrow0 .
$$

两项合起来也为必要条件。全弱极限给出全部整函数的紧一致收敛，反演律使极限的两份函数相等，再用局部零点计数即可。两项均未在原格证明，沿任意正实格距检验。若已经从别处证明有一个正单位下的非零全弱极限，第一项可直接略去。第二项可以改成下文的独立充分条件。

## 结论

存在正的确定性 $z(a)$、强 Schwartz 对偶上的磁场律 $\mu$、共同真空的二分量 Wightman 分布族 $W$ 和实数 $\Delta$，同时满足以下四项。

1. $z(a)a^3\sum_x f(ax)\cdot s_x$ 在所有实格距趋零时依律及按全部联合矩收敛到 $\Phi(f)$，$\Phi\sim\mu$。允许任意多个不同的向量 Schwartz 测试，所有相应乘积可积。
2. $\Phi$ 居中、非零，满足 OS 正向重构的条件，重构为 $2+1$ 维的 $W$。有非高斯线性边缘。每个单位内部方向上，同向任意四个非零非负实 Schwartz 窗的四阶累积量严格负，且对应的截断 Wightman 四点非零。
3. 对任意有限族向量测试，$\Phi(f(r\,\cdot))$ 与 $r^{\Delta-3}\Phi(f)$ 同联合律。每个分量词 $\mathbf i$ 有实解析分离核 $K_{\mathbf i}$，代表全部避开碰撞的紧支联合测试。对任意互异的 $x_1,\ldots,x_n$、$Q\in O(3)$、$r>0$、$u\in\mathbb R^3$，
$$
 \begin{aligned}
 K_{\mathbf i}((rQx_j+u)_j)&=r^{-n\Delta}K_{\mathbf i}((x_j)_j),\\
 K_{\mathbf i}((x_j/|x_j|^2)_j)&=\prod_j |x_j|^{2\Delta}K_{\mathbf i}((x_j)_j)
                   &&(x_j\ne0),\\
 K_{ij}(x,y)&=\delta_{ij}|x-y|^{-2\Delta}.
 \end{aligned}
$$
4. 任取正格距列 $a_j\to0$、确定性正函数 $w$，仅假设同一自由态下 $w(a_j)S_{a_j}$ 弱收敛到非零律 $\eta$。则原列 $w(a_j)/z(a_j)\to c\in(0,\infty)$。对每个 $b>0$，$\eta$ 是 $b\Phi$ 的律当且仅当 $b=c$。对每个实 $\delta$，$\eta$ 有维数 $\delta$ 的伸缩律当且仅当 $\delta=\Delta$。$\eta$ 有 Wightman 重构，而且**每个**这样的重构 $T$ 都满足 $T_{\mathbf i}=c^n W_{\mathbf i}$，等式在全部联合 Schwartz 测试上成立。

因而在所有非零弱子列中，要求分量二点系数为一时，场律、维数和重构分布族这一三元组唯一。格距函数 $z$ 本身可以乘任何趋于一的正函数。由[同号两腿与互补正端](endpoint/strict.md)还得 $1/2<\Delta<3/4$，这一步只用非零全极限及 XY 格点输入。[Ising 的严格维数界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/TwoPoint/Full.lean#L50)也在唯一性结论以外另取格点估计。

## 证明

[首根全列定理的直接证明](pole/direct.md)把格距问题只留给同一个读数。首参数在伸缩下的乘法公式及高斯探针的 Laplace 唯一性先给所有聚点的共同纯幂二点。[两团奇词投影](stress/mass.md)使缩窗与宏观窗的首项只剩一枚磁腿。[远腿四阶亏损](pole/deficit.md)保证按四阶亏损形成的 Hilbert 空间中有非零远腿向量。对这个向量以远处正窗作凸逼近，可使[首根在无穷远响应中有正留数](pole/visible.md)。

在上述开源族中取首根重数和最小的源。先将两团平移拉开，用共同首根的位移识别全部聚点的无穷远磁响应。再将两份内场同时缩小，沿共同子列选两个内场极限。在这两个极限上再次取最小重数和，通过根簇重心的解析性恢复原来两份场的局部磁响应。对测试极化并平移外腿，全部连通核、矩和场律由此恢复。没有预设高阶磁矩伸缩协变，也不用预设根是单根。另有[经复返和根斜率的证明](pole/full.md)及较短的[有限根版本](finite.md)。

取 $z(a)=1/(\sqrt{C_p} b(a))$，粗格距未定义处任意正延拓。全矩收敛、精确伸缩律、无接触质量和二点系数一来自[换元 (2)–(4)](normalization.md#标度和指数)。对分离的任意紧支联合测试，分离核的局部一致收敛给出配对积分，因紧支离对角正距，格点 Riemann 和也有此极限。[非高斯共同子列](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L17)在同一方差单位下只能趋向这一个极限。因此连同其联合重构一起换单位，就有第 2 项。绝对可积性同时由[磁矩上盖](../os/field.md)得到。

反演输入随弱极限传入，因为整函数紧一致收敛，局部根按重数连续。[强弱两窗交换](pole/inversion.md)将这一条首根比较变成无穷远磁腿与原点腿的比较。无穷远腿不随平移改变，因此原点腿在反演共轭的平移下协变。对测试取各阶系数、用平移移动原点腿，得到第 3 项。这一步是对二值自旋观测变形的另一种替换。

最后用[同一条原列上的归一化比](normalization.md#只需要哪一种唯一性)，得到 $\eta=\mathcal L(c\Phi)$，$c$ 的唯一性由任一非零测试的方差得到。取伸缩倍率二，同一方差给出 $2^{2\delta}=2^{2\Delta}$，故维数唯一。将共同真空上的两个场都乘 $c$ 就构成一个重构，谱支撑、局域性、共同词域、真空及正性保持，各阶增长上盖只多 $c^n$。若有另一重构，对每个固定分量词取两个 [Wick 旋转核](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/0155108eba577d00495ab5025869a42107bf956a/ONModel3D/QuantumFieldTheory/SpinField/Critical/Definition/Wick.lean#L23)。二者在严格有序欧氏时间的开集上给出同一矩分布，因而作为连续函数相等。该切片为管域内的全实开片，逐坐标恒等定理及管域连通性给整个全纯核相等，取边界值得全部实时间分布相等。这正是 [Ising II 的竞争单位分类](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Limit/Classification.lean#L28)对任意分量词的论证，无须假设竞争极限原有矩收敛。若 $\eta$ 也有同一单位二点，则 $c^2=1$ 及 $c>0$ 确定 $c=1$。

## 格点检验的范围

* **收敛只需三种颜色。** 在单位立方体的任意有限层二进剖分中，各格胞赋正、负、空三色之一。取两窗为正负区域的指示函数。每张图先固定再送格距趋零，甚至可要求正负闭包分离。由[有号方向的四点半范数](pole/mask.md)控制首参数的两槽改变量，用四阶连通核没有对角质量通过弱星稀释，无须已知二点没有白噪声项。
* **反演只需一块源邻域。** 取得尺度协变后，用球面立体投影和权 $W(x)=(2/(1+|x|^2))^{3-\Delta}$。只对球面常源 $(1,1)$ 附近任意小的一块开球，比较两源乘 $W$ 后的首参数在第四坐标反号前后的值即可。见[首根局部比较](kelvin/neighborhood.md)和[一个随机方向](kelvin/average.md)。在格点可先截掉无穷远和原点小邻域，固定截断送格距趋零，再撤截断。

## 一次合并两项输入

在反演保持的固定球 $D=B(5e_1/4,3/4)$ 内，任取对候选维数 $\delta$ 加权反演不变的光滑非负紧支双窗 $A_0$。给所有同球内充分小的光滑非负加窗 $B$，记 $C=A_0+B$，$C^{I,\delta}(x)=|x|^{2\delta-6} C(x/|x|^2)$。只比较
$$
       \lim_{\ell,\ell'\downarrow0}
              [\lambda_{\ell,1}(C)-\lambda_{\ell',1}(C^{I,\delta})]_+=0 .
$$
由[单球内的首根判据](pole/ball.md)这等价于四项结论且 $\Delta=\delta$。证明用[根簇共振](pole/resonance.md)和[将增量从小球延拓到半空间](pole/bounded.md)。两个格距独立变化，固定同一格距比较不在该结论内。

固定候选维数 $0<\delta<3/2$，把球面源乘 $W_\delta$。用 $\Lambda_\ell(a)$ 记双源 $a$ 在格距 $\ell$ 的首参数，$J$ 是球面第四坐标反号。对[明确给出的确定序列](kelvin/curve.md#确定曲线) $a_n$，只需
$$
       \limsup_{\ell,\ell'\downarrow0}
         |\Lambda_\ell(a_n)-\Lambda_{\ell'}(a_n^J)|\le 2^{-n^2}
                \quad\text{对无穷多个 }n .
$$
两种格距独立趋零。另可[只抽一次固定正窗对](kelvin/single.md)，要求上述两格距差的上极限为零这一事件对测试抽样有正概率。每种检验均与本页四项结论连同 $\Delta=\delta$ 等价。抽样版本依赖独立连续系数的解析零集论证，不能代入任意手选的单个特殊方向。若只求唯一性，在抽样版中取 $\delta=1/2$ 作窗权且去掉 $J$ 即可，不约束所求维数。

也可固定互异位置的 $m$ 枚正荷和 $m$ 枚负荷，在原格对每个点只乘一个一次因子。将首根负倒数同一个固定特殊共形变换后的加权读数比较，格距仍独立趋零。对无界多个 $m$，仅要求在指定位置域内各有正测度的构形达到同一极限，就等价于本页全部结论，见[原点标记和消去远点](kelvin/marked.md)。取恒等变换时只给全列唯一性。

## 可以替换反演输入的方法

* 在已有尺度律的场上，记 $K$ 为单位球外到球内的条件期望，$Q(u,v)=\langle u,|K|v\rangle$。取球外任一固定小开球中的实磁多项式，点号表无穷小伸缩。有
$$
       |Q(u,\dot v)-Q(\dot u,v)|\le C\sqrt{Q(u,u)Q(v,v)}
$$
即得共形，反向共形时可取 $C=0$。用[绝对值与反射内积](coboundary/polar.md)及[分数预测的小球生成](fractional.md)。测量时可取递增有限磁矩表，用交叉矩阵的右绝对值计算，先固定表取格距极限。
* [固定球外小窗的预测](prediction.md)只要求一个最小二乘型在伸缩下的一阶反对称部分有界。另有[逐阶有限矩阵](mirror/gram.md)和[原格球谐判据](surface/lattice.md)，均无需真场开环带分隔。

* [变形观测](separated/laplace.md)沿用 Ising II 的局部相似换元和镜奇抵消，在整个 $1/2<\Delta<1$ 内以每格一枚平滑窗加二维噪声代替原始白噪声。只需[真开环带分隔和宽隙偶转移紧性](mirror/transfer.md)加[固定比例单环的定性收缩](screen/laplace.md)。后一个条件用错配填格的真实输入分布，与[只在匹配模型下的条件总变差](screen/variation.md)有区别。两项先验等价于[两个等概率事件的比较](shell.md)，也可和单环比较一起从[有限格点检验](bridge.md)取得，由同一假设还得非零应力和[含固定应力点的 Ward 恒等式](stress/contact.md)。
* [齐次单环格点试验](screen/poisson-grid.md)以标准柱曲率界和[平均方差损失](screen/variance.md)替代连续真场的各项先验及错配填格条件。还可从[原格外幂的反演行列式](stress/volume.md)得到径向能带维数上界，故有[任意多应力的分离核和指定接触](stress/remove.md)。
* [变形场的可辨认度](concentration/test.md)只要求排除一个变形在精度提高时的渐近完美判别。重合质量只要在某列上有多项式下界即够。可另用[一阶信息门槛](packing.md)。
* [未来锥](modular/cone.md)只要求一个磁窗的实投影没有增益。可在[正欧氏时间的有限和](modular/lattice.md)上检验，或从[角均值](equality/mean.md)进入。

目标量词及单位取自[公开定义](https://github.com/TheoryLandscape/three-dimensional-ising-model/blob/ef23ff3da5ab5e87084a3d694f97f04a5c5c75c0/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Definition.lean#L23)。本页只将该数学目标推广到两个分量，并未给出无条件的 XY 唯一共形极限。
