# 空轴的同号预测与局部 Ward 估计

在任一有限铁磁单位球面图取 $N\ge2$，非负点积边耦合，允许任意实场，只要求有一个共同单位轴 $e$ 垂直于所有场。令 $Y_i=e\cdot s_i$，$K_{ij}=\mathbb E Y_iY_j$。下文的条件期望只给出任意选定点集 $S$ 上的真实自旋，记 $\mathcal F_S=\sigma(s_x:x\in S)$，无需给出全部振幅。

## 一　任意共同的观测集

令 $H_i=\mathbb E[Y_i\mid\mathcal F_S]$，则逐项有
$$
 \boxed{\qquad
       K_{ij}\Pr_{ij}(\gamma\cap S\ne\varnothing)
          \le\mathbb E H_i H_j
          \le K_{ij}\big(1+\Pr_{ij}(\gamma\cap S=\varnothing)\big).
            \qquad}                                                  \tag{1}
$$
特别是 $\mathbb E H_iH_j\ge0$。上界也可与 Cauchy 取小。若 $S$ 分离两点，则两式取等。路径律 $\Pr_{ij}$ 是带全部原实场的标记路径，以下给出定义。当 $K_{ij}=0$ 时两端按零理解。这里允许 $i=j$，以及 $i$ 或 $j$ 已在 $S$。

**证明。** 按[标记的一条路](real-wick.md#被标记的一条路)展开。由于 $e$ 是空轴，未观察时 $K_{ij}=K^\circ_{ij}$。令 $Z(p)$ 为把作用中的每个 $s_x$ 都乘 $p_x$ 后的配分，**包括场项**。用[削弱参数](noisy-path.md#一条带削弱参数的路)的有限完成路径 $\gamma$ 和步权 $dw$，有
$$
        K_{ij}=\int\frac{Z(p(\gamma))}{Z(1)}dw(\gamma).
$$
标记路不许进场腿，未走到的场与边都在 $Z(p)$ 中求和。故即使场方向有正有负，给定路和削弱参数后的权仍非负。归一化给 $\Pr_{ij}$。

若两端都不在 $S$，给定 $s_S$ 后余图有实场 $h_x+\sum_{z\in S}J_{xz}s_z$，通常已不留空轴。用[实场比较](real-wick.md#被标记的一条路)得
$$
       |\operatorname{Cov}(Y_i,Y_j\mid\mathcal F_S)|
                 \le K^\circ_{ij}(\mathcal F_S).
$$
按真实 $s_S$ 边缘积分，条件配分分母相消，恰好
$$
    \mathbb E K^\circ_{ij}(\mathcal F_S)
       =\int_{\gamma\cap S=\varnothing}
                        \frac{Z(p(\gamma))}{Z(1)}dw(\gamma).
$$
的确，未观察端的 $p_x$ 同时削弱原有实场和到 $S$ 的边，$S$ 内作用未变，积分补回整张图。以上也可先按绝对收敛的幂级数计算。若任一端已在 $S$，条件协方差与右侧都为零。用
$\mathbb E H_iH_j=K_{ij}-\mathbb E\operatorname{Cov}(Y_i,Y_j\mid\mathcal F_S)$
即得 (1)。

同理，在给出 $s_S$ 外，再按给定自旋逐点独立观察 $\sqrt{t_x}s_x+Z_x$，$Z_x$ 是独立标准高斯，$H_i$ 改用全部记录预测，则
$$
  \left|K_{ij}-\mathbb EH_iH_j\right|
      \le K_{ij}\mathbb E_{ij}
       \left[\mathbf1_{\{\gamma\cap S=\varnothing\}}
         e^{-\frac12\sum_x t_x(1-p_x(\gamma)^2)}\right].
 \tag{2}
$$
这只是对上述积分再按[高斯消元](noisy-path.md#一条带削弱参数的路)逐点计算。因而正号不要求无噪声观测。这里没有断言不同观测集之间的预测增量逐项同号。

## 二　真自旋截面上的旋转

以下令 $T$ 是垂直于 $Y$ 的第二根轴，场在 $T$ 上的分量为 $h_i\ge0$，可有同时垂直于这两轴的任意场。取 $0\le t_i\le h_i$，置
$$
            F=\sum_i t_iY_i,\quad H=\mathbb E[F\mid\mathcal F_S],
                  \quad V_S=\mathbb E H^2,\qquad
                      a_j=\sum_i t_i K_{ij}.
$$
任给另一组 $0\le s_i\le h_i-t_i$，若每个 $s_j>0$ 的点与 $t$ 的支撑均由 $S$ 分离（允许落在 $S$ 上），则
$$
 \boxed{\quad
    V_S+\sum_j s_j a_j
       \le\sum_{i\in S}\mathbb E\,\mathcal R_i H
       =\sum_j h_j\mathbb E[H Y_j]
       \le\sum_j 2h_j a_j .
       \quad}                                                       \tag{3}
$$
这里 $\mathcal R_iY_i=T_i,\ \mathcal R_i T_i=-Y_i$ 是单点旋转导数。等号是共同旋转分部积分，取 $H$ 的光滑条件积分版本。因为 $\sum_i t_i\mathbb E[H Y_i]=V_S$，分离部分由条件独立性取等，其余用 (1) 取正号。

更局部地，若 $S$ 包含 $t$ 支撑的整个对侧，且与 $t$ 支撑不交，则 $H$ 只读内边界 $\partial_{\rm in} S$ 的自旋。设各点入射边强度和至多 $D$，度数至多 $d_0$。对任一 $i\in\partial_{\rm in} S$，
$$
        \nabla_i H
          =\sum_{y\notin S:\,y\sim i}
               J_{iy}(I-s_i s_i^{\mathsf T})
                                   \operatorname{Cov}(F,s_y\mid\mathcal F_S).
$$
条件协方差向量的模平方不超过
$\mathbb E[(\mathbb E[F\mid\mathcal F_{S\cup\{y\}}]-H)^2\mid\mathcal F_S]$。故 (3) 与 Cauchy 给
$$
   \left(V_S+\sum_j s_j a_j\right)^2
       \le C_D |\partial_{\rm in} S|
                 \sum_{\substack{i\in S,y\notin S\\i\sim y}}
                          (V_{S\cup\{y\}}-V_S).
 \tag{4}
$$
只要 $t$ 与 $S$ 不交即可用这条导数式，$s$ 仍按 (3) 选择。

还有一个不需逐点生长的形式。令 $S$ 在柱上一侧，取 $f$ 在 $S$ 为零，在全部 $t$ 支撑上为一，$0\le f\le1$。则
$$
          V_S\le \sum_{\{i,j\}}J_{ij}(f_i-f_j)^2 .                   \tag{5}
$$
确实令 $\mathcal R_f=\sum_i f_i\mathcal R_i$，边作用在这个旋转下的一阶导数为 $B$。因为 $\mathcal R_f H=0$，有
$\mathbb E[H B]=\sum_i f_i h_i\mathbb E[H Y_i]\ge V_S$。又
$$
 \begin{aligned}
 \mathbb E B^2
   &=\sum_{\{i,j\}}J_{ij}(f_i-f_j)^2\mathbb E(T_iT_j+Y_iY_j)
       -\tfrac12\sum_{i,j} h_i h_j K_{ij}(f_i-f_j)^2 .
 \end{aligned}
$$
对 $B$ 用 $\mathcal R_f$ 分部积分，并对 $\sum_i f_i h_i Y_i$ 作同样处理，再用共同旋转 $\mathbb E T_i=\sum_j h_j K_{ij}$ 即得。用 $K_{ij}\ge0$ 及 Cauchy 即证 (5)。特别在层间边权和至多 $A$ 的柱上，相隔 $r$ 步时 $V_S\le A/r$。

以上论证没有把真自旋截面上的预测函数限制成线性函数。(4) 可在已有正场下保留从 $t$ 流向给定侧其余场点的全部非负响应。(5) 也保留上述二阶式中被扣掉的非负项。这里尚未由这些式子推出小正场下的平方根质量或无对数的自由端估计。
