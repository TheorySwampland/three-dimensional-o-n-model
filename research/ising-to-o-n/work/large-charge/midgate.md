# 共同门间的双路长度与任意尺度链

沿用[同号开迹的共同访问](jointgate.md)的有限自由图。写 $M=\sum f_i z_i$、$f\ge0$、$\langle |M|^2\rangle=1$，
$$
 G_{ij}=\langle z_i\bar z_j\rangle,\quad
 u_i=(Gf)_i,\quad H_i=\langle M^2\bar z_i^2\rangle,\quad
 d=1-\tfrac12\langle |M|^4\rangle .
$$
红蓝两份物理源为 $a-b,c-d'$，四个端点各按 $f$ 求和。双定向 $\alpha$ 为红减蓝，$\eta$ 为红加蓝。在 $\alpha$ 层均匀接线，$E$ 表示两条开迹分别连接 $a,c$ 和 $d',b$。每点 $v$ 在实际 $r_v$ 对接合中均匀选两对，$B_v$ 表示它们分别在两条开迹上，$r_v<2$ 时事件为空。由该文 (3)–(4)，
$$
 \Pr(E)=d,\qquad
 H_v^2/12\le\Pr(E\cap B_v)\le H_v^2/2\le u_v^4/2.                 \tag{1}
$$

## 两枚中间标记

固定不同点 $x,z$，记 $F=E\cap B_x\cap B_z$。在 $F$ 上每条开迹在 $x,z$ 都有一个指定的接合。沿这两个接合之间的开段，只数严格介于两者之间的接合。给任意非负权 $w_1,w_2$，都在 $x,z$ 为零，置
$$
 L_i=\sum_{\text{第 }i\text{ 路开段上的接合 }v}\frac{w_i(v)}{r_v},
 \qquad i=1,2 .
$$
和式计重访。未发生 $F$ 时置零。则有绝对常数 $C$ 使
$$
 \boxed{\;
 \mathbb E[1_F L_1L_2]
 \le C\sum_{y,t}w_1(y)w_2(t)
 \left\langle M^2 z_y z_t \bar z_x^2\bar z_z^2\right\rangle^2 .
 \;}                                                               \tag{2}
$$
若图的度数及耦合有一致上界，可以在两个 $L_i$ 中同时去掉 $1/r_v$，常数仅多依赖这两个上界。

**证明。** 展开左侧，在第一条开段选一处 $y$，第二条选一处 $t$。允许 $y=t$。在 $x,z$ 各拆两对指定接合，在 $y,t$ 各拆所选一对。由此每条路都成为四段，段内方向可以反转，所有未拆接合保持不变。给四个磁端全取正号，在 $x,z$ 各加四个负端，在 $y,t$ 各加两个正端。沿任一路无论先到 $x$ 还是先到 $z$，新的标记依次是负、正、负，所以段的两头始终异号，允许零长段。保持 $\eta$ 不变，得到两份物理源
$$
 a+c+y+t-2x-2z,\qquad -b-d'-y-t+2x+2z.
$$
这里未要求两个中间标记是共访点。

所有新增端头带标签。用各路的段号记明它们对应的切口，反向后只需恢复各段原方向和原来的切口配对，逆像数至多为绝对常数。原来在 $x,z$ 的权与输出之比为 $(r_v+2)!/(r_v!\binom{r_v}2)\le12$。在互异的中间标记处，权比为 $(r_v+1)/r_v\le2$。同点时 $r_v\ge2$，比为 $(r_v+1)(r_v+2)/r_v^2\le3$。求和即得 (2)。若去掉 $1/r_v$，额外因子至多是输出两份图在这两个点总入射重数加固定常数的乘积。每份物理源的总正电荷不超过四，故[固定电荷下的重数矩](../switch/visit/mark.md#余荷固定时的边占用矩)给统一上界，包括 $y=t$。

令 $U=\max(u_x,u_z)$。由[复 Wick 上界](../loop/overlap.md#极点以内)，(2) 右侧至多
$$
 C U^4\prod_{i=1}^2 \left[\sum_y w_i(y)(G_{xy}^2+G_{zy}^2)\right]. \tag{3}
$$
确实两个正磁端都须连接 $x,z$ 中的一处，每个中间正端也须连接这两处之一。利用 $\max(G_{xy},G_{zy})^2\le G_{xy}^2+G_{zy}^2$ 即可。

## 降到双路长度的条件

取三维最近邻临界 XY，$\beta=\beta_\chi$。记全空间自由态的点积二点为 $G(v)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 X_r=\sum_{Q_r}G(v),\quad B_r=\sum_{Q_r}G(v)^2,\quad
 g_r=X_r/r^3,\qquad D_r=r^3g_r^2 .
$$
测试为 $Q_R$ 常值磁窗，按上述单位定标。先在包含 $Q_{4R}$ 的足够大有限自由盒计算，再对固定 $R$ 取热力学极限。由[粗倍增和位置比较](../infrared/scale.md)及自由盒单调性，$u_x\le C\sqrt{g_R}$。对 $x,z\in Q_R$，$r=|x-z|_\infty\ge 3$，取
$$
 A_{xz}=\{y:r/3\le|y-x|_\infty\le 2r/3\},\qquad w_1=w_2=1_{A_{xz}}.
$$
用不含分母的 $L_i$，即两路门间段进入此环的次数。因为 $G_{xy},G_{zy}\le Cg_r$，(3) 给
$$
 \boxed{\quad
 \mathbb E[1_F L_1L_2]\le C g_R^2 X_r^2 g_r^2.
 \quad}                                                            \tag{4}
$$
因此若对 $F$ 有正概率的点对有
$$
                   \mathbb E[L_1L_2\mid F]\ge c X_r^2,              \tag{5}
$$
就得 $\Pr(F)\le C g_R^2g_r^2$。这里 (5) 只需对一列 $R$、足够大的有限盒取一致常数，或采用未除以 $\Pr(F)$ 的形式，在固定 $R$ 后允许一个随盒穷竭趋零的加性误差。还可将 (5) 先对同一二进壳的点对以 $\Pr(F)$ 加权平均，因同壳的 $X_r,g_r$ 分别可比。近点及对角用 (1)。对
$N=1_E\sum_{x\in Q_R}1_{B_x}$，
$$
 \mathbb E N^2\le C D_R B_R,\qquad
 \left(\sum_{x\in Q_R} H_x^2\right)^2\le C d D_R B_R.              \tag{6}
$$
第二式由 (1) 与 Cauchy–Schwarz。第一式的分壳求和用
$\sum_{2^j\le 2R}D_{2^j}\lesssim B_R$，这是因为任一半径 $s$ 上的 $X_s/s^{3/2}$ 由向内各壳平方质量根号与几何核 $2^{-3k/2}$ 的卷积控制，且 $B_{2R}\lesssim B_R$ 由外壳上界和 $D_R\lesssim B_R$ 得到。

(5) 尚未证明。这里的条件选择了双副本中的两条开迹和每路的两个门。[单副本内壳下尾](thickshell.md)用的路径与条件不同。仅靠最近邻性可保证的 $L_i\gtrsim r$ 在 $X_r\gg r$ 的尺度不足以推出 (5)。

## 不要求门间长度的任意尺度链

还有一个完全使用二点数据的上界，允许变动各层的分格比例。取二进 $R=2^k$，以
$R=r_0>r_1>\cdots>r_m=1$ 为任意二进尺度链。用绝对模型常数 $C\ge2$，有
$$
 \boxed{\quad
 \left(\sum_{x\in Q_R}H_x^2\right)^2
 \le C d D_R\left[C^m+\sum_{j=0}^{m-1} C^j
 \left(r_j^3\sum_{s=r_{j+1},2r_{j+1},\ldots,r_j}
                           D_s^2/s^3\right)^{1/2}\right].
 \quad}                                                            \tag{7}
$$
内和按二进取值。非二进 $R$ 可把外层半径增至上一个二进数，仍取原磁窗，因粗倍增只改常数。

**证明。** 用有界个边长 $R$ 的整数半开立方体覆盖 $Q_R$，只数 $Q_R$ 中的门。在边长 $r$ 的盒 $D$ 内记门数为 $N_D$，含事件 $E$。将其分成边长 $l<r$ 的子盒 $D_i$。记 $T$ 为三门互距均至少 $l$、沿第一路依次出现且沿第二路同序或逆序的三元组数。由[奇数标记](jointgate.md)式 (5) 的证明，在三点为 $x,y,z$ 时，所用磁矩为 $\langle M^2 z_y^2\bar z_x^2\bar z_z^2\rangle^2$。故相应质量至多 $C g_R^2(G_{xy}^4+G_{zy}^4)$。这里两端 $x,z$ 的距离可以远大于另外两距之一。固定 $y$，对一个端点用分壳四次和，另一个任意，得到
$$
 \mathbb E T\le C r^6 g_R^2
                 \sum_{s=l,2l,\ldots,r} D_s^2/s^3.                   \tag{8}
$$
与单一最小距离的界相比，(8) 只对一条可能很短的边计费。

在任一样本中，或者 $N_D^2\le C\sum_i N_{D_i}^2$，或者 $N_D^3\le C T$。若前式不成立，从中有放回抽五个点，近于 $l$ 的点对数至多为 $27\sum_i N_{D_i}^2$，故至少一半概率五个点互离。沿第一路排序，第二路上必含长度三的单调子列，以有序抽样槽位求和即得后式。设
$$
 L=\left(r^3\sum_{s=l,2l,\ldots,r}D_s^2/s^3\right)^{1/2}.
$$
在后一情形用 $N_D^2\le L N_D+C T/L$，再用 (1)、(8)，得
$$
 \mathbb E N_D^2\le C\sum_i\mathbb E N_{D_i}^2+C r^3 g_R^2 L .
$$
按给定尺度链迭代，在单点用 (1)，最后对 $N$ 用 Cauchy–Schwarz，得到 (7)。此过程不需要不同子盒间的独立性。

**边缘增长。** 若 $D_s\le C_0 D_R$ 对 $s\le R$ 成立，取相邻二进指数差约为 $\sqrt{\log(2R)}$，末步允许更短，则
$$
 \sum_{Q_R}H_x^2\le C D_R\sqrt d\,\exp(C\sqrt{\log(2R)}).           \tag{9}
$$
这适用于[非退化纪录尺度](../os/reflection.md)的 (4)。若进一步在给定尺度列上有
$$
 D_s\le C_0 D_R\exp[-c(\log(R/s))^\alpha],\qquad
 1/2<\alpha<1,\quad 1\le s\le R,
$$
则 (9) 的指数因子可整个去掉。确实令 $p=1/(1-\alpha)>2$，取 $r_j=2^{-k_j}R$，
$k_j=\min\{\log_2 R,j+\lfloor\epsilon j^p\rfloor\}$，到首次 $r_j=1$ 为止。第 $j$ 个内和的根号至多
$$
 C D_R\,2^{3(k_{j+1}-k_j)/2}e^{-c'(k_j)^\alpha}.
$$
因为 $k_{j+1}-k_j\le 2+C_p\epsilon(j+1)^{p-1}$，$p\alpha=p-1>1$，取 $\epsilon$ 充分小即可在乘 $C^j$ 后统一求和。末项 $C^m\lesssim D_R$ 由 $D_1\gtrsim1$ 和 $m=O((1+\log R)^{1/p})$ 得到，因 $1/p<\alpha$。这里未断言三维临界模型具备这一加强。即使去掉指数因子，仍须另行排除 $\sum H_x^2=o(D_R)$。
