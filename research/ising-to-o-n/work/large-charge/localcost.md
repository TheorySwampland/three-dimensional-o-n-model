# 单个尺度上，四阶亏损与按当前壳归一的相遇量不能同时小

取三维零场最近邻铁磁 XY，$\beta=\beta_\chi$，$z_x=e^{i\theta_x}$。先取自由边界热力学极限。令
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\quad
 g(l)=G(le_1),\quad k(l)=K(le_1),\\
 Q_l=[-l,l]^3\cap\mathbb Z^3,\quad X_l=\sum_{x\in Q_l}G(x),\quad a_l=X_l/|Q_l|,
 \quad M_l=\frac{\sum_{x\in Q_l}z_x}{\langle|\sum_{x\in Q_l}z_x|^2\rangle^{1/2}},\\
 d_l=1-\tfrac12\langle|M_l|^4\rangle,\qquad
 P_l=\sum_{x\in Q_l}\langle M_l^2\bar z_x^2\rangle^2,\qquad w_i=2^{3i}k(2^i).
 \end{gathered}
$$

**定理。** 固定 $0<\rho\le2$，$0<\sigma<\rho/6$ 和 $C_0\ge1$。只在当前半径 $R=2^j$ 要求以下两点条件，
$$
 \frac{X_l}{X_R}\le C_0(l/R)^\rho\quad(1\le l\le R),\qquad
 w_i\le C_0 2^{\sigma(j-i)} w_j\quad(0\le i\le j).                   \tag{1}
$$
则存在 $c>0$ 和 $R_0$ 仅依赖这些参数与模型，使 $R\ge R_0$ 时
$$
 \boxed{\qquad d_{32R}+\frac{P_{32R}}{R^3 k(R)}\ge c .\qquad}          \tag{2}
$$
没有对大于 $R$ 的任何半径作假设。没有假设普通场趋于无质量自由场。若在这些尺度上四阶亏损很小，则[相遇次数](encounter.md)的一阶矩至少是当前荷二壳质量的固定倍，允许该壳在总荷二和中占比趋零。

## 当前尺度的逐腿权

写 $a=a_R,\ b^2=k(R)$，$\tau=\sigma/\rho<1/6$。由位置比较 $g(|x|_1)\le G(x)\le g(|x|_\infty)$、$g,k$ 的轴向递减与对数凸，对每个固定 $0<c_1<C_1<\infty$，
$$
 G(x)\asymp a,\qquad K(x)\asymp b^2\qquad(c_1R\le |x|_\infty\le C_1 R). \tag{3}
$$
对 $G$，由 (1) 在 $Q_R$ 内删去半径 $\delta R$ 的小盒，取固定 $\delta$ 充分小，余下至少一半质量，故 $g(\lfloor\delta R\rfloor)\gtrsim a$。前一半距离的上界由 $g(t)\le C X_t/t^3$ 得到，向外延续对数斜率。对 $K$ 用 (1) 得 $k(R/2)\le C k(R)$ 并同样外推，内侧固定倍率直接用 (1)。此处也用 $K(v)\ge k(|v|_1)$。

使用[按普通二点选择辅助偶极 (1)](hardycharge.md)。对于至多固定枚数的带标签普通腿和荷二腿，其任一中性 Fourier 矩由常数乘逐腿权的积控制。最近距离 $d$ 可截在 $[1,R]$ 内。下端截断是原式的约定，上端截断也合法，因为该证明中指定距离只需不超过该点到其他点的最小距离。缩短指定距离时，在指定半径内重新选辅助点，其他中心仍在该半径以外，中心之间的二点上界与辅助偶极的分母估计不变。两种权为
$$
 D(d)=\sqrt{g(\lfloor d/2\rfloor)},\qquad
 J(d)=\frac{D(d)}{X_d}\sum_{u=0}^d (1+u)^2\sqrt{g(u) k(\lfloor u/8\rfloor)} .
$$
本页需要的精度为
$$
 \boxed{\quad
 D(d)\le C\sqrt a(R/d)^{(3-\rho)/2},\qquad
 J(d)\le C b(R/d)^{3/2+\tau} .\quad}                                \tag{4}
$$
第一式由 $D(d)^2\le C X_d/d^3$。为证明第二式，对 $u$ 作二进分壳，用 Cauchy–Schwarz，对半径 $l=2^i\le d$ 的壳直接用 (1) 在 $[l,2l)$ 上得到 $k(\lfloor u/8\rfloor)\le C l^{-3}w_j(R/l)^\sigma$，故使用的贡献上界是
$$
 C\sqrt{X_l w_j}(R/l)^{\sigma/2}.
$$
包含零的首壳由 $k(0)=1$ 和 $k(1)>0$ 吸收。由[滑动红外界](../infrared/scale.md) $X_d\ge c(d/R)^2 X_R$，故
$$
 \frac{X_l}{X_d}\le C\min\{1,(l/R)^\rho (R/d)^2\}.
$$
分界取 $l_*=R(d/R)^{2/\rho}\le d$。在分界两侧按几何级数求和得
$$
 \sum_{l=2^i\le d}\sqrt{X_l/X_d}(R/l)^{\sigma/2}
 \le C(R/l_*)^{\sigma/2}=C(R/d)^\tau .
$$
$l_*<1$ 时直接用右侧半段即可。合并得 (4)。这个分界避免了要求所有中间尺度都满足 (1)。

## 正转移在有限时间区间的控制

用[双副本奇偶链](walshchain.md)的记号，$B=[-m,m]^2\cap\mathbb Z^2$ 侧壁自由，先取无限长度，$P$ 为正谱 Markov 转移。对一层上支撑直径至多 $R$、$\|f\|_{\ell^2}=1$ 的实权，设
$$
 q_v=\cos(2\theta_v),\qquad q_f=\sum_p f_p(q_{(0,p)}+q'_{(0,p)}),\qquad
 A(t)=R b(R/t)^{1/2+\tau}\quad(1\le t\le R).
$$
则一致有
$$
 \|P^t q_f\|_3\le C A(t)\qquad(1\le t\le R).                         \tag{5}
$$
证明如下。用 (4) 重做[分离层矩界](aspect.md)的横向求和。四层各距至少 $t$ 时，把每枚双荷指向最近的其他标签，平局按无序对全序处理。对位移 $v$ 的一根有向边使用核
$$
 L_t(v)= C b(R/t)^{3/2+\tau}(1+|v|_\infty/t)^{-3/2-\tau}
 \quad (|v|_\infty\le R).
$$
因所有横向点都在同一支撑内，即使时间距离超过 $R$，截断规则仍给该上界。分属不同副本的标签可分别处理，或用全部标签中的较小最近距离。$\|L_t\|_2\le C A(t)$，逐叶用 Cauchy–Schwarz、二环用 Young 即得四点上界 $C A(t)^4$。同层四点以 $t=1$ 作同样估计。于是
$$
 \|q_f\|_3\le C A(1),\qquad \|P^t(q_f P^u q_f)\|_2\le C A(t)^2
 \quad(1\le t\le R,\ u\ge t).
$$
物理矩先在有限自由柱以 Ginibre 放大每个 Fourier 项，故对柱宽一致。应用[时间差三阶矩引理](crossingmoment.md)，其中 $\gamma=1/2+\tau<2/3$。该引理对最大值只取到 $N=R$ 时，仅需上面的 $t\le R$，第二间隔 $u$ 可任意大。亦可在 $t>R$ 将 $A$ 延为 $A(R)$，由收缩和 $t=R$ 的估计得到相同假设。证得 (5)。

## 两端平均的六点检验

令 $D_x,D_y,D_M$ 是以 $3Re_1/4,-3Re_1/4,Re_1/4$ 为中心、最大范数半径 $\lfloor R/64\rfloor$ 的格点立方体。$x,y$ 分别在前两盒均匀取点，横线表示这两个变量的平均。取
$$
 M=\sum_{i\in D_M} f_i z_i,\qquad f_i\asymp(R^3\sqrt a)^{-1},
 \qquad \langle|M|^2\rangle=1
$$
为第三盒的等权窗。归一因子由 (3) 及 $X_R$ 得到。置
$$
 F_{xy}=\langle z_x\bar z_y |M|^2\rangle,\qquad
 J_{xy}=\langle z_x^2\bar z_y^2 |M|^2\rangle,\qquad
 u_x=\langle z_x\bar M\rangle,\qquad
 \theta=\sqrt{P_{32R}/w_j}.
$$
(3) 给 $u_x,u_y\asymp\sqrt a$。由复 Wick 上界
$$
 F_{xy}=G(x-y)+u_xu_y-E_{xy},\qquad
 E_{xy}\ge0,\qquad \overline{E_{xy}}\le C a d_{32R}.
$$
最后一步把逐项非负的四点亏损之和放宽到 $Q_{32R}^4$。对四个位置，平均与两根磁腿给的总权逐项至多 $C R^{-12}a^{-1}$，而 $M_{32R}$ 的四权乘积可比于 $R^{-12}a^{-2}$，用了 $X_{32R}\asymp X_R$。

对 $x$ 为双荷点，另两点取自 $D_M$ 或 $D_y$，有
$$
 H_{uv}(x)\le C a b\,\theta .
$$
事实上距 $x$ 的两个距离均在 $[l,4l]$，$l=\lfloor 7R/16\rfloor$。由[同窗三点比较 (4)](shellcost.md#把固定端的访问换成同窗访问)，右端可取 $C a R^{-3/2}\sqrt{P_{32l}}$。而 $P_{32l}\le C P_{32R}$，因为三个位置的窗都可扩大，归一化分母可比。若 $y$ 为双荷点，另两点取自 $D_M$ 或 $D_x$，同理。

代入[六点交换 (5)](chargecriterion.md#六点交换给出的下界)，
$$
 K(x-y) F_{xy}\le G(x-y)J_{xy}+
   \langle z_x^2\bar z_y\bar M\rangle\langle z_y^2\bar z_x\bar M\rangle .
$$
由 $\sum f_i\le C a^{-1/2}$，末项至多 $C a b^2\theta^2$。逐对减去 $K(x-y)G(x-y)$，用 (3) 并平均得
$$
 b^{-2}\overline{J_{xy}-K(x-y)}
 \ge c-C(d_{32R}+\theta^2).                                        \tag{6}
$$

## 正表示给出相反方向

在[正转移](walshchain.md)中，记右半柱插入的零面向量为 $[\,\cdot\,]$，即各层依时序相乘并用归一化转移传播，最后在零面取 Walsh 变换。设 $\vartheta$ 为零面反射。置
$$
 T=b^{-1}\mathop{\rm avg}_{y\in D_y}[q_{\vartheta y}+q'_{\vartheta y}]=Zt,\qquad
 B=b^{-1}\mathop{\rm avg}_{x\in D_x}[(q'_x-q_x)(|M'|^2-|M|^2)].
$$
这里 $M$ 的所有层都在右侧。$Z$ 为变换后的首向量，$d\nu=Z^2 d\sigma$。取 $H=B/Z$ 于 $Z>0$，其余处取零。逐层应用 (5)，每个横向均匀概率权二范数至多 $C/R$，传播距离在 $[R/2,R]$ 内，故
$$
 \|t\|_{L^3(\nu)}\le C .
$$
下面说明
$$
 \limsup_{m\to\infty}\|H\|_2\le C,\qquad
 \limsup_{m\to\infty}\|H\|_1\le C\theta .                           \tag{7}
$$
第一式由 $\|B\|_{L^2(\sigma)}$ 上界。取反射平方后有两枚双荷、至多四根普通腿。双荷到其余标签距离至少 $cR$，故按 (4) 各付 $C b$。普通腿各付 $C\sqrt a(R/d)^{(3-\rho)/2}$。在三维平均下最近邻有向图逐叶和二环都可求和，因为二环的指数为 $3-\rho<3$。各 $f_i$ 中的 $a^{-1/2}$ 抵消普通腿，故平方范数有一致界。

第二式使用正符号展开。写 $M=X+iY$，两副本的 $X'-X,X'+X,Y-Y',Y+Y'$ 的每一项以及 $q'_x-q_x$ 都有非负 Walsh 系数。逐时刻展开两个普通腿，无论位于哪两层，乘法矩阵和中间各次转移均逐项非负。故把
$$
 (X'-X)(X'+X)-(Y-Y')(Y+Y')
$$
中的减号换成加号，所得向量支配 $|B|$。替换后多项式即 $\Re((M')^2-M^2)$。与 $Z$ 作内积并取柱宽极限，利用两物理副本独立，得
$$
 \limsup_m\int |H|\,d\nu
 \le b^{-1}\mathop{\rm avg}_{x\in D_x}\langle z_x^2\bar M^2\rangle
 \le C\theta .
$$
这一计算与[排除全列平坦](noflat.md)的单平面版本相同。只用固定 $R$ 的物理 Fourier 矩先取柱长、再取柱宽的自由极限。由 $T$ 在 $Z=0$ 处为零及 Parseval，
$$
 b^{-2}\overline{J_{xy}-K(x-y)}
 =\lim_m \langle T,B\rangle_{L^2(\sigma)}
 =\lim_m\int tH\,d\nu \le C\theta^{1/3}.
$$
最后用 $\|H\|_{3/2}\le\|H\|_1^{1/3}\|H\|_2^{2/3}$。与 (6) 比较即得 (2)。

## 纯二点推论

固定 $C_2<\infty$。除 (1) 外，若
$$
 \sum_{i=j}^{j+L}2^{-(i-j)/2}w_i\le C_2 w_j,                         \tag{8}
$$
则有固定 $L_0,R_0,\eta>0$，只要 $L\ge L_0,R\ge R_0$ 就有
$$
 \boxed{\qquad S_{j+1}\le(1-\eta)S_j .\qquad}                        \tag{9}
$$
这里 $S_j$ 如[轴向磁谱](noflat.md)。反之若不存在这样的常数，则有 $j,L\to\infty$ 的反例列使 $S_{j+1}/S_j\to1$。由 $\sigma<1/2$、(1) 和 (8)，[平坦三点 (2)](projectionlimit.md)取 $n=j+L$ 后其归一量至多 $C b$。所以本页两个混合三点的上界 $C a b\theta$ 都可换为 $o(ab)$。同时[单步磁谱结论](exponent.md)给这条列的无质量高斯自由场极限，故 $d_{32R}\to0$。等权盒可用光滑窗逼近，因 (1) 给 $G(v)\le C a (R/(1+|v|_\infty))^{3-\rho}$ 于固定倍率的盒内，三维可积，复 Wick 上界给高阶矩一致有界。于是 (6) 右边有正常数下界而 (7) 第二式趋零，矛盾。

例如若 (1) 及 (8) 对所有充分大 $j$ 以一致参数成立且 $L$ 可任意大，迭代即有 $X_R\le C R^{2-\eta'}$，其中 $\eta'>0$。本页未证明这些条件在所有尺度上成立。即使只在一列尺度有 (1)，(2) 仍给出广义高斯情形必须通过的同窗相遇下界。它的分母为当前壳 $w_j$，将其换成全部内壳之和是尚未完成的一步。
