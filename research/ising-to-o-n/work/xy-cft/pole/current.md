# 内部旋转流的反对称磁点对与荷谱隙

**条件推导，待复核。** 取三维最近邻临界自由 XY 的一条共形磁场子列，采用[径向插入](../stress/radial.md)及[单应力分离核](../stress/diagonal.md)的假设。$Z$ 为复荷一，$\langle Z(x)\bar Z(y)\rangle=|x-y|^{-q}$，$q=2h$，$1/2<h<1$。取单位向量 $n$，定义
$$
       J_\epsilon(n,z)=\frac{(2\epsilon)^{q-2}}{2\mathrm i}
          \big[ Z(z-\epsilon n)\bar Z(z+\epsilon n)
                       -Z(z+\epsilon n)\bar Z(z-\epsilon n)\big].
$$
在单位球内的 $J_\epsilon(n,0)$ 随 $\epsilon\downarrow0$ 强收敛，记极限为 $n\cdot J$，且
$$
          B_J=\lim_{\epsilon\downarrow0}
                        \|J_\epsilon(n,0)\|_{\rm rad}^2
$$
存在，非负，与 $n$ 无关。若 $B_J>0$，此流在各普通磁点的向外通量给出内部荷。特别再假设非零全格距磁场极限，则有
$$
                    L_3>2L_2-h .
$$
此处 $L_j$ 是[整数荷谱底](../convex.md)。尚未在原模型证明 $B_J>0$。

## 正交投影与通量

按[截能生成元](../stress/radial.md#截能生成元)，荷零的能量二以下没有非零自旋。事实上自旋一以上的初级能量至少二，而非真空标量的平移后裔至少有能量 $q+1>2$，见[中性谱隙](band.md#结论)。$J_\epsilon$ 对 $n$ 为奇，故没有标量部。能量二只可能取自旋一初级。于是
$$
  J_\epsilon(n,0)
       =(\epsilon/\epsilon_0)^{D-2}J_{\epsilon_0}(n,0)
       \longrightarrow E_D(\{2\})J_{\epsilon_0}(n,0).
$$
在自旋一上，绕 $n$ 的转动不变向量沿该轴，故投影是 $n$ 的线性函数。能量二的自旋一初级由[散度范数 (4)](../stress/radial.md#截能生成元)守恒。按[两个径向态的分离配对](../stress/radial.md#两个任意径向态的分离配对)，一枚或两枚该插入与任意普通磁点的分离核及中心差商收敛到相应的共形核。

记 $\mathcal I_{ij}(z)=\delta_{ij}-2z_i z_j/|z|^2$。共形换元给出
$$
 \begin{split}
   \langle J_i(z)J_j(0)\rangle&=
                   B_J |z|^{-4}\mathcal I_{ij}(z),\\
   \langle J_i(z) Z(x)\bar Z(y)\rangle&=
      \mathrm i B_J\frac{|x-y|^{1-q}}{|z-x||z-y|}
           \left[\frac{z_i-x_i}{|z-x|^2}
                      -\frac{z_i-y_i}{|z-y|^2}\right].
 \end{split}                                                       \tag{1}
$$
第二式先将矢量放到无穷远，由转动、平移和伸缩只余位置差的方向与给定次数，反演还原。取 $x=-\epsilon n,y=\epsilon n$，用 $J_\epsilon$ 的定义与第一式比较即定常数。

取球面通量作用于球心的一枚 $Z$，得到的径向向量与半径无关，由分离核的散度为零及球外普通词稠密即得。该向量存在于径向空间，可把小球面分片，每片在正距的两个径向态之间作配对；等价地先用模板表述，范数差按镜像自配趋零，只需两份模板及两枚普通点。共同伸缩说明通量向量能量为 $h$，荷一。由[最低磁层唯一性](../stress/fusion.md)，它是 $Z$ 的倍数。与外侧一枚 $\bar Z$ 配对，(1) 给倍数 $4\pi\mathrm i B_J$；作用在 $\bar Z$ 上则反号。将外端固定在球外，对每个球心小球应用此式，再以散度零合并，得到任一闭球面上的单流等式
$$
    \int_{\partial B}\!\langle \nu\cdot J(z)\,Z(E)\rangle\,dS
           =4\pi\mathrm i B_J \,k_B(E)\langle Z(E)\rangle.           \tag{2}
$$
这里全部点互异且不在球面，$k_B$ 为内部的总代数荷。仅主张分离读数，不在相交处相乘两个流。

## 低能三荷

现在加非零全格距假设且 $B_J>0$。若 $L_3=2L_2-h$，取[谱平移 (2)](shift.md#归一化的三荷向量)中的 $\chi_s$。对任一固定模板，在两端配对中把 $\chi_s$ 换为 $Y$ 的误差趋零，由[固定普通词 (3)](shift.md#固定普通磁词的读数)即知。在距零有正间隙的固定小球外，$\chi_s$ 及其反演的合成外词有[一致反射范数上界](../surface/stress-gap.md)，该文 (6)–(7) 的几何估计仅用真二荷、普通腿和谱底未取到，并未用应力非零。故可在固定小球内让模板强趋于 $J$，配对误差对 $s$ 一致。有限覆盖单位球面得到
$$
 \lim_{s\downarrow0}\int_{S^2}
             \langle\chi_s;\nu\cdot J(z);\chi_s\rangle\,dS
         =\int_{S^2}\langle Y;\nu\cdot J(z);Y\rangle\,dS .
$$
对固定 $s$ 的通量在 (2) 中以同号点对逼近全部真二荷即可。两端带流的极限用同一小球外反射范数，在固定 $s$ 下所需的强收敛由[多端点裂](../several.md)给出。两侧的内外端均归一，但左边内部荷为三，右边为二，故与 (2) 矛盾。若只假设[非零自旋二系数](../surface/stress-gap.md)，也有同样的严格谱隙结论。
