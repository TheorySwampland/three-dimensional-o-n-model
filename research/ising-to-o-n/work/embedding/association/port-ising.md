# Ising 精度矩阵减去 Bethe Hessian 后的逐边单调性

设 $G$ 是任意有限图、零外场、非负边耦合 $J_e$ 的 Ising 二点矩阵，$G_{ij}=\langle\sigma_i\sigma_j\rangle$。各边强度有限，故 $G$ 严格正定。记 $r_e=\tanh J_e$，在端点 $i,j$ 上定义边修正
$$
     L_e(r)=\frac1{1-r^2}
                \begin{pmatrix} r^2&-r\\-r&r^2\end{pmatrix},
   \qquad P(J)=I+\sum_e L_e(r_e),
$$
其中各修正对其余坐标延零。$P$ 即零磁化处的 Bethe Hessian，亦见 [Saade、Krzakala、Zdeborová 的谱界](https://arxiv.org/abs/1609.08269)。以下用[混号场的协方差序](hessian.md)给出半正定序下的比较。结论对任意实测试向量成立，无高温条件。以下为研究推导，待独立复核。

## 边增量

只增加边 $e=ij$ 的强度，其余耦合保持不变。用上标 $0,1$ 表示增边前后，$g_b=G^b_{ij}$。则
$$
 \boxed{\quad
    (G^1)^{-1}-(G^0)^{-1}
      \succeq L_e(g_1)-L_e(g_0)
      \succeq L_e(r_e^1)-L_e(r_e^0).
 \quad}                                                                \tag{1}
$$
因此 $G^{-1}-P(J)$ 逐边不减，特别 $G^{-1}\succeq P(J)$。对 $V=D\sqcup S$，以 $G^D$ 表示删除 $S$ 的自由点积核。从没有跨割边的状态逐条加上跨割边，得到
$$
 \boxed{\qquad
    (G^{-1})_{DD}\succeq (G^D)^{-1}
       +\operatorname{diag}_{x\in D}
                \left(\sum_{e=xy:\,y\in S}\sinh^2 J_e\right).
 \qquad}                                                               \tag{2}
$$
对任意实 $f\in\mathbb R^D$，令 $B$ 为 (2) 右侧的对角补偿，便有
$$
   \min_{h\in\mathbb R^S}
      \mathbb E|f^{\mathsf T}\sigma_D-h^{\mathsf T}\sigma_S|^2
     = f^{\mathsf T}((G^{-1})_{DD})^{-1} f
     \le f^{\mathsf T}\big((G^D)^{-1}+B\big)^{-1}f
     \le f^{\mathsf T}G^D f.
$$
因此[单圈的删除结论](port-cycle.md#分块结论)在 Ising 情形不需要任何分块条件。还可以在任意给定的增边次序中保留 (1) 的中间项。

## 条件于两端

令 $E=\{i,j\}$，$R=V\setminus E$，$g=G_{ij}$。给定 $\sigma_E$ 时 $\sigma_R$ 的条件分布与 $J_e$ 无关。条件均值是 $\sigma_E$ 的奇函数，因只有两个二值变量，必为 $A\sigma_E$，其中 $A$ 不依赖 $J_e$。用 $C_+,C_-$ 分别表示给定 $\sigma_E=(1,1)$ 和 $(1,-1)$ 后 $R$ 的协方差矩阵，整体翻转不改变这些矩阵。于是
$$
  G=
     \begin{pmatrix}I&0\\ A&I\end{pmatrix}
     \begin{pmatrix}G_{EE}&0\\0&C(g)\end{pmatrix}
     \begin{pmatrix}I&A^{\mathsf T}\\0&I\end{pmatrix},
 \qquad
  C(g)=\frac{1+g}2 C_++\frac{1-g}2 C_- .
$$
$C_+$ 的场为 $J_{Ri}+J_{Rj}$，$C_-$ 的场为 $J_{Ri}-J_{Rj}$。由[两鬼点比较 (1)](hessian.md#两个鬼点间的作用)，其依据是 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)，有 $C_+\preceq C_-$。又 $G_{EE}^{-1}=I+L_e(g)$。所以精确增量为
$$
 (G^1)^{-1}-(G^0)^{-1}=
 L_e(g_1)-L_e(g_0)+
 (-A, I)^{\mathsf T}\big(C(g_1)^{-1}-C(g_0)^{-1}\big)(-A,I).
                                                                         \tag{3}
$$
最后一项半正定。事实上去掉该边后的端点二点为 $g_*\ge0$，故加边时
$g=\tanh(J_e+\operatorname{arctanh}g_*)$ 随 $J_e$ 上升。沿两端的和与差方向，$L_e(\tanh s)$ 的导数依次为 $-e^{-2s}$ 和 $e^{2s}$，均随 $s$ 不减。这证明 (1)。若 $e$ 为桥，则 $g_*=0$，且 $C_+=C_-$，(1) 两处都为等号。

若增边前去掉 $e$ 的端点仍连通，则 $g_*>0$。此时 (1) 的第二处比较在 $E$ 上严格正定。由此还可读出 $G^{-1}-P(J)$ 的核。先加入全部桥，此时差额为零。对所有非桥边同时按比例从零增至给定强度。任意严格正比例下每条非桥边的两端在去掉该边后都连通，由上述严格比较，对差额求导所得二次型在任何至少有一个非桥边端点势非零的向量上都严格正。另一方面切开全部桥，桥的精度修正完全等于 $L_e(r_e)$，不接触任何非桥边的顶点在切开后孤立。因此差额的核恰由在所有非桥边端点上取零的向量组成。

此证明中两点条件均值的精确线性来自二值自旋，协方差序也用了 Ising 的外场结论。没有据此对一般向量自旋作逐边单调性的推断。
