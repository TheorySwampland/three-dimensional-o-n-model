# 任意图上独立自旋表的重叠指数矩

**研究推导，待复核。** 任意有限无自环图，固定 $2\le N<\infty$，单位球面、非负边强、零场。取两份独立的自旋表 $s,s'$，记 $G_{ij}=2\langle s_i^1s_j^1\rangle$。给任意实矩阵 $D_{ij}$，先置 $H_{ij}=\|D_{ij}\|_{\rm op}$。以下
$$
       U=\sum_{ij} s_i^{\mathsf T}D_{ij}s'_j,\qquad
       B=\sum_{ij,kl} H_{ij} H_{kl} G_{ik}G_{jl}
                           =\operatorname{tr}(G H G H^{\mathsf T}).
$$
不要求 $H$ 对称。则有常数仅依赖 $N$，使
$$
   \boxed{\quad E e^{tU}\le e^{C_N t^2 B}
        \quad(|t|\sqrt B\le c_N),\qquad
                    \|U\|_p\le C'_N p\sqrt B\quad(p\ge1).\quad}      \tag{1}
$$
因此[多层环窗](window.md#固定一组相邻环)中真空重叠的指数矩也可由原来的磁二点平方和直接控制，不必另用格点 Laplace 逆核。$D_{ij}=\lambda_i\delta_{ij}e_1e_1^{\mathsf T}$ 时 $B=\sum|\lambda_i\lambda_j|G_{ij}^2$。

## 加上两层之间的铁磁边

在两个相同的图层间，以 $i$ 到 $j'$ 的无向边加 $t H_{ij}$，$t\ge0$，按全分量点积作用。用 $Z_t$ 及 $G_t$ 表示这个合图的配分和上述规范的二点矩阵。则
$$
                        E e^{\pm t U}\le Z_t/Z_0 .
$$
确实，展开全部边并在每个球面应用偶矩配对。每枚闭圈上的收缩是矩阵乘积的迹，取模至多为 $N$ 乘各边算子范数之积，反向经过时取转置不改范数。这正是合图的同一项。级数在固定图上绝对收敛。

在合图记
$$
        W=\begin{pmatrix}0&H\\H^{\mathsf T}&0\end{pmatrix},
     \qquad X(t)=\operatorname{tr}(G_tW),\qquad
            Y(t)=\operatorname{tr}(G_tW G_t W).
$$
有 $X(0)=0$，$Y(0)=2B$，$\partial_t\log Z_t=NX(t)/4$。对任意四位置 $a,b,c,d$，微分一枚边时由[四腿估计](drift.md#远离有限改动的一荷)及算术几何平均，有
$$
   |\partial_{J_{cd}}G_t(a,b)|\le C_N
       \big(G_t(a,b)G_t(c,d)+G_t(a,c)G_t(b,d)+G_t(a,d)G_t(b,c)\big).
$$
因各项逐点非负，按两层之间的边求和得逐项界
$$
             |\partial_t G_t|\le C_N\big(XG_t+G_t W G_t\big).
$$
矩阵 $A=G_t^{1/2} W G_t^{1/2}$ 实对称，$\operatorname{tr} A^2=Y$，从而 $|\operatorname{tr} A^3|\le Y^{3/2}$。用迹的循环性，得
$$
          X'\le C_N(X^2+Y),\qquad Y'\le 2C_N(XY+Y^{3/2}).
$$
只需考虑 $H$ 不全零，此时由正对角和逐项非负有 $Y>0$。令 $P=X+\sqrt Y$，则 $P'\le C'_N P^2$。在 $0\le t\le c_N/\sqrt B$ 上先得 $P\le2\sqrt{2B}$，再由 $X(0)=0$ 得 $X(t)\le C_N t B$。积分即证 (1)。

## 若两份表来自不同图

两层的有限图可以不同，各自用同一分量数和球面规范。将 $B$ 的两个 $G$ 换为各自的二点矩阵，在 $G_0$ 的两个对角块分别代入这两个矩阵，证明逐式不变。允许外腿另乘确定半径，附加半径可预先并入 $D$ 和各层边强。
