# 从整条首达历史估计横向质量

三维最近邻 $XY$ 自由态，$\beta=\beta_\chi$。取沿 $X$ 的齐次实场 $h>0$，记磁化 $M$，横向核 $K_h(x)$，$\chi=M/h=\sum_x K_h(x)$，$m=m_T(h)$ 为横向轴质量。设
$$
 A=1+\chi m,\quad g(j)=G(j e_1),\quad
 S_R=1+\sum_{k=1}^{R}g(k),\quad
 Y_R=\sum_{\substack{x_1=0\\|x|_\infty\le R}}G(x),\quad
 X_R=\sum_{x\in Q_R}G(x)
$$
其中 $G$ 为全空间零场点积。以下加强[正场单点删减](../large-charge/deletion.md)。原论证在超出一段历史后另取有限自由参照盒，这里从初态开始，代价按离首达层的距离分组，因而可直接读出**全空间**的零场与正场平面和。

## 结论

对一切充分小的 $h$ 和任意正整数 $R$，
$$
 \boxed{\quad
 \sum_{\substack{x_1=0\\|x|_\infty\le R}} K_h(x)
    \le C A^2 S_R,\qquad
 Y_R\le C A^2 S_R+C R^2M^2 .
 \quad}                                                               \tag{1}
$$
两式无须 $mR$ 小。另有二阶矩长度 $\xi^2=(2\chi)^{-1}\sum_x x_1^2K_h(x)$ 的比较，
$$
 \boxed{\qquad
 \frac{\chi}{1+\xi}\le C\sum_{x_1=0}K_h(x)
 \le C' A^2 S_{\lceil1/m\rceil}.
 \qquad}                                                             \tag{2}
$$
这里及以下常数可依赖临界模型。

## 两个预备估计

记 $J=\lceil1/m\rceil$。由[吸收概率界](../large-charge/absorption.md)及[质量上界](series.md#化学势压强与横向质量)有 $m\to0,\ \chi\to\infty,\ \chi m\gtrsim1$。按[横向反射谱](screen.md#屏蔽判据)，归一化的第一坐标边缘是双边几何律的混合，参数至多 $e^{-m}$。故
$$
 \chi^{-1}\sum_{|x|_\infty\ge n} K_h(x)\le 6 e^{-mn},\qquad
 \chi\lesssim m^{-2},\qquad A\lesssim J .                                \tag{3}
$$
第二式取 $n=C_0 J$ 使尾质量不到一半，内盒用 $K_h\le G/2$ 及 $X_n\lesssim n^2$。

另有
$$
 S_{R^2}\le C S_R,\qquad
 \left(\sup_{k\ge J} k g(k)\right)\log(2J)\le C S_J.                     \tag{4}
$$
确实[滑动红外](../infrared/scale.md)给 $\sup_{k\ge J} k g(k)\lesssim X_J/J^2$，而
$$
 \frac{X_J}{J^2}\log(2J)\lesssim
 \sum_{\substack{r\le J\\r\ {\rm dyadic}}} X_r/r^2
 \lesssim S_J.
$$
最后一步交换两个和，每点的总权至多 $C/(1+|x|_\infty)^2$。第二式给第一式，只需对 $R<k\le R^2$ 用 $g(k)\le k^{-1}\sup_{l\ge R} l g(l)$。

## 首达和不同深度的访问总量

从原点运行[逐步吸收](../large-charge/absorption.md)。先在全空间记终点第一坐标的尾为
$$
 H(s)=\chi^{-1}\sum_{x_1\ge s}K_h(x).
$$
固定 $h,R$。正谱混合给 $H(s+1)/H(s)\uparrow e^{-m}$，且 $-s^{-1}\log H(s)\to m$。故可取任意大的整数 $t\ge 4J$，使 $H(t)\ge e^{-2mt}$ 且所有 $s\ge t/2$ 的尾比至少为 $e^{-2m}$。

真正走路在有限自由大盒内进行。取盒充分大，使上述从 $t/2$ 到 $t$ 的各层终点概率与全空间相差至多 $mH(t)/10$，且抵达第 $t$ 层时首达点 $i$ 落在固定大内盒 $Q_U$ 的事件 $E$ 满足 $\Pr(E)\ge H(t)/2$。这是因为终点达到或超过 $t$ 必先命中该层，步数几何尾允许先选 $U$ 再送外盒增长。终点为 $Z$，$V_s$ 为全过程在第 $s$ 层的访问次数，含停下的访问，$\tau_s$ 为第一次到达时刻。每次访问立即吸收概率至少 $\delta=(1+6\beta_\chi\chi)^{-1}$。因此对 $0\le k\le t/2$，
$$
 \Pr(Z_1=t-k)\le C m e^{2mk}H(t),\qquad
 \Pr(\tau_{t-k}<\infty)\le\mathbb E V_{t-k}
          \le C A e^{2mk}H(t).                                         \tag{5}
$$
最后一步先用无条件的逐步停止概率再求和。

记 $\mathcal F_\alpha$ 为进入一次访问尚未决定停下时的历史，位置 $z_\alpha$，$k_\alpha=t-(z_\alpha)_1$。对每个 $u\ge J$，令 $L_u$ 为首达前 $u\le k_\alpha<2u$ 的访问总数。这里不曾抵达时按到吸收为止读数。则
$$
 \boxed{\qquad
 \mathbb E[\mathbf1_E L_u]\le
 C H(t)\,\chi\,[mu+\log(2+A)] .
 \qquad}                                                              \tag{6}
$$
为方便只用整数 $u$。若 $2u\le t/2$，这些访问都在首次到达 $t-2u$ 层以后。该首达的概率至多 $C A e^{4mu}H(t)$。从这次首达起余下访问次数的条件尾至多 $(1-\delta)^{l-1}$。故
$$
 \Pr(E,L_u\ge l)
 \le \min\{\Pr(E),\,C A e^{4mu}H(t)(1-\delta)^{l-1}\}.
$$
这里要留意 $\Pr(E)$ 未必由 $C H(t)$ 控制。本页在 (6) 中可先把 $E$ **稀释到概率恰为 $H(t)/2$**：附加一个独立均匀随机数，只在命中时用它保留比例 $H(t)/(2\Pr(E))$ 的样本，此后 $E$ 表示保留事件。它仍在 $\tau_t$ 可判定，(5) 和余下步数的无条件尾界都不受影响。以这个事件求上述尾和，得到 (6)。若 $2u>t/2$，直接用全过程的几何尾以及 $1\le e^{2mt}H(t)\le e^{8mu}H(t)$，相同求和即可。这个步骤不把条件于将来必命中的演化当成原吸收过程。

## 整段删减

在 $E$ 上令 $D_i=\{y:y_1=t,\ |y-i|_\infty\le R\}$。初态的这片横向行和随着外盒增大，趋于 (1) 左边，因为固定 $t,U,R$ 时只需同时处理有限个首达位置。对每一步用[单点删减 (3)](../large-charge/deletion.md)，只改变本步出发点 $z_\alpha$ 的径向参数。由于 $t$ 层一直未被削弱，当前场中的损失至多为
$$
 C g(k_\alpha)\sum_{y\in D_i} K_{p^\alpha}(z_\alpha,y)
 \le C\min\left\{
    \chi g(k_\alpha)\Pr(Z_1=t\mid\mathcal F_\alpha),
    R^2/k_\alpha^2\right\}.                                             \tag{7}
$$
第一项用 $m_{p^\alpha}(z_\alpha)\le M$ 和整层的终点公式，第二项用 $K_{p^\alpha}\le G_{p^\alpha}/2$ 再增边回完整图。$g(k_\alpha)$ 来自当前点到首达点的零场上界。首达时的剩余行和也至多 $\chi\Pr(Z_1=t\mid\mathcal F_{\tau_t})$。右边均不含未来首达点的位置。

对 $k_\alpha>R^2$ 用第二项。在 $k_\alpha<J$ 的范围，(5) 给出的总期望损失至多 $C A H(t) R^2\sum_{k>R^2} k^{-2}\le C A H(t)$。在 $k_\alpha\ge J$ 的范围，从 $u=\max(J,R^2+1)$ 开始按二进块使用 (6)。所得上界为
$$
 C H(t) R^2\sum_{u} u^{-2}\chi\,[mu+\log(2+A)]
 \le C H(t) A[1+\log(2+A)]\le C' H(t) A^2.                               \tag{8}
$$
这里仅需 $u\ge J$ 且 $u\ge R^2$，求和不截断在有限时间层以内。

其余步采用第一项。记总权 $W_*=\sum_{\alpha<\tau_t,\ k_\alpha\le R^2}g(k_\alpha)$。则
$$
 \mathbb E[\mathbf1_E W_*]\le C H(t) A S_R.                              \tag{9}
$$
确实 $k_\alpha<J$ 用 (5) 逐层相加，得 $C H(t)A S_{R^2}$。若 $J\le R^2$，从 $u=J$ 开始按二进递增至 $R^2$，(6) 给这部分
$$
 C H(t) A \sum_u [u g(u)+J g(u)\log(2+A)] .
$$
第一项按 $g$ 递减至多为 $C S_{R^2}$，第二项用 $\sum_u J/u\le2$、(3)、(4)，至多为 $C S_J$。由 (4) 得 (9)。

取 $E'=E\cap\{W_*\le C_1 A S_R\}$，固定 $C_1$ 足够大使 $\Pr(E')\ge H(t)/4$。在**所有**样本上给 (7) 第一项所用的步赋可预测权 $w_\alpha$：从首步开始、仅在尚未到达 $t$ 层且 $1\le k_\alpha\le R^2$ 的步取 $g(k_\alpha)$，累计权将超过 $C_1 A S_R$ 时起停用。在 $E'$ 上没有截失。于是不带未来事件的期望满足
$$
 \mathbb E\sum_\alpha w_\alpha\Pr(Z_1=t\mid\mathcal F_\alpha)
 =\mathbb E\left[\mathbf1_{\{Z_1=t\}}\sum_\alpha w_\alpha\right]
 \le C_1 A S_R\Pr(Z_1=t).
$$
首达时的剩余项在 $E'$ 上积分至多为 $\chi\Pr(Z_1=t)$。将 (7) 望远镜相加，用 (5)、(8) 和此式，再放大外盒，得 (1) 第一项。第二项只需在全空间用 $G(x)\le2K_h(x)+M^2$。这一步没有把随路径改变的有限盒贴片先当成全空间横向核。

为得 (2)，按 (3) 取 $R=J^2$，贴片外总和至多 $6\chi e^{-mJ^2}=o(1)$，用 (1)、(4) 即可。下界由二阶矩知在时间层 $|x_1|\le C(1+\xi)$ 内至少保留一半行和，而平面和在零层最大。

## 推论

若所有充分大半径有 $X_R\gtrsim R^s$，其中 $1<s\le2$，则 $Y_R\gtrsim X_R/R$，取足够小的固定 $c_0>0$、$R=\lfloor c_0 M^{-2/(3-s)}\rfloor$ 代入 (1)，得
$$
 \boxed{\qquad
 \chi m\gtrsim
 M^{-(s-1)/(3-s)}
 \big/ \sqrt{S_{\lceil M^{-2/(3-s)}\rceil}} .
 \qquad}                                                              \tag{10}
$$
若 $\sum_{k\ge1} g(k)<\infty$，分母可完全去掉。特别地，[参照图平面下界](../large-charge/history.md#有限尺度的参照图)给临界 $Y_R\gtrsim\sqrt R$，故同一选择直接给
$$
 \chi m\gtrsim M^{-1/3}\big/\sqrt{S_{\lceil M^{-4/3}\rceil}} .              \tag{11}
$$
这里使用平面下界本身，不要求从中推出 $X_R\gtrsim R^{3/2}$。

有一个不需附加假设的严格增益，
$$
 \boxed{\displaystyle
 \lim_{h\downarrow0}
   (\chi m) M^{1/3}\sqrt{\log(2/M)}=\infty.}                             \tag{12}
$$
若 $X_R/R^2\to0$，则 $g(k)=o(k^{-1})$，从而 $S_R=o(\log R)$，用 (11)。否则由滑动红外界，$X_R\gtrsim R^2$ 对所有大半径成立，(10) 取 $s=2$ 给 $\chi m\gtrsim M^{-1}/\sqrt{\log(2/M)}$，同样得到 (12)。

如果另有[正场二阶矩体积上界](volume.md)，则 $\xi\lesssim(\chi/M^2)^{1/3}$ 且 $\xi\to\infty$，由 (2) 得
$$
 \chi m\gtrsim(\chi M)^{1/3}/\sqrt{S_{\lceil1/m\rceil}} .
$$
所求三次化学势压强仍由更强的 $\chi m\gtrsim(\chi M)^{2/3}$ 保证。后一比较没有在本页证明。
