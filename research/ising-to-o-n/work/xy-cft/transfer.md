# 两个格点检验下的唯一共形极限

**条件定理，研究推导待复核。** 模型为三维最近邻铁磁 XY 在自由磁化率端点 $\beta_\chi$ 的全格自由态。取自由盒热力学极限之后再变格距。这里把 [Ising II 的唯一共形极限](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Comparator/Unique.lean#L13)的归一化、尺度作用和竞争极限论证用于整个实二分量场。格点比较另用 XY 的荷源、双副本和空间镜奇性。结论不需要 $\beta_\chi=\beta_{\rm ord}$。

## 两个输入

用[高斯探针的方差单位和两个荷源](source.md)，记 $\lambda_{a,j}(f,g)$ 为第 $j$ 个负实根的负倒数，由大到小排，重根计重数，不足补零。$f,g$ 分别是正荷和负荷的任意非负光滑紧支窗。这里每个窗都用同一套格距单位。

* **收敛。** 对[内窗和远腿下界决定的有限个指标](finite.md#非零留数落在有限段)，各 $\lambda_{a,j}(f,g)$ 在 $a\downarrow0$ 时有极限。对此条件，先用任一已证的非高斯子列固定首参数的正下界。检验首参数后，二点及下文的 $\Delta$ 就已确定。
* **反演。** 对支在原点之外的 $f,g$，令 $If(x)=|x|^{2\Delta-6}f(x/|x|^2)$。只要求
$$
        \lambda_{a,1}(If,Ig)-\lambda_{a,1}(f,g)\longrightarrow0 .
$$

两项均为未证的估计，沿任意正实格距检验。若已经从别处证明有一个正单位下的非零全弱极限，第一项可直接略去。第二项可以改成下文的独立充分条件。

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

因而在所有非零弱子列中，要求分量二点系数为一时，场律、维数和重构分布族这一三元组唯一。格距函数 $z$ 本身可以乘任何趋于一的正函数。由已有格点幂界还得 $1/2<\Delta\le3/4$。排除右端是额外问题，见[同号两腿](endpoint/fusion.md)。[Ising 的严格维数界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/TwoPoint/Full.lean#L50)用到了更强的格点估计。

## 证明

[正归一化归约](normalization.md)是第一步。收敛输入先由首个参数在伸缩下的乘法公式和高斯探针的 Laplace 唯一性给出所有聚点的公共纯幂二点。随后[两团尺度分离](stress/mass.md)使缩窗与宏观窗的首阶作用只剩单磁腿。[远腿四阶亏损](pole/deficit.md)保证对任一聚点，该作用在内窗的某个有限序号的零点上可见。将这个零点附近的全部根相加，按[根和位移 (7)](finite.md#零点和的移动)恢复任一外窗的单腿响应。极化并平移这条腿，所有聚点的全部矩相同。于是已有非零全弱极限。此处无须先假设每个聚点伸缩协变。

取 $z(a)=1/(\sqrt{C_p} b(a))$，粗格距未定义处任意正延拓。全矩收敛、精确伸缩律、无接触质量和二点系数一来自[换元 (2)–(4)](normalization.md#标度和指数)。对分离的任意紧支联合测试，分离核的局部一致收敛给出配对积分，因紧支离对角正距，格点 Riemann 和也有此极限。[非高斯共同子列](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L17)在同一方差单位下只能趋向这一个极限。因此连同其联合重构一起换单位，就有第 2 项。绝对可积性同时由[磁矩上盖](../os/field.md)得到。

反演输入随弱极限传入，因为整函数紧一致收敛，局部根按重数连续。[强弱两窗交换](pole/inversion.md)将这一条首根比较变成无穷远磁腿与原点腿的比较。无穷远腿不随平移改变，因此原点腿在反演共轭的平移下协变。对测试取各阶系数、用平移移动原点腿，得到第 3 项。这一步是对二值自旋观测变形的另一种替换。

最后用[同一条原列上的归一化比](normalization.md#只需要哪一种唯一性)，得到 $\eta=\mathcal L(c\Phi)$，$c$ 的唯一性由任一非零测试的方差得到。取伸缩倍率二，同一方差给出 $2^{2\delta}=2^{2\Delta}$，故维数唯一。将共同真空上的两个场都乘 $c$ 就构成一个重构，谱支撑、局域性、共同词域、真空及正性保持，各阶增长上盖只多 $c^n$。若有另一重构，对每个固定分量词取两个 [Wick 旋转核](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/0155108eba577d00495ab5025869a42107bf956a/ONModel3D/QuantumFieldTheory/SpinField/Critical/Definition/Wick.lean#L23)。二者在严格有序欧氏时间的开集上给出同一矩分布，因而作为连续函数相等。该切片为管域内的全实开片，逐坐标恒等定理及管域连通性给整个全纯核相等，取边界值得全部实时间分布相等。这正是 [Ising II 的竞争单位分类](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Limit/Classification.lean#L28)对任意分量词的论证，无须假设竞争极限原有矩收敛。若 $\eta$ 也有同一单位二点，则 $c^2=1$ 及 $c>0$ 确定 $c=1$。

## 可以替换反演输入的三种方法

* [变形观测](separated/ward.md)承接 Ising II 的逐格求和。用局部预测及屏蔽，让特殊共形运动的一阶读数为零。[宽环偶紧传播](mirror/transfer.md)用 XY 的反射和实际配对给出所需的两种预测幂。各文所列前提须一起满足。
* [局部互奇](packing.md)只要求排除一个变形在精度提高时的渐近完美判别。固定正噪声下两律等价还不够。
* [未来锥](modular/cone.md)将几何模作用压到一个磁窗的实投影增益；另可直接用[正欧氏时间的有限和](modular/lattice.md)。这些判据作用在同一格距极限上。

目标量词及单位取自[公开定义](https://github.com/TheoryLandscape/three-dimensional-ising-model/blob/ef23ff3da5ab5e87084a3d694f97f04a5c5c75c0/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Definition.lean#L23)。本页只将该数学目标推广到两个分量，并未给出无条件的 XY 唯一共形极限。
