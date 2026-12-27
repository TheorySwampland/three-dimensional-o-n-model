# 在实际鞍点单位读完任意多条普通桥

**研究推导，待复核。** 在[末图弱尾界](../largefield/remainder.md)的任意零场有限铁磁球面图上，$N\ge2$，只改两件事。按实际实场的斜率而非初图二点定标，以读到第 $m$ 条的时刻分出余场。计数的比较用真实鞍点，不需要 $p_m$ 有正下界。允许原窗自己有可见根。

## 结论

沿用[强场桥流](../continuation/hidden/flow.md)的 $P_a,C_a,B_a,V_a,d_a,\Pi_m,\mathcal P_m,\mathcal B(L)$ 及初图下标 $0$。原窗 $f\ge0$ 方差一，$p_m$ 是 $m$ 条主窗普通桥的总质量，
$$
       P_0(x)=\sum_m p_m x^m/m!=\prod_j(1+x\gamma_j),
       \qquad D=\sum_j\gamma_j^2,\qquad C_0=(\log P_0)' .
$$
对正整数 $m$ 选 $y$ 使 $y C_0(y)=m$。这唯一可解，因为左端严格递增，极限为无穷，后一事实也由所有 $p_m$ 严格为正看出。置
$$
       v=C_0(y),\qquad B=B_0(y)/v^2,\qquad
                            e=\sqrt B+m B .
$$
看一列有限图和整数 $m\to\infty$，只要求
$$
                             m^{3/2} B\longrightarrow0 .
$$
则 $\mathcal P_m$ 和 $\mathcal B(y)$ 中的任一律 $\mathcal Q$ 下，读完全部桥后的实际余表 $a$ 满足
$$
     \boxed{\quad
     \limsup\Pr_{\mathcal Q}
         \{|V_a/v-1|+\sqrt{d_a}/v>u e\}
                                     \le C/u\quad(u\ge1).
           \quad}                                                   \tag{1}
$$
$\mathcal B(y)$ 的结论不须 $m^{3/2} B\to0$，也允许 $m$ 非整数。若整数 $k\ge0$ 满足 $k e\to0$，对于两种律都有
$$
      \boxed{\qquad
         \mathbb E_{\mathcal Q}|p_k^a/v^k-1|\longrightarrow0 .
             \qquad}                                               \tag{2}
$$
这里保留全部路径和实际时间。$p_k^a$ 以余表在原窗的单位计算。对场路版 (2) 需要 $B\to0$ 即可。

特别当 $m^{3/2}D\to0$，有 $m\le y\le 2m$，$v=1-O(mD)$，故可用 (1)，并有 $e\lesssim\sqrt D+mD$。这是因为 $1-C_0(x)\le xD$，先在 $x=2m$ 使用。包含[端点表](table.md#端点密度)的全部增长次数，适当缩小彼处 $c$ 即可。

## 用计数确定归一比

为证明结论，以下把 $f$ 换为 $f/\sqrt v$，并用同名符号表示新量。于是仍有同一 $\mathcal P_m$，而 $\mathcal B(y)$ 变为新 $\mathcal B(m)$。现在
$$
      C_0(m)=1,\qquad B_0(m)=B .
$$
并不要求新初图 $V_0=1$。两种鞅及 $xB_a(x)$ 的上鞅对任意确定倍数的窗都适用，由[累计一次增量](../continuation/hidden/flow.md#累计一次增量)的公式直接缩放即可。

若 $l=m$ 或 $m+k$，$k e\to0$，则
$$
                 p_l=e^{-l}P_0(l)(1+o(1)).
                                                                    \tag{3}
$$
事实上在 $\mathcal B(l)$ 下总数 $J_l$ 是独立 Bernoulli 之和，参数为 $l\gamma_j/(1+l\gamma_j)$。均值 $l C_0(l)$，方差 $l C_0(l)-l^2 B_0(l)$，由生成函数直接得到。因 $|C_0(l)-1|\le k B$ 及 $B_0(l)\le B$，有
$\sqrt l |C_0(l)-1|\to0,\ l B_0(l)\to0$。前一项至多 $k\sqrt B\,\sqrt{l B}$。故在整数 $l$ 处的概率为 $(1+o(1))/\sqrt{2\pi l}$。为见局部计算，设标准差为 $\sigma$，特征函数之模在 $[-\pi,\pi]$ 至多 $e^{-2\sigma^2\sin^2(t/2)}$，按 $\sigma$ 归一后中心化函数趋于 $e^{-t^2/2}$，因三次绝对中心矩之和至多 $\sigma^2$。作 Fourier 反演即得。与均值 $l$ 的 Poisson 在 $l$ 处的概率相除，便是 (3)。于是
$$
      p_{m+k}/p_m\to1,\qquad
     \left|\log\frac{p_m}{e^{-A}P_0(A)}\right|
                \le (A-m)^2 B/2+o(1)\quad(A\ge m),                \tag{4}
$$
用 $\partial_x\log(e^{-x}P_0(x))=C_0(x)-1$ 积分。

## 读满指定条数

固定 $0<\delta\le1$，置
$$
                x_0=\delta/e,\qquad A=m+x_0.
$$
有 $1-C_0(A)\le x_0 B\le\delta\sqrt B$、$A B_0(A)\le2e$。于 $\mathcal B(A)$ 给每条桥独立标上 $[0,A]$ 均匀时刻，按时序读取，停在第 $m$ 条的时刻 $u$，但至迟在 $A-x_0/2$ 停。用 $\rho$ 表此律，$\sigma$ 为实际停止时间，$x=A-\sigma\ge x_0/2$。由[停止计算 (8)](../largefield/remainder.md#停在第-m-条桥)保留初始 $B_0(A)$，有
$$
     \mathbb E_\rho C_a(x)=C_0(A),\qquad
     \mathbb E_\rho[(C_a(x)-C_0(A))^2+B_a(x)]
                                         \le4 A B_0(A)/x_0 .
                                                                    \tag{5}
$$
具体地 $C_a(x)$ 及 $C_a(x)^2-B_a(x)$ 是鞅，$x B_a(x)$ 是非负上鞅。

在 $\rho$ 下以概率 $1-o(1)$ 读满且 $|u-m|\le x_0/2$，记该事件为 $I$。并有 $\mathbb E_\rho[\mathbf1_I(u-m)^2]\lesssim m$。事实上到时刻 $s\in[0,A]$ 的数目按独立标时是总数的二项稀释，仍为独立 Bernoulli 之和，均值 $s C_0(A)$。令 $u_*=m/C_0(A)$，则 $|u_*-m|\lesssim m\sqrt B=o(\sqrt m)$。用 Bernoulli 和的 Bernstein 界在 $s=u_*\pm t$ 比较计数与 $m$，得到在所涉时刻范围内的单边概率上界
$2\exp[-c\min(t^2/m,t)]$。而
$x_0/\sqrt m\to\infty$，因 $\sqrt m e\to0$。在截止时间及下界时刻用此估计，再积分即得两项，负的下界时刻直接略去。

对照律 $\nu$ 取 $\mathcal P_m$ 及独立的单位速率 Poisson 第 $m$ 个到达时刻。$\rho$ 中未读满的部分另列；读满时保留全部路径和最后到达时刻即可。按[似然 (9)](../largefield/remainder.md#停在第-m-条桥)，在 $I$ 上
$$
          \ell=\log(d\rho/d\nu)
            =\log P_a(x)-x+\log[p_m/(e^{-A}P_0(A))].
$$
最后一项由 (4) 为 $O(\delta^2)+o(1)$。置
$\Delta=x(C_a(x)-1),\ J_*=x^2 B_a(x)$。按 (5) 及 $x\asymp x_0$，
$$
 \mathbb E_\rho[\mathbf1_I(\Delta^2+J_*)]\lesssim\delta,\qquad
       |\mathbb E_\rho[\mathbf1_I\Delta]|\lesssim\delta+o(1).
$$
第二式先把 $x$ 换成 $x_0$，代价至多
$C\sqrt{m(e/x_0+x_0^2 B^2)}=o(1)$，再用 (5) 及 $I^c$ 的概率。

取 $E=I\cap\{|\Delta|\le1,\ J_*\le1/4\}$。所失去的 $\rho$ 概率至多 $C\delta+o(1)$，从 $I$ 到 $E$ 删去 $\Delta$ 积分的代价也至多 $C\delta$。在 $E$ 上用[反解余图根表 (4)](../largefield/remainder.md#正余场的比较)，有
$$
      \log P_a(x)-x C_a(x)\le 2J_*,
            \qquad
        |V_a-1|+\sqrt{d_a}\le C/x_0 .
$$
故 $\nu(E)\ge\mathbb E_\rho[\mathbf1_E(1-\ell)]\ge1-C\delta-o(1)$。这就证明指定条数的 (1)。

对 $\mathcal B(m)$ 直接用同样的 $A$，在 $\mathcal B(A)$ 读到确定时刻 $m$，$x=x_0$。此时相对 $\mathcal B(m)$ 的对数似然为
$\log P_a(x_0)-x_0+\log[e^{-m}P_0(m)/(e^{-A}P_0(A))]$。末项绝对值至多 $x_0^2B/2$。直接用 (5) 和上段计算即可，不再需要 $I$ 或任何计数逼近。

## 追加及整份路径

若 $k e\to0$，由 (1) 有 $V_a^k\to1,\ k^2 d_a\to0$ 依概率。非平凡 $k\ge1$ 时 $V_a\to1$，用不重号概率夹在 $1-\binom{k}{2}d_a/V_a^2$ 与一之间，得 $p_k^a\to1$ 依概率。$\mathcal P_m$ 下均值为 $p_{m+k}/p_m\to1$，见 (4)；$\mathcal B(m)$ 下均值为 $P_0^{(k)}(m)/P_0(m)$。后者是以归一质量 $\gamma_i/(1+m\gamma_i)$ 抽取 $k$ 次不重号的概率，至少为 $1-\binom{k}{2}B$。非负性给出 (2)，恢复原场单位即可。

在指定条数情形，(2) 等价于 $\mathcal P_{m+k}$ 忘掉最后 $k$ 条后，与 $\mathcal P_m$ 的总变差趋零，因归一换权正是 $p_k^a$ 除以其均值，且该均值在鞍点单位已趋一。这里 $k e\to0$，因此与[只读打乱端点时可作更多追加](table.md#端点密度)的区间不同。
