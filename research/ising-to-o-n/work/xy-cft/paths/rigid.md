# 共形拉回和原场的高频差

**条件定理，研究推导待复核。** 三维零场自由 XY 的 $\beta_\chi$，假设 [W](../normalization.md)。取任一给定的局部 Möbius 变换 $g$，在一个固定闭立方体 $D$ 邻域无极点，$\Omega_g$ 为其长度伸缩因子。将 $D$ 相似换元为 $[0,1]^3$。$X$ 为磁极限，$Y$ 取 $\Omega_g^\Delta X\circ g$ 的律。下文不假设这两律相同。$P_j$ 表在每个边长 $2^{-j}$ 的二进小立方体上取场的平均，$X_j=P_j X$，$Y_j=P_j Y$。这些测量由普通二点及 Wick 在各固定有限阶范数中定义。$D_2$ 为[真二荷指数](../endpoint/coincidence.md)。

## 一列可变耦合

每个 $n$ 各取一份任意耦合，甚至只耦合两张 $P_n$ 表。记 $\|\cdot\|_p$ 为样本与位置的乘积范数，$\delta_j=P_j-P_{j-1}$。若沿某个无界列存在
$$
    \alpha>\frac{\Delta^2}{D_2-\Delta},\qquad
    \|\delta_j(Y-X)\|_2\le C 2^{-\alpha j}
                          \quad(1\le j\le n),                       \tag{1}
$$
则每个固定 $k$ 均有
$$
                   \|P_k(Y-X)\|_1\longrightarrow0 .
$$
从而 $X,Y$ 在 $D$ 上同律。只对一色满足 (1) 时得这一色同律。若在同一份耦合上对全部 $j$ 成立，则二者在此耦合中几乎处处相等。

为了只检验一部分频带，可以将 (1) 换成对 $U_j=P_j(Y-X)$ 的如下估计。取 $m\to\infty$，$n>m$，使
$$
 \begin{aligned}
   &2^{-n(D_2-2\Delta)+m(D_2-\Delta)}\longrightarrow0,\qquad
                   \sup_n\|U_m\|_2<\infty,\\
   &\|U_m-U_{k(n)}\|_2\longrightarrow0
             \quad\text{对某个 }k(n)\to\infty,\ m-k(n)\to\infty,\\
   &\sum_{j=m+1}^{n}2^{\Delta(j-m)}
                           \|\delta_j(Y-X)\|_2\longrightarrow0 .
 \end{aligned}                                                      \tag{2}
$$
各个估计均不要求逐胞或逐样本。末行还可直接只估一份有号和
$$
         2^{-\Delta m}\left\|\sum_{j=m+1}^n
         P_m[(\delta_j X)(\delta_j(Y-X))]\right\|_1=o(1),           \tag{3}
$$
此时另要求 $\|U_n\|_2^2=o(2^{\Delta m})$。以下先证这些结论。[高频交叠](overlap.md)会去掉对 $U_j$ 本身的要求。

## 磁格胞平方的两端幂

以下对任一实分量计算，令 $q=2\Delta$，$\sigma_j^2=E X_j(x)^2=E Y_j(x)^2=c\,2^{qj}$。二点已共形使同一 $\sigma_j$ 对两张表完全相同。对 $Z=X$ 或 $Y$ 均有
$$
       \boxed{\quad
        \|P_m(Z_n^2-\sigma_n^2)\|_2
                \le C_g 2^{-n(D_2-q)+mD_2}\quad (0\le m\le n).
                   \quad}                                           \tag{4}
$$

确实，对任意两个正窗 $F,G$ 的两色磁平均，写 $A=E[F_1^2G_1^2]$，$B=E[F_1^2G_2^2]$，$C=E[F_1F_2G_1G_2]$。转轴四十五度得 $A=B+2C$，[两色比较](../../os/cluster.md#分量不等式)给 $B\le E F_1^2 E G_1^2$。因此
$$
  0\le\operatorname{Cov}(F_1^2,G_1^2)
        \le 2C=\tfrac14 E[(F_1+\mathrm i F_2)^2(G_1-\mathrm i G_2)^2].
$$
取两枚 $n$ 胞读数，窗宽 $h=2^{-n}$，中心距离 $d$。对 $Y$ 换元后的支撑直径为 $O_g(h)$，密度至多 $C_g h^{-3}$。当 $d\ge C_g h$ 时，[两端点裂逐点上界](../pole/exponent.md#两端的逐点上界)给右端至多
$$
                       C_g h^{2(D_2-q)} d^{-2D_2}.
$$
具体在原格上取近团尺度 $r$ 与远距尺度 $L$，该上界为 $C b_L^2/(b_r/G(r e_1))^2$，$b_L$ 为真二荷轴二点的平方根。由[真二荷正规变化](../pole/harmonic.md#结论)所有充分大尺度均满足该处的纪录条件，先固定 $d,h$ 再送格距趋零即得。近于 $C_g h$ 时直接用 Wick 的 $C_g h^{-2q}$。因 $2D_2<3$，在 $m$ 胞内对这两枚位置按壳求和得到 (4)。

同样，[格点低频恢复 (5)](recover.md#三个尺度估计)在这里可取 $q'=q$，因为二点恰为幂，所有 $Z_j/\sigma_j$ 均有一致的各阶矩。

## 两份相减

由 (4) 和 (2) 第一行，$\sigma_m^{-1}P_m(Y_n^2-X_n^2)$ 的二阶范数趋零。展开平方并用[二进消去 (6)](recover.md#二进差分消去未知位移)，
$$
   P_m(Y_n^2-X_n^2)=2 X_m U_m+P_m(U_n^2)+
                 2\sum_{j=m+1}^n P_m[(\delta_j X)(\delta_j U)] .
$$
(2) 末行和 Cauchy 给 (3)，且 $\|U_n-U_m\|_2=o(1)$。因此在两套前提下均有
$$
                            \|(X_m/\sigma_m)U_m\|_1=o(1).
$$
再乘截到 $[-B,B]$ 的 $X_m/\sigma_m$。对固定 $B$ 仍为小量，撤去截断的误差由 $\|U_m\|_2$ 的一致上界及 $X_m/\sigma_m$ 的高矩随 $B\to\infty$ 一致趋零。令 $k=k(n)$，用 (2) 第二行换成 $U_k$，再取 $P_k$，由上节的 (5) 版本即得 $\|U_k\|_1\to0$。更粗的任何投影亦然。若用 (1)，先将 $\alpha$ 降到小于 $\Delta$，再取 $m=\lfloor\lambda n\rfloor$，$\lambda$ 如[原格估计](recover.md#一张实际表)，$k=\lfloor m/3\rfloor$，则 (2) 成立。二进窗确定局部磁场分布，结论得证。

若有 $\sup_n\|U_n\|_2<\infty$，且 (3) 对某个区间 $c_1 n\le m\le c_2 n$ 一致成立，$0<c_1<c_2<(D_2-q)/(D_2-\Delta)$，则 (2) 第二行不需另验。把此区间切成长度约 $\sqrt n$ 的互离子段。由空间正交，所有子段上首末 $U$ 之差的平方范数之和有界，故总有一段可用。
