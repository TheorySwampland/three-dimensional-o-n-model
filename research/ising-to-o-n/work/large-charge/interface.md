# 一层净荷的相对熵与长柱的熵率

取三维临界最近邻 XY。沿用[同倾斜双流](dispersion.md)的正场和横向周期传递记号。暂取横截面有 $N$ 个格点的方环面，先送时间长度至无穷，再让横截面增大。把零场层核写成 $K=e^{U/2}D e^{U/2}$，$U$ 为[主文](proof.md)的层内能量，$D$ 为时间卷积，$Q_{\rm rot}$ 为整体旋转荷，$X=\sum_x\cos\theta_x$，$v$ 为时间化学势，$h>0$ 是齐次外场。这里在时间边中间取样，使用
$$
 R_v=e^{vQ_{\rm rot}/2}D^{1/2}e^{U/2},\qquad
 B_{v,h}= R_v e^{hX} R_v^*,\qquad
 B_{v,h} b_{v,h}=\lambda_{v,h} b_{v,h}.
$$
$b_{v,h}$ 是 Fourier 系数为正的单位首向量。因 $R_v^* R_v=e^{vQ_{\rm rot}}K$，$B_{v,h}$ 与 $e^{hX/2}e^{vQ_{\rm rot}}K e^{hX/2}$ 有相同非零谱。写
$$
 F_N(v,h)=N^{-1}\log(\lambda_{v,h}/\lambda_{0,0}),\qquad
 D_N(v,h)=F_N(v,h)-F_N(0,h).
$$
设 $\pi_v$ 为 $b_{v,h}$ 的 Fourier 系数模方给出的整数向量分布，$\nu_v$ 为总荷 $q=\sum_x n_x$ 在 $\pi_v$ 下的分布。$v=0$ 的比较态保留同一正场。$\mathrm{KL}(P\Vert Q)$ 表示概率律的相对熵。

## 结论

取[化学势纪录](characteristic.md)，
$$
 \mu\downarrow0,\qquad G=g(\mu),\qquad T=G/\mu^3\to\infty,\qquad
 g(a\mu)\le a^3G\quad(1\le a\le1/\mu).
$$
若原题上界失败，必存在这样的序列。取 $h M(h)=G$，$\rho(h)$ 为[正场刚度](../lee/stiffness.md)，$Q(h)^2=\rho(h)^3/G$。令 $H=1+\log_+(T/Q(h))$。存在绝对常数 $c,C>0$，对充分小的上述 $\mu$ 和一切充分大的横截面有
$$
 \boxed{\begin{aligned}
 \mathrm{KL}(\nu_v\Vert\nu_0)&\ge c\,\frac{NG}{\mu}\,H
                 &&\text{当 } H\ge C,\\
 \mathfrak d(v\Vert0)&\le C NG
                 &&\text{当 } \mu\le v\le 2\mu .
 \end{aligned}}                                                       \tag{1}
$$
第一行也取 $\mu\le v\le 2\mu$。$\mathfrak d$ 是下面定义的平稳 Fourier 层链的每步相对熵率。因此只观测一层的总荷已付出的相对熵，至少相当于 $cH/\mu$ 步的熵率。比较的是两种不同的读数，不由此单独推出混合时间下界。

若另有 $Q(h)\le C_0$，令 $L=\log T$，对 $[\mu,2\mu]$ 中至少一半长度的 $v$ 同时有
$$
 \boxed{\begin{aligned}
 \tfrac12 NG/\mu\le \mathbb E_{\nu_v} q&\le C NG/\mu ,\qquad
 \operatorname{Var}_{\nu_v} q\le C(NG/\mu)L^{-1/5},\\
 \mathrm{KL}(\nu_0\Vert\nu_v)&\ge c(NG/\mu)\log L,\\
 \langle b_{0,h},b_{v,h}\rangle&\le 2\exp[-c(NG/\mu)\log L].
 \end{aligned}}                                                       \tag{2}
$$
此时常数可依赖 $C_0$。这里所估计的是两种齐次正场首态的重叠，场施加的时间长度可以先趋于无穷。横向周期只供平移平均使用。两种横向边界的单位体积压强极限相同，由加闭合边后的层乘算子范数比较得到，见[同倾斜双流](dispersion.md)。

## 单层荷的生成多项式

先在有限自由时间柱中取任一时间割面的净流 $q$。逐点守恒说明它等于割面左侧源边的有符号净量，符号可整体反转。把各点正负源项写成 $a_i z_i+b_i\bar z_i$，初值 $a_i=b_i=h/2$。求 $\mathbb E s^q$ 时，可将左侧的 $a_i,b_i$ 分别乘 $s,s^{-1}$，普通边仍保留实正的 Fourier 权，包括时间偏移产生的 $e^{\pm v}$ 因子。

按[同号源的稳定逼近](taper.md)及[非对称有向边的版本](dispersion.md)，配分函数可在有限图上用非负系数多项式 $P(a,b)$ 逼近，满足
$$
 \prod_i y_i^{d_i} P(x,1/y)
   =\prod_i y_i^{d_i}P(-\mathrm i x,\mathrm i/y)
$$
为实稳定多项式。这里 $d_i$ 为对应负源变量的次数上界，等号用正负总次数相同。给左侧坐标取 $x_i=a_i s,\ y_i=s/b_i$，右侧坐标取 $x_i=a_i,\ y_i=1/b_i$。先把固定坐标从上半平面逼近，按 Hurwitz，所得关于 $s$ 的实系数多项式无上半平面根，故根全实且非正。扣去清分母的单项式，按 $s=1$ 归一化，得到一个整数平移加独立 Bernoulli 和的生成函数。整体反号也有同样形式。

单个 Bernoulli 变量 $Z$ 满足
$$
 \log\mathbb E e^{u(Z-\mathbb EZ)}
 \le (e^{|u|}-1-|u|)\operatorname{Var} Z .
$$
由 $|Z-\mathbb EZ|\le1$ 按指数级数及 $\log(1+x)\le x$ 即得。对独立和相加，再用有限图上一致指数矩去掉逼近，得到
$$
 \log\mathbb E_{\nu_v}e^{u(q-\bar q_v)}
      \le (e^{|u|}-1-|u|)\sigma_v^2,
 \qquad \bar q_v=\mathbb E_{\nu_v}q,\quad
        \sigma_v^2=\operatorname{Var}_{\nu_v}q.                          \tag{3}
$$
说明传到无限柱的步骤。给一条时间割加净量偏移 $u$ 就是在该层核的两个因子 $R_v^*,R_v$ 之间插入 $e^{uQ_{\rm rot}}$。两侧延伸至无穷的夹层向量归一化后趋于 $b_{v,h}$。为处理插入的无界算子，可把被切的层核以外的传递全用 $e^{hX/2}e^{vQ_{\rm rot}}K e^{hX/2}$ 写出。插入后的中央乘积含 $R_v^*e^{uQ_{\rm rot}}R_v=e^{(v+u)Q_{\rm rot}}K$，该算子及对 $u$ 的固定阶导数在紧区间有界，故指数矩和前两阶矩均收敛。

## 一层方差由端点一阶矩给出

取[同倾斜双流](dispersion.md)的 $a_t(v)$，即两份均带 $v,h$ 的差方向中，以一端所在层固定，另一端在相距 $t$ 层的有序源端计数除以 $2N$ 的期望。则
$$
  \sigma_v^2/N=\sum_{t\ge1} t a_t(v),\qquad
  \sum_{t\ge1} t^2a_t(v)=\partial_v^2 F_N(v,h),\qquad
  2\sum_{t\ge1} a_t(v)\le h\partial_h F_N(v,h).                          \tag{4}
$$
首式先在自由时间柱把左侧全部源边赋速度一，右侧为零。由守恒，测试恰是割面净流。按该页 (4) 的正核，对每个 $t>0$ 有 $t$ 个跨割层对。先固定截面、场和偏移，用该页 (6) 的谱隙截尾取极限。后两式由同一推导得到。

在 $v=0$，$h\partial_h F_N(0,h)\to G$，且 $\limsup_N\partial_v^2F_N(0,h)\le\rho(h)$。后一式也可由[整数流超二次界](../continuity/cumulant.md)给出的 $\partial_v^2F_N(0,h)\le 2 D_N(t,h)/t^2$ 先送 $N$ 至无穷再送 $t\to0$ 得到。故充分大截面上由 Cauchy 不等式
$$
 \sigma_0^2/N\le C\sqrt{G\rho(h)}
              = C(G/\mu) (Q(h)/T)^{1/3}.                              \tag{5}
$$
由 $D_N$ 关于 $v$ 的凸性、[联合压强比较](../continuity/pressure.md)和纪录条件，在充分大截面有 $D_N(\mu,h)\ge G/2$、$D_N(4\mu,h)\le C G$。因此对 $\mu\le v\le 2\mu$，
$$
 \bar q_v/N=\partial_v F_N(v,h)\in[G/(2\mu),C G/\mu].
$$
等号由自由时间柱对全部时间步的偏移同时求导得到。由 (3) 和相对熵变分式，在 $v=0$ 的比较态上用 $u q$，$u=H/6$，结合 $\bar q_0=0$ 与 (5)，即得 (1) 的首行。

## 熵率及倾斜态的反向代价

核 $B_{v,h}$ 的 Fourier 矩阵元严格正，且从 $v=0$ 到 $v$ 恰乘 $e^{v(q(n)+q(m))/2}$，因 $D$ 在该基中严格正且对角，$U,X$ 是实角的铁磁耦合及正场，$h>0$。写 $b_v=b_{v,h}$。平稳转移为
$$
 P_v(n,m)=\frac{B_{v,h}(n,m)b_v(m)}
                    {\lambda_{v,h}b_v(n)}.
$$
对 $b_v(n)^2$ 取单步转移相对熵的平均，首向量的对数比相消，得到
$$
 \mathfrak d(v\Vert0)=v\bar q_v-ND_N(v,h)\le C NG .
$$
积分可行。固定截面下，$b_v(n)$ 由首态方程和 $R_v$ 中时间卷积的平方根给出阶乘级上界，保留一次转至 $m=0$ 的项及各点正场的单点 Bessel 项，给出 $-\log b_v(n)\le C_{N,v,h}(1+\sum_x |n_x|\log(2+|n_x|))$。上、下界同样适用于 $v=0$。因此平稳路径 $k$ 步的相对熵恰是初始整层相对熵加 $k\mathfrak d$，初始项至少为 $\mathrm{KL}(\nu_v\Vert\nu_0)$。

最后设 $Q(h)\le C_0$。有
$$
 \int_\mu^{2\mu}\partial_v^2 F_N(v,h)\,dv\le C G/\mu ,
$$
故至少一半长度上 $\partial_v^2 F_N(v,h)\le C' G/\mu^2$。在这些 $v$ 上，取 $d=\lceil G^{-1/3}L^{1/5}\rceil$。由[同倾斜双流 (2)](dispersion.md)的尾质量及 (4)，
$$
 \frac{\sigma_v^2}N
   \le 2d\,C G+
      \Big(\sum_{t\ge2d}a_t(v)\Big)^{1/2}
      \Big(\sum_t t^2 a_t(v)\Big)^{1/2}
   \le C (G/\mu)L^{-1/5}.
$$
此处尾质量界用的是整个偏移区间上的结论。对 $\mathrm{KL}(\nu_0\Vert\nu_v)$ 用测试 $-u q$，$u=(\log L)/10$，结合 (3) 得到反向代价。取同一 $u$，(3) 的两种读数还给
$$
 \Pr_{\nu_0}(q\ge\bar q_v/2)+
 \Pr_{\nu_v}(q<\bar q_v/2)\le 2e^{-c(NG/\mu)\log L}.
$$
把首向量内积按上述两个荷区间拆开，各用一次 Cauchy 不等式即得 (2)。未有与熵率同阶并只损失 $O(1/\mu)$ 长度的界来控制初始相对熵，仍不能推出三次增压。
