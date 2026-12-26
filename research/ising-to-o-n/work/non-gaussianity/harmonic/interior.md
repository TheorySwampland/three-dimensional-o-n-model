# 非主模离极点多于一个亏损宽度时的全分量真竖边压强

**研究推导，待复核。** 固定有限整数 $N\ge3$，三维最近邻零场单位球面。在偶周期磁化率端点 $\beta_*$ 先取该温度的偶周期热力学极限，沿 W 和可积二荷纪录 $1<\rho<3/2$ 的共同子列，记号和有限周期逼近取自[次临界压强](../largefield/pressure.md#记号和结论)。$Y,Y'$ 是两份独立初图读数，每一轴单层协方差矩阵 $K$ 取算子范数一，$Kv=v>0,\ \|v\|=1$。置
$$
  M=Y_v,\qquad U=M\cdot M',\qquad W=\sum_iY_i\cdot Y'_i,
       \qquad B=W-U,\quad
  d=1-\mathbb E(M^1)^4/3,\qquad \tau=\sqrt d,\quad\eta=\sqrt\tau .
$$

## 结论

在磁根及谱极限的子列上，对任意随图趋一、满足 $(1-q)/\tau\to\infty$ 的 $q<1$，
$$
      \boxed{\quad
         \eta^N\mathbb E e^{U+q B}\ \longrightarrow\
                      \mathcal I(0)\,D(1)^N.
             \quad}                                                  \tag{1}
$$
$\mathcal I(0)$ 是主模的极点积分，$D(1)$ 是所有非主模的行列式因子。证明有一项[较小剂量的版本](cell.md#结论)，那里把全部簇逐个估计并需 $1-q\ge\tau^\omega$。以下改用大簇的总磁权和小簇的增长阶数估计。这仍没有处理 $1-q=O(\tau)$，特别不包含 $q=1$。

## 补偿图的非主迹

设 $q_*\to1$ 满足 $\eta^N\mathbb E e^{U+q_* B}\le C_*$。以下用[补偿图](../duplicate/approach.md#参数)的记号，$s=1-q\ge\tau,\ \epsilon=\sqrt{\tau/s},\ r=s+\epsilon$，以及
$$
       1/2\le q<q_*,\qquad q_*-q\ge\vartheta s,
              \qquad |h|\eta\le L,\quad h\parallel e_1 .
$$
$Q$ 是指数权 $qW+s h\cdot(M+M')-s|h|^2$ 的归一双层图。写 $X=\sqrt s(Y-vh),\ X'=\sqrt s(Y'-vh),\ P=I-vv^{\mathsf T}$。则存在 $c>0$ 使得
$$
           \boxed{\quad
       0\le p=s\,\mathbb E_Q B\lesssim_{C_*,L,\vartheta} r^c .
                  \quad}                                           \tag{2}
$$
常数 $\vartheta\in(0,1)$ 固定。只需处理 $r$ 小，因[余迹总量 (10)](../duplicate/approach.md#条件均值与差的协方差)给上界常数及非负性。

选横轴 $a\ge2$。取 $F$ 为[逐胞投影](cell.md#低空间模式与一层内部的符号簇)，$\delta=r^\theta$，固定 $\theta>0$ 充分小。以 $D_0=I-F$ 区别于行列式因子。设第二层该轴内部 FK 簇列为 $w_C$，簇号为 $\sigma_C$，$a_C=v^{\mathsf T}w_C$。由[第二层偏置及大簇 (2)](../duplicate/weight.md#应用于大簇)的证明，对 $a_C\ge s$ 的部分有
$$
       \mathbb E_Q\left|\sum_{a_C\ge s}\sigma_C
                           \langle X^a,D_0w_C\rangle\right|
                                                      \lesssim r^c .
$$
该文证明中分别控制了 $FP$ 和 $D_0$，这里仅用后者。

对于 $a_C<s$ 的所有列，令 $t_C=\tanh((q/s)\langle X^a,w_C\rangle)$。给定第一层、第二层除该轴符号外的自旋及已抽的内部 FK 边，可用 $t_C$ 代替 $\sigma_C$。按[簇号计算](cell.md#低空间模式与一层内部的符号簇)，$\mathbb E_Q\sum_C t_C^2\lesssim1/s$。由[小簇总平方 (1)](aggregate.md#结论)，
$$
 \begin{aligned}
  \left|\mathbb E_Q\sum_{a_C<s}\sigma_C
                           \langle X^a,D_0 w_C\rangle\right|
     &\le \left(\mathbb E_Q\sum_C t_C^2\right)^{1/2}
          \left(\mathbb E_Q\sum_{a_C<s}
                              \langle X^a,D_0 w_C\rangle^2\right)^{1/2}\\
     &\lesssim r^c .
 \end{aligned}
$$
这里及下文可缩小 $c$。另一方面[低空间模式 (4)](cell.md#低空间模式与一层内部的符号簇)给
$$
       |\mathbb E_Q\langle X^a,FP(X')^a\rangle|
                             \lesssim s\delta^{-\rho}+\epsilon .
$$
故 $\mathbb E_Q\langle X^a,P (X')^a\rangle\lesssim r^c$。对纵轴用[合并所有轴](cell.md#合并所有轴)中第一段的比较，纵向跨层中心协方差的迹由一根横轴上控，两轴主模中心项相差 $O(s+\epsilon^2)$，纵向非主均值的平方和为 $O(r)$。得 (2)。

## 在宽度的任意发散倍数以前

若 (1) 失效，次临界下界及单调性允许在每张逆例图取[首次超额水平](../largefield/level.md#先取压强的一个水平) $q_*$，使左端恰为预测值加一固定正数。该参数仍满足 $(1-q_*)/\tau\to\infty$。因此对任意固定 $0<\vartheta<1/2$，在
$$
             1-b\le q\le q_1=1-(1-q_*)/(1-\vartheta)
$$
上，用 (2) 积分有
$$
       \int_{1-b}^{q_1} p\,\frac{dq}{1-q}
           \lesssim_{C_*,L,\vartheta}
                     b^c+\left(\frac{\tau}{1-q_*}\right)^{c/2} .
$$
这对 $|h|\eta\le L$ 一致。按[补偿压强的积分与末段](../duplicate/cycle.md#传到压强)的 (10) 第一式，$\log(s^{N/2}J_q(h))$ 在这一区间的改变量趋零，先取格距极限再送 $b\downarrow0$。由该文 (8) 前后的固定次临界公式，$q_1$ 处的补偿压强剖面便在紧集上一致趋于预测值。积分公式 (9) 给 $q_1$ 的主项。

最后一个固定比例的区间可照所引末段处理。具体地，$p(q_1,h)\to0$ 由 (2)，非主模的负部代价至多 $s/q_1$，所以在 $q_1$ 下 $s B$ 于一次均值趋零。$Z=\sum_i X_i\cdot X_i'$ 趋于协方差 $I_N/2$ 的高斯向量的平方长度。因在 $q_1$ 处已知主模、差模式及全部重叠的均值极限，该文小指数矩半径可取一个不依赖 $\vartheta,L$ 的常数。选 $\vartheta$ 小于这个半径，在该处乘 $e^{\vartheta Z}$ 就得到 $q_*$ 处的 $J_{q_*}(h)/J_{q_1}(h)\to(1-\vartheta)^{-N/2}$。再次用 (9) 及其尾界，$q_*$ 的压强只有预测主项，矛盾。
