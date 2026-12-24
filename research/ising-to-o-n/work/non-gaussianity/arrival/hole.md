# 对角标记、避开标记的臂与剩余半径方差

**研究推导，待复核。** 对[极点检验](puncture.md)所用的两份多项式，这里在任意有限图上给出全部系数的正表示。对数二阶导数等于两项之差，两项在高斯反设下都有明确极限。还没有证明足以排除这些极限的方差上界。

## 真空标记

设分量数 $N\ge3$，$\kappa=N/2$，有限零场单位球面图 $J$，$N$ 维径向配分写作 $F_N$，见[真空图变换](wedge.md#全阶的恒等式)。用 Laplace 核 $e^{-m\cdot q/2}$ 及 $L=\operatorname{diag}(m_i)-J$。记
$$
       \mathcal P_J(\operatorname{diag}u+z ff^{\mathsf T})
             =\sum_I u_I(P_I+z B_I),\qquad u_I=\prod_{i\in I}u_i .
$$
$f\ge0$，$I$ 遍历全体点集的子集，$C=I^{\rm c}$。则 $F_N(\mathbf1)P_I$ 和 $F_N(\mathbf1)B_I$ 分别等于下列两式在平方半径 $\mathbf1$ 的逆变换，
$$
       W_I=\det(L_{C,C})\det(L)^{-\kappa-1},\qquad
       W_I D_I,\qquad
       D_I=f_C^{\mathsf T} L_{C,C}^{-1} f_C .                       \tag{1}
$$
空矩阵的行列式取一，其上 $D_I=0$。这由在 $\det(L+\operatorname{diag}u+zff^{\mathsf T})$ 里取 $u_I$ 的系数得到。

改写成
$$
       W_I=\det(L_{C,C})^{-\kappa}
                         \left(\frac{\det(L_{C,C})}{\det L}\right)^{\kappa+1}.
$$
后一因子只含**经过 $I$ 的圈**，用强度 $\kappa+1$。确实取 $J$ 无对角，先提出 $\prod_{i\in I}m_i^{-\kappa-1}$，剩下的对数按
$\operatorname{tr}((\operatorname{diag}(m)^{-1}J)^a)/a$
展开，恰减去不经过 $I$ 的项。提出的因子是 $I$ 上零步圈的 Gamma 部分。第一因子在 $C$ 上是普通 $N$ 分量真空。$D_I$ 是额外一条从 $f$ 到 $f$、全程避开 $I$ 的普通桥，仍采用实际单位自旋。只用这些正展开及时间表卷积便得到 (1) 的非负性。各部件在固定半径上的收敛同[有限图正表示](puncture.md#有限图的正表示)。

对于每份系数，先抽经过 $I$ 的全部圈，若为 $B_I$ 再抽这条桥，剩下的平方半径记作 $q$。因 $I$ 上没有剩余真空，恒令 $q_i=0$ 于 $I$。补上 $C$ 中的 $N$ 分量真空及其配分，按系数总质量归一。系数为零时不必抽样。另取
$$
       K_{ij}^q=\frac N{N-1}
          \mathbb E_q\!\left[(\omega_i\cdot\omega_j)^2-\frac1N\right]
$$
为剩余球面图的真二荷相关，$\omega$ 是单位方向，$q_i q_j=0$ 处任意约定。记 $\mathcal Q_{ij}^q=q_i q_j K_{ij}^q$，包括 $\mathcal Q_{ii}^q=q_i^2$。

## 剩余半径

令
$$
           r_i=q_i\quad(A=P),\qquad
           r_i=q_i\mathbf1_{\{\text{额外桥避开 }i\}}\quad(A=B)
$$
及 $\mathcal R_{ij}=r_i r_j K_{ij}^q$。对 $A=P$ 或 $A=B$，在 $A_I>0$ 的上述概率下，有
$$
 \boxed{\qquad
        \frac{A_{I\cup\{i\}}}{A_I}=\frac1N\mathbb E_I r_i,\qquad
        \frac{A_{I\cup\{i,j\}}}{A_I}
            =\frac1{N^2}\mathbb E_I(r_i r_j-\mathcal R_{ij}),
                     \quad i,j\notin I,\quad i\ne j .
             \qquad}                                                \tag{2}
$$
对于 $P$，在 (1) 相对于 $W_I$ 增加一两个标记，只需乘对应的 $L_{C,C}^{-1}$ 主子式。将它与剩余真空一起反变换，用[外幂恒等式 (1)](wedge.md#全阶的恒等式)在给定 $q$ 处的版本即可。两点主子式给 $(q_i q_j-\mathbb E_q(s_i\cdot s_j)^2)/(N(N-1))$，其中 $s_i=\sqrt{q_i}\,\omega_i$。这正是 (2) 的第二式。

对 $B$，额外标记还要把桥限制为不再经过新点。因为给定新点集 $E$ 时 $D_I$ 变成了 $D_{I\cup E}$，正好只保留桥避开 $E$ 的事件。在此事件上桥没有用掉新点的时间。正展开也表明 $A_I=0$ 时所有扩充均为零。

令 $A(u)=\sum_I u_I A_I$。给定逐点非负的 $u$，按 $u_I A_I/A(u)$ 取 $I$ 再按上述方式抽 $r,\mathcal R$，则
$$
   \boxed{\qquad
          N\partial_i \log A=\mathbb E r_i,\qquad
          N^2\partial_i\partial_j\log A
                    =\operatorname{Cov}(r_i,r_j)-\mathbb E\mathcal R_{ij}.
             \qquad}                                                 \tag{3}
$$
这里假定 $A(u)>0$。因 $r_i=0$ 于已选点，(2) 可直接求和。对角 $i=j$ 时由多仿射性和 $\mathcal R_{ii}=r_i^2$ 得同一公式。

## 真空的另一份分解

专取 $A=P$，用 $u=tH,\ H\ge0,\ t>0$。在 $N$ 分量原真空的全部圈中，包括零步圈，置 $z_\gamma=H\cdot T^\gamma/2$。把原测度乘以下式后归一，
$$
          \prod_\gamma w(t z_\gamma),\qquad
          w(x)=\left(1+\frac{1-e^{-x}}\kappa\right)e^{-x/\kappa}.
$$
每条圈条件独立保留，保留概率取
$$
                    a(x)=\frac{\kappa e^{-x}}{\kappa+1-e^{-x}},
                         \qquad x=t z_\gamma .
$$
置 $q$ 为保留圈的时间和，用 $\mathbb E_t$ 表本节的概率。则 (3) 仍成立，用 $r=q,\ \mathcal R=\mathcal Q^q$。此处与先抽 $I$ 的半径分布不必相同。

事实上，令 $V=t\operatorname{diag}H$，有
$$
      \det(L+V)\det L^{-\kappa-1}
             =\det(L+V)^{-\kappa}
                        \left(\frac{\det(L+V)}{\det L}\right)^{\kappa+1}.
$$
右侧两因子分别给强度 $\kappa e^{-t z}$ 和 $(\kappa+1)(1-e^{-t z})$ 的圈。固定总时间 $\mathbf1$ 后，总强度相对原真空的密度只需再乘常数 $e^{-t\sum_i H_i/N}$ 就是所用的乘积。给定删除圈和剩余时间表，保留圈上的 $V$ 给常数，故仍有普通球面真空。对 $u$ 求一阶、二阶导数，只需在左侧乘对应的 $(L+V)^{-1}$ 主子式，与前节相同即得 (3)。

特别写 $P(t)=P(tH)$，则
$$
   N^2(\log P)''(t)
     = \operatorname{Var}_t(H\cdot q)-\mathbb E_t[H^{\mathsf T}\mathcal Q^q H],
     \qquad
     \mathbb E_t[H^{\mathsf T}\mathcal Q^q H]
         =4(\kappa+1)\mathbb E_t\sum_\gamma a(t z_\gamma) z_\gamma^2 .
                                                                    \tag{4}
$$
第二式从[给圈染色](../traceaxis/color.md#一份公共的底层测度)得到。给定 $q$，$\sum H_i((s_i^1)^2-(s_i^2)^2)$ 的二阶矩按共同旋转为 $4H^{\mathsf T}\mathcal Q^q H/[N(N+2)]$。而给定保留圈，颜色独立，二阶矩为 $4/\kappa$ 乘保留圈的 $z_\gamma^2$ 之和。

## 在极点处分离两个量

采用[磁极点检验](puncture.md#两份多项式)的假设、增边图 $J'$、张量权 $H$ 及同一取限次序。写 $\beta_0=1+1/\kappa$，则固定 $t>0$ 时，
$$
 \begin{aligned}
       N^{-2}\mathbb E_t[H^{\mathsf T}\mathcal Q^q H]
          &\longrightarrow
               \frac{\beta_0}{(1+\beta_0 t)^2},\\
       N^{-2}\operatorname{Var}_t(H\cdot q)
          &\longrightarrow
               \frac{\kappa+1}{(\kappa+t)^2}
                   -\frac{\beta_0^2-\beta_0}{(1+\beta_0 t)^2}.
 \end{aligned}                                                       \tag{5}
$$

第一行只需[删圈的极点律](law.md)中真空圈的长度极限。计入 $w$ 乘积后，保留圈在 $z>0$ 的强度为
$$
           \kappa a(tz)w(tz)e^{-z}\frac{dz}{z}
                =\kappa e^{-(1+\beta_0 t)z}\frac{dz}{z}.
$$
这里二次长度和也可在极限中计算。具体地，未改权时的圈长按 $\ell^2$ 取限，则 $\prod w(tz_\gamma)\sum a(tz_\gamma) z_\gamma^2$ 是非负有界连续函数。连续性来自 $1-w(x)=O(x^2)$ 于零点。有界性用 $-\log w(x)\ge c\min(x^2,x)$ 和 $a(x)x^2\le C\min(x^2,x)$。代入 (4)，再用[对数二阶导数 (2)](puncture.md#两份多项式)即得第二行。

最后令 $t\to\infty$，(5) 中第二个极限与第一个极限之比趋于 $\kappa+2$。因此只需对这些图和充分大的固定 $t$，在格距及极点极限中证明
$$
              \operatorname{Var}_t(H\cdot q)
                      \le C \mathbb E_t[H^{\mathsf T}\mathcal Q^q H]+o(1),
                        \qquad C<\kappa+2 ,
$$
就能排除所用的 W。这一方差上界尚未得到。逐点 $H_i$ 均趋零，若某种估计另有 $O_t(\sum_i H_i^2)$ 的误差，在所用纪录满足 $R^3 b_R^2\to\infty$ 时也无碍。
