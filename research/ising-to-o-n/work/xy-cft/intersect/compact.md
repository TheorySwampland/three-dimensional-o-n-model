# 由角区的信息上界得到交叉配对的紧性

**研究推导，待复核。** 在[两处实现的信息上界](../action/capacity.md)中，先给两个分开的测试各留一点空间余量。证明同时满足两处定位的算子在单位球上弱趋零时，作用真空后同**整个新增角联合测试**的交叉配对也一致趋零。允许任意收缩，不要求这些算子已经是相互正交的等距。

## 设定与结论

取三维零场自由 XY 在 $\beta_\chi$ 的真格平面，选定格距列和自由超滤 $\mathscr U$。在[真空生成空间](../modular/reset.md) $\mathcal K_0=\mathcal K_{\rm loc}$ 上，用 $b(Y)$ 记有界格点算子列压缩到该空间的作用。设
$$
    W=A F L,\qquad W^c=B E,\qquad Q=A F B,\qquad D=A L E
$$
为[角区分割](../action/capacity.md#近区与远区)，并记
$$
 \begin{split}
     M&=\{b(Y):Y\text{ 支在 }W\text{ 或 } Q^c\}',\\
     g&=\lim_{\mathscr U}
        [S_\Omega(AF)-S_\Omega(F)+S_\Omega(AL)-S_\Omega(L)]<\infty .
 \end{split}                                                        \tag{1}
$$
特别是 $W$ 中有三乘三阶梯格时，可用[中央格上界](../entropy/turn.md#一类不需要任意背景的条件)选取 $g$ 有界的列。

令 $N\subset M$ 为 von Neumann 子代数。要求 $N$ 与 $W$ 的压缩生成代数有正规空间张量积表示，且另与 $Q^c$ 的压缩生成代数有这样的表示。两份表示都由真实乘积给出，不要求忠实。该要求在下文的正宽几何中成立。记 $\mathcal Y_D$ 为全体 $D$ 上的真实量子收缩列。则对于 $N$ 单位球中的任意弱零序列 $X_j$，
$$
 \boxed{\qquad
       \lim_{j\to\infty}\sup_{Y\in\mathcal Y_D}
                        |\langle\xi,b(Y) X_j \eta\rangle|=0,
      \qquad
       \xi\in\mathcal K_0,\quad
       \eta\in\overline{M\Omega}.
       \qquad}                                                       \tag{2}
$$

在 $\mathcal K_0$ 可分时，$X\mapsto (\langle\xi,b(Y)X\eta\rangle)_{Y\in\mathcal Y_D}$ 在 $N$ 单位球从弱算子拓扑到一致范数连续，因而为紧映射。等价地，$Y$ 给出的这一族 $N$ 上的正规泛函在预对偶中范数相对紧。这由单位球的紧度量性、对 $X$ 的一致连续和有限网即得，或使用紧算子的对偶。这里没有要求任意 $Y$ 的压缩保持乘积。

## 固定数目的编码

若 (2) 不成立，经缩放和稠密性可取 $\xi$ 为单位向量、$\eta=C\Omega$，$C\in M$ 为收缩。通过子列和标量相位，存在 $\lambda>0$，$Y_j\in\mathcal Y_D$ 使
$$
       \Re\langle\xi,b(Y_j) Z_j\Omega\rangle\ge\lambda,\qquad
                          Z_j=X_j C\in M .                           \tag{3}
$$
对每个固定的 $i$，在 $W$ 或 $Q^c$ 上的收缩列 $V$ 满足
$$
       \sup_V|\langle Z_i\Omega,b(V)Z_j\Omega\rangle|
                  =\sup_V|\langle C\Omega,
                         X_i^* X_j b(V) C\Omega\rangle|
                                     \longrightarrow0.               \tag{4}
$$
因为 $X_i^*X_j$ 在 $N$ 的有界球中超弱趋零。两份正规乘积表示中，$C\Omega$ 的向量态拉回后都可在范数下用有限个乘积正规泛函的和逼近。后一事实可把正规泛函延到张量积 Hilbert 空间上的迹类，再用有限和初等张量逼近两个端向量。故 (4) 对两边分别成立。这里只用两个分开的信息通道。

给定任意 $n\ge2$，用 (4) 逐个选择 $n$ 个下标，使所有 $i\ne j$ 的上确界至多 $n^{-8}$，再编号为 $1,\ldots,n$。附加一份不被测试的辅助空间 $G$，带正交单位向量 $e_0,\ldots,e_n$。令
$$
    u_j=Z_j\Omega\otimes e_0+
                    (1-Z_j^*Z_j)^{1/2}\Omega\otimes e_j,\qquad
    \Psi=n^{-1/2}\sum_{j=1}^n|j\rangle_J\otimes u_j .
$$
各 $u_j$ 是单位向量，因 $Z_j\in M$，在 $W,Q^c$ 的对角测试都给真空期望。不同 $u_i,u_j$ 的交叉项只剩 $e_0$ 标号，故有 (4) 的小量。取实际单位向量列为代表，记同样的符号。逐对选迹范数见证，加总参考 $J$ 上的矩阵元，有
$$
  \lim_{\mathscr U}
     \max_{R=W,Q^c}
       \|\rho^\Psi_{JR}-n^{-1}1_J\otimes\omega_R\|_1
                               \le n^{-7} .                          \tag{5}
$$
这里 $G$ 已经迹去。它只保证 (5) 的对角块，不给联合测试任何额外的物理能力。

## 一份相干检验

由 (5)，用[同一纯化](../action/recovery.md#同时搬动一组向量)将 $JW$ 边缘调成精确的 $n^{-1}1_J\otimes\omega_W$，只付 $O(n^{-7/2})$ 的向量范数误差上极限。全部多余辅助并入不在 $D$ 的 $B$ 中。调整后仍有 $JQ^c$ 的 $O(n^{-7/2})$ 迹距误差。按[信息恒等式 (2)–(3)](../action/capacity.md#一个恒等式)，将 $J$ 的条件熵连续性分别用于 $JQ^c$ 及还原 $JD$，得
$$
   \lim_{\mathscr U} I_\Psi(J:D)\le g+o_n(1).
$$
这里 $o_n(1)$ 表示先固定 $n$ 取格距超滤，再让 $n$ 趋无穷。具体地，调整后的态满足 $I(J:AL)=0$，且
$$
       I(A:E\mid L J)\le I(A:E B\mid L J)
                = S(A\mid L J)+S(A\mid F).
$$
右侧就是未调整真空的格点角区上界。这个步骤不乘 $W$ 或 $D$ 的维数。由 (5) 也有
$$
   \lim_{\mathscr U}
      D(\rho^\Psi_{JD}\Vert n^{-1}1_J\otimes \rho^\Psi_D)
       =\lim_{\mathscr U}\left[I_\Psi(J:D)+\log n-S_\Psi(J)\right]
       \le g+o_n(1).                                                \tag{6}
$$

另一方面，用 (3) 选出的实际 $D$ 上收缩组成同一正收缩
$$
               H=\frac1n\sum_{i,j}|i\rangle\langle j|
                                          \otimes Y_i^*Y_j .
$$
它是行算子 $n^{-1/2}(Y_1,\ldots,Y_n)$ 的平方。以下是**格点相乘后**才取极限。将 $\xi$ 也取单位代表，得
$$
 \begin{aligned}
   \lim_{\mathscr U}\operatorname{Tr}\rho^\Psi_{JD} H
      &=\lim_{\mathscr U}\left\|
                  \frac1n\sum_j(Y_j\otimes1_G)u_j\right\|^2
        \ \ge\ \lambda^2,\\
   \operatorname{Tr}\big((n^{-1}1_J\otimes \rho^\Psi_D)H\big)
        &\le n^{-1}.
 \end{aligned}
$$
第一行只用行输出与 $\xi\otimes e_0$ 的内积。对 $H,1-H$ 作二元测量，相对熵数据处理给 (6) 的左边至少为
$\lambda^2\log n-\log 2$，同 $n$ 的任意性矛盾。这就证明了 (2)。

原证明还给出有限表版本。若 $Z_1,\ldots,Z_n$ 是 $M$ 中收缩，对 $W$ 和 $Q^c$ 分别满足 (4) 的交叉上界 $n^{-8}$，则任取相应 $D$ 上的 $Y_j$，都有
$$
   \left\|\frac1n\sum_j b(Y_j) Z_j\Omega\right\|^2
                  \le \frac{g+\log 2+o_n(1)}{\log n}.                \tag{7}
$$
只需最后将 $\xi$ 取为左端和向量的归一化。这个读数保留每个 $Y_j$ 的独立选择。

## 一组直接适用的区域

加[带权压强有界](../action/direct.md#几何与参数)。若 $W,U$ 为有界坐标矩形且 $W\Subset U$，另有有界坐标矩形 $O$ 的严格扩大仍在 $Q$ 内，可取
$$
                    N=\bar M(O)\cap\bar M(U)' .
$$
这里 $\bar M$ 用[真空生成空间上的矩形代数](annulus.md#真空生成空间上的正宽交叠)。确实 $W$ 的单次压缩属于任一略大的矩形代数。对 $Q^c$ 的单次压缩即使支撑无界，也按[矩形乘法与对偶](../modular/duality.md#收缩和放大)属于某一严格扩大 $O$ 的矩形代数的对易代数，因为内代数约化 $\mathcal K_0$。由[两侧的正规乘积](annulus.md#真空生成空间上的正宽交叠)，两处都满足 (4) 所需条件，且 $N\subset M$。该压力条件也给 $\mathcal K_0$ [可分性](center.md#从平均到几乎处处)。若只用 $N$ 的子代数，两处条件仍成立。

(2) 是同一份向量下对所有联合外部测试的结论，并未断言该外部与 $N$ 已对易。若 $b(Y)X_j$ 的左端向量也随 $j$ 变化，(3) 中可能没有一份共同的 $\xi$，此时最后一枚相干检验未必有下界。
