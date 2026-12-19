# 正场开路的单点删减和更强的质量下界

取 $\mathbb Z^3$ 最近邻铁磁 XY，$\beta=\beta_\chi$，齐次正场 $h$ 沿第一自旋分量。先取自由穷竭的全格极限，记
$$
 M=\langle\cos\theta_0\rangle_h,\qquad
 \chi=M/h,\qquad K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 m=\sup\{s\ge0:\sum_x e^{s|x_1|}K_h(x)<\infty\}.
$$
本页将[逐步插值](history.md)中的 $2/7$ 改进到 $1/3$。存在 $c>0$，对充分小的 $h>0$ 有
$$
 \boxed{\displaystyle
 \chi m\ge\frac{c}{M^{1/3}\sqrt{\log(2/M)}} .}                            \tag{1}
$$
相应地，[化学势屏蔽 (4)](../lee/screen.md)对题设自由横截面给出
$$
 \boxed{\quad g_{\beta_\chi}(\mu)\le h M/6
 \quad\text{只要}\quad |\mu|\le
      \frac{c h}{M^{4/3}\sqrt{\log(2/M)}} .\quad}                        \tag{2}
$$
两式的 $c$ 可不同，只依赖临界模型。主要改变是直接比较带场横向核，因而只在历史起始处付一次 $M^2$ 误差。这里不使用带场横向核随普通边耦合的单调性。

## 只计访问该点的路

在有限自由盒内，$0<h\le1$，记 $p\in[0,1]^\Lambda$ 下的边强度为 $\beta p_u p_v$，场强为 $h p_u$，写 $K_p$ 为此模型的横向核，$G_p$ 为同耦合的零场点积。若 $p'$ 只将 $p_z$ 降低，则
$$
 \boxed{\quad K_p(y,i)-K_{p'}(y,i)\le C K_p(y,z) G_p(z,i).\quad}          \tag{3}
$$
这对任意三点成立，$C$ 只依赖 $\beta$。

由[横向开路公式 (2)](../lee/screen.md)，$K_p(y,i)$ 是从 $y$ 到 $i$ 的全体游走的非负权和。写一条路为 $x_0,\ldots,x_l$，$n_v$ 是顶点序列中 $v$ 的出现次数。设 $J_{uv}=\beta p_u p_v$，$H_u=h p_u$。该路的权为
$$
 2^{-l-1}\prod_{j<l}J_{x_jx_{j+1}}
 \int\frac{Z(dJd,dH)}{Z(J,H)}
       \prod_v d\lambda_{n_v}(d_v^2),\qquad
 d\lambda_n(u)=\frac{(1-u)^{n-1}}{(n-1)!}\,du\quad(n\ge1),
$$
$\lambda_0$ 是在一处的点质量，$dJd$ 表示边乘两个端点参数。固定 $d$，该配分比随每个 $J_{uv},H_u$ 不增。这由写出对数导数、将纵场接至公共自旋并用 Ginibre 单调性得到。故未访问 $z$ 的路在 $p\to p'$ 时权不减，损失至多是原核中访问 $z$ 的总权。

为界后者，按[吸收过程的递推 (2)](absorption.md)展开到从 $y$ 首次抵达 $z$，在 $z$ 尚未取新标记时停住。详细说，对任意终点 $i$ 展开 $p_i K_p(y,i)$。在当前点 $x$，局部停止项为
$\mathbf1_{\{x=i\}}p_x\int_0^1 R(u)\,du/2$，其余项以
$\beta p_xp_w R(u)\,du/2$ 传到邻点 $w$，将 $p_x$ 乘 $\sqrt u$。
$R(u)$ 为单点改变后的配分比。展开使用的恰是上面的路权乘初始 $p_i$。事实上每次的配分比连乘约消，同一点先后抽出的参数乘积为 $d_v^2$，第 $j$ 次标记 $u_j$ 带因子 $u_j^{n_v-j}$。这些测度的乘积在映射 $\prod_j u_j$ 下的第 $k$ 阶矩为 $k!/(k+n_v)!$，正是 $\lambda_{n_v}$ 的矩。

设首达前累积的非负传递权为 $d\nu$，对应参数为 $\tilde p\le p$，且 $\tilde p_z=p_z$。在 $p_i>0$ 时，访问 $z$ 的总路权为
$$
 \int\frac{\tilde p_i}{p_i} K_{\tilde p}(z,i)\,d\nu
 \le \tfrac12 G_p(z,i)\int d\nu .
$$
这里用[横向核随场下降](../lee/response.md)和零场增边。另一方面展开 $p_z K_p(y,z)$ 到同一次首达后只保留立即停止，因 $R(u)\ge e^{-6\beta-1}$，有 $K_p(y,z)\ge e^{-6\beta-1}\int d\nu/2$。这先对参数全正成立，非负展开可按长度截断再取极限，零参数由有限图连续性处理。于是证得 (3)。

## 只从一段历史开始计费

取 $R$ 足够大，$D=\lceil C_0 R\log(2R)\rceil$，在[参照图下界 (3)](history.md)中已证存在 $\beta_*<\beta_\chi$ 使
$$
 Y_{R,D}=\sum_{y_1=0,\ |y|_\infty\le R}G_{\beta_*,Q_D}(0,y)\ge c\sqrt R,
 \qquad Q_D=[-D,D]^3 .
$$
设 $A=1+\chi m$。本页证明只要 $m(D+1)\le1$、$A\le R$，就有
$$
 \boxed{\quad Y_{R,D}\le C A^2\log(2R)+C R^2 M^2 .\quad}                 \tag{4}
$$
固定 $h,R$，置 $J=\lfloor1/m\rfloor\ge D+1$。从原点运行[正场吸收过程](absorption.md)，记终点为 $Z$，$\tau_l$ 是首次到达第 $l$ 层的时刻，未到达取无穷。取 $t>2J$ 足够远，再取足够大的自由盒，写 $H=\chi^{-1}\sum_{x_1\ge t}K_h(x)$。由[远层尾比论证 (6)](history.md)（在那里将向后观察距离改为 $J$，$mJ\le1$），
$$
 \Pr(E)\ge H/2,\quad
 \Pr(Z_1=t-k)\le C m H\ (0\le k\le J),\quad
 \mathbb E V_{t-k}\le C A H\ (0\le k\le J).                             \tag{5}
$$
$E$ 表示 $\tau_t<\infty$ 且首达点 $i$ 距盒壁大于 $D$，$V_l$ 为全过程在第 $l$ 层的访问次数。最后一式由每步立即吸收概率至少 $\delta=(1+6\beta_\chi\chi)^{-1}$ 得到。$m>0$ 由同一吸收界保证。

只在 $\sigma=\tau_{t-D-1}$ 到 $\tau_t$ 之前这一段记录变化。在 $E$ 上，$\sigma$ 时 $i+Q_D$ 仍完全未削弱。写 $S=\{y:y_1=t,\ |y-i|_\infty\le R\}$，以 $p^\alpha$ 表示时刻 $\alpha$ 进入一步但尚未决定是否停止的参数，用 $z_\alpha$ 记当前位置。由[横向比较 (4)](../lee/phase/stop.md)和零场增边，在 $E$ 上逐样本有
$$
 Y_{R,D}\le 2\sum_{y\in S} K_{p^\sigma}(y,i)+(2R+1)^2 M^2 .
$$
这次将正场核一直保留到 $\tau_t$。对 $\sigma\le\alpha<\tau_t$ 的每步写 $k=t-(z_\alpha)_1\ge1$。由 (3) 和[临界自由二点上界](../infrared/scale.md)，贴片读数的损失至多为
$$
 \frac Ck\sum_{y\in S}K_{p^\alpha}(z_\alpha,y)
 \le \min\left\{\frac{C\chi}{k}\Pr(Z_1=t\mid\mathcal F_\alpha),
                         \frac{C R^2}{k^2}\right\}.                     \tag{6}
$$
第一项用当前终点律，因整层 $t$ 还未削弱，可以放大到全层。第二项用 $K_{p^\alpha}\le G_{p^\alpha}/2$ 并增边至临界全格。$\mathcal F_\alpha$ 为到达本步时的历史。首达时剩下的贴片读数至多为 $\chi\Pr(Z_1=t\mid\mathcal F_{\tau_t})$。

## 远处返回的截断

对 $R^2<k\le J$ 用 (6) 第二项。由 (5)，即使去掉 $E$，总期望也至多为
$$
 C A H R^2\sum_{k>R^2} k^{-2}\le C A H.
$$
其余步用第一项，权重 $1/k$。其中 $1\le k\le\min(J,R^2)$ 部分的总权期望由 (5) 至多为 $C A H\log(2R)$。对 $k>J$ 则 $1/k\le m$。又
$$
 \Pr(\sigma<\infty)\le\mathbb E V_{t-D-1}\le C A H .
$$
在 $\sigma$ 后剩余访问总数的条件尾至多为 $(1-\delta)^{l-1}$（至少访问 $l$ 次，计入当前次）。取 $l=\lceil C_1\delta^{-1}\log(2+A)\rceil$，可把 $\sigma<\infty$ 且剩余次数超过 $l$ 的概率压到 $H/8$。其余样本上，$k>J$ 的总权至多 $ml\le C A\log(2R)$。这里使用 $A\le R$，无需 $\log(1/m)=O(\log R)$。

由 Markov 不等式，存在 $E'\subset E$，$\Pr(E')\ge H/4$，使从 $\sigma$ 到 $\tau_t$ 前采用 (6) 第一项的累计权重至多 $W=C_2 A\log(2R)$。可直接定义 $E'$ 为满足这条累计限制的 $E$ 样本，从而它在 $\tau_t$ 可判定。对所有样本，逐步将这类权重在累计将超出 $W$ 时起截为零，得可预测权 $w_\alpha$。是否在 $\sigma$ 以后、是否尚未抵达 $t$ 层、是否到达此步以及当前 $k$ 均为当前信息。于是
$$
 \mathbb E\sum_\alpha w_\alpha\Pr(Z_1=t\mid\mathcal F_\alpha)
 \le W\Pr(Z_1=t).
$$
这正是[逐步插值 (9)](history.md)的条件期望计算。对 $E'$ 上的初始读数、(6) 两类损失和末次读数求期望，得到
$$
 Y_{R,D}\Pr(E')\le C R^2 M^2\Pr(E')+
                 C A H+C\chi(1+W)\Pr(Z_1=t).
$$
代入 (5) 即证 (4)。

## 幂次选择

取小的固定 $b>0$，令 $R=\lfloor b M^{-4/3}\rfloor$。由临界磁化消失，$R$ 趋于无穷。若 $A>R$ 则已够。若 $m(D+1)>1$，由[正场磁化下界](../lee/transverse.md)给出的 $\chi\ge c M^{-2}$，有 $\chi m\ge c M^{-2/3}/\log(2/M)$，也已够。否则在 (4) 中 $C R^2M^2\le(c/2)\sqrt R$，只需预先选小 $b$。因此 $A^2\log(2R)\ge c\sqrt R$，证明 (1)。全部过程先固定正场，随后选层、取有限盒，从未对一个趋零的命中概率使用不一致的相对极限。

临界性用于参照图、无源红外界与 $M\to0$。所需的三次压强判据为 $\chi m\gtrsim(\chi M)^{2/3}$，仍强于 (1)。当前 (4) 让 $A$ 出现两次，一次来自每层的总访问数，另一次来自按终点分布测得的整层读数。它还没有给出这两者之间的进一步约束。
