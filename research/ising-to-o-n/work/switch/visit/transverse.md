# 弱观测下横向与纵向的交叉检验

本页在[旋转表示](../../embedding/association/rotation.md)中同时保留磁化平方与荷二场，不估计任一横向响应的二次矩。结论是一个必要条件。若磁化趋于高斯，而荷二场有非消失投影，则在**任意固定的归一化观测强度区间**，以两个交叉响应之一为权重抽取格点、时刻与观测记录后，对应的纵向响应除以横向响应在 $L^1$ 中趋于零。交换两个响应亦成立。该条件只在真正传递投影的样本上检验比值。

## 记号与范围

在零外场有限铁磁 XY 图上取 $z_i=X_i+\mathrm iY_i=e^{\mathrm i\theta_i}$，各点参考测度为 Haar 概率。实非负磁窗 $f$ 归一到 $\mathbb E X_f^2=1$，其中 $X_f=\sum_i f_i X_i$，$Y_f$ 同理。写

$$
F=X_f^2,\quad F'=Y_f^2,\quad D=3-\mathbb E X_f^4,
\quad A=(F-F')/2,\quad A_\perp=X_fY_f .
$$

令 $q_i=\cos 2\theta_i$，$s_i=\sin 2\theta_i$，在有限点集 $I$ 上取 $w_i\ge0$，归一到

$$
H=\sum_{i\in I}w_i q_i,\quad H_\perp=\sum_{i\in I}w_i s_i,\quad
\mathbb E H^2=1,\qquad L=\mathbb E AH>0.
$$

这里 $\mathbb E A^2=1-D/3$，$\mathbb E[F F']=1-D/3$，$\operatorname{Cov}(F,-F')=D/3$。若 $G_{ij}=\mathbb E z_i\bar z_j$，则

$$
\mathbb E H^2=\tfrac12\sum_{ij} w_i w_j\mathbb E z_i^2\bar z_j^2,
\qquad L=\tfrac14\sum_i w_i\mathbb E\left[(X_f+\mathrm iY_f)^2\bar z_i^2\right].
$$

取 $d_i>0$ 满足 $\sum_{i\in I} w_i^2/d_i=1$。给定 $t>0$，观测 $O_i=\sqrt{td_i}\,q_i+Z_i$，$Z_i$ 为独立标准实高斯，独立于原系统。用帽号表示给定 $O$ 的后验平均。对 $U=A,H$，定义

$$
b_i^U=\widehat{s_i U_\perp},\qquad
c_i^U=\widehat{q_i U}-\widehat{q_i}\,\widehat U .
$$

这里的横向是荷二平面中的横向。$b_i^U,c_i^U$ 都依赖于 $t,O$。四组数均非负。事实上，给定全体 $q$ 时两组分量符号独立，$\mathbb E[F\mid q]$ 与 $-\mathbb E[F'\mid q]$ 递增。逐点观测保留振幅的 FKG 格条件，故 $c_i^A,c_i^H\ge0$。若 $T_{ij}=\mathbb E[X_i X_j\mid q]$，$T'_{ij}=\mathbb E[Y_i Y_j\mid q]$，给定 $q$ 后的相应横向量是 $2(Tf)_i(T'f)_i$ 和 $4\sum_jw_jT_{ij}T'_{ij}$，均非负。最后一并取后验均值。

## 交叉响应

令 $V(t)=\mathbb E[\widehat A\widehat H]$，$v=\operatorname{Var}(\mathbb E[F\mid q_I])$。有

$$
\begin{aligned}
V(0)&=0,\qquad
V'(t)=\sum_{i\in I}d_i\mathbb E[c_i^A c_i^H],\\
V(t)&=t\sum_{i\in I}d_i\mathbb E[b_i^A c_i^H]
=t\sum_{i\in I}d_i\mathbb E[b_i^H c_i^A],\\
0&\le L-V(t)\le
\epsilon_t:=C\sqrt{\frac{D}{t}\left(1+\log_+\frac{v}{D}\right)} .
\end{aligned}\tag{1}
$$

$C$ 为绝对常数，$D=0$ 时右端约定为零。第一行是后验均值鞅的协变差。具体地，用有相同终点信息的过程 $dO_i(u)=\sqrt{d_i}q_i\,du+dB_i^0(u)$，后验均值鞅的创新系数为 $\sqrt{d_i}c_i^U$，见[创新过程](../observation.md)。第二行对 $\mathcal R=\frac12\sum_i\partial_{\theta_i}$ 分部积分，分别取 $A_\perp\widehat H$ 与 $H_\perp\widehat A$。因为 $\mathcal R U_\perp=U$，$\mathcal R q_i=-s_i$，且 $\partial_{O_i}\widehat U=\sqrt{td_i}c_i^U$，即得两式。

证明第三行时，令 $g(u)=\mathbb E\operatorname{Cov}(F,H\mid O(u))$。补反射 $q\mapsto-q$ 交换 $F,F'$ 的条件律，并改变 $H$ 的符号，故 $g(u)=L-V(u)\ge0$。第一行说明 $g$ 递减。用创新布朗运动 $B$ 表示 $\widehat F$，它关于驱动为递增函数。由振幅后验 FKG 与补反射，

$$
D/3\ge\operatorname{Cov}(\widehat F(B),-\widehat F(-B)),\qquad
\operatorname{Var}\widehat F\le v .
$$

在创新终点取标准化一次方向 $\sum_i w_i B_i(t)/\sqrt{td_i}$，协方差是 $t^{-1/2}\int_0^t g(u)\,du\ge \sqrt t g(t)$。应用[高斯一次投影估计](iterate.md#高斯一次投影只损失一个对数)并按 $v$ 缩放，若 $x=tg(t)^2>0$，则 $x\le v$ 且 $D\ge c x/(1+\log(v/x))$。按 $x\le D$ 与 $x>D$ 分开，得到 (1)。

## 必需的比值退化

任取 $0<a<b<\infty$ 使 $\epsilon_a<L$。在时刻 $a\le t\le b$、格点 $i\in I$ 与当时的观测记录上定义两种概率。第一种相对于 $dt$、计数测度和当时观测律的密度为 $d_i b_i^A c_i^H/N$，第二种为 $d_i b_i^H c_i^A/N$，分别记为 $\nu_A,\nu_H$。它们有相同的归一化分母

$$
N=\int_a^b V(t)\frac{dt}{t}\ge(L-\epsilon_a)\log(b/a)>0.
$$

**命题。** 对 $U=A,H$ 均有

$$
\boxed{\qquad
\mathbb E_{\nu_U}\frac{c_i^U}{b_i^U}
\le \frac{V(b)-V(a)}{N}
\le\frac{\epsilon_a}{(L-\epsilon_a)\log(b/a)} .
\qquad}\tag{2}
$$

比值在分母为零处取零，不改变该概率下的读数。证明只需约去分母并使用 $c_i^A c_i^H\ge0$ 和 (1) 的第一行。此处不以对角的方差导数代替交叉导数。后者的**总增量**受四阶亏损控制，所以不需寻找随图而变的时刻或让 $b/a$ 发散。

特别地，若沿图序列 $L$ 有正下界，$v\le2$，且 $D\to0$，则 (2) 对任一固定区间最终成立，两种比值在各自的概率下皆趋于零。等价的充分输入是存在固定的 $a,b,\delta,p>0$，只需对两种选择中的一种有

$$
\nu_U\{c_i^U\ge\delta b_i^U\}\ge p.
$$

即使 $\epsilon_a\ge L$ 而暂不能在 (2) 中除法，直接用 $V(a)\ge L-\epsilon_a$ 也给出同一必要下界

$$
C\sqrt{D(1+\log_+(v/D))}
\ \ge\ \sqrt a\,L\,\frac{p\delta\log(b/a)}{1+p\delta\log(b/a)} .
$$

若分母 $N$ 为零，则由 (1) 有 $\epsilon_a\ge L$，也满足这个下界。

## 空间分离时的纵向预算

在三维自由极限，若 $f$ 的支撑与 $I$ 位于某个合法反射面两侧，以 $*$ 记反射，则

$$
\int_0^\infty\sum_i d_i\mathbb E[(c_i^A)^2]dt
=\operatorname{Var}(\mathbb E[A\mid q_I])
\le v\le \operatorname{Cov}(F,F^*)\le 2(\mathbb E X_f X_{f^*})^2 .
\tag{3}
$$

最左等号由鞅等距及 $t\to\infty$ 观测恢复 $q_I$。第一个不等式由补反射的奇部正交投影得到。第二个不等式将 $F$ 与 $q_I$ 的任一单位方差函数作反射 Cauchy–Schwarz，后者的反射范数不超过普通范数。最后用同分量四点 Wick 上界，亦可由[双副本计数](../identity.md)的带标签四点上界对实分量求和。对任一 $i\in I$，同样有

$$
\mathbb E[(b_i^A)^2]\le
\|\mathbb E[A_\perp\mid (z_j)_{j\in I}]\|_2^2
\le \mathbb E[A_\perp A_\perp^*]
\le 2(\mathbb E X_f X_{f^*})^2 .
$$

这里第一步先给定 $I$ 上的全体自旋及观测噪声，再用 $|s_i|\le1$。最后一步可用旋转对称将中间量写成 $\mathbb E[(X_f+\mathrm iY_f)^2(X_{f^*}-\mathrm iY_{f^*})^2]/8$。

更一般地，若 $f$ 与 $I$ 在半径 $r,s$、中心距 $R\ge4(1+\max(r,s))$ 的两块，平移混合自由态的[最大相关上界](../../continuity/maximal.md)给出

$$
v\le C\frac{(1+r)(1+s)}{R^2}\operatorname{Var}F .
$$

在 (3) 的磁化平方预算中可取两界的较小者。若把 $F$ 换成块内其他平方可积、关于给定振幅的条件均值递增的读数，并以其补反射伴侣定义反相关，则 (1) 的末行仍可使用这个最大相关预算。旋转分部积分的两条横向式另需对应的原函数与正性。

所有涉及固定 $f,I$ 的有限体积观测公式可先在自由盒内证明，再传到自由极限。固定观测值时后验分母为正，分子分母均由有界连续自旋函数给出。紧时间区间上可用有限维高斯移位的可积上界换极限。无限时间的纵向等距直接在极限态对有限个被观测量使用。

## 尚缺的比较

(3) 约束纵向平方和与各个横向量的二次矩。它没有给出 (2) 的加权概率下同一位置的比值下界。逐个横向量的界再对 $i$ 求和会多出 $\sum d_i$，不能直接替代这种比较。即使得到比值下界，仍要让 $L$ 在目标尺度不消失，或另用[荷二投影较弱的回归](../junction.md)处理其余情形。本页没有证明三维临界四阶差有一致正下界。
