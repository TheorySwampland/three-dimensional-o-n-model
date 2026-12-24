# 只记录部分格点上的一个横坐标

**研究推导，待复核。** 取有限图、单位球面铁磁、整数 $N\ge4$。用 $X,Y,Z,W$ 表示四根正交轴及相应坐标。真实场为 $h_i X_i$，$h_i\ge0$。取任意非空点集 $S$，只记录 $Y_S$。条件于此记录的期望用尖括号表示。令 $a$ 为非负实列，$S$ 上严格正。

## 任意辅助源下的方差

写
$$
 \begin{aligned}
 K_{ij}&=\langle W_i W_j\rangle,\qquad m_i^a=(Ka)_i,\\
 M_{ij}^a&=\langle Z_i W_j (a\cdot Z)(a\cdot W)\rangle,\qquad
 H_{ij}^a=\langle Z_i W_i W_j(a\cdot Z)\rangle,\qquad
 R_{ij}^a=(H_{ij}^a)^2/M_{ij}^a.
 \end{aligned}
$$
最后的商只用 $i,j\in S$，零测集外分母严格正。对任意确定实权 $f_i$，
$$
 \boxed{\qquad
     \operatorname{Var}\sum_{i\in S} f_iY_i^2
                       \le 4\sum_{i,j\in S}f_i^2\,\mathbb E R_{ij}^a .
 \qquad}                                                            \tag{1}
$$
这里 $\mathbb E$ 是原图平均。辅助源 $a$ 不改变取样，只影响右端。未记录点既不出现在和式中，也没有把其 $Y$ 坐标当作已知。若只把[原全记录转动估计](../../../ising-to-o-n/work/uniform-phase-diagram/arm/rotation.md)中的 $f$ 选在 $S$ 上，则第二个求和指标仍遍历全图。只留下两个端点都在 $S$ 上的项要用[转动记录后的条件不等式](../../../ising-to-o-n/work/longitudinal-zero/steer.md#给定记录后的非负量)。

## 条件矩的基本关系

给定各坐标的绝对值以及除 $Z,W$ 符号外的所有资料，这两组符号是独立的零场铁磁 Ising。因此 $K$ 非负，$M^a,H^a$ 作为 $a$ 的多项式系数非负。$M^a$ 中用 $i,j$ 两点各自的场腿得严格正性。还有
$$
 \boxed{\qquad
  M_{ij}^a\ge a_i H_{ij}^a,\qquad
         0\le H_{ij}^a\le 2m_i^a K_{ij} .
 \qquad}                                                            \tag{2}
$$
第一式只留 $a\cdot W$ 中的 $a_i W_i$。为证第二式，先在给定 $Y_S$ 后另加任意实场 $\eta b\cdot Z$。实际未受场的 $W$ 方向支配 $\operatorname{Var}(Z_i)$，用[实场比较 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。指定坐标可先乘 $\exp[-B\sum_{i\in S}(Y_i-y_i)^2]$，再送 $B\to\infty$，以下均在 $|y_i|<1$ 使用。由 $Z,W$ 平面转动，比较 $\eta^2$ 项得到
$$
           \langle Z_i W_i(b\cdot Z)(b\cdot W)\rangle
                   \le (K b)_i^2 .
$$
确实 $\tfrac12\langle(Z_i^2-W_i^2)(b\cdot Z)^2\rangle$ 正是左端。取 $b=u a+u^{-1}\mathbf1_j$，只留两个交叉项，再对 $u>0$ 优化，得到 (2)。$\mathbf1_j$ 表示点 $j$ 的单位向量。

特别令 $a=h$，此处 $h$ 指真实场强表，仍沿 $X$ 取真实场。分别在 $X,Z$ 及 $X,W$ 平面作全图转动得到
$$
  m_i^h=\langle X_i\rangle,\qquad H_{ij}^h=\langle X_i W_i W_j\rangle,
  \qquad M_{ij}^h=\langle X_iX_j-W_iW_j\rangle .                      \tag{3}
$$
例如 $M^h$ 先在 $X,Z$ 平面对 $Z_iW_j(h\cdot W)$ 分部，再在 $X,W$ 平面对 $X_i W_j$ 分部。

## 保留二阶导数

$\rho$ 为记录的概率密度，先在 $\rho$ 内引入真实的另一个小场 $u_i Z_i$，$u_i=\epsilon a_i$，$\epsilon>0$。本节所有期望都在这个小场下计算。用 $\bar m_i,\bar M_{ij}$ 表示给定**全部** $Y$ 后的
$$
           \mathbb E[ Z_i\mid Y],\qquad
           \mathbb E[ Z_i Z_j-W_i W_j\mid Y].
$$
令 $w_i=\partial_{Y_i}\psi$，$\psi$ 是 $Y_S$ 的光滑函数，其余 $w_i$ 取零。写
$$
 \begin{aligned}
 c_i&=\sum_j J_{ij}(w_i-w_j)Y_j,\qquad
 g_i=\partial_i w_i+c_i,\qquad q=-\sum_i u_i w_i Y_i,\\
 \mathcal L_{\rm all}\psi&=-q-\bar m^{\mathsf T}g,\qquad
 \mathcal L_S\psi=\mathbb E[\mathcal L_{\rm all}\psi\mid Y_S].
 \end{aligned}
$$
由[投影分部](../../../ising-to-o-n/work/center-kernel/projection.md#二两个分部积分式)，
$$
   \mathcal L_S\psi
       =-\rho^{-1}\sum_{i\in S}\partial_i
                    (\rho\,\mathbb E[\bar m_i\mid Y_S] w_i).
$$
两次分部只需要 $Z,W$ 平面的两根轴，固定 $Y$ 时仍可在该平面外保留其它未观测的坐标与 $X$ 场。也可先连这些坐标一并给定，再对它们平均两次分部的线性等式。因所用 $w_i$ 只有 $Y$ 分量且只依赖 $Y$，$q,g$ 不变。因此[平方公式](../../../ising-to-o-n/work/center-kernel/projection.md)也保持，给出
$$
 \begin{aligned}
 \mathbb E(\mathcal L_{\rm all}\psi)^2
  =\mathbb E\bigg[&
        \sum_{ij}\bar M_{ij}(\partial_j w_i)^2+
        \sum_i u_i\bar m_i w_i^2+
        \sum_{i<j} J_{ij}\bar M_{ij}(w_i-w_j)^2\\
       &+(\bar m^{\mathsf T}g)^2-g^{\mathsf T}\bar M g
          \bigg].                                                   \tag{4}
 \end{aligned}
$$

下面证明另三项足以支付从全记录投影到稀疏记录的损失，即
$$
            \|\mathcal L_S\psi\|_2^2
                     \ge\mathbb E\sum_{ij}\bar M_{ij}(\partial_j w_i)^2 .
                                                                        \tag{5}
$$
固定一份记录 $Y_S=y$，把 $w_i,d_i=\partial_i w_i$ 都当作常数。改用以下实试验。在点 $i\in S$ 给定 $Y_i\cos(\delta w_i)-W_i\sin(\delta w_i)=y_i$，再给整图增加实场 $\delta d\cdot W$，其它点的 $w,d$ 仍为零。记 $F=u\cdot W$。此时有
$$
              \operatorname{Var}_\delta F\le
                       \mathbb E_\delta(u\cdot Z) .
$$
确实仍用上节的二次惩罚逼近。由实场比较，左边至多为 $u^{\mathsf T}K^\circ u$，其中 $K^\circ$ 为不经场腿或二次项的标记路核。单个 $Z$ 腿只能连到 $u$ 的场腿，故 $K^\circ u=\mathbb E_\delta Z$。在 $\delta=0$ 有等号，用 $Z,W$ 共同转动即可。

为恢复原记录，在指数和读数中用
$$
  (Y_i,W_i)\longmapsto
    (Y_i\cos(\delta w_i)+W_i\sin(\delta w_i),\
           W_i\cos(\delta w_i)-Y_i\sin(\delta w_i)).
$$
写 $F_\delta$ 为换元后的读数，$A,C$ 为换元后指数的一、二阶导数，在零处有
$$
 \begin{aligned}
  F'_0&=q,\qquad F''_0=-\sum_i u_i w_i^2 W_i,\qquad A=g\cdot W,\\
  C&=-\sum_{i<j}J_{ij}(w_i-w_j)^2(Y_iY_j+W_iW_j)
                                 -2\sum_i d_i w_i Y_i .
 \end{aligned}
$$
在这个固定记录上把方差比较两边乘回相对配分。$F_0$ 均值为零，故右移均值平方后，右边二次系数为
$$
      \mathbb E[q+F_0 A\mid Y_S]^2
                  =\mathbb E[q+\bar m^{\mathsf T}g\mid Y_S]^2 .
$$
左边为 $F_\delta^2-u\cdot Z$ 的未归一化平均。用生成元 $\mathcal R W_i=Z_i,\ \mathcal R Z_i=-W_i$，有
$$
           \mathbb E[(F_0^2-u\cdot Z)V\mid Y]
                            =\mathbb E[\mathcal R^2 V\mid Y].
$$
取 $V=A^2+C$，注意 $C$ 的最后一项不参与。故左边二次系数恰为
$$
 \mathbb E\left[
    q^2+2 q\,\bar m^{\mathsf T}g+g^{\mathsf T}\bar M g
       -\sum_i u_i\bar m_i w_i^2
       -\sum_{i<j}J_{ij}\bar M_{ij}(w_i-w_j)^2\ \middle|\ Y_S
           \right] .
$$
再对记录平均，按 (4) 该数的平均恰为右边所需的二阶导数项，得到 (5)。

## 撤去辅助小场

把 (5) 除以 $\epsilon^2$，令 $\epsilon\downarrow0$。由 $Z,W$ 平面转动及小场展开，$\bar m/\epsilon,\bar M/\epsilon^2$ 在给定 $Y_S$ 后的条件均值分别趋于 $m^a,M^a$。固定有限图时各被积式的展开余项一致有界，因而对于原场 $hX$ 有
$$
 \mathcal L\psi=-\rho^{-1}\sum_{i\in S}\partial_i(\rho m_i^a\partial_i\psi),
 \qquad
       \|\mathcal L\psi\|_2^2\ge
                 \mathbb E\sum_{i,j\in S} M_{ij}^a(\partial_j w_i)^2 . \tag{6}
$$

$\mathcal L$ 在光滑函数上的像在零均值空间稠密。把 $Y_S$ 提升到 $S$ 上的单位球面乘积。记录相对投影先验的密度 $p$ 光滑严格正，各 $b_i=m_i^a/(1-Y_i^2)$ 亦然。光滑性可从逐点矩展开看出，$K_{ii}$ 分子含有 $1-Y_i^2$，余项除去该因子后仍光滑，$K_{ij}$ 在 $i\ne j$ 时同理。严格正下界只用 $a_iK_{ii}$ 与给定单点后有界的作用。提升后 $-p^{-1}\sum_i\operatorname{div}_i(p b_i\nabla_i)$ 是紧连通流形上的光滑椭圆算子，在只读各点 $Y_i$ 的函数上恰是 (6)。对每个光滑零均值的这类右端解方程，再按逐点固定 $Y$ 轴的正交群平均，所得解仍只读各点 $Y_i$。也可用带两阶导数的球面多项式逼近该解，再作群平均，得到 $Y_S$ 的多项式逼近。

最后对 $F=\sum_{i\in S} f_iY_i^2$ 作分部。对全部自旋同时在 $Y,W$ 平面作转动，作用不变，由此
$$
  \tfrac12\mathbb E(F\mathcal L\psi)
      =\sum_i f_i\,\mathbb E[(a\cdot Z)Z_i Y_i w_i]
      =\sum_{i,j\in S} f_i\,\mathbb E[H_{ij}^a\partial_j w_i].
$$
对末式用 Cauchy 与 (6)，再用像稠密性，得到 (1)。
