# 四分量削弱一轴的格点压强直到高斯极点

**研究推导，待复核。** 四分量时可以把[两轴压强的小剂量](../radiallaw/pressure.md)沿削弱一轴的方向延拓。在 W 的牛顿平台上，直到该方向高斯答案的第一个正极点以前，真实格点指数都一致可积。用到的有限图估计只须倾斜以后的横向二荷二阶矩。

## 任意有限图的增量界

取任意有限零场铁磁四分量图，单位球面，记四轴为 $X,Y,Z,W$，不带 $\sqrt2$。给定非零实权 $h_i\ge0$。取
$$
 \begin{aligned}
     D&=\sum_i h_i(1/4-X_i^2),&
        A&=\sum_i h_i(Y_i^2+Z_i^2),&
        C&=\sum_i h_i W_i^2,\\
     Q&=\sum_i h_iY_i Z_i,& B&=2C-A .
 \end{aligned}
$$
$D=A+C-3\sum_i h_i/4$。按 $e^{tD}$ 倾斜归一，$t\ge0$ 任意，写期望 $\langle\cdot\rangle_t$，$K_t=\langle Q^2\rangle_t>0$。横向三轴组向量为 $u_i=(Y_i,Z_i,W_i)$，$L$ 为 $\sum_i h_i(u_i u_i^{\mathsf T}-|u_i|^2 I_3/3)$ 的 Frobenius 范数。令 $D^\circ=D-\langle D\rangle_t$。存在绝对常数 $c,C_0>0$ 使
$$
  \boxed{\qquad
       \left\langle e^{c L/\sqrt{K_t}}\right\rangle_t
                 +\left\langle e^{c D^\circ/\sqrt{K_t}}\right\rangle_t
                                           \le C_0 .
        \qquad}                                                     \tag{1}
$$
对 $D^\circ$ 只取所写的正方向。

给定全部 $a_i=Y_i^2+Z_i^2$。第一块为零场 XY，第二块是平方半径 $1-a_i$ 的 XY，另有势 $t\sum_i h_i W_i^2$。这是因为 $-X_i^2=W_i^2-(1-a_i)$，余下项逐点只依赖 $a_i$。第二块取 $W$ 为余弦轴，势中非常数部分是非负系数的二倍角余弦。因此两块的角配分给 $a$ 的格条件。具体地，任意两个不同点的半径平方的对数配分混合偏导是边均值与边、二倍角之间协方差的非负组合，均用圆周 Ginibre。对于第二块两个偏导都要反号，乘积符号不变。逐点的附加因子不影响格条件。

第一块 $\langle Q^2\mid a\rangle_t$ 随每个 $a_i$ 递增，由[两轴展开](../radiallaw/pressure.md#三轴和四轴的倾斜)即可。第二块对任一 $s\ge0$，$\langle e^{s C}\mid a\rangle_t$ 随 $a_i$ 递减。确实这是把势强从 $t$ 提到 $t+s$ 的角配分比，取对数后对场强积分，积分内的 $C$ 均值随各点平方半径 $1-a_i$ 不减。除去显式半径因子外，仍是带非负二倍角场的 Ginibre 比较。

于是条件独立和 FKG 给
$$
       \langle Q^2 e^{s B}\rangle_t
                  \le K_t \langle e^{s B}\rangle_t
                                \qquad(s\ge0).
$$
在受场图只旋转 $Y,Z,W$，该三轴联合律仍整体旋转不变。$B$ 恰是三轴无迹张量前两对角之和取负再乘三，$Q$ 为对应的非对角。直接用[整体转动下界 (3) 及随后推论](../radiallaw/pressure.md#整体转动的下界)，得 (1) 的 $L$ 项。

再以 $A^\circ,C^\circ$ 表各自减去受场均值。给定 $a$ 后 $A$ 已确定，条件均值 $\langle C\mid a\rangle_t$ 递减。故对 $s\ge0$，
$$
 \begin{aligned}
       \langle e^{sD^\circ}\rangle_t
           &\le \langle e^{s A^\circ}\rangle_t
                                      \langle e^{s C^\circ}\rangle_t,\\
       \langle e^{s A^\circ}\rangle_t
           &\le \langle e^{s(A^\circ-2C^\circ)}\rangle_t,\\
       \langle e^{s C^\circ}\rangle_t
           &\le \langle e^{s(C^\circ-A^\circ/2)}\rangle_t .
 \end{aligned}
$$
第一行用上述条件指数递减，第三行用它和 $e^{-s A^\circ/2}$ 都递减，并用后者均值至少为一。第二行先给定 $a$，用 Jensen 将 $C^\circ$ 换成条件均值，剩下两个因子都递增，再用 FKG 和 Jensen。因此没有要求负指数 $\langle e^{-2sC}\mid a\rangle_t$ 自己有单调性。又 $2\langle C\rangle_t=\langle A\rangle_t$ 由横向三轴旋转成立，后两行右侧分别只读 $-B$ 和 $B/2$。于是从 $L$ 的指数矩得到 (1)。

## 高斯极点以前

回到三维最近邻的[牛顿平台](../plateau/selector.md)，取周期磁化率端点 $\beta_*$，W 及可积二荷纪录。$N=4$，取 $h_i=v(i/R)/m_R$，$v$ 非零、非负光滑紧支。记 $\lambda_j$ 为[参考谱](spectrum.md#参考谱与单圈量) $\alpha\sqrt v\,G\,\sqrt v$ 的非零特征值，$\lambda_1$ 最大。令
$$
      D_*=\frac12\sum_j\lambda_j
                \left(\tfrac14\sum_{b=2}^4(Z_{bj}^2-1)
                       -\tfrac34(Z_{1j}^2-1)\right),
$$
$Z_{bj}$ 为独立标准高斯。原图 $D,Q$ 与其它无迹张量的共同极限由磁 Wick 二次型给出，尤其 $D\Rightarrow D_*$。则
$$
     \boxed{\qquad
       \lim_R\langle e^{tD}\rangle_0=\mathbb E e^{tD_*}
                     \qquad(0\le t<4/\lambda_1) .
        \qquad}                                                     \tag{2}
$$
所有固定阶张量多项式都可同乘，收敛在区间内的紧集上一致。依次取热力学与格距极限，或先固定支撑窗在充分大的有限图上作对角逼近。

证明中只需一步一步加入正增量。固定 $0<T<4/\lambda_1$。极限上 $e^{t D_*}$ 倾斜后，横轴高斯模方差为 $(1-t\lambda_j/4)^{-1}$。故 $K_t$ 的目标值为
$$
         \tfrac14\sum_j\lambda_j^2(1-t\lambda_j/4)^{-2} ,
$$
它与 $|\mathbb E_t D_*|$ 在 $[0,T]$ 都有共同上界，记上界加一为 $M$。起点 $t=0$ 已有张量固定阶矩收敛。若在某个 $t\in[0,T]$ 已有受场归一律的弱收敛和 $K_t,\langle D\rangle_t$ 收敛，则在所有充分大的图上这两量的绝对值至多 $M$。按 (1)，在该归一律下，$0\le s\le c/(3\sqrt M)$ 时 $e^{s D}$ 连同 $Q^2$ 或 $D$ 都一致可积。确实正尾取略大的指数即可，$Q$ 由 $L$ 控制。$D$ 的负尾在 $s>0$ 受负指数抑制，在 $s=0$ 使用已知矩。故可把结论推进到 $t+s\le T$。用有限次同一步长到达 $T$。在任意略大的 $T'<4/\lambda_1$ 再做一次，得到整段 $[0,T]$ 的一致可积性，原图所有张量固定高矩和 Hölder 即给含多项式的结论及局部一致性。

## 一个负势比较的充分条件

写 $D_X=D$，以 $D_W$ 表换用 $W$ 轴，取 $D_{2}=D_X+D_W$。若能对这类格点图证明
$$
     \langle e^{tD_2}\rangle_0
             \le C\langle e^{tD_X}\rangle_0^2
                      \qquad(0\le t<2/\lambda_1) ,                  \tag{3}
$$
其中 $C$ 对 $t$ 一致，就排除这一分支。因为左边在每个固定 $t$ 的下极限至少为相应高斯二次型的指数矩，后者在 $t\uparrow 2/\lambda_1$ 发散，而右边由 (2) 一致有界。允许在 (3) 右侧加上逐 $t$ 的 $o_R(1)$。这里两根轴都是削弱，第一节的反关联只用于给定分块后的**正向**增强，尚未证明 (3)。
