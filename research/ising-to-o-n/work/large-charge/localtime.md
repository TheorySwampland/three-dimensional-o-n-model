# 立即吸收同时减少访问次数和每次删减

采用[首达前远端磁化](farfield.md)的临界三维最近邻 XY、全格自由态及正场量 $M,\chi,m,J,A,\xi,w,Q$。先固定正场，所有这些量取全格自由极限。设某个 $1/2<\alpha<1$ 满足
$$
 G(x)\le C_\alpha(1+|x|_\infty)^{-2+\alpha}.                            \tag{1}
$$
这是附加假设。下文的 $A=1+\chi m$，$w=1/(m\xi)$，$J=\lceil1/m\rceil$。记
$$
 p=2-1/\alpha,\qquad
 \rho_*=\frac{1+p+2p(1-\alpha)}{3},\qquad
 \nu=\frac{2\alpha-1}{\min(3,1+(1+\alpha)p+\rho_*)}.
$$

## 结论

在 (1) 下，取固定充分小的 $c_0>0$ 和 $s=\lfloor c_0 J\rfloor$，$W_s$ 为立方盒外全固定正向时的中心磁化，$\delta=\min(1,W_s/M)$。有
$$
 \boxed{\qquad
 w\le C_\alpha\big[1+\delta^{1+p} A^p + J^{(2\alpha-1)/3}\big].
 \qquad}                                                              \tag{2}
$$
若另有 $\limsup_{h\downarrow0} Q(h)<\infty$，则
$$
 \boxed{\begin{aligned}
 \mathcal T_R&\le C R^{\nu},\qquad
 g_{\beta_\chi}(\mu)\le C|\mu|^{3-\nu},\\
 E_q(R)&\ge c |q|\big(|q|/|B_R|\big)^{1/(2-\nu)}
       \qquad(1\le|q|\le |B_R|).
 \end{aligned}}                                                       \tag{3}
$$
刚度与扇区能量均用[题设](proof.md)的真实格点转移和自由侧壁，压强估计取充分小的非零 $|\mu|$。常数可依赖假设中的上界。相较于[单次远端因子 (2)](armgain.md)，近处多出 $\delta^p$，深处不付对数。例如 $\alpha=3/4$ 时，$p=2/3$、$\rho_*=2/3$，$\nu=3/17$，小于此前的 $6/31$。下面的深度带访问数估计 (5) 和有限贴片估计 (6) 均不需要 (1)。

## 薄层中的两次使用

采用[吸收过程 (2)–(3)](absorption.md)和[带外场的选层](farfield.md)。给定 $h$ 后取充分远的 $t$，再取足够大有限自由盒。从原点出发，第 $n$ 次到达的信息为 $\mathcal F_n$，位置 $z_n$，本步削弱前的参数为 $p^n$，$\ell_n=m_{p^n}(z_n)/M$。这里 $m_b(x)$ 为边强 $\beta_\chi b_i b_j$、场 $h b_i$ 时的磁化。终点为 $Z$，$\tau$ 是第 $t$ 层的首次到达时刻，$i=z_\tau$，$k_n=t-(z_n)_1$。将首达且 $i$ 落在预定内盒的事件稀释为 $E$，概率为 $H_t/2$，其中 $H_t=\chi^{-1}\sum_{x_1\ge t}K_h(x)$。只计实际到达的时刻。

令 $I_n$ 为 $n<\tau$、$1\le k_n\le2s$ 且
$\ell_n\le C_0\delta p^n_{z_n}$ 的指示。由[带外场鞅及条件访问 (5)–(6)](farfield.md)，在 $E$ 内除去至多八分之一的条件概率，前两条件即保证第三条件。在未经筛选的律上，只要 $I_n=1$，立即停下的条件概率至少为 $c/(\chi\delta)$。于是
$$
 \mathbb E\sum_{n<\tau}I_n\mathbf1_{\{k_n=k\}}
 \le C\chi\delta\,\Pr(Z_1=t-k)
 \le C\delta A\Pr(E)\qquad (1\le k\le2s).                              \tag{4}
$$
末步用[远层尾比 (5)](../lee/history.md)。另一方面在这些时刻的删减权还有 $\ell_n\le C_0\delta$。

对边长至多 $2d$ 的确定格点盒 $D'$，置 $N=\sum I_n\mathbf1_{\{z_n\in D'\}}$，$L=\sum I_n\ell_n\mathbf1_{\{z_n\in D'\}}$。沿用[条件访问幂矩](armgain.md)中严格递增时刻的求和，得到
$$
 \mathbb E L^l\le C_l\delta^l X_{2d}^{\,l-1}\mathbb E N,\qquad
 X_b=\sum_{|x|_\infty\le b}G(x),\qquad l=1,2,\ldots
$$
确实每次消去最末时刻，给定前一次的信息时，未来符合条件的访问次数均值至多 $C\delta X_{2d}/\ell_{\rm prev}$，正好消去前一个 $\ell$。重合时刻多出的权和最初剩下的权都至多 $C_0\delta$。最初的指示仍在，故最后是符合条件的次数。

对 $1\le d\le s$，把深度 $1$ 到 $d$ 按横向边长 $d$ 分盒，首达点 $i$ 的半径 $d$ 球至多遇到常数个盒。用各盒 $l$ 次幂的和控制最大值的 $l$ 次幂，(4) 给
$$
 \mathbb E\left[\sum_{n<\tau,\ |z_n-i|_\infty\le d}I_n\ell_n\mid E\right]
 \le C_l\delta X_{2d}^{1-1/l}(\delta A d)^{1/l}.
$$
令 $B=\max(1,\delta A)$，$b=\min(s,\lceil B^{1/\alpha}\rceil)$。在 (1) 下选 $l$ 使 $2\alpha-1-\alpha/l>0$。按二进壳与 $X_{2d}\le C d^{1+\alpha}$ 求和，半径 $b$ 内的 $\sum I_n\ell_n G(z_n-i)$ 条件均值至多
$C\delta B^{1/l} b^{2\alpha-1-\alpha/l}\le C\delta B^p$。
若 $b<s$，球外至半径 $s$ 的部分由 (4) 至多为
$C\delta^2 A\sum_{k\ge1}\max(k,b)^{-2+\alpha}\le C\delta B^p$。
所以距离 $s$ 内的代价为 $O(1+\delta^{1+p} A^p)$。

## 深度带的剩余步数

对 $U\ge J$ 的二进带 $U\le k_n<2U$，令 $L_U$ 为首达前在带内的次数。以下改进[深度带估计 (6)](../lee/history.md)，
$$
 \boxed{\quad \mathbb E[L_U\mid E]\le C\chi m U .\quad}                \tag{5}
$$
当 $2U\le t/2$ 时，按[终点层概率与立即停止](../lee/history.md)有
$\mathbb E L_U\le C\chi mU e^{4mU} H_t$。对任意整数 $a\ge1$，
$$
 \mathbb E(L_U-a)_+\le e^{-c a/\chi}\mathbb E L_U .
$$
事实上对每次带内到达，若此后还有至少 $a$ 次带内到达，则本次开始至少 $a$ 步没有停止，条件概率至多 $(1-c/\chi)^a$。对各次到达求和即得。故
$\mathbb E[L_U\mid E]\le a+2e^{-c a/\chi}\mathbb E L_U/H_t$，取 $a=\lceil C_1\chi mU\rceil$ 即可。当 $2U>t/2$ 时用全过程步数均值至多 $C\chi$，及 $H_t\ge e^{-2mt}\ge e^{-8mU}$，同取 $C_1$ 充分大。这一步不要求首达概率等于终点尾概率。

## 只读二阶矩长度以内的贴片

取 $d=\lceil 10\xi\rceil$，则
$$
 \boxed{\qquad
 \sum_{x_1=0,\ |x|_\infty\le 2d}K_h(x)\ \ge\ c\chi/\xi .
 \qquad}                                                              \tag{6}
$$
令 $D_0=[-d,d]^2\cap\mathbb Z^2$，$a(z)=|D_0\cap(D_0+z)|/|D_0|$。对第 $0$ 层和第 $j$ 层各自的 $\sum_{z\in D_0}\sin\theta_{j,z}$ 用 Cauchy–Schwarz 和平移不变性，得到 $\sum_z a(z)K_h(j,z)\le\sum_z a(z)K_h(0,z)$。对 $|j|\le d$ 求和。因 $\sum |x|_2^2 K_h(x)=6\chi\xi^2$，半径 $d$ 以内至少有一半质量，且 $a(z)\ge1/4$。利用 $\xi\to\infty$ 即得 (6)。

在第 $t$ 层以 $i$ 为心读取同一贴片。每次 $|z_n-i|_\infty>s$ 的删减，用[单点删减 (3)](deletion.md)和 $2K_{p^n}\le G$，若 $2d\le s/2$，损失至多
$$
 C\xi^2\max(J,k_n)^{-4+2\alpha}.
$$
若 $2d>s/2$，$w$ 已有常数上界。深度至 $J$ 用一般层访问数条件均值至多 $C A$，更深用 (5) 求和。故球外总损失条件均值至多
$$
 C \xi^2 \chi J^{-4+2\alpha}.
$$
在 $E$ 内以 Markov 不等式同时保留近处和远处估计的固定倍数界，并保留带外场鞅的好事件。再用[终点层鞅](length.md)选到一条记录，在首达前及首达时同时有
$\sum_{y_1=t} K_{p^n}(z_n,y)\le C A\ell_n$。
沿这条记录望远镜求和，近处每步损失至多 $C A\ell_n G(z_n-i)$，最终剩余至多 $C A$。对固定 $h,t$ 和内盒可先把外盒取到充分大，使 (6) 对所有可能的 $i$ 同时保留一半。于是
$$
 c\chi/\xi\le C A(1+\delta^{1+p}A^p)+C \xi^2\chi J^{-4+2\alpha}.
$$
由 $A\asymp\chi m$ 得 $w\le C(1+\delta^{1+p}A^p+J^{2\alpha-1}/w^2)$，从而有 (2)。临界性在这里用于全格自由态的衰减输入和[两个长度的预备比较](length.md)，包括 $m\to0$、$\chi m\ge c$ 和 $\xi\to\infty$。

## 代回原自由截面的荷能

以下附加 $Q$ 有界。记 $H=(hM)^{-1/3}$、$v=J/H$、$\zeta=\chi/H^{1+\alpha}$。在 $v$ 充分大且 $\mathcal T_{\lfloor s/5\rfloor}\le C_* v$ 时，[自然尺度与一臂估计 (4)–(5) 的证明](armgain.md)给
$$
 \zeta\le C,\quad v\le C w,\quad A\le C\zeta J^\alpha/v^{1+\alpha},\qquad
 \delta\le C\min\{v^{-1/3},\ \zeta^{-1/2}v^{-(2-\alpha)/3}\}.
$$
该处只用到了 $1/2<\alpha<1$，没有使用最后的幂次比较。对右端两幂分别取 $1-p$ 次及 $2p$ 次，相乘即得 $\delta^{1+p}\zeta^p\le C v^{-\rho_*}$。代入 (2) 得
$$
 v\le C\left(1+J^{2\alpha-1}v^{-(1+\alpha)p-\rho_*}
                   +J^{(2\alpha-1)/3}\right),\qquad v\le C'J^\nu .
$$
在充分大纪录 $T=\mathcal T_R$ 上取 $m(h)=c_*/R$，由[自由柱压强下界与正场屏蔽 (2)](length.md)有 $T\le C Q w\le C v$。取 $c_0$ 充分小使 $\lfloor s/5\rfloor\le R$，上述前提即成立。得 $T\le C R^\nu$，非纪录取其此前最大值。再取 $m(h)=2|\mu|$，若 $v>J^\nu$，已证刚度界再次保证前提，故总有 $v\le C J^\nu$。从 $g_{\beta_\chi}(\mu)\le C|\mu|^3 Qw$ 及 $E_q(R)\ge\mu q-|B_R|g_{\beta_\chi}(\mu)$ 得 (3)，其中取 $\mu$ 同号，绝对值为足够小常数乘 $(|q|/|B_R|)^{1/(2-\nu)}$。这里逐个固定整数荷的下界仍有尺寸损失。
