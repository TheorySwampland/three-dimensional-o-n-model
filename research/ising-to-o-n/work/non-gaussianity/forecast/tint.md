# 混色标记的初始张量

**研究推导，待复核。** 采用[逐色加场](palette.md#结论)的三维最近邻零场球面模型、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W 和可积二荷纪录。此处使用方窗的空间正则性。把[同色混合项](../harmonic/extend.md#混合项)的零报告初值推广到多色，作为有号磁报告的输入。

## 结论

$Y,A,v,\eta$ 如[逐色加场](palette.md)。定义
$$
     T_j=\left.\partial_z^{\otimes j}
                     \mathbb E e^{z^\top Y-z^\top A z/2}\right|_{z=0}.
$$
固定共同的至多 $N-1$ 维色空间，取复窗 $F_1,\ldots,F_k$，每处都在其复化中，$|(F_b)_i|\le L v_i$。$k$ 固定，$j$ 任意。则有 $C,a>0$，独立于 $k,j$，使
$$
    \boxed{\quad
    \|T_{k+j}[F_1,\ldots,F_k,\cdot^{[j]}]\|_{\rm HS}
            \le C_{k,L}\sqrt{j!}\, C^{j+1}\eta^{k+a}
            \qquad (j\ge1).
    \quad}                                                         \tag{1}
$$
$[j]$ 指留出全部位置和颜色的 $j$ 个自由指标，那里不要求留空轴。$j=0$ 时可去掉额外的 $\eta^a$，由[有号累积量](../continuation/response/ising.md#单层与实场)及指数展开得到。后述取系数 $k=0$ 也成立。(1) 允许对所有原坐标作同一固定有界线性变换，标记空间限制按原色解释。

## 混色实场的全部中心矩

仍令 $h=\sum t_a f^a\otimes e_a$，$v/2\le f^a\le2v$，场方向留一根空轴，$|t_a|\le c/\eta$。在相应物理概率 $\mathbb P_h$ 下取 $X=Y-Ah$，再取 $Z\sim\mathcal N(0,A)$。有统一界
$$
           \|\mathbb E_h X^{\otimes j}\|_{\rm HS}
               +\|\mathbb E Z^{\otimes j}\|_{\rm HS}
                             \le \sqrt{j!}\, C^{j+1}.             \tag{2}
$$
确实以空轴作时间方向，实场保留实锥稳定性，全部协方差平方和一致有界，均值与 $Ah$ 只差二范数有界的列。故直接用[自由张量](interlace.md#自由张量)中补回协方差和平移的估计，再将时间方向的相位复原。

取 $0<\lambda<1/20$，用相对边长 $\delta=\eta^\lambda$ 的[逐胞主窗投影](../harmonic/degree.md#低阶张量的高空间模式) $P$，每种颜色相同，置 $D=I-P$。在 $\delta R<1$ 时取单点胞。由该处的双差分估计和[逐色加场 (1)](palette.md#结论)，
$$
    \|\mathbb E_h(DX)^{\otimes2}\|_{\rm HS}
            +\|\mathbb E(DZ)^{\otimes2}\|_{\rm HS}
                                     \lesssim \eta^{a_1}
$$
对某个 $a_1>0$。这里用到了 $1<\rho<3/2$，零场的界为 $C\delta^{(3-2\rho)/2}$。

把任意一根腿投在 $D$，用独立等律的 $X'$，平方范数至多
$$
  \|\langle DX,DX'\rangle\|_2
     \|\langle X,X'\rangle\|_{2j-2}^{j-1}
       \le C\eta^{a_1}\sqrt{(2j-2)!}\,C^{2j-1}.
$$
第二因子在 $j=1$ 时取一，其余情形是 $2j-2$ 次矩张量的二范数。高斯同理。故在 (2) 左侧每张矩表中只留全 $P$ 部分，费用至多 $\sqrt{j!} C^{j+1}\eta^{a_1/2}$。

在 $P$ 的归一化胞基中，每根单位基向量逐点至多 $C\delta^{-3/2}v_i$，维数至多 $C\delta^{-3}$。写 $\kappa_l,\kappa_l^*$ 为 $PX,PZ$ 的累积量张量。由[逐色加场 (1)](palette.md#结论)，前两阶之差在二范数中至多 $C\eta^{a_0}$。对 $l\ge3$，
$$
            \|\kappa_l\|_{\rm HS}
                \le l!\,(C\eta\delta^{-3})^l .
$$
确实对数配分去掉二次项在逐点模至多 $c v_i/\eta$ 的复场域有界。在所用实场处沿任一胞基向量的有界线性组合取导数，先用一元 Cauchy 再极化，或给每个参数取半径 $c\delta^{3/2}/(l\eta)$ 的圆周，最后乘维数的 $l/2$ 次幂。

对 $1\le j\le\log(1/\eta)$，在累积量的指数母函数中取变量 $z=\sqrt j$。误差级数
$\sum_{l\ge1} z^l\|\kappa_l-\kappa_l^*\|_{\rm HS}/l!$ 为 $O(\eta^{a_2})$，$a_2>0$。把对称积范数逐项替换成乘积，全部至少有一块误差的分拆在矩张量上的费用至多 $j!z^{-j} e^{C z^2}O(\eta^{a_2})$。更高 $j$ 可在 (2) 中增大基数，吸收固定的 $\eta$ 负幂。连同高空间模式得到
$$
    \|\mathbb E_h X^{\otimes j}-\mathbb E Z^{\otimes j}\|_{\rm HS}
            \le\sqrt{j!}\,C^{j+1}\eta^{a_3}
$$
其中 $a_3>0$ 一致。再次乘以协方差的负二次指数，得到所有 $j\ge1$ 的 Wick 矩有相同上界。

## 沿同一实参数取系数再拆开各色

令 $F=\sum_a f^a\otimes e_a$ 如上。考虑
$$
    V_j(s)=\left.\partial_z^{\otimes j}\mathbb E
         \exp\{(s F+z)^\top Y-(s F+z)^\top A(s F+z)/2\}\right|_{z=0}.
$$
实 $|s|\le c/\eta$ 时，它等于上述 Wick 矩乘 $\mathbb E e^{s F^\top Y-s^2 F^\top A F/2}$，后一量一致有界。复圆上的粗界由[自由张量 (2)](interlace.md#自由张量)的零场版给出，仅须转回时间坐标的相位。因此[实区间取系数 (3)](interlace.md#从实区间取固定系数)取 $\epsilon=0$，缩小一次幂指数即可证明 (1) 的同窗 $F$ 版本。

给定结论中的任意 $k$ 根窗，在共同颜色空间取实正交基 $e_a$，令各 $f^a$ 从 $v$ 出发加上这些窗各色分量的实部、虚部的小实线性组合。参数在固定小立方体内时仍满足 $v/2\le f^a\le 2v$。按 $k$ 次多项式插值取其最高次混合项并复线性合并即为 (1)。插值只增加依赖 $k,L,N$ 的常数。
