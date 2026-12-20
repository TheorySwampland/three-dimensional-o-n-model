# 三分量共根读数的逐系数正性

各点放两份独立均匀 $S^2$ 自旋 $s_i,t_i$，各点之间也独立。记第一坐标为 $X_i,Y_i$，余下两坐标为 $\bar s_i,\bar t_i$。置
$$
 \begin{aligned}
 U_i&=X_i+Y_i,\qquad V_i=X_i-Y_i,\\
 A_{ij}&=\bar s_i\cdot\bar s_j+\bar t_i\cdot\bar t_j,\qquad
 B_{ij}=\bar t_i\cdot\bar t_j-\bar s_i\cdot\bar s_j .
 \end{aligned}
$$
**定理。** 任取上述四类变量的有限乘积，允许任意重复，其先验期望非负。还可加入任意个
$$
             s_i\cdot s_j+t_i\cdot t_j
                  =\tfrac12(U_i U_j+V_i V_j)+A_{ij}.                \tag{1}
$$
于是[两副本的标记积分](../dimer-hit/parity.md)
$$
  I(H;\epsilon)=\mathbb E_0
       \prod_{ij\in E(H)}(s_i\cdot s_j+\epsilon_{ij}t_i\cdot t_j)
$$
在**所有负号边副本共用同一个端点**时非负。允许任意正号边、任意多条共根负号边。这里用无自环多重图，正自环只给常数，负自环使整个积分为零。

确实若公共端点为 $o$，可以分别旋转两份自旋，将 $s_o,t_o$ 都固定为第一单位向量。共同旋转每一份不影响这份内的点积。每个接根的正负号边因子分别变成 $U_i,V_i$，其余全用 (1)。

## 证明

令
$$
      r_i=\sqrt{1-X_i^2},\qquad q_i=\sqrt{1-Y_i^2},\qquad
      a_i=q_i+r_i,\qquad b_i=q_i-r_i .
$$
给定所有第一坐标后，横向两角可写为 $\alpha_i+\delta_i$、$\alpha_i-\delta_i$，其中 $\alpha,\delta$ 是两套独立均匀角。因为该和差映射在圆群直积上为满同态，乘积 Haar 测度不变。用 $\alpha_{ij}=\alpha_i-\alpha_j$，$\delta_{ij}$ 同理，则
$$
 \begin{aligned}
  A_{ij}&=\tfrac12(a_i a_j+b_i b_j)\cos\alpha_{ij}\cos\delta_{ij}
          +\tfrac12(a_i b_j+b_i a_j)\sin\alpha_{ij}\sin\delta_{ij},\\
  B_{ij}&=\tfrac12(a_i b_j+b_i a_j)\cos\alpha_{ij}\cos\delta_{ij}
          +\tfrac12(a_i a_j+b_i b_j)\sin\alpha_{ij}\sin\delta_{ij}.
 \end{aligned}                                                       \tag{2}
$$
有限乘积逐项展开。角积分是同一个实积分的平方，因而非负。

剩下各点是 $U_i,V_i,a_i,b_i$ 的单项式。关键是
$$
                     a_i b_i=U_i V_i .
$$
条件于 $|U_i|,|V_i|$ 时，$a_i$ 不变。交换 $X_i,Y_i$ 或同时反号都保持先验，故 $U_i,V_i$ 的符号在非零处独立均匀。$b_i$ 的符号是这两者符号的乘积，因为 $a_i>0$ 几乎处处。因此每个单项式的符号平均或为零或为非负数。这就给出定理。

## 同轴场与幂级数

考虑任意有限三分量模型，密度正比于
$$
              \exp\left(\sum_{ij} J_{ij}s_i\cdot s_j+
                                    \sum_i h_i X_i\right)
$$
且 $J,h\ge0$，记未归一配分为 $Z$。若 $F,G$ 为第一坐标的任意单项式，或这类单项式的非负组合，则
$$
          Z^2\operatorname{Cov}(F,G)
     \quad\text{关于所有 }J_{ij},h_i\text{ 的幂级数逐系数非负}.        \tag{3}
$$
因为两份读数之差是 $U,V$ 单项式的非负组合，每项的 $V$ 总次数为奇数。把两个差的积乘双份未归一权再取先验期望，结果为左侧的两倍，按指数展开即可。各变量有界，有限复盘上绝对收敛。同理，用一条横向点积 $\bar s_i\cdot\bar s_j$ 替换其中一个单项式时，系数逐项非正，因其副本差是 $-B_{ij}$。

两条不共端点的负号键不在此结论内。固定一个负号键的一端为根后，另一条负号键为
$$
               \tfrac12(U_iV_j+V_iU_j)-B_{ij}.
$$
(2) 给出两项各自的符号，但没有比较它们。若横向有三个或更多分量，(2) 中单个角对的表示也不能直接使用。
