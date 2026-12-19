# 用中性反射偶态的二重计数控制每个扇区的余迹

取有限连通铁磁 XY 横截面，层内耦合沿时间重复，时间边有同一正强度。允许自由或周期侧壁。采用[中性谱](neutral.md)的真实格点传递 $P=K/\lambda_0$，荷 $q\in\mathbb Z$ 的首值是 $e^{-E_q}$。记
$$
 Z_q(n)=\operatorname{Tr}_q P^n,\qquad S(n)=\sum_q e^{-nE_q},
 \qquad \mathcal I\omega=-\omega .
$$
在中性扇区按角反射 $\mathcal I$ 分解，记两个子空间的迹为 $Z_+(n), Z_-(n)$。引入 $S(n)$ 时，每个电荷恰取一次首态，不计非首态或其它重数。$E_0=0$，$E_{-q}=E_q$。真空属于偶空间，$Z_0=Z_++Z_-$。以下只对正整数 $n\ge4$ 取迹。有限截面上 $P$ 是正半定迹类算子。其核每端的层内权各计一半，中间时间边的卷积 Fourier 特征值为各点正 Bessel 系数的乘积，故正性及迹类直接成立。同荷 Fourier 配置之间因横截面连通而有正矩阵元，故每个荷扇区首值单重、首向量可取 Fourier 系数正，详见[原格点谱](../lee/spectrum.md)。该文的整数荷凸性 $E_{q+1}+E_{q-1}\ge 2E_q$ 同样适用于连通周期截面，另见[周期热迹证明](../continuity/winding.md)。

## 结论

第一组不需要横向对称性。有
$$
 \boxed{\begin{aligned}
 Z_-(n)^2+Z_-(2n)&\le Z_+(n)^2-Z_+(2n),\\
 0\le Z_q(n)-e^{-nE_q}&\le 2\frac{\sqrt{Z_{2q}(n)Z_0(n)}}{Z_q(n)}\sqrt{Z_+(n)^2-Z_+(2n)}\qquad(q\in\mathbb Z).
 \end{aligned}}                                                       \tag{1}
$$
写 $\Delta_{0,+}$ 为中性反射偶空间内第一激发相对于真空的能量，$\Delta_{0,-}$ 为中性反射奇空间的最低能量，空集取 $+\infty$。写 $\Delta_q$ 为全部荷 $q$ 态中次大值相对首值的对数能隙。于是
$$
 \boxed{\qquad \Delta_{0,+}\le 2\Delta_{0,-},\qquad
 \Delta_{0,+}+E_{2q}\le 4E_q+2\Delta_q .\qquad}                             \tag{2}
$$
特别是在[严格中性隙](neutral.md)的截面上，$\Delta_{0,+}\ge\Delta_0>E_2$。在 $q=1$ 时，式 (2) 给
$$
 \Delta_1-\gamma_1\ge\tfrac12(\Delta_{0,+}-E_2)\ge\tfrac12(\Delta_0-E_2)>0,
 \qquad \gamma_1=E_2-2E_1.
$$
在临界自由方截面上，所引中性估计因而也给这个差 $(2R)^{-C}$ 的下界。对其它 $q$，由 $E_{2q}\ge 2 E_q$ 知 $E_q+\Delta_q\ge\Delta_{0,+}/2$。式 (2) 可与[各扇区严格隙](strict.md) $\Delta_q>\gamma_q$ 取优。

还可把计数限制到总动量为零。令有限交换群 $\Gamma$ 通过保持横向图及耦合的置换作用。以 $\xi\in\widehat\Gamma$ 记动量，取同时对角化后的正交本征基，第 $i$ 态的本征值记为 $s_i$。定义
$$
 r=\#\{\xi:2\xi=0\},\qquad
 B(n)=\sum_{\substack{i\ne j\ \text{均为中性反射偶态}\\
                         \xi_i+\xi_j=0}}(s_i s_j)^n .
$$
这里 $i,j$ 有序，允许其中一个是真空。则有只依赖 $r$ 的常数 $C_r$，使
$$
 \boxed{\begin{aligned}
 0\le Z_q(2n)-e^{-2nE_q}&\le C_r[\sqrt{B(n)}+B(n)]\qquad(q\in\mathbb Z),\\
 1\le\frac{\operatorname{Tr} P^{4n}}{S(4n)}
 &\le1+C_r[\sqrt{B(n)}+B(n)] .
 \end{aligned}}                                                       \tag{3}
$$
[同动量奇荷对](../ising-i/injection/pair.md)用所有正奇荷扇区的二重计数控制完整热迹。这里另行保留每个扇区的一个首态，余下计数只看中性反射偶空间。特别是 $B(n)\to0$ 时，相对于全部首态之和的误差趋零，不需要事先限制有效荷的个数。

## 两个共同重数读数

对 $g\in\Gamma$ 令 $U_g$ 为相应层置换。暂省略 $n$，记
$$
 T_q(g)=\operatorname{Tr}_q U_g P^n,\qquad
 T_\pm(g)=\operatorname{Tr}_{0,\pm} U_g P^n,\qquad
 R(g)=T_+(g)-T_-(g).
$$
上标 $[2]$ 表示同时换成长度 $2n$ 和置换 $2g$。整体角旋转与 $U_g$ 对易，$\mathcal I$ 把 $q$ 换为 $-q$，故 $R(g)=\operatorname{Tr}(\mathcal I U_g P^n)>0$，严格正来自角积分。所有 $T_q(g)$ 都是非负实数，因为在角 Fourier 基上 $P$ 矩阵元非负，$U_g$ 是置换。又
$$
 T_{-q}(g)=T_q(g),\qquad 0\le T_q(g)\le T_0(g).
$$
后一个比较来自带整体实角 $a$ 的置换闭合配分函数 $\sum_q e^{\mathrm i q a}T_q(g)$ 处处为正，任一 Fourier 系数不超过常数项。

固定 $g$，将两个同样置换闭合的 $n$ 周期柱叠合，写两份角为 $u+v,u-v$，按[反射双盖 (3)](../embedding/association/reflection.md)展开共同边重数 $m$。取正内积
$$
 (A,D)_g=\sum_m \mathfrak w_g(m) A(m)D(m),\qquad
 \mathfrak w_g(m)=\lambda_0^{-2n}\prod_e\frac{(2J_e)^{m_e}}{m_e!}
 \left(\int\prod_e \cos(\nabla_e u)^{m_e}\,du\right)^2 .
$$
边集包含置换后的接缝，角积分用乘积 Haar 概率，不再把重数权归一到概率。只看正权的 $m$。给定 $m$，每一角系均可用均匀平衡定向作和，亦可用实坐标配对并给每圈权二。定义两个实函数

* $w_{2q}(m)$ 是平衡定向在接缝上的净量为 $2q$ 的条件概率。
* $f(m)$ 是配对后每圈都偶次经过接缝的条件概率。

则
$$
 \boxed{\quad
 (w_{2q},w_{2p})_g=T_{q+p}(g)T_{q-p}(g),\quad
 (w_{2q},f)_g=T_q^{[2]}(g),\quad (f,f)_g=R(g)^2 .
 \quad}                                                               \tag{4}
$$
为证首式，两套方向同向的边分给第一份物理流，异向的分给第二份。两套净量是两份流的和与差，副本分色的二项数恢复各自的阶乘。次式把两个柱的接缝目标对调。和角 $u$ 不变，差角 $v$ 在接缝反射，故按圈取迹恰得 $f$。若同时给两物理柱接缝施加实角 $a$，只在 $u$ 上留下相位。对调后得到一条长 $2n$、置换 $2g$、整体角 $2a$ 的柱，取 $e^{2\mathrm i q a}$ 系数即得次式。这与[固定总荷的双盖](../ising-i/injection/pair.md)相同，此处保留完整的 $f$。末式在两物理柱接缝上都施加角反射，$u,v$ 同时反射，两个条件因子相乘。上述实角展开均绝对收敛。对每圈的偶次条件只依赖接缝穿越次数的奇偶，允许任意折返。

## 反射奇空间与非首项

把 $T_q=T_q(g)$ 等简写。由 (4) 和 Cauchy 不等式，
$$
 T_0^{[2]}\le T_0 R=T_+^2-T_-^2.
$$
因此
$$
 \begin{aligned}
 T_-^2+T_-^{[2]}&\le T_+^2-T_+^{[2]},\\
 D(g)^2:=\|w_0-f\|_g^2
 &=2(T_+^2+T_-^2-T_0^{[2]})
 \le 4(T_+^2-T_0^{[2]}),\\
 |T_q^2-T_q^{[2]}|
 &=|(w_{2q},w_0-f)_g|\le \sqrt{T_{2q}T_0}\,D(g)\le T_0 D(g).
 \end{aligned}                                                        \tag{5}
$$
令 $g=0$ 得 (1) 首式。因 $Z_q(2n)\le e^{-nE_q}Z_q(n)$，最后一式除以 $Z_q(n)>0$ 再用 $Z_-(2n)\ge0$ 即得 (1) 次式。固定截面及 $q$ 后让 $n\to\infty$，$Z_+(n)^2-Z_+(2n)$ 的首项来自真空与一个偶激发态，指数为 $\Delta_{0,+}$，由迹类性质可直接取 $n$ 次根。第一式的左边衰减率是 $2\Delta_{0,-}$，第二式左边是 $E_q+\Delta_q$，右边是 $\Delta_{0,+}/2+E_{2q}/2-E_q$，故得 (2)。若偶空间只有真空，则 (1) 使所有余迹和反射奇空间的迹都为零。

## 横向平均

记 $b_{q,\xi}$、$b_{\pm,\xi}$ 为上述各空间中动量 $\xi$ 的 $n$ 次迹，$b_q,b_\pm$ 是对应向量。平均均指 $g$ 的均匀平均。由特征标正交性，
$$
 \mathbb E_g T_+^2=\|b_+\|_2^2,\qquad
 \mathbb E_g T_+^{[2]}=\sum_{2\xi=0} b_{+,\xi}(2n)\ge0,\qquad
 B(n)=\mathbb E_g(T_+^2-T_+^{[2]}).
$$
同样的平均非负性适用于 $T_-^{[2]}$，这里没有假定其逐个 $g$ 非负。置 $B=B(n)$。由 (5) 和 $0\le T_q\le T_0$ 得
$$
 \|b_-\|_2^2\le B,\qquad \mathbb E_g D(g)^2\le4B,\qquad
 \|b_q\|_2\le\|b_0\|_2\le\sqrt r+2\sqrt B.
$$
最后用 $\|b_+\|_2^2\le B+\sqrt r\|b_+\|_2$，因每个 $2n$ 次迹至多相应 $n$ 次迹。故 $T_q^2-T_q^{[2]}$ 的每个 Fourier 系数绝对值都至多
$$
 C_* =2\sqrt B(\sqrt r+2\sqrt B).
$$
系数本身是总动量给定、同属 $q$、两个不同本征态的有序对质量。特别是总动量零的系数包含 $\sum_{2\xi\ne0} b_{q,\xi}^2$，因为角 Fourier 基上的实矩阵可取复共轭，动量反号而同荷。非自反动量的 $2n$ 次迹之和因而至多 $C_*$。

余下 $2\xi=0$ 至多有 $r$ 项。令 $a=e^{-nE_q}$。首态在横向置换下不变，因为在角 Fourier 基上其系数正且归一。把首态与该动量的每个非首态作对，得
$$
 a(b_{q,\xi}-a\mathbf1_{\xi=0})\le C_*/2.
$$
每个非首态 $n$ 次权至多 $a$，故其 $2n$ 次权之和也至多 $C_*/2$。求和得 (3) 第一行。再用
$$
 Z_q(4n)-e^{-4nE_q}\le e^{-2nE_q}[Z_q(2n)-e^{-2nE_q}],
 \qquad S(2n)\le 3 S(4n),
$$
即得第二行。后一不等式由整数荷凸性 $E_{2j}\ge2E_j$，并把正奇数 $2j+1$ 与正偶数 $2j$ 分组得到，正负号求和时 $j=0$ 的组需单独处理。更明确地，对递减数列 $d_j=e^{-2n E_j}$ 有
$\sum_{j\ge1}d_j\le d_1+2\sum_{j\ge1}d_{2j}$，因而 $S(2n)\le 1+2d_1+4\sum_{j\ge1}d_{2j}\le3 S(4n)$。

## 在临界热迹问题中

取三维临界最近邻模型，时间周期和横向周期均为 $4n=2^j$，横向群为两维平移，$r\le4$。以 $E_1^{\rm per}(4n)$ 表示该周期横截面的无限时间一荷能隙。由 (3)，题设自由侧壁的 $\sup_R\mathcal T_R<\infty$ 等价于在这一族横截面上同时有
$$
 \sup_n B(n)<\infty,\qquad \inf_n n E_1^{\rm per}(4n)>0 .             \tag{6}
$$
确实，第二项以电荷凸性控制 $S(4n)$，故两项由 (3) 给[二进立方热迹判据](../ising-ii/winding.md)。反向由同一判据的矩形版给 $\operatorname{Tr} P^n$ 一致有界，从而 $B(n)$ 有界。若 $n E_1^{\rm per}(4n)\to0$，则对任意固定 $k$，由[二倍荷比较](../continuity/winding.md)得 $n E_{2^k}\to0$，违背一致热迹界。只取 $n\ge4$，有限个小尺寸不影响条件。

上述谱比较不区分有序相。临界点尚需控制 (6) 中的两项，尤其单有中性偶态上界不自动控制柔软的整体旋转。周期截面只通过热迹的等价定理联系题设的自由柱，没有把周期与自由截面的能隙混用。
