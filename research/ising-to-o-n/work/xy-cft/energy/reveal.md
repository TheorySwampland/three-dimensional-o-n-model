# 逐点揭露产生的正能量

**研究推导，待复核。** 以下在原始无穷格上，不取周期横截面。取三维 XY 在 $\beta_\chi$ 的全格自由态，使用[整面 Markov 性](../../ising-ii/plane.md)。结论也适用于有相同一步正转移的一般可逆平稳过程。

## 精确的正增量

记 $X_0,X_{-1}$ 为两相邻整层，平面律为 $\pi$，$A$ 为从 $X_0$ 到 $X_{-1}$ 的条件期望，视作 $L^2(\pi)$ 上的正自伴收缩。$Jf=f(X_0)$ 为至两层空间的等距嵌入。对平面自旋子集 $S$ 记
$$
 {\cal G}_S=\sigma(X_{-1}, X_0|_S),\qquad
 P_S=E[\,\cdot\mid{\cal G}_S],\qquad
 Q_S=J^*P_SJ .
$$
于是
$$
 A^2=Q_\varnothing\le Q_S\le Q_T\le Q_{\mathbb Z^2}=1
             \quad(S\subset T),\qquad Q_S1=1 .
$$
对 $S$ 上任一有界磁乘子 $W$，$Q_S$ 与 $W$ 对易，因为 $P_S$ 与相应的两层乘子对易。定义
$$
 B(S)=\tfrac12(Q_S-A^2),\qquad G=\tfrac12(1-A^2).
$$
则 $0\le B(S)\le G$，$B(S)1=0$，且有**无误差的内区作用**
$$
                     [B(S),W]=[G,W].                               \tag{1}
$$
取任意顺序 $x_1,x_2,\ldots$ 穷竭平面，$S_j$ 表前 $j$ 点。则
$$
 b_j=B(S_j)-B(S_{j-1})\ge0,\qquad
 \sum_j b_j=G,\qquad
 [b_j,W]=0\quad(\operatorname{supp}W\subset S_{j-1}).               \tag{2}
$$
和按强算子收敛，每项的二次型是相应条件期望的鞅差平方范数的一半。对每个固定有限区域，还可在其各点之间平均全部揭露次序，仍为正的逐点分解且和为 $B(S)$。这使有限区域的格点对称性不会因指定一个起点而丢失。

记 $H=-\log A$，[一步无零空间](../action/transfer.md#原整层一步无零空间)保证 $H$ 定义稠密。谱上 $0\le H-G\le H^2$。令格距 $a$，$P_{a,L}=\mathbf1_{[0,aL]}(H)$，则
$$
 \|P_{a,L}a^{-1} B(S)P_{a,L}\|\le L,\qquad
 \|P_{a,L}a^{-1}([B(S),W]-[H,W])P_{a,L}\|
                       \le 2aL^2\|W\|.                              \tag{3}
$$
后一个对易子允许按双线性型理解，不要求 $W$ 保存定义域。对 $W=s_x^i/b(a)$，若 $1/b(a)=O(a^{-d})$ 且 $d<1$，右侧仍趋于零。任意固定 $L$ 处的相应磁点带宽估计见[原整层磁词](../action/transfer.md)。式 (3) 的第一式对任意 $S$ 一致，故 (2) 的任意部分和在该能带也一致有界。

## 外区的精确误差

在给定 $X_{-1}$ 后，$B(S)$ 正是用 $X_0|_S$ 作预测获得的增益。若 $Y$ 为未揭露位置的有界乘子，令
$$
                    d_Y=E[Y(X_0)\mid{\cal G}_S]
                                  -E[Y(X_0)\mid X_{-1}] .
$$
则
$$
 2\langle Y,B(S)Y\rangle=\|d_Y\|_2^2,\qquad
             2[B(S),Y]1=J^*d_Y.                                     \tag{4}
$$
对一般两端函数 $f,g$，用 $Y$ 为实乘子时有
$$
 \begin{aligned}
 2\langle f,[B(S),Y]g\rangle
 &=\langle (P_S-P_\varnothing)Jf,(P_S-P_\varnothing)J(Yg)\rangle\\
 &\quad-\langle(P_S-P_\varnothing)J(Yf),(P_S-P_\varnothing)Jg\rangle .
 \end{aligned}
$$
故在真空至能带的一端，得到
$$
  \|P_{a,L}a^{-1}[B(S),Y]1\|
                 \le \sqrt{L/(2a)}\,\|d_Y\|_2 .
$$
这里的预测严格只在两相邻层之间，$Y$ 与 $S$ 可以在同一平面。反向则有 $\langle Y,[B(S),Y]1\rangle=\|d_Y\|_2^2/2$。

(1) 尚不足以断言 $B(S)$ 是支在 $S$ 的量子算子。即使是有限个格点，给定上一层后的同层自旋仍有关联，故 (4) 一般不为零。还有一项结构限制，所有 $b_j$ 均湮灭真空，不能直接以这些正项作为非零应力点场。可利用的是 (1) 的作用及 (2) 对全部部分和的能量控制。恢复真正局部的能量还须估计远端的预测增益或补上一项不改变内区作用的算子。
