# 指定未微分字母后的乘法与删位差

**有限表恒等式及固定共形聚点上的估计，待复核。** 取[两图覆盖](../interior/sphere.md)及[共形链](current.md)。把每个条件矩只给定未取微分的字母。所得乘法严格结合、保持每一活动方向的零和，代价是保留值的边界不再服从通常乘积公式。这里算出全部差项，它们只在连通的位置簇上有显著贡献。

## 给定普通字母

保留所引页的 $p_i,\xi_z,\chi$ 和两组外积。为免字母与链混淆，以 $H\subset\Lambda$ 表一批已读的普通位置，以 $I$ 表与 $H$ 不交的一列活动位置。一个链族 $A$ 在每组 $I,H$ 上有系数
$$
                     A_{I;H}(x_I,x_H).
$$
它关于 $I$ 的次序交错，在每个 $i\in I$ 分别对 $x_i$ 作**不加权的和**为零。系数可取第二组外积中的值。它在上端 $R=H\cup I$ 对应的质量为
$$
                  \mu_H(x_H) A_{I;H}(x_I,x_H),
        \qquad \mu_H(x_H)=E\prod_{i\in H}p_i(x_i).
$$
同一 $R$ 的不同方向用的 $H$ 不同，不要求不同上端之间有投影相容性。对 $|I|$ 有固定上界时，这个系数的任何固定阶范数和质量相对 $\mu_R$ 的密度范数等价，只付共同单格正底的常数。

以 $A_H$ 记在固定 $H$ 下对全部 $I$ 的位置链。定义
$$
                    (A B)_H=A_H\wedge B_H .                        \tag{1}
$$
这包括第二组外积，其交错号与[共形链 (1)](current.md#两份外积)相同。对于分到 $I,J$ 的两份系数，第一份只读 $H,I$，第二份只读 $H,J$。所以每个活动方向仍有零和。结合律是固定 $H$ 的通常结合律。

以 $\iota_i$ 为在位置外积上缩去方向 $i$，删首位取正。写
$$
       q_i=q_i(x_i\mid x_{H-i})=\mu_H/\mu_{H-i}\quad (i\in H).
$$
保留值的上端边界及其平方为
$$
          (\partial A)_H=\sum_{i\in H}q_i^{-1}\iota_i A_{H-i},
                         \qquad \partial^2=0.                      \tag{2}
$$
确实 $\mu_H/q_i=\mu_{H-i}$，故 (2) 在固定上端 $R$ 的质量上就是[星形边界](../sampling/star.md#边与上端)中去掉方向保留叶的部分。每个撤值面已因零和消去。此式保持其余活动方向的零和。

对 $i\in H$ 定义
$$
                 \Delta_i A=(A_{H-i})_{\bar i}-A_H ,
$$
下标 $\bar i$ 表删去含活动方向 $i$ 的项。此处的 $\Delta_i$ 在普通位置上作一次增读前后的差，不是换字母值。对 $A$ 位置次数为 $k$ 的齐次项，(1)–(2) 给
$$
 \begin{aligned}
   &(\partial(A B)-(\partial A) B-(-1)^k A\partial B)_H\\
   &\quad=\sum_{i\in H}q_i^{-1}\left[
         (\iota_i A_{H-i})\wedge\Delta_i B
            +(-1)^k\Delta_i A\wedge(\iota_i B_{H-i})\right].
 \end{aligned}                                                       \tag{3}
$$

## 条件矩与对数

以下 $F,M,G$ 专指在本页 (1) 中定义的对象，须与给定全部字母后的版本区别。令 $e_i$ 为第一组外积的第 $i$ 枚基，写
$$
 \begin{aligned}
  T_H&=\prod_{i\notin H}(1+e_i\,d p_i),\\
  F_H&=E[T_H\mid x_H],\qquad
       M_H=E[Z_* T_H\mid x_H],\\
  L&=\log F,\qquad G=M F^{-1}.
 \end{aligned}                                                       \tag{4}
$$
每个 $d p_i$ 是实际概率的一形式。给定 $x_H$ 相当于在真场上乘 $\prod_{i\in H}p_i$ 再除 $\mu_H$。$\partial F=d_0F$、$\partial M=d_\chi M$ 仍精确成立，因为对每个固定的 $R=I\cup H$，乘 $\mu_H$ 的 $F_{I;H},M_{I;H}$ 与[该页 (1)](current.md#两份外积)乘 $\mu_R$ 的相应系数逐项相同。这里只是乘法和归一化换过。$F,M,L,G$ 都在每一个活动位有零和。

对普通位作删位差后，连通部分满足
$$
 \boxed{\begin{aligned}
 (d_0 L)_H
     &=\sum_{i\in H} q_i^{-1}
                    (\iota_i L_{H-i})\,e^{\Delta_i L},\\
 (d_\chi G)_H
     &=\sum_{i\in H} q_i^{-1}
          \left[\iota_i G_{H-i}
                     +(\iota_i L_{H-i})\Delta_i G\right]
                                  e^{\Delta_i L}.
 \end{aligned}}                                                     \tag{5}
$$
相乘时始终用 (1)。所有指数和对数都是有限项，因第二组外积的维数只有四，且 $L_\varnothing$ 在位置次数零处为零（对任意 $H$ 均然）。

证明如下。$(\iota_i F_{H-i})=(\iota_i L_{H-i})\exp((L_{H-i})_{\bar i})$，因含 $i$ 的平方项均为零。对 $d_0$ 有 $d_0 F=(d_0 L)F$，因为 $L$ 的两种外积次数相同，将 $d_0 L$ 提到每项左端时的号恰与外微分经过前面各因子时的号相同。将 $\partial F=d_0 F$ 的两边乘 $F_H^{-1}$ 得第一式。同理
$$
 \iota_i M_{H-i}=\left[
         \iota_i G_{H-i}+(\iota_i L_{H-i})(G_{H-i})_{\bar i}
                    \right]\exp((L_{H-i})_{\bar i}) .
$$
另一方面 $d_\chi M=(d_\chi G) F+(d_0 L) G F$。相减即得第二式。

## 差项的支撑

给定 $I,H$，令 $|I|$ 和 $|\Lambda\setminus H|$ 各不超过预定常数。范数可按 $\mu_H$ 取，再对活动位取任意值。对任意固定 $p<\infty$，
$$
 \begin{aligned}
       \|L_{I;H}\|_p &\le C N^C
          \exp\{-c\min(N^{1/3},\operatorname{diam} I)\},\\
       \|G_{I;H}\|_p &\le C N^C
          \exp\{-c\min(N^{1/3},\operatorname{diam}(I\cup\{z\}))\}.
 \end{aligned}                                                       \tag{6}
$$
直径取球面距离 $d_N$，下标 $I$ 在第一式非空。对 $\Delta_i L,\Delta_i G$ 亦成立，直径中的集合再加上 $\{i\}$。

前两式同[连通簇估计 (3)](current.md#只有连通簇)。所有普通位都实际读取，余下只删固定枚，可在取厚环时一起避开。对 $\Delta_i$ 项，把 $i$ 也算入需要分离的点。先按 $x_{H-i}$ 的后验取条件矩。给定另一个 $x_i$ 只需再乘 $p_i$ 并除以 $q_i$，后者有共同正底。在所分的两组真记录严格独立时，这一增读若在系数涉及的所有位置之外的一组，则完全不影响该系数。若系数中的位置跨两组，则前后两个连通项都为零。用厚环上的总变差逐项替换即可，有限阶高矩及截断仍按所引文处理。因此 (5) 展开后，每份区别于通常乘积公式的项都须经过一个共同的 $i$，各因子从这个位置起有指数局部化。这里不要求一般两个任意链的 (3) 也有相同性质。

## 零次的确切差项

取 $Y\in\mathfrak h$，写 $g_H=G_{\varnothing;H}=E[Z_*\mid x_H]$，并记
$$
 t_i(Y)= q_i^{-1}L_{i;H-i}(Y).
$$
它是只微分第 $i$ 枚概率的条件对数导数。因此
$$
       E[t_i(Y)\mid x_{H-i}]=0,\qquad
                 \sum_{i\in H} t_i(Y)=0.
$$
第一式是单位概率归一，第二式是真场在全部窗共同运动下保测。对 $Y=D$，(5) 的位置零次项给
$$
      -3 g_H=
         \sum_{i\in H} q_i^{-1}G_{i;H-i}(D)
             +\sum_{i\in H}t_i(D)(g_{H-i}-g_H).                     \tag{7}
$$

两行的代价不同。第一和逐项在 $x_i$ 上有零边缘，第二和未得到这一性质。可以让第二和作用在一枚反对称的零次算子上，仍只另加逐项零边缘的局部密度。事实上记 $\Pi_i$ 为给定 $x_{H-i}$ 的条件平均，$T_i$ 为乘以 $t_i(D)$，置
$$
                U_H=\tfrac12\sum_{i\in H}(T_i\Pi_i-\Pi_iT_i).
$$
这是 $L^2(\mu_H)$ 上的实反对称算子，且 $U_H1=0$。有
$$
 \boxed{\quad
        (-3-U_H)g_H
              =\sum_{i\in H}\left[
                    q_i^{-1}G_{i;H-i}(D)
                    +\tfrac12(1-\Pi_i)T_i(\Pi_i g_H-g_H)
                           \right].
       \quad}                                                      \tag{8}
$$
确实 $\Pi_i T_i\Pi_i=0$，又 $\Pi_i g_H=g_{H-i}$。将 (7) 的末和减去 $U_Hg_H$，并用 $\sum_i T_i=0$ 即得。右端每个 $i$ 的条件均值为零，并由 (6) 和 Hölder 有 $C N^C e^{-c\min(N^{1/3},d_N(i,z))}$ 的每个固定阶矩上界。

有限表上 $(-3-U_H)^{-1}$ 在二阶范数至多 $1/3$，但这不表示逐位零边缘或位置局部性在取逆后仍保留。对高于零次的链，(5) 还包含删位差的若干外积，不能只用 (8) 代替。
