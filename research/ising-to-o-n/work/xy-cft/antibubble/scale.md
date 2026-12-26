# 从正场的响应区段到重复配对的时间差

**原格推导，待复核。** 三维最近邻铁磁 XY 在零场自由态的磁化率端点 $\beta_\chi$。齐次正场取同一耦合下的自由盒穷竭，纵向磁化为 $M(h)$，单分量横向核为 $K_h$。置
$$
 \begin{aligned}
   G(x)&=2K_0(0,x),\qquad X_R=\sum_{Q_R}G,\qquad B_R=\sum_{Q_R}G^2,\\
   a_R^2&=X_R/R^3,\qquad h_R=1/(R^3 a_R),\qquad
   L_R=B_R R^3/X_R^2,\qquad \chi_h=M(h)/h .
 \end{aligned}
$$
$Q_R=[-R,R]^3\cap\mathbb Z^3$。下面给出[Ising I 正场估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Magnetic.lean#L66)在 XY 所需的两个幂次，以及一个尚须控制的、给定重数和配偶以后的条件方差。将 $h$ 降低到一段有响应的小区间后，同时保证两层有许多完全相同的配偶。这个步骤不要求磁场全格距收敛。

## 可选场强

固定一个 $0<b<1/5$，小于[齐次场幂次上界](../../large-charge/pinnedcharge.md#保持原柱曲率及低荷谱)中给出的正指数。再固定充分小的 $t>0$，令 $r=(1-t)/(1+t)$。从任一 $h_0>0$ 开始，以 $u=h_0 r^j$ 表满足
$$
             M(ru)\le r^b M(u)                                      \tag{1}
$$
的首个非负整数 $j$ 对应的场值。如果始终不满足，则 $M(h_0 r^j)\ge r^{jb} M(h_0)$ 对每个 $j$ 成立，违反所引幂次上界。于是
$$
   M(u)\ge M(h_0)(u/h_0)^b,\qquad
   \chi_u\ge \chi_{h_0}(u/h_0)^{b-1}.                               \tag{2}
$$

在大自由盒 $\Lambda$ 上作[交替圈试验](cycle.md)，该文的 $h$ 逐点等于 $u/(1+t)$，两份物理场分别为 $u,ru$。$\mathcal A$ 为重数及场腿颜色，$p_{ac}$ 是单层从场腿 $a$ 到另一枚场腿 $c$ 的条件概率。令 $\mathscr P$ 为所有互异有序对。存在 $p_*,c_*>0$ 仅依赖模型与上述选取，使
$$
 \liminf_{\Lambda\uparrow\mathbb Z^3}
      \frac{\mathbb E_t\sum_{(a,c)\in\mathscr P}
                p_{ac}^2\mathbf1_{\{p_{ac}\ge p_*\}}}
           {|\Lambda|uM(u)}
                   \ge c_* .                                       \tag{3}
$$
这里及下文用立方盒穷竭。确实，[场腿计数 (3)](cycle.md#双份图及交替圈)除以 $|\Lambda|uM(u)$，长度二项的下界至少为
$$
         \frac{(1+t^2)(1-r^b)}{t(1+t)}
                               -2(1+t^2)t^2 .
$$
其 $t\downarrow0$ 极限是 $2b$。正场磁化的体积平均收敛由增边和内部点夹逼即可。再去掉 $p_{ac}<p_*$ 的部分至多付 $2p_*$，因为每行的条件配偶概率和为一。可取 $p_*<b/8$ 并在 (3) 留出固定裕量。

给定一个半径 $R$，若 $\chi_u/X_R$ 足够大，(3) 可在下列更小的集合 $\mathscr F$ 上使用，减小 $c_*$ 即可，
$$
    \mathscr F=\{(a,c)\in\mathscr P:
           |x_a-x_c|_\infty> c_1 R\sqrt{\chi_u/X_R}\}.              \tag{4}
$$
由[两端位置上界 (5)](cycle.md#实际重复的端点)和 $K_{u},K_{ru}\le G/2$，要去掉的部分在所用单位下至多为 $C X_{\lfloor c_1 R\sqrt{\chi_u/X_R}\rfloor}/\chi_u$。令 $\chi_u/X_R\ge c_1^{-2}$，按[两尺度上界](../../infrared/scale.md#结论与临界点)即得 $C' c_1^2$。先固定 $c_1$ 足够小。还可去掉根部距盒外小于任一固定整数的项，代价随盒增大趋零。

## 条件时间方差

取 $\mathscr S=\mathscr P$，或在 (4) 可用时取 $\mathscr S=\mathscr F$。按 (3) 左端分子的权抽取 $\mathcal A$ 和一对标号 $a,c$，即只在两层配偶完全重复且单层配偶概率至少 $p_*$ 时取根。令 $\mathcal V_\Lambda(u,\mathscr S;g)$ 为在此律下
$$
          \operatorname{Var}\!\left(
              R_{e(a)}(g)/\chi_u \mid\mathcal A,\ a\leftrightarrow c
                           \right)
$$
的平均。时间读数用一层的实际配对，不把抽到的标号所在点当成无标号的场源。$g$ 为确定实表，可以依赖于盒和场。置
$$
     \mathcal V(u,\mathscr S)=
         \limsup_{\Lambda\uparrow\mathbb Z^3}
                   \sup_{|g|\le1}\mathcal V_\Lambda(u,\mathscr S;g).
$$

对任一 $h_0=\tau h_R>0$，取上节的 $u$。写 $q=M(h_0)/a_R$，则
$$
 \boxed{\quad
       \mathcal V(u,\mathscr S)
         \le C\left(\frac{L_R\tau}{q^3}
                    +\frac{\sqrt\tau}{q^{5/2}}\right).
      \quad}                                                       \tag{5}
$$
事实上，[重复配对方差 (4)](cycle.md#实际重复的端点)及 (3) 先给
$$
      \mathcal V(u,\mathscr S)
         \le \frac{C\sum_x G(x) K_u(0,x)}{M(u)^2\chi_u}.             \tag{6}
$$
这里用 $K_{ru}\le G/2$。在固定 $u>0$，$K_u$ 的极限可以先按固定位移取，横向核在所有自由盒有[统一指数尾](../../lee/screen.md#正场统一衰减)。$K_u$ 的两项余弦分别按增边和内部点夹逼，下限与上限相同。故取测试表的绝对值以后，体积平均的极限合法。Ward 等式给 $\sum K_u(0,x)=\chi_u$。

在 $Q_R$ 内用 $2K_u\le G$。若 $\chi_u\le X_R$，外部用 $G\lesssim a_R^2$ 及行和即可。若 $\chi_u>X_R$，在 $R<|x|_\infty\le s=\lceil R\sqrt{\chi_u/X_R}\rceil$ 用 $K_u\le G/2$ 和 $G(x)\lesssim a_R^2 R/|x|_\infty$。外部一个 $G$ 至多 $C a_R^2 R/s$。两种情形都得
$$
            \sum_x G(x) K_u(0,x)
               \lesssim B_R+a_R^2\sqrt{X_R\chi_u}.
$$
代入 (6)，用 $\chi_{h_0}=q X_R/\tau$ 与 (2)，两项分别给 (5) 中两项再乘 $(u/h_0)^{1-3b}$ 和 $(u/h_0)^{(1-5b)/2}$。两幂均正。

因此，如果 (1) 的小场上一致有 $\mathcal V(u,\mathscr P)\gtrsim1$，就得到
$$
 M(\tau h_R)\le C a_R
               \big[(L_R\tau)^{1/3}+\tau^{1/5}\big] .                \tag{7}
$$
对大场也可由 $L_R\gtrsim1$、$a_R^3/h_R=X_R^2/R^3\gtrsim1$ 及 $M\le1$ 补齐，第二项下界用[全部半径增长](../growth.md)。特别可统一选择小的 $c$ 使 $M(c h_R/L_R)\le a_R/4$。正场中任一有限子域上不超过此场的场表，其每个点的磁化同样有界。这里尚未证明该条件方差的下界。

## 对全格距磁极限的含义

在[非零全格距磁极限 W](../normalization.md)下，$a_R$ 正规变化于 $-\Delta$，$1/2<\Delta<3/4$，从而 $L_R$ 有界。在任何满足 $X_l/X_R\le C(l/R)^{3/2+\eta}$ 的增长纪录上也有该界，按二进壳求和即可。若沿上述任一列有 $M(h_R)/a_R\to\infty$，取 $\tau=1$，便有 $\chi_u/X_R\to\infty$。在 (4) 所列**实际远端**中重复配对仍占正比例，而 (5) 给出
$$
                       \mathcal V(u,\mathscr F)
                               \lesssim (a_R/M(h_R))^{5/2}\to0 .
$$
同一结论对任一预定分区成立，具体是把两条路在各分区内的时间差分别平方求和，在 (3) 的配对律下除以 $\chi_u^2$ 后均值也趋零。只需在分区上取独立公平均匀号作 $g$，再对 (5) 的有限盒版本平均，两份条件独立带来系数二。分区大小、位置和数目均可随盒变，无需将测试表固定到连续极限。此处没把按期望取上确界换成按图取上确界。

(7) 给的是齐次场上界。单从 $M(h)\le W_s+hX_s/2$ 不能推出全正边界单臂 $W_s\lesssim a_s$。在 [Ising 的层宽估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Wall/Step.lean#L64)中还需分隔面上的混合压强控制。
