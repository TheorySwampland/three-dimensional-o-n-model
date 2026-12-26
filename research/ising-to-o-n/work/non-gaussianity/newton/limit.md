# 磁上指数二时二荷时间的下界

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。令 $z=s^1+\mathrm i s^2$，
$$
 \begin{aligned}
    X_r&=\sum_{j\in Q_r}\langle z_0\bar z_j\rangle,
       &x&=\limsup_r\log_r X_r,\\
    b_r^2&=\langle z_0^2\bar z_{re_1}^2\rangle,
       &p&=\limsup_r\log_r(r^3 b_r).
 \end{aligned}
$$
则
$$
           \boxed{\qquad x=2\quad\Longrightarrow\quad
                                     p\ge15/11 .\qquad}             \tag{1}
$$
不假设 Wick，也不要求 $X_r/r^2$ 在某列有正下界。

设 $x=2$ 且 $p<15/11$。在半径 $R$ 取窗 $F=\mathbf1_{Q_R}/(R^3 A)$，其中 $A^2=X_R/R^3$。在大偶周期图上，给定第一平面的初始平方振幅 $a$，读一条从 $F$ 到 $F$ 的普通角桥 $P$。写 $V$ 为去重迹，$G_a$ 为初图含半径的角二点。令 $H_R$ 是事件
$$
       P\subset Q_{R^8},\qquad
                \|G_a|_{V\times V}\|_{\rm op}> R^{1/66}.
$$
联合质量 $\mu_R$ 包含原振幅律和未归一角桥。

先在[两份同配二荷表的初图算子界 (1)](../returnpath/midpoint.md#结论)的第二种情形中取 $L=8,M=12,\epsilon=1/66$，固定其需要的充分大 $K\ge8$。由 $x=2$，有任意远的磁历史纪录 $S$ 使 $X_S=S^{2-o(1)}$。按[逐边界 (1)–(2)](edge.md#结论)，在 $[S^{1/(2K)},S^{1/K}]$ 中选平坦的二进 $R$。于是 $X_R\asymp R^3 G(0,Re_1)=R^{2-o(1)}$，且两文需要的磁估计在同一列成立。对固定桥端用初图算子界，再按两端的权求和即得
$$
                \limsup_{\rm vol}\mu_R(H_R)
                         \lesssim R^{-12}A^{-2}=R^{-11+o(1)} .
$$

另一方面，[截断后的下降](cap.md)给 $p\ge33/25$，且 $15/11<11/8$。记 $\beta=3-p>18/11$，则
$$
                       \frac{8\beta-13}{3}>\frac1{33}.
$$
故[去重迹上初图算子下界 (1)](trace.md)可用 $\gamma=1/66$，给出
$$
                \liminf_{\rm vol}\mu_R(H_R)
                        \gtrsim R^{-3}A^2=R^{-4-o(1)} ,
$$
矛盾。临界值 $p=15/11$ 时算子下界仍有余量，但[两处高荷的分离费用 (2)](cycle.md#带邻点的两处高荷)只给 $d_*=3$，所用上界未覆盖等号。
