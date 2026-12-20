# 临界 XY 相遇二阶矩的显式次幂界

在三维零场最近邻铁磁 XY 取 $\beta=\beta_\chi$，自由边界。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，全空间自由态中的读数为
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 k(r)=K(re_1),\quad X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,\quad
 A_R=X_R/|Q_R|,\quad B_R=Y_R/|Q_R|.
$$
设 $M=\sum f_i z_i$，$f$ 非负，支撑在 $Q_R$，$\langle |M|^2\rangle=1$，$\|f\|_\infty\le C_0/(R^3\sqrt{A_R})$。令
$$
 P=\sum_{x\in Q_R}\langle M^2\bar z_x^2\rangle^2,\quad
 d=1-\langle|M|^4\rangle/2,\quad
 \Psi_R=\sqrt{\log(2R)\log(2+\log(2R))}.
$$

取[相遇计数](encounter.md)的两份独立有向流，物理源分别为 $a-b,c-e$，四端按 $f_a f_b f_c f_e$ 求和。红减蓝方向上均匀配对，含外腿，形成两条开迹。记 $L_i(x)$ 为第 $i$ 条开迹在 $x$ 的访问次数，含重复和端点，$N=\sum_{x\in Q_R}L_1(x)L_2(x)$。令 $E$ 为 $a$ 连 $c$、$e$ 连 $b$ 的事件。流实验先在有限自由盒做，固定 $R,f$，按有限盒方差重新定标，最后对盒穷竭取上极限。以下常数仅依赖固定模型与 $C_0$。

**定理。** 对所有尺度，不要求 $Y_R$ 或 $X_R$ 满足额外增长条件，
$$
 \boxed{\quad
 \limsup_{\Lambda\uparrow\mathbb Z^3}\mathbb E_\Lambda N^2
 \le e^{C\Psi_R} P Y_R,\qquad
 d\ge e^{-C\Psi_R}P/Y_R .\quad}                                      \tag{1}
$$
特别地，常值窗有
$$
 \boxed{\qquad
 d_R\ge e^{-C\Psi_R}
 \left(\frac{|Q_R|\,k(R)}{Y_R}\right)^2 .\qquad}                      \tag{2}
$$
与[相遇矩界 (1)](encounter.md)的二阶情形相比，(1) 将 $Y_R$ 的一个因子换成实际的 $P$，并把无条件的 $C_\epsilon R^\epsilon$ 换成明确的次幂。$P\le C Y_R$ 由[一次访问的平移平均](../switch/visit/macro.md)得到。与[慢增长亏损界 (1)](chargegrowth.md)相比，(2) 将比值的次数从 $4+\epsilon$ 降为二。这些估计仍不提供尺度一致的正亏损。

## 标记数的依赖

下面使用[相遇计数 (4)–(7)](encounter.md)的切路规则，重算常数。记 $H_f(x)=\langle M^2\bar z_x^2\rangle$。暂将有限盒内各 $f$ 的重新定标隐去，充分大时定标倍率在 $[1/2,2]$ 内。由该文 (4)，
$$
 \Pr_\Lambda(E)=d_\Lambda,\qquad
 \mathbb E_\Lambda[1_E N]\ge P_\Lambda/2.
$$
其中下标表示有限盒相应值。切开一次共同访问并用有源重数界，直接保留该文 (7) 证明中的 $H_f(x)^2$，有
$$
 \mathbb E_\Lambda[(L_1(x)L_2(x))^j]\le C H_f(x)^2,\qquad j=1,2 .     \tag{3}
$$
右侧是全空间值，有限盒未定标的正 Fourier 矩由 Ginibre 单调性受其控制。还要用 $P\ge |Q_R|^{-3}$。事实上 $H_f(x)\ge f_x^2$，而 $\sum f_x\ge1$，故由 Hölder 得证。

设 $m\ge3$ 为奇数，$1\le l\le R$。指定 $m$ 个有序点，彼此距离至少 $l$，外端到它们也要求至少 $l$。每点选两条开迹各一次访问，第一条按指定次序，第二条同序或逆序，计数为 $T$。则
$$
 \mathbb E_\Lambda T\le (C m)^{C m} B_l^m (A_l/A_R)^2 .              \tag{4}
$$

具体地，在每处拆两对所选接合，保持和方向，令差方向的四外端全正，各标记按负正交替添四个同号端。奇数个标记使两路不论同序还是逆序都能按此接线。令 $D=2\sum_{i\ {\rm even}} x_i-2\sum_{i\ {\rm odd}} x_i$，输出两份物理源为 $a+c+D,-b-e-D$。每个所切点从 $r$ 个配对变为 $r+2$ 个，输入相对输出的局部配对权倍率是 $(r+1)(r+2)$。给输出端指定局部切口标签、记录各段方向和连接方式，最多 $(C m)^{C m}$ 种恢复方法。舍掉输出连接限制后，可以直接对输出的有源边重数取矩。

为核对这些矩的阶数，在总正荷至多 $p\le 2m+4$ 的输出源下，一条边总箭头数 $n_e$ 满足
$$
 \mathbb E_{\rm src} e^{n_e}\le (C m)^{C m}.
$$
由[删边估计 (5)](encounter.md)，删边后的各偏移源质量 $c_j$ 至多为 $(1+|j|)^{2p}\max_{|k|\le p}c_k$。故指数矩至多为
$$
 \frac{\sum_{j\in\mathbb Z} I_{|j|}(\mathrm e\beta)(1+|j|)^{2p}}
      {\min_{0\le j\le p} I_j(\beta)} .
$$
分母由 $I_j(\beta)\ge(\beta/2)^j/j!$ 控制，分子用 $(1+|j|)^{2p}\le(2p)!\exp(1+|j|)$ 及 Bessel 级数求和。只考虑非零源质量。故每个 $r+2$ 的 $2m$ 次矩也至多 $(C m)^{C m}$，因为只有常数条入射边，且 $n^{2m}\le(2m)!e^n$。对 $m$ 个点用 Hölder，所有配对权倍率的乘积期望仍为 $(C m)^{C m}$。

两份输出各有 $m$ 个双荷和两个同号普通端。由[隔离半径界 (1)](isolation.md)都取半径 $l$，每份关联至多 $(C m)^{C m} B_l^{m/2} A_l$。这里两个同号普通端彼此可以重合。外端求和至多 $(\sum f_i)^4\le C A_R^{-2}$，得 (4)。同一计数取一个标记时不需位置分离，直接保留两份 $H_f(x)$，乘上当地次数的固定次幂，即为 (3)。

## 同时选择分格比例与标记数

取整数 $L\ge4$。用边长为 $L^k$ 的单个格点立方体覆盖 $Q_R$，$k$ 最小使 $L^k\ge 2R+1$。逐层等分为 $L^3$ 个子盒，末层边长一。记 $N_D$ 为盒 $D$ 内的计数，只计 $Q_R$ 中的点。

在非末层盒 $D$，设子盒边长 $l$。用 $T_m(D)$ 计其中互距至少 $l$、距四外端至少 $l'=\max(1,\lfloor l/3\rfloor)$ 的所有有序 $m$ 元组及 (4) 的访问选择。这里 $l<2R+1$，$1\le l'\le R$，$l'\ge l/5$。令 $h=m^2+4$。对任意 $W\ge1$ 有
$$
 N_D^2\le (54h^2)^2\sum_{D'\text{ 子盒}}N_{D'}^2
                   +W N_D+2h^m W^{2-m}T_m(D).                       \tag{5}
$$
确实，按各点计数比例有放回抽 $h$ 对访问。若存在近于 $l$ 的两点的概率超过一半，近对总数至少为 $N_D^2/(2h^2)$，且至多为 $27\sum_{D'}N_{D'}^2$，因为只涉及相邻子盒。否则至少一半抽样两两分离，排除四外端附近各至多一个点后仍有 $m^2$ 个。按第一条迹排序，第二条的次序必含长度 $m$ 的单调子列。选出槽位至多 $h^m$ 种，故 $N_D^m\le2h^m T_m(D)$。对 $N_D\le W$ 和 $N_D>W$ 分开即得 (5)。零计数时直接成立。

固定一层，非空盒至多 $C R^3$ 个，每盒元组最多 $(Ll)^{3m}$ 个。由 (4)、$A_{l'}/A_R\le C R^3$ 和 $B_{l'}\le C Y_R/l^3$，
$$
 \sum_D 2h^m\mathbb E_\Lambda T_m(D)
 \le (C m)^{C m} L^{3m} R^9 Y_R^m .
$$
取
$$
 W=(C_1 m)^{C_1} L^9 (2R)^{26/(m-2)}Y_R.
$$
因 $9(m-2)\ge3m$，$Y_R\le |Q_R|$，$P\ge |Q_R|^{-3}$，增大绝对常数 $C_1$ 后，上式乘 $W^{2-m}$ 至多 $P$。的确，消去 $m$ 相关因子和 $L$ 后至多为任意预定小常数乘 $R^{-17}Y_R^2\le C R^{-11}$。

由 (3)，每层 $\sum_D \mathbb E_\Lambda N_D\le C P$，末层 $\sum_D\mathbb E_\Lambda N_D^2\le C P$。逐层对 (5) 求和并递推，得
$$
 \mathbb E_\Lambda N^2\le (C m)^{C(k+1)} W P .
$$
取 $m$ 为不小于 $3+\sqrt{\log(2R)}$ 的最小奇数，$L=\lceil 4e^{\Psi_R}\rceil$。于是
$$
 (k+1)\log(C m)+\log(W/Y_R)
 \le C\left[\left(1+\frac{\log(2R)}{\Psi_R}\right)
              \log(2+\log(2R))+\Psi_R+\sqrt{\log(2R)}\right]
 \le C'\Psi_R .
$$
这给 (1) 第一式。对 $1_E N$ 用 Cauchy–Schwarz，再令自由盒趋于全空间，得 $P^2/4\le d e^{C\Psi_R}P Y_R$，从而得到第二式。每个 $R$ 下的标记数及分格比例都在穷竭之前固定。

## 六点估计的截断

最后只取常值磁窗，记 $\rho=|Q_R|k(R)/Y_R$，$\xi=\sqrt{P/Y_R}$。对充分大的 $R$，沿用[全尺度六点检验](chargegrowth.md)中中心 $\pm\lfloor R/4\rfloor e_1$、半径 $\lfloor R/40\rfloor$ 的两个小盒 $D_i$。置
$$
 F=(\Re M)^2,\qquad U_i=(|D_i|\sqrt{B_R})^{-1}\sum_{x\in D_i}\cos(2\theta_x).
$$
由[六点交换 (5)–(7) 及振幅正关联 (10)](chargecriterion.md)，
$$
 \rho\le C(d_R+\xi+\operatorname{Cov}(F,U_1U_2)),\qquad
 |\operatorname{Cov}(F,[U_1]_T[U_2]_T)|\le C T\xi .                  \tag{6}
$$
这里 $[u]_T$ 截到 $[-T,T]$。第一式的正项仅需跨盒 $K(x-y)\ge k(R)$。第二式来自 $T(U_1+U_2)\pm[U_1]_T[U_2]_T$ 逐坐标递增，以及 $\operatorname{Cov}(F,\cos(2\theta_x))=H_f(x)/4$，没有用到荷二增长假设。

由[隔离半径界 (2)](isolation.md)可取 $T=(C\log(2R))^C$，使超出截断的概率至多 $(2R)^{-40}$。使用 $\|F\|_2\le C$ 和 $|U_i|\le C R^{3/2}$，截断误差至多 $C R^{-17}$。因 $P\ge |Q_R|^{-3}$ 及 $Y_R\le |Q_R|$，$\xi\ge cR^{-6}$，故误差可并入 $\xi$。由 (6) 与 (1)
$$
 \rho\le C(d_R+T\xi)\le e^{C'\Psi_R}\sqrt{d_R},
$$
得到 (2)。有限多个小尺度由 (1) 的严格正下界吸收。用到临界性的关键处是[隔离半径证明](isolation.md)中压小不同辅助偶极间的普通配对，依靠的是 $\beta_\chi$ 处的滑动红外估计。

若记 $t=\liminf -\log k(R)/(2\log R)$，由 (2) 和[荷二增长判据](chargecriterion.md)立即有
$$
 \liminf_{R\to\infty}\frac{-\log d_R}{\log R}\le 2(2t-3)_+ .
$$
确实，$t\ge3/2$ 时 $Y_R=R^{o(1)}$，沿定义 $t$ 的子列应用 (2)。$t<3/2$ 时已有正常数子列下界。

若另有[单向幂比较 (1)](shellcost.md)，该文 (2) 还给出无穷多个半径 $R$ 同时满足
$$
 P_R\ge c,\qquad d_R\ge c e^{-C\Psi_R}/Y_R .
$$
仍有两个可能的损失，即 (1) 中显式的次幂因子及 $P_R/Y_R$ 可能趋零。这里未证明临界荷二和的正增长指数，也未排除四阶亏损缓慢消失。
