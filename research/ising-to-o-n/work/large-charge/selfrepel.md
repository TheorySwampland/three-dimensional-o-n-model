# 首达点附近开路势的指数矩

三维最近邻 XY，取 $\beta=\beta_\chi$，全格用自由极限。零场点积记为 $G(x)$，$g(k)=G(k e_1)$，距离取最大模。设
$$
 D_b=1+\max_{1\le k\le2b} k^{3/2}g(k)\qquad (b\ge1).
$$
本页给出无条件的首达估计，保留这个实际的二点读数。在额外的衰减假设 $D_\infty=\sup_b D_b<\infty$ 下，它给出
$$
 \boxed{\qquad E_q(R)\ge
   \frac{c |q|}{R\log^{2/3}(2R)},\qquad
 \chi_T(h)m_T(h)\ge \frac{c}{M(h)^{2/3}\log(2/M(h))}.\qquad}          \tag{1}
$$
前式对题设自由侧壁、原时间步和任意整数荷，后式对全格齐次正场 $h$ 充分小。常数允许依赖 $D_\infty$。这分别把[桥上有序访问矩 (3)](visit.md)与[正场加权矩 (6)](../lee/moment.md)分母上的对数次幂 $4/3,2$ 降为 $2/3,1$。证明同时控制全部近距离的加权和，不逐壳选取最大值。并未将这个额外衰减作为临界模型的已知性质。

## 有序时刻之间的核

以下两种路径都在有限自由图中实际运行。$z_n$ 是到达第 $n$ 步时、尚未抽取新标记的位置，$p^n$ 是此前累积的点参数，$\mathcal F_n$ 是此刻信息。$\tau$ 是首次到达预定轴向层的时刻，未到达时视为无穷。只统计实际发生的访问。

* 在[零场桥 (4)–(5)](visit.md)中，取自由柱的远端 $u=(-N,o)$、$v=(N,o)$，首达层为零。采用原文的 $L=2e^{-mN}a_o a_*$、$\ell_n=p_v^n G_{p^n}(z_n,v)/L$。这里 $m=E_1(R)$，$a_y=\langle\psi_1,z_y\psi_0\rangle$ 是非负 Fourier 系数单位首向量之间的单荷矩阵元，$a_*=\max a_y$。写 $A=\sum_y a_y^2\ge c$。取 $N$ 和柱长足够大。
* 在[正场吸收过程](absorption.md)中，取充分小的 $h>0$，$M=\langle\cos\theta_0\rangle_h$，$K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h$，$\chi=M/h$，$m$ 为 $K_h$ 的轴向指数质量。写 $A=1+\chi m$，$J=\lceil1/m\rceil$。取[整段历史 (5)–(6)](../lee/history.md)的充分远首达层 $t$，$\ell_n=m_{p^n}(z_n)/M$，其中 $m_p$ 为耦合 $\beta p_xp_y$、实场 $hp_x$ 下的磁化。

两种情形都有 $0<\ell_n\le1$，在任意实际到达的 $n<\tau$，给定非负函数 $f$，
$$
 \mathbb E\left[\sum_{n<j<\tau}f(z_j)\mid\mathcal F_n\right]
 \le\frac C{\ell_n}\sum_y G(z_n-y) f(y).                              \tag{2}
$$
对桥，这就是上述有序访问矩只计一次将来访问的证明，保留每个落点。具体地，位置 $y$ 在零层之前，后缀总权至多 $C p_y^j L$，改在 $y$ 停止的局部权至少 $c p_y^j$。对全部前段求和，改换终点后的总权至多 $p_y^n G_{p^n}(z_n,y)$，再除以 $L\ell_n$。对正场，在 $y$ 每次访问的立即吸收概率至少 $(1+6\beta\chi)^{-1}$，而给定历史终点在 $y$ 的概率为 $h p_y^n K_{p^n}(z_n,y)/m_{p^n}(z_n)$，用 $2K_{p^n}(z_n,y)\le G(z_n-y)$ 即可。

## 随机中心和全部近壳

桥的事件 $E$ 为全事件。正场取首达点 $i=z_\tau$ 在预定内盒的事件，可稀释到概率 $H(t)/2$，其中 $H(t)=\chi^{-1}\sum_{x_1\ge t}K_h(x)$。令 $d_n$ 为首达层与 $z_n$ 的轴向距离。对桥取任意固定整数 $b\ge1$，对正场取 $1\le b\le J$。由[桥每层访问 (5)](passage.md)或[正场每层访问 (5)](../lee/history.md)，有限图取得足够大时有
$$
 \mathbb E\sum_{n<\tau}\mathbf1_{\{d_n\le b\}}\le C A b\Pr(E).
$$
桥上先定 $R,b$，该不等式因相应的上极限估计而成立。定义
$$
 W_b(i)=\sum_{n<\tau}\ell_n G(z_n-i)\mathbf1_{\{|z_n-i|\le b\}} .
$$
存在仅依赖临界模型的 $c,C>0$，使
$$
 \boxed{\quad
 \mathbb E[\exp(c W_b(i)/D_b^2)\mid E]\le 1+C A(1+b)^4,
 \qquad
 \mathbb E[W_b(i)\mid E]\le C D_b^2\log(2+A+b).
 \quad}                                                               \tag{3}
$$

证明先固定该层一点 $x$，写 $r_y=1+|y-x|$，$w(y)=r_y^{-3/4}$，$f_x(y)=G(y-x)\mathbf1_{\{|y-x|\le b\}}$。在 $|z-x|\le b$ 上有
$$
 \sum_y G(z-y) f_x(y)w(y)\le C D_b^2 w(z).                              \tag{4}
$$
由[坐标压缩](../infrared/scale.md)，左边至多
$C D_b^2\sum_y (1+|z-y|)^{-3/2} r_y^{-9/4}$。取 $r=1+|z-x|$，$r_y<r/2$ 部分至多 $C r^{-3/2}r^{3/4}$，$r/2\le r_y\le2r$ 部分至多 $C r^{-9/4}r^{3/2}$，其余按二倍壳求和至多 $C r^{-3/4}$。这里常数没有 $\log b$。

取 $s=c/D_b^2$，把 $e^{s W_b(x)}$ 展为各访问时刻 $1+(e^{s\ell_n f_x(z_n)}-1)$ 的乘积。括号中的增量至多 $2s\ell_n f_x(z_n)$。对恰取 $p\ge1$ 个严格递增时刻的项，在末时刻用 $1\le(1+b)^{3/4}w(z_{n_p})$。从末项起，舍去其 $\ell_{n_p}$，以 (2)、(4) 对未来时刻求和，所得 $1/\ell_{n_{p-1}}$ 恰被前一项抵消。重复至第一个时刻，该阶的期望至多
$$
 2s(1+b)^{3/4}(C s D_b^2)^{p-1}
 \mathbb E\sum_{n<\tau}f_x(z_n)w(z_n).
$$
所有项非负，可先截断时间。取 $c$ 小使公比不超过 $1/2$。对该层所有 $x$ 求和，固定一个 $z_n$ 时至多 $C(1+b)^2$ 个中心非零，且须 $d_n\le b$。因 $f_x w\le1$，于是
$$
 \sum_x\mathbb E(e^{s W_b(x)}-1)\le C(1+b)^{3/4+2} A b\Pr(E).
$$
在 $E$ 上随机中心对应的增量被该和的被积函数控制。除以 $\Pr(E)$、再用 Jensen 不等式得 (3)。

## 自由柱的无条件形式

设 $B=(8R+1)^2 a_*^2$。对任意整数 $b\ge1$，
$$
 \boxed{\quad
 \sqrt R\le C B\left[D_b^2\log(2+A+b)
   +A\sum_{k\ge1}\min\{g(\max\{b,k\}),e^{-m k/2}g(\lceil k/4\rceil)\}\right].
 \quad}                                                               \tag{5}
$$
在轴向距离 $k$、总距离大于 $b$ 时，未削弱的柱点积有两个界 $g(\max\{b,k\})$ 和 $C e^{-m k/2}g(\lceil k/4\rceil)$。后者如[零场桥的可和支配](passage.md)，用中间的荷一谱范数和两端各 $\lfloor k/4\rfloor$ 步的同点二点，$k<4$ 用常数，此时 $m$ 由单链比较一致有界。由该文 (4)–(5) 的每层访问和可和支配，先穷竭自由柱，再送 $N\to\infty$，得全部远项的期望上极限至多为 (5) 括号中第二项的常数倍。

最后在零层取 $f_y=(1+\operatorname{dist}_\infty(y,\partial B_R))^{-1/2}$。由[距离权下界](profile.md)和[自由盒折叠 (2)](slide.md)，每个 $i$ 的原柱加权行和至少为 $c$。固定 $R$ 后取充分大有限柱，上述有限多个下界可同时保留一半。由[改换终点鞅 (4)](visit.md)，概率至少 $7/8$ 的记录在全部 $n\le\tau$ 满足
$$
 \sum_y f_y G_{p^n}(z_n,y)\le C\ell_n a_*\sum_y f_y a_y\le C\ell_n B/\sqrt R .
$$
这里零层在首达前完全未动。用 Markov 不等式同时选总势至多其期望常数倍的记录。沿它对起点 $i$ 的行和逐步用[单点删减 (3)](deletion.md)望远镜，零场时 $2K=G$，得到
$$
 c\le C B R^{-1/2}
 \left(1+\sum_{n<\tau}\ell_n G_{\rm cyl}(z_n,i)\right).
$$
近项增边至全格后由 (3) 控制，远项如上，证得 (5)。

当 $D_\infty<\infty$，取 $b=\lceil A^2\rceil$，尾和乘 $A$ 至多 $C D_\infty A/\sqrt b$。又 $A\le B\le(8R+1)^2$，故 $\sqrt R\le C B\log(2R)$。当 $m\le1$ 时在轴向距离 $k=\lfloor1/m\rfloor$ 取真实传递算子的首投影，得 $a_*^2 e^{-mk}\le g(k)\le C m^{3/2}$，故 $B\le C R^2 m^{3/2}$。$m>1$ 时结论直接成立。由整数荷凸性 $E_q\ge |q|m$ 得 (1) 前式。

## 正场

仍假定 $D_\infty<\infty$。由[正场磁化下界](../lee/transverse.md)有 $\chi\ge c M^{-2}$。若 $J\le2 A^2$，则 $\chi\le A J\le2A^3$，结论已够。否则取 $b=\lceil A^2\rceil\le J$。首达前、球外且深度不超过 $J$ 的势，在 $E$ 上条件期望至多
$$
 C A\sum_{k\le J}\max\{b,k\}^{-3/2}\le C .
$$
深度大于 $J$ 时，由[整段历史 (6)](../lee/history.md)，在 $U=J,2J,4J,\ldots$ 的深度带上求和，所得至多
$$
 C\sum_U U^{-3/2}\chi [m U+\log(2+A)]
 \le C A J^{-1/2}\log(2+A)\le C\log(2+A).
$$
结合 (3) 得完整首达势的条件均值至多 $C\log(2+A)$。由[条件终点的最大不等式](repeated.md)，可同时选一条势至多此界固定倍数的记录，且每步直到首达都有
$$
 \sum_{y_1=t} K_{p^n}(z_n,y)
 = \chi\ell_n\Pr(Z_1=t\mid\mathcal F_n)\le C A\ell_n .
$$
对任意给定半径 $r$ 的零场平面和 $Y_r$，先在首达层取足够大的内盒，再穷竭有限图。沿该记录逐点删减并用 $G\le2K_h+M^2$，与[正场加权矩 (4)](../lee/moment.md)同样得到
$$
 Y_r\le C A\log(2+A)+C r^2 M^2 .
$$
临界性保证 $Y_r\ge c\sqrt r$ 及 $M\to0$。取 $r=\lfloor c_0 M^{-4/3}\rfloor$，$c_0$ 充分小，可吸收末项，故 $A\log(2+A)\ge c M^{-2/3}$，推出 (1) 后式。全过程先定场强与测试半径，后选远层及有限盒，最后才让场强下降。

(3)、(5) 不要求给定二点衰减指数。只用红外上界时 $D_b$ 允许增长到 $C\sqrt b$，不能由它们推出 (1)，即使采用 (1) 的额外假设也还缺少固定大荷的超线性增益。
