# 剥去一条普通磁腿后的荷一核

采用[双球壳测试](laplacecut.md)的三维最近邻零场铁磁 XY 模型和 $\beta=\beta_\chi$。记 $z_i=e^{i\theta_i}$，
$$
 G(i)=\langle z_i\bar z_0\rangle,\quad K(i)=\langle z_i^2\bar z_0^2\rangle,\quad
 k(r)=K(re_1),\quad a_R=|[-R,R]^3\cap\mathbb Z^3|^{-1}
 \sum_{i\in[-R,R]^3\cap\mathbb Z^3}G(i),\quad b_R^2=k(2R).
$$
先取全空间自由极限。假设[磁谱](projectionlimit.md)满足全列二进平坦 $S(2R)/S(R)\to1$，取[界面预测](interfaceprediction.md)中选出的无穷列半径。以下结论限于这一分支。

在任意子列中可再取子列使
$$
 \frac{G(\lfloor Ru\rfloor)}{a_R}\longrightarrow\Gamma(u)=\frac{C_0}{|u|_2},
 \qquad
 \frac{K(\lfloor Ru\rfloor)}{b_R^2}\longrightarrow F(u)
 \qquad (u\ne0),                                                     \tag{1}
$$
在穿孔空间局部一致，$C_0>0$，$F(2e_1)=1$。每一对这样的极限都满足
$$
 \boxed{\quad D(u)=\frac{F(u)}{\Gamma(u)}
 \ \text{在三维全空间局部可积、正定，且对坐标面反射正。}\quad}       \tag{2}
$$
特别地，$rF(re_1)$ 在 $(0,\infty)$ 完全单调。单独使用荷二反射正性直接得到的是 $F(re_1)$ 完全单调。这里对壳极限 $F$ 在原点的可积性没有要求。

核 $D$ 由真实格点上的一族荷一插入实现。这些插入与任何固定的普通磁场多项式在反射空间中渐近正交。同时，分别在两端保留一枚这种插入后，其余分离磁窗的矩趋于 $D$ 乘普通自由场的 Wick 矩。本文只涉及两枚这种插入，未证明剩余自由度本身高斯。

## 非零位移的紧性

按[界面预测 (2)](interfaceprediction.md)的选取，若 $R=2^j$，$w_i=2^{3i}k(2^i)$，则 $w_i\le 2^{|i-j|/4}w_j$，$b_R^2\asymp k(R)$。因此 $K$ 由轴向上界控制，在 (1) 的极限中有
$$
 0\le F(u)\le C
 \begin{cases}
 |u|_2^{-13/4},&0<|u|_2\le1,\\
 |u|_2^{-11/4},&|u|_2\ge1 .
 \end{cases}                                                        \tag{3}
$$
对 $G$ 用同文 $9/8$ 次幂近距界和轴向单调即可。

核 $H=K,G$ 的归一分别记为 $h_R=b_R^2,a_R$。固定 $0<c<1$，对 $|p|_\infty\ge cR,\ |p-p'|_\infty\le\eta R,\ 0<\eta<c/16$，有
$$
 |H(p)-H(p')|\le C_c h_R\sqrt\eta .
$$
确实，设 $p_1=|p|_\infty$，取第一坐标最靠近 $p_1/2$ 的整格面，在其右侧比较 $p,p'$ 对应的荷插入。各自与自身镜像的位移均为轴向，长度与 $p_1$ 相差至多 $2\eta R+1$，交叉镜像位移的一范数至多 $p_1+3\eta R+1$。由位置下界及轴向凸性，二者之差的反射平方范数至多 $C_c\eta h_R$，因为在 $[cR/2,\infty)$ 上轴向差商绝对值至多 $C_c h_R/R$。这里异点时 $\eta R\ge1$，同点时差为零。再与零点的镜像插入作反射 Cauchy–Schwarz 即得。故可在所有紧环带同时取连续极限。普通磁窗在临界平坦分支的高斯自由场极限将第一核唯一辨认为 $\Gamma$。这里的高温逼近、红外界、磁窗极限及三点消失均在临界模型中使用。

## 单个球壳

以下令 $\vartheta$ 是第一坐标零面反射。固定右半空间内 $p$，取实光滑 $f_p$ 在 $p$ 邻域恒一，紧支撑在完全位于右侧的小球内，令
$$
 j_p=-\Delta f_p/(4\pi C_0),\qquad
 M_R(h)=\frac{1}{R^3\sqrt{a_R}}\sum_i h(i/R)z_i,\qquad
 W_R(p)=b_R^{-1}\left(\sum_i\psi_{p,R}(i)z_i^2\right)\overline{M_R(j_p)} .
$$
这里 $\psi_p$ 是支撑在 $f_p=1$ 的内球内的任意光滑概率密度，$\psi_{p,R}(i)$ 是 $\psi_p(i/R)$ 归一成总和一的格点权，内球与 $j_p$ 的支撑分离。由构造 $\int j_p(u)\Gamma(u-v)\,du=f_p(v)$，插入 $W_R(p)$ 的整体旋转荷为一。对右侧任意 $p,q$ 及这样选取的球，
$$
 \lim_R\langle W_R(p)\,\overline{\vartheta W_R(q)}\rangle
 =\iint\psi_p(u)\psi_q(v)\,D(u-\vartheta v)\,du\,dv .                  \tag{4}
$$

事实上令 $i,l$ 分别取自右内球和反射后的左内球。用[分离双荷背景比较 (3)](projectionlimit.md)，(4) 左端取极限以前等于下式按 $\psi_{p,R}(i)\psi_{q,R}(\vartheta l)$ 的平均，
$$
 \frac{K(i-l)}{b_R^2}\frac{a_R}{G(i-l)}
 \left\langle\frac{z_i\bar z_l}{a_R}
   \overline{M_R(j_p)}\,M_R(\vartheta j_q)\right\rangle+o(1).         \tag{5}
$$
其中该文的壳归一与 $b_R$ 可比。两个普通端远离两枚内球点，且分居两侧，故余项可按磁窗权绝对值求和。

第一部分系数由 (1) 一致趋近 $D((i-l)/R)$。在两内球上用光滑张量积的有限和一致逼近这一连续系数。余下的期望有一致上界，由复 Wick 上界及支撑分离即得。每个张量积项可取普通磁窗极限。配对中 $j_p$ 对应的腿只能与右内球配对，值恰为一，左侧同理。因而得到 (4)。在 (5) 两边再放入有限个普通磁窗，只要它们支撑彼此分离且远离两个外球，同一证明给出右端乘以新增普通磁窗的自由场 Wick 矩。新增窗总荷不为零时两边都为零。

单独的 $W_R(p)$ 与左侧任意固定磁窗多项式的矩趋于零。事实上左侧磁窗彼此可以重叠，展开有符号测试后用绝对值支配。凡总荷相抵的项，先用[开迹交换](isolation.md)与真空抽取双荷的两个普通伙伴。二者都距内球正的宏观距离，故[平坦三点估计 (2)](projectionlimit.md)给归一前 $o(a_R b_R)$。再按普通 Wick 上界求和其余腿的配对，普通窗的绝对值二点矩一致有界。合并各归一因子即得零极限。

(4) 左端给出的矩阵对任意有限点组都半正定。取完 $R$ 极限再让所有内球缩到点，得到 $D(p-\vartheta q)$ 的反射正性，因 $D$ 离开原点连续。立方对称给所有坐标面版本。

## 空间正定性和轴向限制

由 (3)，$D(u)$ 在零附近被 $C|u|_2^{-9/4}$ 控制，在无穷远处被 $C|u|_2^{-7/4}$ 控制。故它是局部可积的缓增核。以下核对其普通正定性，避免对 $F$ 在原点作延拓。对紧支撑光滑横向测试 $h$，令
$$
 c_h(t)=\iint \overline{h(u)}h(v)D(t,u-v)\,du\,dv,\qquad t>0.
$$
它连续，趋于无穷远时衰减，且在 $0<t\le1$ 时至多 $C_h t^{-1/4}$。由反射正性，$c_h(t+s)$ 半正定。固定 $\epsilon>0$ 和步长 $a>0$，序列 $m_n=c_h(\epsilon+na)$ 的两个 Hankel 矩阵 $(m_{i+j})$ 和 $(m_{i+j+1})$ 均半正定。由 Stieltjes 矩定理它是非负轴上正测度的矩。有界性将支撑限制在 $[0,1]$。对每个 $a$ 将该矩测度以 $x\mapsto -a^{-1}\log x$ 推到 $[0,\infty]$，总质量均为 $c_h(\epsilon)$。取 $a\downarrow0$ 的弱收敛子列。对固定 $t>0$ 让整数 $n$ 满足 $na\to t$，则 $e^{-na\lambda}$ 一致趋于 $e^{-t\lambda}$，故 $c_h(\epsilon+t)$ 为极限测度的 Laplace 变换。令 $t\downarrow0$ 可知无穷远处无质量。最后将该测度乘 $e^{\epsilon\lambda}$，由 Laplace 变换唯一性，各个 $\epsilon$ 的结果一致，给出 $c_h$ 在正半轴的 Laplace 表示。相同论证对 $D(te_1)$ 直接成立，即得 $tF(te_1)$ 的完全单调性。

对一组有限个横向测试 $h_i$，将这些 Laplace 测度极化，得到矩阵值测度 $\mu$。由 Laplace 变换唯一性，对任意系数组合所得的二次型测度正是相应 $c_h$ 的非负测度，故 $\mu$ 半正定。在任意时间差 $t\ne0$ 上，横向配对矩阵是
$$
 \int_{[0,\infty)} e^{-\lambda|t|}\,d\mu(\lambda).
$$
先将谱截在有限区间，$e^{-\lambda|t|}$ 正定，所以对形如 $\sum_i f_i(t) h_i(u)$ 的光滑紧支撑测试，时空二次型非负。去掉截断时，各非对角元由相应两个对角元的算术平均支配，后者在有限时间区间可积。因此极限仍非负。由张量积稠密性得全部测试的普通正定性，证明 (2)。

由此可在二点及两枚荷一插入的混合矩层面剥去一条普通磁腿。这个限制单独仍容许 $F(u)$ 正比于 $|u|_2^{-3}$，尚未排除临界荷二和的慢增长。
