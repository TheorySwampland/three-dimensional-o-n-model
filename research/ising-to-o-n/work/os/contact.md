# 保留接触项的多分量旋转不变性

固定有限 $N\ge2$，[周期磁化率端点](../continuity/endpoint.md)或[体磁化起点](../continuity/boundary.md)的平移不变临界态 $\nu$。取 $a\downarrow0$ 的任一给定格距列，$n=\lfloor1/a\rfloor$，$B_a^2=n^3 X_n$，沿该列已有同一场
$$
        \Phi_a^i(f)=B_a^{-1}\sum_x f(ax)s_x^i
$$
的联合矩收敛。用 $S_{a,c},S_c$ 记格点和极限的矩，$c=(c_1,\ldots,c_k)$ 为任意分量词，空词的矩是一。对 $Q\in SO(3)$ 写 $F^Q(x_1,\ldots,x_k)=F(Qx_1,\ldots,Qx_k)$。

**延拓命题。** 若每个分量词在支撑避开全部两点对角线的紧支光滑测试上满足 $S_c(F^Q)=S_c(F)$，则在全部联合 Schwartz 测试上成立。只须假定两两分离的紧支光滑乘积版本。加上格点已有的一个空间反射即得 $O(3)$。此处没有对 $X_{\delta n}/X_n$ 作趋零假设，二点接触质量可为正。

下文给出从分离旋转到全旋转的独立步骤。标量情形 [Ising I 的入口](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/ising-i-lean/output/IsingI/UniversalOS.lean#L34-L49) 在得到分离旋转后用无对角质量。这里替换的是这一步。证明本身不需对角质量的存在性定理。

## 小块内任意加权二次和

取实紧支光滑 $f,g$。固定光滑径向 $\psi$，在原点邻域等于一，支在单位球内，$0\le\psi\le1$。写 $\psi_\delta(z)=\psi(z/\delta)$。任取两个标签 $i,j$，置
$$
 A_{a,\delta}=B_a^{-2}\sum_{x,y}
 f(ax)g(ay)\psi_\delta(a(x-y))s_x^i s_y^j .
$$
则对 $0<a\le\delta$、$\delta$ 充分小，
$$
                   \operatorname{Var}_\nu A_{a,\delta}\le C_{f,g}\delta . \tag{1}
$$

把 $ax$ 落在半开方块 $\delta(u+[0,1)^3)$ 的部分记为 $A_u$。它只读边长 $3\delta$ 的扩大块 $D_u$，非零块数最多 $C_f\delta^{-3}$。对格点落在 $D_u$ 的单分量和 $Z_h=B_a^{-1}\sum_{ax\in D_u}s_x^h$，有
$$
           \|Z_h\|_4\le C\delta^{3/2}.
$$
这是因为块内格点数至多 $C(\delta n)^3$，各点二点行和只需用 $X_n$，再用[单方向矩母函数界](../continuity/endpoint.md#方差单位和场) (3)。四标签单项式期望非负，包括各点有重合的情形。确实，在有限零场图上展开边指数后各项按站点成为球面坐标幂矩的乘积，随后取局部极限。因此展开 $A_u^2$ 后可把各系数换成绝对值上界，得到
$$
          \|A_u\|_2^2\le \|f\|_\infty^2\|g\|_\infty^2
           \nu(Z_i^2 Z_j^2)\le C\delta^6.
$$
由[任意块最大相关](../continuity/maximal.md) (1)，远块间
$$
     |\operatorname{Cov}(A_u,A_v)|
        \le C\delta^6(1+|u-v|_\infty)^{-1}.
$$
相邻的有界多个指数差用 Cauchy–Schwarz，同式仍成立。每行的距离权求和不超过 $C\delta^{-2}$，故总和至多 $C\delta^6\delta^{-3}\delta^{-2}$，即 (1)。

## 一对近点的消去

记 $F(x,y,z)=f(x)g(y)G(z)$，$G$ 为其余变量的紧支光滑乘积，$c=(i,j,b)$。由 (1) 与 Cauchy–Schwarz，先固定 $\delta$ 过格距极限，有
$$
 \left|S_c(F\psi_\delta(x-y))-
 S_{ij}((f\otimes g)\psi_\delta(x-y))S_b(G)\right|\le C_F\sqrt\delta . \tag{2}
$$
其余变量的随机乘积在 $L^2$ 一致有界由 Hölder 和单分量矩界得出。它们可与所选的一对任意重叠。

又有
$$
 \left|S_{ij}((f^Q\otimes g^Q)\psi_\delta(x-y))-
 S_{ij}((f\otimes g)\psi_\delta(x-y))\right|\le C_{f,g}\delta .       \tag{3}
$$
的确，格点式中将 $g(ay)$ 换为 $g(ax)$，代价至多 $C_{f,g}\delta$，因为 $|a(x-y)|\le\delta$，二点行和至多 $X_n$。换后由平移不变性得
$$
  \left[\frac1{X_n}\sum_z\psi_\delta(az)\nu(s_0^i s_z^j)\right]
        n^{-3}\sum_x (fg)(ax).
$$
方括号不超过一且不依赖测试。将 $f,g$ 同时旋转，第二因子仍趋于相同的积分，故有 (3)。此处无需单独选择方括号收敛的子列。

按词长归纳。零阶显然，一阶由零场对称性。若已知低阶的全旋转，置 $\Delta_c(H)=S_c(H^Q)-S_c(H)$，由 (2)、(3) 及截断的径向性得
$$
        \lim_{\delta\downarrow0}\Delta_c(F\psi_\delta(x-y))=0.         \tag{4}
$$
对任意选定的一对同样成立，置换时标签随变量移动。由各阶单项式期望非负和 Hölder，在固定紧集上有一致的 $|S_{a,c}(H)|\le C\|H\|_\infty$。故将任意紧支光滑 $F$ 用支在同一较大紧集的有限和乘积一致逼近，误差乘截断后对 $\delta$ 一致，(4) 仍成立。这里只需有限个光滑单位分解作直积，在每格用函数的抽样值。

给每一对 $r<s$ 用各自的参数 $\delta_{rs}$。则
$$
 \Delta_c\left(F\prod_{r<s}(1-\psi_{\delta_{rs}}(x_r-x_s))\right)=0
$$
由分离旋转成立。若只知分离乘积的版本，将这个紧支撑集以足够细的直积网格作上述逼近，每个非零项的各因子支撑两两分离。依次令一个参数趋零，其余固定。每次 (4) 去掉一个因子，直至得到 $\Delta_c(F)=0$。最后由联合 Schwartz 连续性即得命题。

## 精确的对角限制

若使用正 Radon 矩测度，(2) 还给出比旋转延拓更强的结论。记 $D_{12}=\{x_1=x_2\}$，则
$$
      S_{ijb}|_{D_{12}}=(S_{ij}|_{D_{12}})\otimes S_b .               \tag{5}
$$
直接在紧支乘积上支配收敛，再用一致逼近即可。二点限制由空间平移和内部对称性为 $\kappa\mathbf1_{i=j}\,dx\,\delta_x(dy)$，$\kappa\ge0$。任意两点分属不同矩因子时，乘积测度在该对角线上为零，因为每个因子限制在紧盒后的单点边缘无原子。后一事实可将该盒的小平移在指定坐标上取无穷多个不同位置，若有单点质量则在稍大紧盒内得到无穷质量。

因此对连通矩按阶数归纳，在矩的分拆中，指定两点不在同块的项在该对角上为零，两点单独成块的项之和恰好用尽 (5)，包含它们的其余真子块由归纳也无此质量。三阶起的连通矩都不给任何两点对角线质量。特别地，若二点只有接触质量，则全场是高斯白噪声。事实上支撑分离的不同点附近的二点矩为零，此时还须消去分离的高阶矩，见下段。

对分离构形可用反射正性。取一个严格支撑超平面隔开一个点及其余点，在充分小的直积邻域上做反射 Cauchy–Schwarz。单点侧的反射平方范数由二点纯接触为零，另一侧有限，故分离矩在该直积邻域上为零。任一互异构形均有这样的外露点和超平面。由全旋转和平移可用任意方向，故分离高阶矩全零。结合上述连通矩无对角质量及矩确定性，得到白噪声结论。此结论没有排除某些网格出现这种情形。
