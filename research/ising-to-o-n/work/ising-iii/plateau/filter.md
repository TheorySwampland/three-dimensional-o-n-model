# 只需真实单壳平均独立性

本节给出 [raw](raw.md) 中 (11) 的另一充分条件，仍假设磁场具备 [fisher](fisher.md) 的有隙运动估计、开环带的空间 Markov 分隔和固定比例先验上界。除这些先验输入外，只需在一个固定形状环带，给定真实报告后，其两端的**平均条件总变差依赖趋零**。不要求端点一致赔率比或最坏起点的转移控制，不要求一个给定的收敛率。单壳估计本身尚未从 XY 证明。

## 一阶得分比二阶矩略强

先固定观测单位，取 $Y=\Phi+W$ 及 [raw](raw.md) 中的半密度速度。对单位球内紧支光滑速度 $u$，记 $\mathscr S^u$ 为包括真实外部的增广得分。下列加强只用于半密度速度，不要求非保积的其他信号增益也有此性质。

$$
\|\mathscr S^u\|_{7/3}\le C\|u\|_{C^m}.
\tag{1}
$$

这里 $m$ 为固定有限阶数。关键是半密度流对加噪后的完整数据本身是群作用。直接由正密度的高阶导数界不能在指定时间点推出 (1)。

**一元估计。** 固定 $a>0$，取 $p\ge0$ 于 $[-2a,2a]$，具有连续三阶导数。令 $M=\max_{0\le j\le3}\sup |p^{(j)}|$。在 $[-a,a]$ 上，非负性及二阶 Taylor 估计给 $|p'|^2\le C_a M p$。于是
$$
\int_{-a}^a\frac{|p'|^{7/3}}{p^{4/3}}\,dt
\le C_a M^{2/3}\int_{-a}^a |p'|p^{-2/3}\,dt
\le C'_a M .
\tag{2}
$$
零点处被积函数约定为零。最后一步将 $\{p'\ne0\}$ 分成开区间。在两个端点导数均零的长度 $\ell$ 区间，线性插值应用于 $p'$ 给 $\sup |p'|\le M\ell^2/8$，所以该段 $p$ 的增量绝对值至多 $M\ell^3/8$，$p^{1/3}$ 的总变差至多 $C M^{1/3}\ell$。至多两个碰端区间各直接付 $M^{1/3}$。求和即得。这里每段单调，端点趋近零时也可先在内部积分再取极限。

**返回观测。** 以 [fisher](fisher.md) 的固定根格分解归一化速度，只需对每一块证明。有限格、有限维报告和真实外部记录的联合密度记 $p_t$，由该文 (25) 把导数阶数增至四，得到
$$
\int\max_{0\le j\le3}\sup_{|t|\le 2a}|p_t^{(j)}|\,d\mu_{\rm ref}\le C_a .
$$
这是因为四阶有隙运动界仍由[同步运动](../../ward/motion.md)给出，余下簇求和只多固定次幂，用时间基本定理控制上确界。由 (2)，有限坐标的 $7/3$ 阶得分矩对 $t\in[-a,a]$ 的积分一致有界。

设 $U_t$ 为半密度流，扩充的完整数据为 $(Y,\Phi_{\rm out})$。完整数据在参数 $t$ 的律是零参数律的 $(U_t,\mathrm{id})$ 推前。因为 $u$ 远离真实外部，这也就是只动信号得到的统计实验。由群性质，时刻 $t$ 的得分等于零时刻的得分复合 $(U_{-t},\mathrm{id})$。这一点可先用有界光滑柱函数求导，再用 (F) 的 Riesz 代表。特别地所有 $t$ 的完整得分矩相同，允许为无穷大。有限坐标得分是完整得分的相应条件期望。取递增的格内坐标族穷尽完整报告，先在时间和数据的联合概率空间用条件期望收敛，再用 Fatou，得到完整得分的 $7/3$ 阶矩的时间积分有限。该矩与 $t$ 无关，故 (1) 成立。若首先给定了更大的真实外部，再投影到所需信息只会缩小范数。

## 单向核

固定中心为零，$B_r$ 为半径 $r$ 球。记
$$
X_r=\Phi|_{B_{2r}\setminus\overline B_r},\qquad
\mathcal G_r=\sigma(Y|_{B_r}),\qquad
\mathcal H_r=\sigma(Y,\Phi|_{B_r^c}).
$$
任取 $\mathcal G_r$ 及 $\mathcal H_r$ 的标准可测版本。球面无需作为独立观测，光滑测试可以均方切除任意薄的球面邻域。记 $Y_{r,s}$ 为 $r<|x|<s$ 上的报告。考虑只给定本环报告之后，把起始真实状态送到下一环真实状态的核
$$
K_{r,s}^{y}(x,dz)
=\mathbb P\{X_s\in dz\mid X_r=x,\ Y_{r,s}=y\}.
$$
由开环带 Markov 分隔，追加半径 $r$ 内的历史报告并不改变这个核。新增报告在起始环带本身的部分给定 $X_r$ 后只涉及独立噪声，亦无妨。

定义总变差距离为事件概率差的上确界，取值至多一。令
$$
\nu_{r,s}^{y}=\mathcal L(X_s\mid Y_{r,s}=y),\qquad
\tau_{r,s}(x,y)=\|K_{r,s}^{y}(x,\cdot)-\nu_{r,s}^{y}\|_{\rm TV}.
$$
总变差可由可数生成代数的事件取上确界。注意参考律 $\nu_{r,s}^{y}$ 不包含更早的历史。记
$$
\begin{aligned}
b(r)&=\mathbb E\,\tau_{r,8r}(X_r,Y_{r,8r})\\
&=\mathbb E\left\|
\mathcal L(X_r,X_{8r}\mid Y_{r,8r})
-\mathcal L(X_r\mid Y_{r,8r})\otimes\mathcal L(X_{8r}\mid Y_{r,8r})
\right\|_{\rm TV}.
\end{aligned}
$$

**单壳条件 (B)。** 当 $r\to\infty$ 时，$b(r)\to0$。

这里可用 Pinsker 不等式将 (B) 换成更强的 $I(X_r;X_{8r}\mid Y_{r,8r})\to0$。也可由 [screen](screen.md) 的 (S) 通过限制两侧记录得到 (B)。两个条件都要处理给定观测后的真实端点依赖。逐个固定磁窗的重构不保证 (B)。

## 任意历史下的单步估计

先给出一个不需要密度的概率不等式。取 $X\sim\mu$ 和转移 $K_X$ 生成 $Z$，设 $\nu$ 是 $Z$ 的边际。取**任意**参考律 $\nu_0$，令 $\tau(x)=\|K_x-\nu_0\|_{\rm TV}$。则
$$
\operatorname{Var}\big(\mathbb E[f(X)\mid Z]\big)
\le C\big(\mathbb E[\tau(X)f(X)^2]
       +\mathbb E[\tau(X)]\,\mathbb E[f(X)^2]\big).
\tag{3}
$$
确实，对任意 $\|g\|_{L^2(\nu)}\le1$，令 $\bar f=\int f\,d\mu$，则
$$
\begin{aligned}
|\operatorname{Cov}(f(X),g(Z))|^2
&=\left|\int (f(x)-\bar f)g(z)\,\mu(dx)(K_x-\nu)(dz)\right|^2\\
&\le\left(\int (f-\bar f)^2\,d\mu\,d|K_x-\nu|\right)
     \left(\int g^2\,d\mu\,d|K_x-\nu|\right)\\
&\le 4\int (f(x)-\bar f)^2\big(\tau(x)+\mathbb E\tau(X)\big)\,\mu(dx).
\end{aligned}
$$
最后一步用总变差的三角不等式及 $|K_x-\nu|\le K_x+\nu$。取上确界并展开平方即得 (3)。允许参考律与末端真实边际不同，正是追加历史后还能使用本环统计量的原因。

## 过滤二阶能量

用 $\mathcal H_r$ 与 $\mathcal G_r$ 的投影 $P_r^+$ 和 $P_r^-$。对 $U=\mathscr S^u$，$u$ 支于单位球，取 $r\ge10$，令
$$
T_r=(P_r^+-P_r^-)U,\qquad
Q_r=\mathbb E[T_r^2\mid\mathcal G_r].
$$
以下也适用于任意支在半径四以内、用真实磁场和独立噪声可读的局部平方可积 $U$。由于区域分隔，$T_r$ 只用 $Y|_{B_r}$ 和 $X_r$ 即可读，且在给定球内报告时均值为零。事实上额外给定的外部磁记录中，环带以外的部分在给定 $X_r$ 后不再影响 $U$ 和内报告。对于 $s>r$，
$$
T_s=(P_s^+-P_s^-)T_r.
$$
这只用 $\mathcal H_s\subset\mathcal H_r$ 和 $\mathcal G_r\subset\mathcal G_s\subset\mathcal H_s$。

从半径 $a$ 出发，在半径 $r=8a$ 处开始检测，终点 $s=8r=64a$。令 $\mathcal G=\mathcal G_s$。固定 $\mathcal G$ 后，$X_r$ 的起点律已包含了全部历史，末端 $X_s$ 仍按 $K_{r,s}^{Y_{r,s}}$ 产生。$T_a$ 与 $X_s$ 在给定 $\mathcal G,X_r$ 后条件独立。因而 $Q_s$ 就是固定 $\mathcal G$ 后，将
$$
f(X_r)=\mathbb E[T_a\mid\mathcal G,X_r]
$$
预测到 $X_s$ 的方差。用 (3) 且取参考律 $\nu_{r,s}^{Y_{r,s}}$，再用条件 Jensen，记 $\tau=\tau_{r,s}(X_r,Y_{r,s})$，得到
$$
Q_s\le C\left(
   \mathbb E[\tau T_a^2\mid\mathcal G]
   +\mathbb E[\tau\mid\mathcal G]\,\mathbb E[T_a^2\mid\mathcal G]
\right).
\tag{4}
$$
转移核只需在起始真实状态与本环报告的联合律下定义，增加历史不改变几乎处处的等式。

## 平方根的递推

取 (4) 的平方根后再条件于 $\mathcal G_a$，对第一项用 Jensen，对第二项用 Cauchy–Schwarz，得到
$$
\mathbb E[\sqrt{Q_s}\mid\mathcal G_a]
\le C\left(
\sqrt{\mathbb E[\tau T_a^2\mid\mathcal G_a]}+
\sqrt{\mathbb E[\tau\mid\mathcal G_a]\,Q_a}
\right).
$$
这里发挥作用的是 $a$ 到 $8a$ 之间没有拿来作检测的尺度段。整个 $T_a$ 支在 $B_{2a}$ 内，而 $\tau$ 支在 $B_{8a}$ 外。该间隔中的报告仍然全部使用，不用人为留观测空隙。对任意 $\mathcal G_a$ 事件 $A$，由先验分离，
$$
\mathbb E[\mathbf1_A\tau T_a^2]\le C_0 b(8a)\mathbb E[\mathbf1_A T_a^2].
$$
去掉 $T_a^2$ 也成立。因此
$$
\mathbb E[\sqrt{Q_{64a}}\mid\mathcal G_a]
 \le C'\sqrt{b(8a)}\,\sqrt{Q_a}.
\tag{5}
$$
没有把本环平均总变差当成更早或更晚报告任意再加权后的统一界。

给定任意 $M>0$，由 (B) 对足够大的 $a$ 有 $C'\sqrt{b(8a)}\le64^{-M}$。在半径 $a,64a,\ldots$ 上迭代 (5)，$\mathbb E\sqrt{Q_r}$ 即以任意指定幂衰减。处于相邻半径间的 $r$ 直接用 $Q_{r'}\le\mathbb E[T_r^2\mid\mathcal G_{r'}]$ 对 $r'\ge r$ 及 Jensen，故 $\mathbb E\sqrt{Q_{r'}}\le\mathbb E\sqrt{Q_r}$。

最后 $\|T_r\|_1\le\mathbb E\sqrt{Q_r}$。另一方面由 (1) 和条件投影，$\|T_r\|_{7/3}\le2\|\mathscr S^u\|_{7/3}$。插值得
$$
\|T_r\|_2\le C_M r^{-M}\|u\|_{C^m}\quad\text{对一切 }M>0.
\tag{6}
$$
这就给出 [raw](raw.md) 式 (11)。任意包含 $B_r$ 的实际报告域的裁剪差，都受 $\|T_r\|_2$ 控制。由于 (1) 只需半密度位置流，沿 [raw](raw.md) 的一转动三平移路线即可迫出非零磁对自旋二，无需引入非恒定噪声的紧化拼接。

## 边界

(B) 在目标模型中仍未证明。给定区域 Markov 和正距离的先验比例界后，(5) 直接把它转为任意幂的过滤估计。但相邻真磁记录和观测的耦合不能仅靠先验转移紧性消除，相关抽象反例见[高精度观测与后验屏蔽](../../ward/screen.md)。
