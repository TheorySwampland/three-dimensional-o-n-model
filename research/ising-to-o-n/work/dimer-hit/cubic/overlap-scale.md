# 三维重叠增压的两尺度计算

## 结论

考虑三维最近邻零场铁磁 XY 模型，取全格自由态的两份独立副本 $s,s'$。记
$$
 \begin{gathered}
   Q_R=[-R,R]^3\cap\mathbb Z^3,\quad
   g(x)=\mathbb E[s_0\cdot s_x],\quad B_R=\sum_{Q_R}g^2,\quad
   Y_R=(|Q_R|B_R)^{1/2},\\
   P_R(h)=\log\mathbb E\exp\left(h\sum_{x\in Q_R}s_x\cdot s_x'\right),
                       \qquad h\ge0 .
 \end{gathered}
$$
以 $\mathcal T_r$ 表示[标准双端柱体曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)。存在绝对常数 $a,C,c>0$，使 $1\le r\le R$ 时
$$
 \boxed{\quad
 c(R/r)^3\log(1+c h^2 Y_r^2)
       \le P_R(h)
       \le C(R/r)^3\big(\mathcal T_r+h^2 Y_r^2\big)
                  \qquad (hY_r\le a).
      \quad}                                                         \tag{1}
$$
下界对任意 $h\ge0$ 成立。不要求平方泡图满足增长假设，也不要求温度处在临界点。

若 $\sup_r\mathcal T_r<\infty$，则一致地有
$$
 P_R(h)\asymp
 \begin{cases}
       h^2 Y_R^2 ,&0\le h\le 1/Y_R,\\
       (R/r)^3 , &1/Y_R\le h\le1,\quad hY_r\asymp1,\quad 1\le r\le R,\\
       h |Q_R| , & h\ge1 .
 \end{cases}                                                         \tag{2}
$$
中间一行总可选到这样的 $r$；不同的固定比较常数只改变结论的常数。这里所用的统一曲率界在三维临界 XY 上仍是附加条件。

## 零场二阶量

$g^2$ 非负且正定，相应于逐点取两份独立自旋的张量积。由
$|Q_r\cap(Q_r+x)|\ge |Q_r|/8$ 对 $x\in Q_r$ 成立，
$$
     c_0 Y_r^2\le\sum_{x,y\in Q_r}g(x-y)^2\le |Q_r| B_{2r}.
$$
有 $B_{2r}\le C_0 B_r$。确实，将 $Q_{2r}$ 分成有界个直径至多 $r$ 的小立方块，块内二重和至多为其点数乘 $B_r$，块间用正定核 Cauchy 不等式。结合上式在 $2r$ 处的下界即得。特别地，$Y_{2r}/Y_r$ 有统一上界，且 $Y_R/Y_r\gtrsim (R/r)^{3/2}$。

记 $L_D=\sum_{x\in D}s_x\cdot s_x'$。由整体旋转对称，
$$
            \mathbb E L_{Q_r}^2=\tfrac12\sum_{x,y\in Q_r}g(x-y)^2
                                                  \asymp Y_r^2 .
$$
由[高斯极点内的上界](../../loop/overlap.md#极点以内)，$hY_r\le c_1$ 时
$$
             \log\mathbb E e^{h L_D}\le C_1 h^2 Y_r^2
                              \qquad (D\subset Q_r).                  \tag{3}
$$
若两副本都换成任意有限自由图的限制，仍有此上界，因为二点逐项由全格自由态控制。这一步利用 XY 的增边比较。

## 分块下界

在 $Q_R$ 中放置至少 $c(R/r)^3$ 个互不相交的 $Q_r$ 平移。两个副本合成一张不相交并图，因
$\exp(h s_x\cdot s_x')$ 关于两角之差有非负 Fourier 系数，用[两副本余弦比较](../../infrared/scale.md#自由态与两个方向的反射)可依次去掉未被覆盖的格点，并使各块期望的乘积给出下界。每块指数矩至少为 $1+h^2\mathbb E L_{Q_r}^2/2$。这证明 (1) 的左侧。

## 任意边界下的内块

给定 $Q_{4r}$ 外全部自旋。在内盒，外邻只给出边界上的实相位场，各项强度固定。两副本的外部条件可以完全不同。对任意 $D\subset Q_r$，
$$
 \mathbb E\big[e^{h L_D}\mid s,s'\text{ 在 }Q_{4r}\text{ 外}\big]
       \le \mathbb E_{+,+} e^{h L_D}.
$$
这里 $+,+$ 表示两副本的所有外邻均固定在同一零角。确实，对指数作 Fourier 展开，每一项在两份条件律下因独立而分解。每个角单项的绝对期望，均由[任意角度与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)控制。各项在两份零角条件下的期望非负，故可以重求和。

零角条件律在 $Q_r$ 上的密度相对于 $Q_{4r}$ 自由律在 $Q_r$ 上的密度至多为 $\exp(12\log(2)\,\mathcal T_r)$，见[体积一臂估计下方的密度比较](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)。这里是先把两份条件的 Fourier 项对齐，然后只对全对齐的条件律比较密度。与 (3) 合用，得
$$
     \log\mathbb E\big[e^{h L_D}\mid \text{两份外部}\big]
            \le 24\log(2)\,\mathcal T_r+C_1 h^2 Y_r^2
                         \qquad(hY_r\le c_1).                         \tag{4}
$$

## 合并与反解

用边长 $2r+1$ 的立方块平铺格点，取其与 $Q_R$ 的交，得到不超过 $C(R/r)^3$ 块。以块坐标模五逐维着色，同色块对应的半径 $4r$ 外盒之间没有相邻边。给定这些外盒外的自旋，同色块的内部在各个副本中均条件独立。对 $5^3$ 种颜色用 Hölder，再对各色用 (4)，取 $a=c_1/5^3$，便得到 (1) 右侧。

对 (2)，当 $hY_R\le a$ 直接用 (3) 与方差下界。若 $hY_R>a$ 而 $hY_1\le a$，取最大的 $r\le R$ 使 $hY_r\le a$，由 $Y_{2r}/Y_r$ 有界可知 $hY_r\asymp1$。用 (1) 即得 (2)。若还满足 $hY_R\le1$，此时 $R/r$ 有界，亦得 (2) 的第一行。若 $hY_1>a$ 且 $h\le1$，则 $h$ 有固定正下界，直接用 $P_R(h)\le h|Q_R|$ 及 (1) 在 $r=1$ 的下界即可。最后对 $h\ge1$，由凸性和 $P_R(0)=0$ 有 $P_R(h)\ge h P_R(1)$。

例如若在 $1\le r\le R$ 上有 $B_r\asymp r^b$，则 (2) 的中间段为
$$
                P_R(h)\asymp R^3 h^{6/(3+b)} .
$$
这直接把重叠的非线性增压指数与平方泡图增长联系起来，不使用对单副本自旋二点的幂律拟合。

## 用单副本磁化率归一化

置 $X_R=\sum_{Q_R}g$。考虑满足
$$
                        |Q_R| B_R\le C X_R^2                           \tag{5}
$$
的一列半径。由 Cauchy 反向总有 $X_R\le Y_R$。若柱曲率一致有界，则 (2) 在所选半径上给出
$$
              P_R(t/X_R)\le C' t^2\qquad(t\ge0).
$$
确实在中间段有 $(R/r)^3\lesssim(Y_R/Y_r)^2$，在大场段用 $|Q_R|\le Y_R^2$。若已知所有半径上的 (5)，还有严格小于二的幂。下面给出所需的自改进。

给定小常数 $\epsilon>0$，对 $r=\lfloor\epsilon R\rfloor$，由 (5) 和 Cauchy 得
$$
                  X_r\le \sqrt{|Q_r|B_R}\le X_R/2
$$
在 $\epsilon$ 充分小时对所有大 $R$ 成立。因此
$$
                  B_R-B_r\ge (X_R-X_r)^2/|Q_R|\ge c B_R .
$$
取二进比例 $\epsilon$ 并迭代，得到某个 $\eta>0$ 使 $B_R/B_r\gtrsim(R/r)^\eta$，从而 $Y_R/Y_r\gtrsim(R/r)^{(3+\eta)/2}$。可减小 $\eta$ 使 $\eta\le3$。再由 (2) 得
$$
         \boxed{\quad
             P_R(t/X_R)\le C'
               \begin{cases}
                   t^2,&0\le t\le1,\\
                   t^{6/(3+\eta)},&t>1 .
               \end{cases}
                  \quad}                                             \tag{6}
$$
在大场段只需核对 $t=X_R$，其上由 $P_R(t/X_R)\le t|Q_R|/X_R$。作为直接推论，[单窗亏损的极点下界](../../loop/overlap.md#结论与范围)可在 (5) 所选半径上应用，得到立方体磁化的归一化四阶亏损一致正。因为 $g$ 正定且非负，同二阶量小节的论证给
$\sum_{x,y\in Q_R}g(x-y)\asymp |Q_R|X_R$，故所需的 $t$ 为固定常数量级。

## Ising 的同一机制

取零场最近邻铁磁 Ising 自由态，$g$ 仍为自旋二点。这次以
$$
   T_r^{\rm I}=\log\frac{Z_{Q_{4r}}(Q_r+,\,\partial^+ Q_{4r}+)}
                             {Z_{Q_{4r}}(Q_r+,\,\partial^+ Q_{4r}-)}
$$
代替 $\mathcal T_r$，其中 $\partial^+$ 是外邻层，固定层内部的常数边权可约去。则 (1) 成立，若 $T_r^{\rm I}$ 一致有界，(2) 及其后的推论也成立。

具体地，(3) 用 Ising 电流配对。分块下界用并图上的 Griffiths 不等式。任意外部符号条件下，内盒每个自旋单项的绝对期望不超过全正边界下的值。可将两份变量写成 $\sigma=a+b,\ \sigma'=a-b$，令第一份取全正外场，第二份取任意符号外场。所得联合指数中 $a,b$ 的各线性系数非负，二次项为两份同号铁磁作用。对每个 $\sigma_I\pm\sigma'_I$ 展开，系数非负；单点先验在 $(\pm1,0),(0,\pm1)$ 上均匀，所有单项矩非负。于是两种符号的期望均非负，得到比较。

全正条件律相对自由律在内块的密度比最大值取在内块全正。确实从零至全正外场插值时，对密度比取对数导数，只有第一项依赖内块取值，由 Ising 单调性在内块全正时最大。自由律给内块全正的概率不小于外层全负时的相应概率。又全正与全负外层的无内块约束配分相同，故最大比值至多为 $\exp T_r^{\rm I}$。这样 (4) 及后续分块论证全部适用。
