# 两条独立普通开迹的共同响应损失

沿用[停时标记](stop.md)和[极小权](bubble.md#先选权)的有限连通零场 XY 图。取两个完全独立的普通 $f\to f$ 开迹 $\sigma,\sigma'$，含连续时间，分别由 $R/V$ 取样，终态半径为 $r,r'$，访问集合为 $W,W'$。给定非空标记区 $D$。设
$$
 \ell=\max_{x\in D}
 \frac{\langle z_f^2\bar z_x^2\rangle}{2 m_x^2}\le\frac12,\qquad
 \ell<\theta<1,\qquad
 A_r=\{x:m_x(r)\le\theta m_x\}.
$$
$A_{r'}$ 同理。这里首次降到 $\theta m_x$ 的标记一访下界可用 $(1-\ell/\theta)m_x^2$，由[停时改换终点](stop.md#连续时间与改换终点)即得，其余停时式仍适用。

## 独立相遇

对任意支撑在 $D$ 的非零非负权 $w$，有
$$
 \boxed{\quad
 V^2\Pr(D\cap A_r\cap A_{r'}\ne\varnothing)
 \ \ge\ \frac{\theta^2}{64}
 \left(1-\frac{\ell}{\theta}\right)^4
 \frac{\left(\sum_x w_xm_x^4\right)^2}
      {\sum_{x,z} w_x w_z m_x^2m_z^2G_{xz}^2}.
 \quad}                                                             \tag{1}
$$
左端要求同一个点在两张剩余图上均损失固定比例的响应。未要求两条开迹自身交于该点。

仍取 $\sum w_x m_x^4=1$ 的极小权，记其能量为 $E$、正支撑为 $D_0\subseteq D$，记 $\mu_z=w_zm_z^2$。对任意 $v_z\ge0$ 及 $x\in D_0$，由[较早停时的行和论证](bubble.md#在较早停时用势的极大值原理)，有
$$
 \sum_z \mu_z v_z B_{xz}
 \le\frac{4m_x}{\theta}\max_{u\in D_0}
           \frac{\sum_z \mu_z v_z G_{uz}}{m_u}
 \le\frac{4m_x}{\theta}\sqrt E\left(\sum_z\mu_z v_z^2\right)^{1/2}.
$$
具体地，在 $\tau_x$ 取 $b_z=\mathbf1_{\{z\in D_0,\,\tau_z\ge\tau_x\}}p_z \mu_z v_z$，其支撑上 $m_z(p)\ge\theta m_z$。用极大值原理把 $G^p b$ 与 $G^p(p f)$ 的比值从支撑推广到移动点，即得第一式。第二式使用 $\sum_z\mu_z G_{uz}^2=E m_u^2$。

取 $v_z=B_{xz}$，便得 $\sum_z\mu_z B_{xz}^2\le16 m_x^2 E/\theta^2$。因此由[换终点式 (4)](stop.md#二访只须在较早的停时估计)，
$$
 \sum_{x,z}w_x w_zR[X_xX_z]^2
 \le4\sum_{x,z}\mu_x\mu_z B_{xz}^2\le 64 E/\theta^2 .
$$
令 $T=\sum w_x X_x X'_x$。两次独立试验在未归一化的 $R\otimes R$ 下，$T$ 的一阶矩至少为 $(1-\ell/\theta)^2$，二阶矩即上式左边。用 Cauchy–Schwarz，且 $T>0$ 时必有共同损失点，得到 (1)。

## 从共同损失点抽出一条桥

假设 $\ell<1/2$，选 $\ell<\theta<1/2$。例如 $D$ 避开 $f$ 的支撑，$D$ 上各点的度数有上界、正邻边的耦合有统一正下界和有限上界，则由[同一正窗的严格钉扎损失](../../ising-i/pin.md)可将 $\theta$ 与两个端点都隔开固定正量。

给定两条开迹，只要 $x\in D\cap A_r\cap A_{r'}$，就有
$$
 \boxed{\quad \mathbb P_{fx}(\gamma\cap W\ne\varnothing,\
                              \gamma\cap W'\ne\varnothing)\ge 1-2\theta .
 \quad}                                                             \tag{2}
$$
这里 $\gamma$ 是另抽的一条普通开迹，从 $f$ 至 $x$，走在原图上。可用预定次序选第一个合格的 $x$。

事实上，对任一给定的 $W$ 和在其外恒为一的 $r$，
$$
 R_{fx}(\gamma\cap W=\varnothing)\le m_x(r).
$$
若 $x\in W$ 显然成立。否则对每条避开 $W$ 的普通带时间路径，记它的剩余半径为 $s$。其每步耦合及两个端点权在改图中不变，而真空配分比由[不同坐标的格条件](../../large-charge/twotrail.md#真空比的乘性下界)满足
$$
     Z(J^{rs})/Z(J^r)\ge Z(J^s)/Z(J),
$$
因为 $r\vee s=\mathbf1$，$r\wedge s=rs$。故由时间密度，原图上避开质量至多为改图上相应质量，再放开避开条件即得。对 $W,W'$ 用并集界推出 (2)。

(1) 和 (2) 都不需要另一条混合双迹。它们未给出两条普通首迹本身相交的概率，也未把存在这样的桥的概率上界交给四阶亏损。

## 三维中任意小的固定阈值

对三维最近邻零场自由 XY，固定 $\beta_\chi\le\beta\le\beta_m$，取 $f=\mathbf1_{Q_R}$ 和 $D=Q_{\lfloor R/2\rfloor}$，先取自由盒热力学极限。即使两个窗重叠，仍有
$$
 \lim_{R\to\infty}\lim_{\Lambda\uparrow\mathbb Z^3}\ell_{\Lambda,R}=0 .
$$
事实上按[零融合 (1)](../../xy-threshold/zero.md)，在 $\langle z_f^2\bar z_x^2\rangle$ 中两个外端均距 $x$ 至少 $s$ 的部分至多是 $\epsilon_s m_x^2$，$\epsilon_s\to0$。其余部分按单点次乘性至多为 $2X_s m_x$。固定 $s$ 后内窗 $m_x\ge X_{\lfloor R/2\rfloor}\to\infty$，再送 $s\to\infty$。

因此任意固定 $0<\theta<1/2$、任意固定正整数 $k$，在所有充分大的 $R$、再充分大的自由盒上，以下事件的概率至少为
$$
 c\,\theta^2(1-2\theta)^k\,\frac{X_R^2}{R^3B_R}.
$$
先抽两条独立普通首迹。若有共同损失点，按预定次序取其中一个 $x\in D$，再从原图独立抽 $k$ 条普通 $f\to x$ 桥。要求有这样的 $x$ 且每条桥都同时碰到两条首迹。估计取 $\ell\le\theta/2$，在 (1) 取 $w=\mathbf1_D$，用[内窗的二点比较](bubble.md#三维临界自由盒的后果)，最后应用 (2)。特别地，取 $\theta=1/(4k)$，前因子可换为 $c'/k^2$，尺度门槛允许依赖 $k$。这些桥共用一个按首迹选出的终点，未把它当作预先独立取样的终点。
