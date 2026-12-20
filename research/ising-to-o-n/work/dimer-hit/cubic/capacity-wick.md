# 任意分量球面模型的标号矩与积和式

## 配对上界

给定有限零场铁磁单位球面模型，$N\ge2$。取
$$
       Z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2,\qquad
       G_{ij}=\langle Z_i\bar Z_j\rangle
                       =\langle s_i^1 s_j^1\rangle .
$$
允许各标签用非负线性组合代替单点。对两份长度 $k$ 的有序列表 $A,B$，置
$$
      M(A,B)=\Big\langle\prod_{i\in A} Z_i
                              \prod_{j\in B}\bar Z_j\Big\rangle.
$$
若 $B$ 由 $l$ 种标签组成，重数 $b_1,\ldots,b_l$，则
$$
 \boxed{\quad
   0\le M(A,B)\le
      \frac{k^k}{k!}\left(\prod_{j=1}^l\frac{b_j!}{b_j^{b_j}}\right)
                                 \operatorname{per} G_{A,B}.
     \quad}                                                          \tag{1}
$$
积和式按全部带编号标签计算。可交换两份列表，取两个因子中较小者。一般因子至多 $e^k$，一种标签时因子为一。固定 $l$ 时至多为 $C_l(1+k)^{(l-1)/2}$，由 Stirling 界即得。乘在各标签上的正比例因子不计入类型数。

另有一个不损失因子的算子估计。用同一批非负线性组合 $Z_1,\ldots,Z_n$ 同时作为正、负标签库。记 $M_k$ 为全部 $n^k$ 个有序列表上的矩阵 $M(A,B)$。对任意逐项非负向量 $q$，
$$
       \boxed{\quad
         M_k q^{\otimes k}\le k!(Gq)^{\otimes k},\qquad
                        \|M_k\|_{\rm op}\le k!\|G\|_{\rm op}^k .
              \quad}                                                \tag{2}
$$
第一条为逐项不等式。这里不假设任意坐标标号的逐项高斯配对比较。

## 固定负荷源

记 $P(p,q)=\langle e^{p\cdot Z+q\cdot\bar Z}\rangle$。两组源可以用不同的标签库。按[独立荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，所有系数非负，每项两类次数相同。固定 $q\ge0$，作为 $p$ 的函数有非负系数的实稳定多项式逼近，见[半平面约定](charge-pole.md#平面荷与普通实稳定性)。这一点在任意次正荷微分后仍成立。对多项式可逐个变量用单变量导数的实稳定闭包，求导后允许恒零。重复标号也可先用独立变量。

对任意部分标签列表 $D$，令 $P_D$ 为对应的正荷源导数。在 $p=0$，实稳定性的对数导数比较给
$$
                    P_{D+i+j} P_D\le P_{D+i}P_{D+j}.
$$
确实对严格正实自变量，$\partial_i\log P_D$ 沿另一个上半平面变量的虚部非正，取边界导数给出结论，继而由连续性及逼近取极限。因此对所有正荷标签逐次取比，
$$
           0\le P_A(0,q)\le\prod_{i\in A}P_i(0,q)
                               =\prod_{i\in A}\sum_j G_{ij}q_j.       \tag{3}
$$
其中 $P(0,q)=1$。若分母可能为零，先给图加严格正的连接并取全正的 $q$，再连续取回。严格正性可直接由平面荷的非负展开看出，每个正荷都能沿一条正边路径输送到某个负荷。

由荷守恒，$P_A(0,q)=(M_k q^{\otimes k})_A/k!$，得 (2) 的第一条。取 $v>0$ 为 $G+\epsilon\mathbf1\mathbf1^\top$ 的最大特征向量，$\lambda$ 为对应特征值。由非负矩阵比较，$M_k v^{\otimes k}\le k!\lambda^k v^{\otimes k}$。按 $v^{\otimes k}$ 作对角相似变换后每行和不超过 $k!\lambda^k$。又 $M_k$ 实对称半正定，令 $\epsilon\downarrow0$ 即得第二条。

## 容量计算

为完整起见，给出所需的多项式估计。令 $Q$ 为 $k$ 个变量中次数 $k$ 的齐次实稳定多项式，系数非负。则
$$
       [x_1\cdots x_k]Q\ge
             \frac{k!}{k^k}\inf_{x>0}\frac{Q(x)}{\prod_i x_i}.        \tag{4}
$$
事实上固定前 $k-1$ 个正变量，所得 $R(t)=Q(x_1,\ldots,x_{k-1},t)$ 根全为非正实数。若 $R(0)>0$，
$$
       R(t)\le R(0)\left(1+\frac{R'(0)t}{kR(0)}\right)^k,\qquad t>0 ,
$$
因为可用 $k$ 个非负斜率的一次因子，次数不足者添常数。故
$R'(0)\ge ((k-1)/k)^{k-1}\inf_{t>0} R(t)/t$，这一步对 $k=1$ 按等号理解。$R(0)=0$ 时由 $t\downarrow0$ 也成立。于是取一次项后新多项式的容量至少为原容量的 $((k-1)/k)^{k-1}$ 倍。导数及实数代入保持稳定或给出零多项式，递推得到 (4)。

对 $B$ 中 $l$ 个类别用不同变量，令 $Q(q)$ 为 (3) 最右侧。非负系数给出
$$
        \frac{M(A,B)}{\prod b_j!}
                         \le\inf_{q>0}\frac{Q(q)}{\prod q_j^{b_j}} .
$$
现在把 $q_j$ 换成 $b_j$ 个不同变量之和。新多项式为非负一次式的乘积，满足 (4)，全变量乘积项系数恰为 $\operatorname{per}G_{A,B}$。在每组和固定时，分母的变量乘积最大值为 $(q_j/b_j)^{b_j}$。故其容量为上式右端乘 $\prod b_j^{b_j}$。代入 (4) 证明 (1)。

## 实标号与重叠

将 $2k$ 个同分量标签按 $s^1=(Z+\bar Z)/\sqrt2$ 展开，只有两类荷数相等的项。每项用 (1)，若一律取因子 $k^k/k!$，则
$$
        0\le\left\langle\prod_{j=1}^{2k} s_{i_j}^1\right\rangle
          \le\frac{k^k}{k!}\sum_{\mathcal P}
                         \prod_{ab\in\mathcal P}G_{i_ai_b}.          \tag{5}
$$
$\mathcal P$ 遍历带标签的完整配对。每个配对有 $2^k$ 种端点定向，抵消归一化。对任意实分量标签，左侧仍非负，且不超过同位置的全第一分量值，因为[实配对展开](../../continuity/cut.md#两个交叉配对)的每个开链都要求两端同色。此处的上界对所有配对求和，未强制右边配对同色。

再取独立副本 $Z'$，将非负窗口的平方根预先吸收到各 $Z_i$ 中，$G$ 随之缩放。记 $H_k$ 为 $G^2$ 的特征值的 $k$ 次完全齐次对称多项式。则
$$
 \begin{aligned}
     \frac{\mathbb E|\sum_i Z_i\bar Z_i'|^{2k}}{(k!)^2}
        &=\frac{\operatorname{Tr} M_k^2}{(k!)^2}
          \le \left(\frac{k^k}{k!}\right)^2 H_k,\\
       \mathbb E e^{2q\,\operatorname{Re}\sum_i Z_i\bar Z_i'}
        &\le \det(I-e^2 q^2 G^2)^{-1}
                             \qquad (e|q|\,\|G\|_{\rm op}<1).
 \end{aligned}                                                       \tag{6}
$$
因为积和式的矩阵为 $k!$ 乘 $G^{\otimes k}$ 在对称张量上的限制，在其正交补为零。第一式据 (1) 成立，第二式由整体相位对称、$k^k/k!\le e^k$ 和几何级数得到。若只有至多 $l$ 类标签，则在第一式用 $C_l^2(1+k)^{l-1} H_k$ 代替右端，给出直到 $|q|\|G\|_{\rm op}<1$ 的界。

式 (2) 单独只控制一个算子范数。(6) 涉及全部特征值的平方和，要在标签数无界时达到精确高斯极点，还须处理这个差异。
