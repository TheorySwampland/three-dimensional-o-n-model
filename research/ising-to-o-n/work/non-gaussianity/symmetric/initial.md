# 径向响应在报告前的精确上界

**研究推导，待复核。** 采用[径向响应](adaptive.md)的 $N=3,4$，$U=F-G=\mathbb E[|s_f|^2\mid a]$。对每个 $i,j$ 用 $\kappa_{ij}^U(0)=\operatorname{Cov}(|s_f|^2,q_iq_j)$。令 $T,M$ 用[同窗实色普通桥](intersection.md#记号与结论)。则在任意有限图
$$
    \kappa_{ii}^U(0)=0,\qquad
 \boxed{\qquad
         |\kappa^U_{ij}(0)|\ \le\ \frac{de}{N}\, M_{ij}
                              \quad (i\ne j).
       \qquad}                                                      \tag{1}
$$
另对同一二维块内部的换色切口给出协方差等式。其结果是 $\sum_i w_i v_i Z_i$ 在起点有统一上界，故[典型列的发散 (6)](adaptive.md#按径向能量逐列减速)要求在实际报告开始以后产生发散。

## 平面和第三色的相反符号

取任意一对实色 $X,Y$，$D_i=X_i^2-Y_i^2$。另取第三色 $Z$，写
$$
     P_{ij}=\operatorname{Cov}(X_f^2,D_iD_j),\qquad
     Q_{ij}=\operatorname{Cov}(Z_f^2,D_iD_j).
$$
由零场旋转，$P_{ij}$ 的第一槽也可用 $(X_f^2+Y_f^2)/2$。有
$$
             P_{ij}\ge0,\qquad Q_{ij}\le0,\qquad
                        P_{ij}-Q_{ij}=M_{ij}\quad(i\ne j).         \tag{2}
$$
确实，另以该平面作第一块。给定平面各点平方振幅，$D_iD_j$ 的条件期望是平面二荷两点的一半，非负且递增。平面磁点积的条件期望也递增。两者的条件协方差非负，由同一平面 Ginibre，具体为[角图中的二次系数](../traceaxis/field.md#无纯真空费用的误差界)所用的余弦字符比较。再用振幅 FKG，得 $P_{ij}\ge0$。第三色属于另一块，$Z_f^2$ 的条件期望递减且与平面读数条件独立，得 $Q_{ij}\le0$，同[三色六点比较](../../large-charge/universalwire.md#独立相遇的二阶矩)。等号即[两色相减 (2)](intersection.md#远反射给逐对增益)。

$|s_f|^2$ 关于颜色旋转不变。在两个无迹平方振幅读数上，协方差只按矩阵迹配对变化。对本式的对角矩阵也可直接用各色置换，因各坐标平方和恒为一。$q_i$ 矩阵的平方迹为 $de/N$，$D_i$ 的为二。故
$$
            \kappa^U_{ij}(0)=\frac{de}{2N}
                                 (2P_{ij}+(N-2)Q_{ij}) .
$$
由 (2) 和 $N\le4$ 得 (1)。同点时 $|s_f|^2$ 在给定单个自旋后的均值恒定，故协方差为零。

## 初始能量有界

按[快纪录](intersection.md#记号与结论)取 $I$ 为固定大小比例的实心盒，$w_i$ 在 $I$ 恒定，$r_i=|I|w_i^2$。由 $\operatorname{Var} H=1$ 及旋转，
$$
       w_i\asymp (R^3 b_R)^{-1},\qquad r_i\asymp 1/Y_R.
$$
在 $t=0$ 有 $c_i^U=0$，所以[径向响应](adaptive.md#径向响应的能量)的 $R_{ij}=\kappa^U_{ij}(0)$。对任意该文允许的 $B_i$，
$$
 \boxed{\quad
       \sum_j w_j v_j Z_j\big|_0=I_\gamma(0)
          \le\sum_{i,j}r_i r_j(\kappa^U_{ij}(0))^2\lesssim 1.
 \quad}                                                            \tag{3}
$$
距离 $\le l$ 的部分更有 $O((l/R)^\eta)$ 上界，由[独立相遇 (1)](intersection.md#记号与结论)得到。以上写在热力学极限的固定窗上，也可先在每个 $R$ 取足够大的有限周期盒。

在 W 下取同一系列快纪录，$f$ 用支在空带另一侧的固定非零非负光滑窗，按 $\langle X_f^2\rangle=1$ 缩放。由[宽纪录的三点 (2)](../tensor/apply.md#结论)得 $L$ 有正下界。这里只用一枚张量，取平面 $D$ 和两个第一色磁端，磁窗中保留两处互离的非零小窗即可，因为格点同号三点非负。归一量级由[普通增长](../twoplane/regular.md#结论)给出。故[确定轮廓 (1)](projection.md#单次报告)及[自适应 (5)、(6)](adaptive.md#径向响应的能量)确实在同一组盒窗上适用。

## 起点的另一组正密度

取任意二维块 $A$，令 $a$ 为该块的振幅平方，平面取 $X,Y$，置
$$
           B_i^A=\mathbb E[X_fY_f X_iY_i\mid a] .
$$
它随 $a$ 递增，因为是条件平面的 $\langle (X_f+\mathrm iY_f)^2 (X_i-\mathrm iY_i)^2\rangle$ 的八分之一，展开后用同平面 Ginibre。对 $i\ne j$，
$$
 \boxed{\qquad
    \operatorname{Cov}(B_i^A,a_j)=\tfrac12(1-2/N)\, M_{ij}.
       \qquad}                                                      \tag{4}
$$
确实由[一次切口的余图读数](../twoplane/double.md#在未观测平面内用两个实色)，或直接在同窗普通桥以 $2X_iY_i$ 作换色切口，$B_i^A$ 的总质量为 $\mathbb E T_i/2$。在它的权重下，余块振幅 $1-a_j$ 的均值积分为
$\tfrac12(1-2/N)\mathbb E[T_i(1-T_j)]$。因两外腿和切口都在 $A$，余块未用。相减即得 (4)。
