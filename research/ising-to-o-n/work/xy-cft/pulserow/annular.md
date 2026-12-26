# 任意有界平面片内的分裂与环带

**研究推导，待复核。** 用[物理平面网](convex.md)、[全尺度的内部核分解](physical.md#开区中的共同有限输出)、[直缝删除](../armmotion/seam.md)。固定一份方差单位的自由 XY 聚点和超滤。以下给出 [Ising 的 AnnularSplit、LocalSplit 和 ThickDual](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/TypeI/Annulus.lean#L36)，没有边界形状限制。

## 从平面紧集对偶取得中间因子

$\mathcal R(\Pi)=\mathcal B(\mathcal K_0)$。事实上，由[水平投影](../armmotion/boost.md#水平投影与物理网)，平面整网生成全时空网。若 $T$ 与之对易，则对任意局域算子 $A$，函数
$$
           \langle T^*\Omega,e^{itH}A\Omega\rangle
                   =\langle e^{itH}A^*\Omega,T\Omega\rangle
$$
的谱同时在两条相反的闭半轴上，因此为常数。由[物理零能真空唯一](../modular/reset.md#真空生成的部分)，取长时间平均后得常数 $\omega(T)\omega(A)$，循环性即给 $T$ 是标量。

任取非空开集 $U\Subset V$，$U$ 有界。可在两片间放两个有界有限格形 $U\Subset P_s\Subset P_t\Subset V$，使
$$
             \mathcal R(P_j)=\mathcal R(\overline{P_j}^{\,c})'
                            \qquad (j=s,t).                          \tag{1}
$$
取一张包含 $\overline U$ 的紧有限格形，以最大范数作正开增厚 $P_r$，限制在仍严格含于 $V$ 的参数区间。$r<r'$ 时 $\overline P_r\subset P_{r'}$。由[紧集外部对偶 (1)](convex.md#外部的补全)，
$$
                \mathcal R(\overline P_r^{\,c})'
                               =\bigcap_{q>r}\mathcal R(P_q).
$$
物理 Hilbert 空间可分，见[能带核分解](physical.md#开区中的共同有限输出)。单位球带弱算子拓扑是紧可度量空间。因此除去至多可数个 $r$，递增的弱闭单位球族在 $r$ 右连续。具体地，若右极限多一枚元素，取可数基中一只避开原球且含该元素的开集，该基元对这一差别只会出现一次。故可取所需 $s,t$。

由直缝删除，每个 $P_j$ 的全部边缘可去掉，因它们落在有限条直线上。因此
$$
            \mathcal R(P_j)\vee\mathcal R(\overline P_j^{\,c})
                                   =\mathcal B(\mathcal K_0).
$$
结合 (1) 得 $\mathcal R(P_j)$ 为因子。相同论证表明，任一单调参数的有界开集族 $P_r$ 若满足 $r<r'\Rightarrow\overline P_r\Subset P_{r'}$，则 (1) 也只可能在至多可数个参数处失败。后一断言不需要其边缘可去掉。

## 两个严格分开的边界

记 $M=\mathcal R(P_s),\,N=\mathcal R(P_t)'$。两者以及它们的并均有循环分离真空，分别用内部、外部和中间开盒即可。由[任意紧内时空片的核分解和实时间留白](physical.md#开区中的共同有限输出)，真空联合态在 $M\bar\otimes N$ 上正规。明确地，取 $P_s$ 的发展代数及其能带核估计，因 $P_s\Subset P_t$，它的小实时间平移在 $N'$ 中。按[独立副本等距](../equality/phase.md#互信息和有限测量)，两槽乘法给出正规映射
$$
                          M\bar\otimes N\longrightarrow M\vee N .
$$
也可直接取该正规态的 GNS 表示，因 $\Omega$ 对并循环，稠密集上的乘积表示正是它。两因子之空间张量积仍是因子，故保幺正规表示忠实。两侧代数均处于标准形式，因而同构由酉实现。具体地，在并代数的自然正锥中取忠实真空乘积态的向量 $\zeta$，将 $AB\zeta$ 映至 $A\Omega\otimes B\Omega$，$A\in M,B\in N$，即得所需酉。

在后一表示中取 $\mathcal B(\mathcal K_0)\otimes1$，送回得 I 型因子 $F$，满足
$$
              \boxed{\qquad \mathcal R(U)\subset F\subset\mathcal R(V).\qquad}
                                                                    \tag{2}
$$
若 $U$ 为空，可直接取标量因子。与[只用小矩形得到内矩阵](../screening/matrix.md#在一只小盒中先放入无穷-i-型因子)相比，(2) 的小端允许任意形状和任意个分支。此处对中间有限格形的内部及其外部先用 (1) 和去缝得到因子，绕开在非矩形外部另证交叠乘积的忠实性。

## 环带对易子与局部回收

若 $K\Subset D\Subset W\Subset V\Subset A$ 为开集，$V$ 有界，允许 $A$ 无界，则
$$
          \boxed{\quad
          \mathcal R(A\setminus\overline K)'
                      \subset\mathcal R(D)\vee\mathcal R(V)' .
                \quad}                                              \tag{3}
$$
取紧集 $C=\overline V\setminus D\subset A\setminus\overline K$。$\mathcal R(D)'\cap\mathcal R(V)$ 中的每一算子都与 $\mathcal R(C^c)$ 对易，因为 $C^c=D\cup\overline V^{\,c}$。由[紧集对偶](convex.md#外部的补全)得到它属于 $\mathcal R(A\setminus\overline K)$，取对易子即得 (3)。

只给 $K\Subset D\Subset W\Subset A$ 时，在 $W,A$ 间插入 $V$，由 (2) 有 $\mathcal R(W)\subset F\subset\mathcal R(V)$，这就是 (3) 配用的环带分裂。为说明它的具体用法，假设代数 $T$ 含 $\mathcal R(A\setminus\overline K)$，并且 $\mathcal R(D)$ 中与 $\mathcal R(W)\cap T$ 对易的每一算子也都与 $\mathcal R(W)$ 对易。那么
$$
                           \mathcal R(W)\subset T .                 \tag{4}
$$
确实在 $F=\mathcal B(\mathcal H_1)\otimes1$ 的分解下，$T'\subset\mathcal R(D)\vee\mathcal R(V)'$ 中每一算子的第二槽矩阵系数都在第一槽的 $\mathcal R(D)$ 中，又与 $\mathcal R(W)\cap T$ 对易。逐一使用假设再重组系数，得 $T'\subset\mathcal R(W)'$。这也是[矩阵系数回收](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/TypeI/Split.lean#L65)。全套陈述随一张类空平面作同一 Poincaré 移动仍成立。
