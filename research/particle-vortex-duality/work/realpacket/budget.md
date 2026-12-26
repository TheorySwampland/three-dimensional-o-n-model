# 固定荷二点给出的磁压强尺度和

**研究推导，待复核。** 采用[体对角线估计 (1)](diagonal.md#结论)的原齐次 GG、连续真空、磁通单位和压强记号。固定 $b\in\mathbb Z\setminus\{0\}$，令
$$
           \gamma_b=\frac{|b|}{2\sqrt3},\qquad
           r_j=r_0\lambda^j,\qquad \lambda>\sqrt3,\qquad r_0>0 .
$$
$S_b$ 是乘了两份逐点因子的真单极轴向二点。以下结论仅需二点的下界。上界的常数不要求原格或连续四点的尺度比。

## 有限区间

取 $\eta=\sqrt3/\lambda$。由所引 (1) 逐项相加，得到
$$
 \boxed{\qquad
     (1-\eta)\sum_{j=1}^{J} r_j^3 A(\gamma_b/r_j^2)
       \ \le\ \log\frac{u_b(r_0)}{u_b(r_J)}
       \ \le\ \log\frac{C_{b,r_0}}{\sqrt{S_b(r_J)}} .
       \qquad}                                                     \tag{1}
$$
最后一项只用[每点配分界 (2)](board.md#用真实连续配分定义)。允许质量 $t=t_J$ 取在给定实紧段，常数一致，每份和式在**同一**质量和真空内读。任给 $L>0$，至少
$$
              J-\frac{1}{(1-\eta)L}
                         \log\frac{C_{b,r_0}}{\sqrt{S_b(r_J)}}
$$
个指标 $1\le j\le J$ 同时满足
$$
  \boxed{\begin{aligned}
      r_j^3 A(\gamma_b/r_j^2)&\le L ,\\
      r_j^3 G(u/r_j)&\ge\gamma_b|u|-L\qquad(u\in\mathbb R).
  \end{aligned}}                                                   \tag{2}
$$
事实上第一式的例外数由 (1) 直接限制，第二式是凸共轭。若仅在终点有 $S_b(r_J)\ge c\,r_J^{-p}$，$p<\infty$，则 (2) 可覆盖给定的任意固定比例 $1-\delta$，$0<\delta<1$，只需相应选取有限 $L$ 并取 $J$ 充分大。

## 同一质量

设固定质量和单侧满足
$$
                        S_b(r)\ge c\,r^{-p}\qquad (r\gg1).          \tag{3}
$$
比如二点倍距比有正下界即够，二进半径即可。则 (2) 有上述任意预定的下密度。相应地，$G(h)/h^3$ 在 $h\downarrow0$ 有严格正的上极限。还可以用 (1) 的单个最大项及 $A$ 的单调性，得到全尺度的
$$
       A(B)\le C B^{3/2}\log(1/B),\qquad
       G(h)\ge c'\,\frac{h^3}{\log^2(1/h)}
                                      \quad (B,h\downarrow0).       \tag{4}
$$
第二式在共轭中取 $B=\varepsilon h^2/\log^2(1/h)$，固定充分小的 $\varepsilon>0$。若对数中的长度带单位，可先除以任一固定参考单位。尤其恒源压强无平台。用[共同单点率与单对距离差](../match/square.md#以两种荷量复述)，(1) 也给固定荷二点和大荷单点拉开费用的比较，顺序是在每个固定 $r_j$ 上先送共同大荷极限，随后才送 $J$。

如果已知[连续交替阵](board.md#用真实连续配分定义)的 $u_b(r/\lambda)/u_b(r)$ 对全部大 $r$ 有界，则原体对角线估计给**全部**大尺度的 (2)，从而 (4) 可去掉对数。此处可以只在相邻比有界的一列尺度给出 $u_b$ 的这项上界，按 $A$ 的单调性夹逼。但 (3) 自身或各尺度二点倍距比的下界只给出了 (1) 的尺度和控制，尚未排除代价在稀疏尺度有高峰。以下两项不需要加这个阵列假设。

## 有三次系数时

假设存在 $c_*=\lim_{h\downarrow0}G(h)/h^3\in[0,\infty)$，并写
$$
     d_b=\liminf_{r\to\infty}
                   \frac{\log(1/S_b(r))}{2\log r}.
$$
若 $d_b<\infty$，则 $c_*>0$，并且
$$
   \boxed{\quad
          d_b\ \ge\ \sup_{\lambda>\sqrt3}
                  \frac{1-\sqrt3/\lambda}{\log\lambda}
                  \frac{2\gamma_b^{3/2}}{3\sqrt{3c_*}}\ .
         \quad}                                                     \tag{5}
$$
证明时不必先给 $A$ 求渐近。对任意固定 $u\ge0$，(1) 中的单项从下方以 $\gamma_b u-r_j^3 G(u/r_j)$ 代替。除以 $J\log\lambda$，取下极限，并用 $S_b$ 单调性把几何半径上的下极限认作 $d_b$。得到
$$
             d_b\ge\frac{1-\sqrt3/\lambda}{\log\lambda}
                               (\gamma_b u-c_*u^3).
$$
于是系数不能为零，优化即得 (5)。即使只知道上极限有限，(5) 也可将 $c_*$ 换成该上极限。此时只能断言上极限非零。特别，若将同一真空中每个固定荷的纯二点与 XY 的真点谐波相认，(5) 就对每个已相认的磁维数给出同一个压强系数的必要条件。未假设荷间的联合四点。

## 压强的幂上界

若同一质量有 $G(h)\le C |h|^q$ 于充分小 $|h|$，$q>1$，则对小正 $B$ 在共轭中选 $h=c B^{1/(q-1)}$ 即得 $A(B)\ge c' B^{q/(q-1)}$。由 (1)，当 $q>3$ 时，
$$
             S_b(r)\le C_b\exp(-c_b r^{(q-3)/(q-1)}) .
$$
当 $q=3$ 时，(5) 给出 $|b|^{3/2}$ 阶的维数下界。若已知 $G$ 在零附近恒零，改用 $A(B)\ge c B$，即为固定荷二点的指数下降。所有结论只用恒源压强，对有限波数真空响应没有附加假设。
