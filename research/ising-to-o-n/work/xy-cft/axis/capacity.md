# 有硬端的任意相位表及稀疏通路的半阶容量

**条件定理，研究推导待复核。** 三维最近邻 XY 在 $\beta_\chi$，先只假设[标准柱曲率界](../../os/vector/twist.md) H。正纵场 $h$ 可在任意有限子图上任意强，允许普通边减弱。对普通正向边上的实速度 $A$，用整数流 $I$ 写
$$
       \mathcal E_h(A)=\operatorname{Var}_h\sum_e I_e A_e.
$$
等价地在实相位 $tA$ 处对负对数配分在零求二阶导数。速度在场腿上始终为零。用全格边表给出 $A$ 后限制到当前图，假定支撑有限且距场点至少 $\eta R$，固定 $\eta>0$。记 $\|A\|_2$ 为全格计数范数，定义
$$
       M_l(A)^2=\frac1{|Q_l|}\sum_{v\in Q_l}
                           \|A(\cdot+v)-A\|_2^2 .
$$
有
$$
  \boxed{\quad
       \mathcal E_h(A)^{1/2}\le C_\eta
             \left(R^{-1/2}\|A\|_2
                   +\sum_{1\le l\le R}^{\rm dyad} l^{-1/2}M_l(A)
             \right).
        \quad}                                                      \tag{1}
$$
这里无需 $A$ 逐格光滑。与[齐次场的谱界](../smoothing/symbol.md)相比，分频后先开方再相加，允许远处非齐次硬场。特别对 $1/2<\alpha<1$，
$$
      \mathcal E_h(A)\le C_{\eta,\alpha} R^{-1}
         \left(\|A\|_2^2+\sup_{1\le l\le R}(R/l)^{2\alpha}M_l(A)^2\right).
                                                                    \tag{2}
$$

## 同一频带

令 $p_l$ 为 $\{0,\ldots,l-1\}^3$ 上均匀概率，$S_l$ 表卷积 $p_l^{*3}$，按正向边起点坐标作用。若 $l\le c_\eta R$，$c_\eta$ 充分小，且 $F$ 支撑距场至少 $\eta R/2$，则
$$
               \mathcal E_h(S_l F)\le C_\eta l^{-1}\|F\|_2^2.       \tag{3}
$$
将 $F$ 按边长 $l$ 的格块分为 $F_B$，每块卷积后的支撑在半径 $6l$ 内。其第 $k=0,1,2$ 阶格差有上界
$$
       C l^{-3-k} \|F_B\|_1 \le C l^{-3/2-k}\|F_B\|_2 .
$$
每个差分放到一个卷积因子，余一因子付逐点上界。

以固定种颜色使同色块的 $20l$ 邻域不交。对同色和，把各块 $18l$ 邻域以外的格点全钉纵向，曲率只增，由[相位单调性 (2)](../../lee/phase/rayleigh.md)。各块独立，至新场仍有 $6l$ 的间隙。用[固定尺度角流 (2)](../smoothing/volume.md)及上面三阶估计，每块至多付 $C l^{-1}\|F_B\|_2^2$。固定种颜色用二阶三角合并即得 (3)。这是[流压强分色](../smoothing/amplify.md#从方差到指数矩)的平方和版本。

对二进 $l$ 令 $D_l$ 表 $\{0,l\}^3$ 上均匀概率的三次卷积。于是 $S_{2l}A=S_l D_l A$ 且
$$
                     \|(1-D_l)A\|_2\le C M_{8l}(A).
$$
后式把 $|v|_\infty\le3l$ 的每一处差分先经 $Q_{3l}$ 中的点中转再平均即可。用最大二进 $L\le c_\eta R$，令 $c_\eta<1/10$。从 $S_1A=A$ 逐档望远镜到 $S_L A$，逐项用 (3) 即证 (1)。$R$ 有界时由 $\mathcal E_h(A)\le\beta_\chi\|A\|_2^2$ 直接吸收。对 (1) 右边用几何级数得到 (2)。

## 留下通路所需的容量

沿用[稀疏诱导环带](dilute.md)中的 $S=\partial Q_{\lfloor R/4\rfloor}, B=\partial Q_{\lfloor R/2\rfloor}$，开环记为 $A_0$。任取 $D\subset A_0$，只留 $D$ 和两端，扭转曲率为 $\mathcal T_D$。取 $\phi$ 是固定光滑函数在步长 $1/R$ 上的取样，最大范数半径 $1/3$ 内为零，半径 $5/12$ 外为一。记
$$
       \mathcal B_R(U)=R^{-3/2}
           \left(\|U\|_2+\sum_{1\le l\le R}^{\rm dyad}
                                    \sqrt{R/l}\, M_l(U)\right)
$$
用于任意格点实表。若 $U\ge1$ 于
$D_*=D\cap\{0.32R\le |i|_\infty\le0.43R\}$，则
$$
             \boxed{\qquad \mathcal T_D\le C \mathcal B_R(U)^2 .\qquad}
                                                                    \tag{4}
$$

先将 $U$ 截断到 $[0,1]$，右边只减。给两端硬钉纵场，将普通边的速度取为 $A_j(x)=U(x)\nabla_j\phi(x)$。在保留的每条边上这正是 $\nabla\phi$，逐点转角后等价于两端相对转角。由
$$
       \|A\|_2\le C R^{-1}\|U\|_2,\qquad
       M_l(A)\le C R^{-1}\{M_l(U)+(l/R)\|U\|_2\},
$$
在 (1) 中相加即得 (4)。有界 $R$ 时可改在全部 $D$ 上要求 $U\ge1$，以下只考虑 $R$ 充分大。

因此若 $\mathcal T_D\ge c>0$，有一张支于 $D_*$ 的概率表 $\pi$，使每个二进边长 $1\le l\le R$ 的全格分块 $\mathcal Q_l$ 都有
$$
        \boxed{\qquad
          \sum_{C\in\mathcal Q_l}\pi(C)^2\le C_c(l/R)^2 .
                   \qquad}                                         \tag{5}
$$
确实在支于 $Q_{10R}$、$\mathcal B_R(U)\le1$ 的紧凸集上，由 (4) 有
$\max_U\min_{i\in D_*} U(i)\le C_c$。有限极小极大给同一 $\pi$ 对所有这些表满足 $|\pi(U)|\le C_c\mathcal B_R(U)$。任给各块非负数 $t_C$，可只取碰 $D_*$ 的格块。用每块的光滑截断乘 $t_C$ 后相加，截断在本块等于一，在固定倍扩大块外为零，互相有界重叠。所得表满足
$$
      \|U\|_2\le C l^{3/2}\|t\|_2,\qquad
      \|\nabla U\|_2\le C l^{1/2}\|t\|_2 .
$$
于是 $\mathcal B_R(U)\le C(l/R)\|t\|_2$，用对偶性即得 (5)。特别，任意 $0<d<2$ 均有
$$
       \sum_{i,j}\pi_i\pi_j
             (R/(1+|i-j|_\infty))^d\le C_{c,d}.
$$
对每级只需相邻块的乘积和，按 (5) 作几何求和即可。

## 只检验一张补图的磁响应

再使用[镜像削弱](../smoothing/defect.md)的全部前提及[稀疏诱导环带](dilute.md)的 $g_R=a_R^2$。若存在所述削弱，则沿该列有一对互补的诱导子图 $E,P$，令 $D=P\cap A_0$，仍有 $\mathcal T_D\ge c>0$。取 $f$ 是 $A_0$ 上的均匀概率，记
$$
       V(i)=G_\infty(i,f)/g_R,\qquad U_E(i)=G^E(i,f)/g_R
$$
为全格和自由补图的响应，后者在 $E$ 外补零。这对图可使
$$
     0\le U_E\le V\le C\quad\text{于 }A_0,\qquad
              R^{-3}\sum_{A_0}(V-U_E)^2=o(1).                      \tag{6}
$$
事实上在[分区推导](dilute.md#可以只留诱导子图)中只取 $\pi=f$。该文第二个方括号即给删图损失 $o(g_R)$，在 $E$ 中可将两处端点削弱恢复。起图 $G$ 与 $G_\infty$ 在所需平均上的差也是 $o(g_R)$，由[两端均离开小盒的命中界](../../non-gaussianity/transport/box.md)及取充分大的有限自由图。全格行和上界给所需的有界性。

令 $W_R=\{0.29R\le |i|_\infty\le0.46R\}$。对**任一** $1/2<\alpha<1$，上述图必有
$$
     \sup_{1\le l\le R/100} (R/l)^{2\alpha}
       \frac1{R^3|Q_l|}
          \sum_{i\in W_R,\ v\in Q_l}
                    |U_E(i+v)-U_E(i)|^2\longrightarrow\infty .
                                                                    \tag{7}
$$
确实取一枚有界光滑截断 $\chi(i/R)$，支在 $W_R$ 内侧一个正比例距离，在 $D_*$ 上为一。取 $b>0$ 小于 $V$ 在 $A_0$ 上的一致下界，令
$$
                 U(i)=\chi(i/R)(1-U_E(i)/b)_+ .
$$
在 $D_*$ 上 $U_E=0$，故 (4) 给 $\mathcal B_R(U)\gtrsim1$。而 (6) 使 $R^{-3/2}\|U\|_2=o(1)$。若 (7) 有有界子列，截断和正部只使 $R^{-3/2}M_l(U)$ 至多为 $C(l/R)^\alpha$。在 $\mathcal B_R$ 中先控制 $l\le\epsilon R$ 的和为 $O(\epsilon^{\alpha-1/2})$，其余各级按二阶范数趋零，即得矛盾。

所以排除该削弱只需在自由补图的**一张体积源**上控制 (7) 的任一指数。这里没有得到此正则性。式 (5) 排除了由少于二维的集合承载角传递，但 (6) 本身并不排除格距以上遍布细孔的补图。
