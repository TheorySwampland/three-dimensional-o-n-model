# 普通桥停下后硬壳响应的可积上盖

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$、[W](../normalization.md) 与[固定剂量正场环检验 U](../winding/replace.md)，因而有[标准柱曲率界 H](../surface/warm.md)。本节将[硬壳增长](../screening/growth.md#每个好窗在切断前换一次终点)中首入面的证明用于普通桥的任意一次到达停时。只需多项式费用，不用首入层平均。

## 多尺度计数

记 $\mu^p_{xy}$ 为平方振幅 $p$ 的零场普通桥，质量为相应的复二点 $G^p(x,y)$，带实际振幅。图均在充分大的有限自由原格盒内，可任意删弱格边及振幅。记 $m_i^p(x)$ 为只将目标 $B_i$ 全钉正时端点 $x$ 的磁化。给出任意有限个目标格盒 $B_i=Q_{d_i}(v_i)$。设 $t_{ii'}$ 为两盒硬接线的相对角曲率截到一，相交取一，并令 $\mathcal D=\max_i\sum_{i'}t_{ii'}$。对每个非空表，$L$ 记一条桥命中的目标个数，每个目标只计一次。由[多尺度阶乘矩 (7)](../aperture/factorial.md#多尺度目标)，
$$
      \mu^p_{xy}\{L\ge a\}
       \le C e^{-c a/\mathcal D}
             \left(\sum_i m_i^p(x)\right)\max_i m_i^p(y),
                       \qquad a\ge\mathcal D.                      \tag{1}
$$
只须取单位权，把第 $k$ 阶矩除以 $(C_1\mathcal D)^k k!$ 对 $k\ge1$ 求和，其中 $C_1$ 足够大。取[小接线](../smoothing/pin.md)的 $1/2<\gamma<1$，当 $D=|v_i-v_{i'}|_\infty\ge 8\max(d_i,d_{i'})$ 时，
$$
               t_{ii'}\le C (d_i d_{i'}/D^2)^\gamma .              \tag{2}
$$
分别在两端至距离 $D/4$ 的完整几何环带用[串联](../../lee/series.md#串联与分片)，可先补回格边，曲率截断和接线方向点积的比较见[相对角](../../lee/phase/rayleigh.md)。近处用一。因此对步长 $d$、半径 $C_0 d$、位置直径 $O(Nd)$ 的目标有 $\mathcal D\le C N^{3-2\gamma}$，常数允许依赖固定倍数。

## 在局部停下

初图取大自由盒，不削弱。用 $G$ 表全格点积二点，$g_s^2=s^{-3}\sum_{Q_s}G$。固定 $s=|x-y|_\infty$，$1\le r\le s$，$M=s/r$。沿 $x$ 到 $y$ 的普通桥，在任一到达步停下，当前停留尚未读。允许不停。记停点 $u$，停下以前已读的点集合 $S$，余表 $p$，前缀积分 $d\alpha$，整桥积分为 $d\alpha\,d\mu^p_{uy}$，见[精确的步权](../axis/erase.md#精确的步权)。固定一只位置任意的 $Q_{C_0r}(c)$。只考虑停在其中的前缀。记
$$
                  M_l^p(u)=m^p_{u+\partial Q_l}(u).
$$
对任意指定 $A>0$，有一批只由前缀判定的例外，整桥质量至多 $C_A M^{-A}g_s^2$，在其余前缀 $\mathcal A$ 上有
$$
          \boxed{\qquad
              \int_{\mathcal A} M_r^p(u)\,d\alpha
                                      \le C M^{12}g_s .
                   \qquad}                                        \tag{3}
$$
不假定停点距 $x$ 为 $s$ 的固定比例。可以在右端任意增大固定幂。

取 $3-2\gamma<d<2$。令 $l$ 从 $r$ 起逐级变成 $\lfloor l/8\rfloor$。每级置 $N=\lceil N_0 s/l\rceil$，$a=\lfloor l/N\rfloor$，$N_0$ 为充分大常数。遇到 $l<N$ 就停止细分。在 $l\ge N$ 时，对每只边长 $O(l)$ 的局部盒内、$a\mathbb Z^3$ 网格上的中心 $z$，将 $Q_{32a}(z)$ 碰 $S$ 的称为坏中心。例外条件取某级在 $Q_l(u)$ 内有多于 $C_2 N^d$ 个坏中心。确实，以步长 $l$ 放 $O((1+r/l)^3)$ 只半径 $3l$ 的预定盒即可覆盖所有这种局部盒。每个预定盒的坏中心数由**整桥**命中数上盖。丢掉距任一端点不足 $64a$ 的 $O(1)$ 个中心，其余目标对两端的 $m$ 至多为 $C g_a$，由[全正一臂](../crown.md)得到。由 (1)、(2) 和 $g_a/g_s\le C(s/a)^\nu$，$\Delta<\nu<3/4$，每只预定盒的例外质量至多为
$$
           C N^3 (s/a)^{2\nu} e^{-c N^{d-3+2\gamma}}g_s^2 .
$$
这里 $s/a\le C N_0 (s/l)^2$。对各盒及各级求和得到所称例外界。

## 不逐点支付前缀数

对余下前缀，以 $u$ 为心在 $l/4$ 到 $3l/4$ 的环带用[硬壳访问 (2) 及坏中心比较](../report/cut.md#从根到硬外沿的真实路径)。网格用上段同一全局原点，取整时只将用于计数的环带稍缩即可。得
$$
     M_l^p(u)\le C N^{-1-\gamma}
                 \sum_{z\ {\rm 好}}m_{Q_a(z)}^p(u)
              + C N^{d-1-2\gamma} M_{\lfloor l/8\rfloor}^p(u).     \tag{4}
$$
每座好盒的 $32a$ 邻域都未动过，$u$ 在 $Q_{12a}(z)$ 以外。由[单根硬端条件 (1)、(3)](../screening/single.md#单根条件)及 U，
$$
             m_{Q_a(z)}^p(u)
                 \le \frac C{g_a}\operatorname{Av}_{i\in Q_{3a}(z)}
                                                       G^p(u,i) .
$$
对固定 $z$ 的好事件积分。对每个 $i$，将同一条已读前缀重拼到 $i$，该停时须能由已读记录判定，故
$$
                   \int_{z\ {\rm 好}}G^p(u,i)\,d\alpha\le G(x-i).
$$
可按[首次进入的重拼 (6)](../erasure/entrance.md#首次进入时重拼)直接用乘积步权，条件不使用原终点是否在此步终止。若停时的规则含 $y$ 的位置，则在重拼时始终保持这个参数。对出现过的好盒，$x$ 距 $i$ 至少 $a$，因为 $x$ 或在 $S$ 中或等于 $u$。故每只好盒的积分至多为 $C g_a$。可能使用的几何中心总数至多 $C(1+r/a)^3$。这些论证只在全部所用盒和格点都包含在初图时使用，先选充分大的自由穷竭即可。

记 $I_l=\int_{\mathcal A}M_l^p(u)\,d\alpha$。由 (4) 得
$$
      I_l\le C_{N_0}(s/l)^8 g_s
                + C N^{d-1-2\gamma} I_{\lfloor l/8\rfloor} .
$$
在 $l<N$ 时，$M_l^p(u)\le C p_u$。这是因为给定全部邻角后，作用于 $u$ 的合场至多为 $6\beta_\chi\sqrt{p_u}$，单位角均值的模至多为合场模的常数倍，再乘读数振幅。即使停点曾被访问，零步重拼仍给
$$
      \int_{\mathcal A} p_u\,d\alpha
            =\int_{\mathcal A}G^p(u,u)\,d\alpha
                        \le\sum_{u\in Q_{C_0r}(c)}G(x-u).
$$
因 $s\le C_{N_0}(s/l)^2$，用 $g_s\gtrsim s^{-\nu}$ 可知终端项至多为 $C_{N_0}(s/l)^8 g_s$。取 $N_0$ 充分大使 (4) 的末项系数乘 $16^{12}$ 至多 $1/2$，由小至大归纳即得 (3)。
