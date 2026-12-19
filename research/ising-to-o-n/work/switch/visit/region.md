# 分离区域的弱观测递推

本页给出一个条件性推广。[固定度树](broadcast.md)在每层用精确的线性特征值。对一般分离区域，若只能在每层把这个线性系数上界到常数倍，常数会随层数积累。下面把一次观测直接投影到远处的分隔集，允许非线性误差用较粗的转移界。文末列出应用于三维临界格点时尚需证明的估计。

## 假设与结论

设有一族深度 $L$ 的有根 $d$ 叉树。顶点 $v$ 的高度 $h(v)$ 是它到下方叶子的距离，$I_v$ 为下方的叶集。每个顶点有状态 $\Theta_v$，边缘分布为 $\pi_v$。状态可取一般标准 Borel 空间。给定某点的状态，其子状态元组由转移核抽取。给定子状态元组，各子树再独立地递归抽取。子状态元组在给定母状态时不必独立。要求 $\Theta_v$ 连同所有直接子状态的联合密度为 $G_v(\theta_v,(\xi_w)_{w\prec v})$，相对于 $\pi_v\otimes\bigotimes_{w\prec v}\pi_w$。这里 $w\prec v$ 仅指直接的子点。记 $\bar G_v(\xi)=\int G_v(\theta,\xi)d\pi_v(\theta)$，并假设

$$
\begin{aligned}
\operatorname*{ess\,sup}_{\xi:\bar G_v(\xi)>0}
\int \left(\frac{G_v(\theta,\xi)}{\bar G_v(\xi)}\right)^2d\pi_v(\theta)&\le C,\\
\max_{w\prec v}\operatorname*{ess\,sup}_{\xi_w}
\int \bar G_v(\xi)^2\prod_{j\ne w} d\pi_j(\xi_j)&\le C.
\end{aligned}\tag{1}
$$

第一项是给定全部子状态后母状态的条件密度平方积分，第二项是给定任一子状态后其余子状态的联合条件密度平方积分。所有参考测度始终用相应的边缘概率乘积。两项一起特别给出 $\|G_v\|_2\le C$。若有更强的联合密度一致正上下界，则 (1) 自动成立。
所有常数允许依赖 $d$，但不依赖区域大小与 $L$。

叶 $i$ 有中心化信号 $r_i=r_i(\Theta_i)$，$|r_i|\le1$，观测 $Y_i=\sqrt t\,r_i+Z_i$，$Z_i$ 独立标准高斯且与状态独立。记

$$
Q_v=d^{-h(v)/2}\sum_{i\in I_v}r_i,\qquad \chi_v=\operatorname{Var}Q_v.
$$

若 $a$ 是 $v$ 的祖先，定义 $T_{v,a}F=\mathbb E[F(\Theta_v)\mid\Theta_a]$，按边缘概率的 $L^2$ 范数取算子范数，作用域仅取均值为零的函数，$T_{a,a}=I$。若整个模型有保测对称、叶信号不变且所有转移协变，可只在不变的零均值子空间取范数。

假设有 $\lambda>1$、$0<\tau<\lambda^2$ 使得对任意 $a$、$h=h(a)$、$0\le j\le h$，

$$
\begin{aligned}
\chi_a&\le C\lambda^h,\\
\sum_{i\in I_a}\|\mathbb E[r_i\mid\Theta_a]\|_2^2&\le C\lambda^h,\end{aligned}\tag{2}
$$

$$
\begin{aligned}
\sum_{v:\,\text{在 }a\text{ 下第 }j\text{ 层}}\|T_{v,a}\|^2&\le C\tau^j.\end{aligned}\tag{3}
$$

**命题。** 在 (1)–(3) 下，有

$$
\operatorname{Var}(\mathbb E[Q_a\mid Y_{I_a}])\le C' t\lambda^{2h(a)}.\tag{4}
$$

若根上的 $\chi$ 还满足 $\chi\ge c'\lambda^L$，则根上即有所需的 $O(t\chi^2)$ 观测估计。

## 叶的线性项

记 $\nu_v$ 为观察 $Y_{I_v}$ 后 $\Theta_v$ 的后验密度，相对于 $\pi_v$。定义

$$
X_v^a=\mathbb E\|T_{v,a}(\nu_v-1)\|_2^2,\qquad X_v=X_v^v.
$$

算子仅对状态变量作用，输出仍是观测的函数。对叶 $i$ 及 $0\le t\le1$，

$$
X_i^a\le C t\|\mathbb E[r_i\mid\Theta_a]\|_2^2+C t^2\|T_{i,a}\|^2.\tag{5}
$$

事实上，给定状态时高斯似然为 $\ell(y)=\exp(\sqrt t\,r_i y-t r_i^2/2)$，边缘似然 $\bar\ell$ 至少为 $e^{-t/2}$。$X_i^a$ 是 $\|T_{i,a}(\ell-\bar\ell)\|_2^2/\bar\ell$ 对标准高斯 $y$ 的积分。按 $y$ 的 Hermite 正交展开，一次项为 $\sqrt t\,y\,T_{i,a}r_i$，高阶项的平方和至多 $\|T_{i,a}\|^2\sum_{j\ge2}t^j/j!$。此处算子始终作用于中心化的状态函数。

## 传播到同一祖先

对内部点 $v$，暂以各子点观测的边缘律乘积为参考概率，写 $\mathbb E_*$。令 $u_w=\nu_w-1$，则不同 $w$ 的随机函数独立，各自在每个状态处的均值几乎处处为零。记

$$
P(\theta_v)=\int G_v(\theta_v,(\xi_w))\prod_{w\prec v}(1+u_w(\xi_w))\prod_{w\prec v}d\pi_w(\xi_w),
\qquad W=\int P\,d\pi_v .
$$

真实联合观测律的密度为 $W$，$\nu_v=P/W$。观测来自高斯平移，故 $W>0$。$P/W$ 是给定子状态后母状态的条件密度的正混合，所以 (1) 给出逐观测的 $\|P/W\|_2\le\sqrt C$。按子集展开 $P-1=\sum_{S\ne\varnothing}P_S$，令 $W_S=\int P_S d\pi_v$。单点项 $P_{\{w\}}=T_{w,v}u_w$，因而对应 $W_{\{w\}}=0$。写

$$
B_S=T_{v,a}(P_S-W_S),\qquad Z=\Big\|\sum_{S\ne\varnothing} B_S\Big\|_2^2.
$$

对于非空 $S$，以 $b_w=\|u_w\|_2$ 记子误差，$\mathbb E_*b_w^2=X_w$。对内部子点 $b_w$ 一致有界。若 $w$ 是叶，则 $\mathbb E_* b_w^3\le C' X_w$，这里仍只需 $t\le1$。确实，令 $v_0=\operatorname{Var}r_w$，与观测本身作线性相关给 $X_w\ge t v_0/(1+t v_0)$，这是由 $\operatorname{Var}(\mathbb E[r_w\mid Y_w])\le v_0 X_w$ 得到的。若 $v_0=0$ 则 $X_w=b_w=0$。由似然关于 $r_w$ 的 Lipschitz 上界和 $\bar\ell\ge e^{-1/2}$，有 $b_w\le C\sqrt{t v_0}(1+|Y_w|)e^{|Y_w|}$，所以三阶矩至多 $C'(t v_0)^{3/2}$。再由 (1) 与 Cauchy–Schwarz 得

$$
|W_S|\le C\prod_{w\in S}b_w,\qquad
\|B_S\|_2\le 2C\|T_{v,a}\|\prod_{w\in S}b_w.
$$

不同子集的 $B_S$ 在参考概率上正交。对单点项，转移的复合给 $B_{\{w\}}=T_{w,a}u_w$。因此

$$
\mathbb E_* Z\le \sum_{w\prec v}X_w^a+
C'\|T_{v,a}\|^2\bigg(\sum_{w\prec v}X_w\bigg)^2.
$$

为处理归一化，使用 $1/W=1-(W-1)+(W-1)^2/W$。在 $\mathbb E_*[(W-1)Z]$ 的展开中，任何只出现一次的子指标都因独立和中心化消失。其余项至少有两个不同子指标各出现两次，且每个指标至多出现三次，因为 $W-1$ 从二元子集开始。因此绝对值至多是上式的误差项，常数可放大。最后由 $\|P/W\|_2\le\sqrt C$ 可得 $Z/W\le C'\|T_{v,a}\|^2 W$。$\mathbb E_*[(W-1)^2 W]\le C'(\sum_w X_w)^2$，因为把 $W=1+(W-1)$ 展开后，二次项用正交，三次项沿用上面的中心化计数。因此

$$
\boxed{X_v^a=\mathbb E_*[Z/W]\le
\sum_{w\prec v} X_w^a+C'\|T_{v,a}\|^2\bigg(\sum_{w\prec v}X_w\bigg)^2.}\tag{6}
$$

递推中一次项的系数恰为一。

## 二阶误差的求和

把 (6) 以同一个祖先 $a$ 展开至所有叶，再用 (5)。若 $t\lambda^h\le c_0$，归纳假设较小高度有 $X_w\le A t\lambda^{h(w)}$，则

$$
X_a\le C_1t\lambda^h+C_2t^2\tau^h+
 C_3 A^2 t^2\sum_{j=0}^{h-1}\tau^j\lambda^{2(h-j-1)}
\le C_1 t\lambda^h+C_4(1+A^2)t^2\lambda^{2h}.
$$

此处正好需要 $\tau<\lambda^2$。先固定充分大的 $A$，再选充分小的 $c_0$，得到 $X_a\le A t\lambda^h$ 对整个范围成立。

## 叶和的传递

设 $m_w=\mathbb E[Q_w\mid Y_{I_w}]$，$y_w=\|m_w\|_2$，令 $E_v=\max_{w\prec v}X_w$。沿用上述独立参考概率。定义子状态的有符号测度

$$
dD_w(\xi)=\mathbb E[(Q_w-m_w)\mathbf1_{\Theta_w\in d\xi}\mid Y_{I_w}].
$$

其总量为零，总变差至多 $2\mathbb E[|Q_w|\mid Y_{I_w}]$。用 $\bar G_v=\int G_v\,d\pi_v$，则

$$
m_v=d^{-1/2}\sum_{w\prec v}m_w+
\frac{1}{\sqrt d\,W}\sum_{w\prec v}\int\bar G_v\,dD_w\prod_{j\ne w}(1+u_j)d\pi_j .
$$

积分中每一项，其他指标的乘积可减一，因为 $\bar G_v$ 对其他状态平均后恒为一。为了避免假设 $W$ 有正下界，定义

$$
L_w(\xi_w)=\int\bar G_v(\xi)\prod_{j\ne w}(1+u_j(\xi_j))d\pi_j(\xi_j),\qquad
\Delta_w=\|L_w-1\|_\infty.
$$

由 (1) 第二项及展开，$\Delta_w\le C'\sum_{\varnothing\ne S\subset\{j\ne w\}}\prod_{j\in S} b_j$。因此 $\mathbb E_*\Delta_w^2\le C'E_v$，且它与 $w$ 子树观测独立。记 $R_w=\int L_w dD_w$，$B_w=\mathbb E[(Q_w-m_w)^2\mid Y_{I_w}]$。由于 $D_w$ 总量为零，若 $\Delta_w\le1/2$，则 $W\ge1/2$ 且 $R_w^2/W\le2 B_w\Delta_w^2$。若 $\Delta_w>1/2$，对权 $L_w$ 用 Cauchy–Schwarz，得 $R_w^2/W\le B_w(1+\Delta_w)\le 6 B_w\Delta_w^2$。所以余项在真实概率下的 $L^2$ 范数至多 $C'\sqrt{E_v\max_w\chi_w}$。首项中 $w\ne j$ 的交叉平均只保留 $W_{\{w,j\}}$，故

$$
|\mathbb E_*[W m_w m_j]|\le C y_w y_j\sqrt{X_w X_j}.
$$

由此 $y_v\le (1+CE_v)\max_w y_w+C\sqrt{E_v\max_w\chi_w}$。叶上 $y_i^2\le X_i$。当 $t\lambda^h\le c_0$，由 $E_v\le A t\lambda^{h(v)-1}$，沿高度递推中各乘数的总积一致有界，误差和至多 $C\sqrt t\lambda^h$。当 $t\lambda^h>c_0$，由 $y_a^2\le\chi_a$ 即可。证毕。

## 立方格的接口

可在嵌套的分离立方盒上把各层分隔面的自旋取作状态，在最小盒中只取被观测点。最近邻 Gibbs 性保证给定各小盒分隔面后内部独立，母盒分隔面与子盒分隔面的联合密度则须在积分掉之间的缓冲区以后考察。每个有限图的有限边界自旋联合密度相对于其边缘乘积有正上下界，**尺度一致**的 (1) 尚未证明。全体自旋同时取反保留 $r_i$，因而 (3) 只需考察取反不变的零均值扇区。

为说明参数范围，假设每层边长比为 $b$，叶数按 $d^h$ 增长，荷二两点函数在距离 $R$ 处量级为 $R^{-2\Delta_2}$。若有 (2) 且 $\lambda=d b^{-2\Delta_2}>1$，而相隔 $j$ 层的单个转移范数平方至多 $C b^{-\eta j}$，则 (3) 只需

$$
d b^{-\eta}<d^2 b^{-4\Delta_2},\qquad
\eta>4\Delta_2-\log_b d.
$$

该计算只说明充分条件。它没有预设临界指数存在，也没有把普通二点函数的衰减当成一般边界函数的算子范数界。若要完成[弱观测判据](../observation.md)，还需根上 $\chi$ 的下界和相应正窗投影。
