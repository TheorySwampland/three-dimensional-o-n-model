# 普通单端链交点条件均值的低尾

**研究稿，待复核。** 三维最近邻零场铁磁 XY 在自由磁化率阈值 $\beta_\chi$。记 $|x|=|x|_\infty$，$Q_R=\{|x|\le R\}$，$z_x=e^{\mathrm i\theta_x}$，
$$
 G(x)=\langle z_0\bar z_x\rangle,\qquad
 H_{uv}(x)=\langle z_u z_v\bar z_x^2\rangle,\qquad
 \mathcal B_R=\sum_{Q_R}G(x)^2 .
$$
先固定端点取自由盒热力学极限，随后才送远端至无穷。普通链用一份物理流，源为原点到远端的单位荷，每条有向边重数 $m$ 的权为 $(\beta_\chi/2)^m/m!$，在各点连同外腿独立均匀配对。取[任意方向的单端律](densityfree.md)，从原点的正外腿读无穷链 $\gamma$，另取独立副本 $\gamma'$。不叠加辅助真空。定义
$$
 P(x)=\Pr(x\in\gamma),\quad \mathcal P_R=\sum_{Q_R}P(x)^2,\qquad
 D_R=\mathbb E[\,|\gamma\cap\gamma'\cap Q_R|\mid\gamma\,]
     =\sum_{x\in\gamma\cap Q_R}P(x).
$$
按不同点计数，$D_\infty=\lim_R D_R$。全篇不假设四点 Wick 分解。

## 结论

对所有整数 $R\ge1$、实数 $t\ge1$，置 $L=\log(2+\mathcal B_{\lfloor R^{1/5}\rfloor})$，则
$$
 \boxed{\qquad
 \Pr(D_R\le t)\le C\left(\frac{t}{L}
                   +\frac{\sqrt{t\,\mathcal P_R}}{L^2}\right).
 \qquad}                                                           \tag{1}
$$
对于无穷链还可去掉半径的幂次损失。记 $R_j$ 为首个满足 $\mathcal B_{R_j}\ge \exp(2^j)$ 的二进半径，$j\ge1$。有
$$
 \boxed{\qquad
    \Pr(D_\infty<\infty)>0
       \quad\Longrightarrow\quad
    \sum_{j\ge1}\frac{2^{4j}}{\mathcal P_{R_j}}<\infty .
 \qquad}                                                           \tag{2}
$$
特别地，若 $\liminf_{R\to\infty}\mathcal P_R/\log^4(2+\mathcal B_R)<\infty$，则 $D_\infty=\infty$ 几乎处处。事实上将 $\log\mathcal B_R$ 夹在相邻两个 $2^j$ 间并用 $\mathcal P_R$ 的单调性即可。若全列有 $\mathcal P_R=O(\log^4\mathcal B_R\cdot\log\log\mathcal B_R)$，(2) 的级数也发散。由[混合泡图 (1)](mixedbubble.md)，以上充分条件中的 $\mathcal P_R$ 都能换成荷二二点和 $\sum_{Q_R}\langle z_0^2\bar z_x^2\rangle$。

[普通单端泡图 (1)](ordinarybubble.md)给出 $\mathbb E D_R=\mathcal P_R\ge c\log(2+\mathcal B_R)$。本页保留第一条链的低访问事件，控制该条件均值很小的概率。条件均值无穷尚不能推出两条链几乎必然相遇无穷次。

## 保留一条链的合并

记 $h_x$ 为 $\gamma$ 在 $x$ 的出现次数，计入起点。对普通有限桥 $0\to b$ 记
$$
       p_b(x)=H_{0b}(x)/G(b),\qquad h(x)=P(x)/G(x).
$$
由[单访与次数 (6)](twotrail.md)，$p_b(x)$ 是桥访问 $x$ 的概率，出现次数的均值至多 $C p_b(x)$，从而 $\mathbb E h_x\le C P(x)$。由[普通单端泡图 (2)](ordinarybubble.md)，
$$
 p_b(x)\le \min\left\{
 \frac{P(x)G(x-b)+G(x)P(x-b)}{G(b)},\
 \frac{G(x)G(x-b)}{G(b)}\right\},\qquad P(x)\le G(x).               \tag{3}
$$

令 $T\in\mathbb N\cup\{\infty\}$，$\rho_b$ 为桥完全留在 $Q_T$ 的概率，$Q_\infty=\mathbb Z^3$。若 $\rho_b\ge1/2$，则
$$
 h(b)\ \ge\
 \mathbb E\exp\left[-C\sum_{x\in Q_T}h_x p_b(x)\right].             \tag{4}
$$
证明先在自由盒中取独立的 $0\to c,0\to b$ 两条普通桥。用[两迹合并 (5)](twotrail.md)，保留第一条桥，第二条限于 $Q_T$。因同起点两标签的两种指派等权，
$$
 \frac{H_{bc}(0)}{2G(b)G(c)}
 \ \ge\
 \mathbb E\!\left[
 {\bf1}_{\{\gamma_b\subset Q_T\}}
 \exp\left(-(\log 2)\sum_{x\in Q_T}h_x(\gamma_c)h_x(\gamma_b)\right)\right].
$$
先取 $T$ 有限。固定两端取自由极限，接着送 $|c|\to\infty$。固定端的链离开 $Q_m$ 的概率上极限至多 $C_b m^2g(\lfloor m/2\rfloor)^2=o(1)$，这里 $g(l)=G(le_1)$，用 (3) 第二项在球面求和及[零红外振幅](residuezero.md)。固定球内步数由局部重数矩控制。第一条链在 $Q_T$ 的计数随远端收敛，可用[有限球截断](inversevisit.md)的有序切开，先到半径 $m>2T+2$ 再到一个给定 $x\in Q_T$ 的概率上极限也是 $O_T(m^2g(\lfloor m/2\rfloor)^2)$。左侧由平移及固定平移比收敛到 $h(b)/2$。对第二条桥在限域事件下用 Jensen，其条件次数均值至多 $C p_b(x)/\rho_b$，即得 (4)。$T=\infty$ 时对固定 $b$ 让有限 $T$ 增大，$\rho_b\to1$，用有界收敛即可。

对任一事件 $E\subset\{D_T\le t\}$ 写 $\delta=\Pr(E)>0$，
$$
 q(x)={\bf1}_{Q_T}(x)\,\mathbb E[{\bf1}_E h_x].
$$
在 (4) 中再对第一条链限制于 $E$ 作 Jensen，得到
$$
          \delta\log\frac{\delta}{h(b)}
                     \le C\sum_x q(x)p_b(x).                        \tag{5}
$$
下面两条估计同时成立，
$$
           \sum_x q(x)P(x)\le C t,\qquad \sum_x q(x)^2\le C t.       \tag{6}
$$
确实，按首次访问的次序，在 $Q_T$ 中只接纳使累计 $P$ 权仍不超过 $t$ 的新点，在首次超出时永久停止。接纳 $x$ 由到达该点的前缀决定。给定这一前缀，包含此次在内的 $x$ 处次数的条件均值一致有界。为说明这点，先在有限自由盒按[逐步删除](../sector/fold.md)删去前缀。指定步的副本编号约去边阶乘，已配 $k$ 对、余下 $m$ 对的顶点留下因子 $m!/(m+k)!$。对 $k>0$ 它等于 $\int_0^1 u^m(1-u)^{k-1}\,du/(k-1)!$，$k=0$ 时取 $u=1$。故余链是从 $x$ 出发、边权乘 $\sqrt{u_i u_j}$ 的普通桥的混合，外腿的因子并入混合权。对每个削弱用[次数上界 (6)](twotrail.md)，因为 $x$ 是余链起点，其访问概率为一。先截断余链步数，按固定前缀过自由和单端极限，再单调去截断，这个条件上界仍成立。于是对所有接纳点先付 $P$ 权再乘次数，期望至多 $Ct$。在 $E$ 上所有访问点都被接纳，这给第一式。第二式再用 $q\le CP$。

## 在许多桥长上同时比较

令 $r_i=2^i$，$S_i=\{r_i\le |x|<2r_i\}$，$S_0$ 另含原点。置
$$
 d_i=r_i^3 g(r_i)^2,\quad B_i=\sum_{k=0}^i d_k,\quad
 \lambda_i=d_i/B_i,\quad
 u_i=\left(\sum_{S_i}P^2\right)^{1/2},\qquad
 v_i=\left(\sum_{S_i}q^2\right)^{1/2}.
$$
负指标的序列补零。由[位置比较与滑动红外](../infrared/scale.md)，$B_i\asymp\mathcal B_{r_i}$，$\sum_{S_i}G^2\le C d_i$。以下取大整数 $n$，写 $B=B_n$、$\ell=\log B$。只用 $\ell$ 足够大时的指标集
$$
 I_n=\{i:B^{1/6}\le B_i\le B^{1/3},\quad
              X_{r_i}\le C_0 r_i^3 g(r_i)\},\qquad X_r=\sum_{Q_r}G .
$$
固定 $C_0$ 充分大。有
$$
 \sum_{i\in I_n}\lambda_i\asymp\ell,\qquad
 i\in I_n\ \Longrightarrow\
 16 r_i\le r_n,\quad d_i 2^{i-n}\le C B^{-1/3}.                    \tag{7}
$$
这些正是[普通单端泡图的选壳](ordinarybubble.md)使用的界。简述证明，$d_i\le8d_{i-1}$ 给 $\log(B_i/B_{i-1})\asymp\lambda_i$。未加 $X$ 条件前总权为 $\asymp\ell$。由分壳和 Cauchy–Schwarz，
$X_{r_i}^2/r_i^3\le C\sum_{k\le i}2^{-3(i-k)/2}d_k$，除以 $B_i$ 后对 $i\le n$ 求和至多 $C(1+\ell)$，故不合格指标权至多 $C(1+\ell)/C_0^2$。滑动红外给 $B\le C2^{n-i}B_i$，即得末两界。对 $i\in I_n$、$r=r_i$，位置比较及轴向对数凸性给 $G(b)\asymp g(r)$ 于 $b\in S_i$，$g(\lfloor r/2\rfloor)\le C g(r)$。对 $l\ge r$ 有 $g(l)\le C(r/l)g(r)$。

用 $\operatorname{av}_i$ 表示对 $b\in S_i$ 的等权平均。定义
$$
 U_i=\sum_{k\le i+3}2^{-3(i-k)/2}u_k,\qquad
 V_i=\sum_{|k-i|\le 3}v_k,\qquad
 A_i=\frac{\sum_{k\le i}\sqrt{d_k}\,v_k}{\sqrt{B_i}} .
$$
对 $i\in I_n$，(3) 给出
$$
 \operatorname{av}_i\sum_x q(x)p_b(x)
 \le C\left(
 t+\frac{U_i}{\sqrt{\lambda_i}} A_i+U_i V_i+
 \sum_{k\ge i+2}2^{i-k}v_k\sum_{|l-k|\le1}u_l
 \right).                                                          \tag{8}
$$
分三段验证。

* $|x|<r/2$ 时，(3) 第一项分子中的 $P(x)G(x-b)$ 付 $CP(x)$，由 (6) 求和至多 $Ct$。同一分子中的 $G(x)P(x-b)$ 用 $\operatorname{av}_i P(x-b)\le C r^{-3/2}U_i$，再按壳估计 $\sum_{|x|<r/2}q(x)G(x)\le C\sum_{k\le i}\sqrt{d_k}v_k$，得到第二项。
* $r/2\le |x|<4r$ 时有 $\operatorname{av}_i G(x-b)\le C X_{8r}/r^3\le Cg(r)$，$G(x)\le Cg(r)$，以及 $\operatorname{av}_i P(x-b)\le C r^{-3/2}U_i$。最后一式按 $x-b$ 的壳求和再用 Cauchy–Schwarz。于是付 $Ct+C U_i V_i$。
* $x\in S_k$、$k\ge i+2$ 时，$G(x)$ 和 $G(x-b)$ 均至多 $C2^{i-k}g(r)$。对每个 $b$ 在 $x$ 上用 Cauchy–Schwarz，平移后的点落在 $S_{k-1}\cup S_k\cup S_{k+1}$，得到末项。

交叉项的关键是
$$
                   \sum_{i\ge0}\lambda_i A_i^2
                      \le C \sum_{k\ge0}v_k^2 .                    \tag{9}
$$
这是带权 Hardy 估计。确实，
$$
 A_i^2\le\frac1{B_i}
    \left(\sum_{k\le i}\frac{d_k}{\sqrt{B_k}}\right)
    \left(\sum_{k\le i}\sqrt{B_k}v_k^2\right)
 \le \frac{2}{\sqrt{B_i}}\sum_{k\le i}\sqrt{B_k}v_k^2 .
$$
对 $i\ge k$ 有 $\sum d_i/B_i^{3/2}\le C/\sqrt{B_k}$，分出首项后用积分即可。交换求和证得 (9)。

为同时处理不同的 $n$，置
$$
 W_i^2=\lambda_i A_i^2+V_i^2+
                     \sum_{k\ge i+2}2^{i-k}v_k^2 .
$$
对任意 $J\subset I_n$，有
$$
 \begin{aligned}
 \sum_{i\in J}\lambda_i\operatorname{av}_i\sum_x q(x)p_b(x)
 &\le C t\ell+
  C\sqrt{1+\mathcal P_{r_n}}
         \left(\sum_{i\in J}W_i^2\right)^{1/2}
  +C\sqrt t\,\ell B^{-1/6},\\
 \sum_{i\ge0}W_i^2&\le C t .
 \end{aligned}                                                     \tag{10}
$$
第二式由 (6)、(9) 及几何求和。第一式中，$\sum_{i\in I_n}U_i^2\le C\mathcal P_{r_n}$，所以 (8) 中两项带 $U_i$ 的费用可直接用 Cauchy–Schwarz。末项先限 $k\le n-2$，对 $(i,k)$ 同时用 Cauchy–Schwarz，把 $2^{i-k}$ 分给两个平方和，$u$ 的平方和至多 $C\mathcal P_{r_n}$。对于 $k\ge n-1$，由 $P\le G$ 及合格 $i$ 的滑动红外，$\sum_{|l-k|\le1}u_l\le C 2^{(k-i)/2}\sqrt{d_i}$。固定 $i$ 后余项至多 $C\sqrt{t d_i 2^{i-n}}\le C\sqrt t B^{-1/6}$，最后用 (7)。这里没有对 $Q_{r_n}$ 外的普通单端泡图增长作假设。

## 从合并代价读出低尾

设 $\mathcal P_{r_n}\le \ell^6$，并假定 (4) 可用于全部 $i\in I_n$ 的桥端。取
$$
                  J_n=\{i\in I_n:u_i^2\le \ell^7\lambda_i\}.
$$
去掉指标的总权至多 $1/\ell$，由 (7) 余下总权至少 $c\ell$。在 $J_n$ 上有
$$
       \operatorname{av}_i h(b)
       \le C u_i/\sqrt{d_i}\le C\ell^{7/2}B^{-1/12}.
$$
因此若 $\delta\ge B^{-1/24}$，由 (5) 及对数凹性，(10) 给出
$$
 c\delta\ell^2\le C t\ell+
 C\sqrt{1+\mathcal P_{r_n}}\left(\sum_{i\in J_n}W_i^2\right)^{1/2}
 +C\sqrt{t}\,\ell B^{-1/6}.                                        \tag{11}
$$

先证 (1)。取 $T=R$，$E=\{D_R\le t\}$，$r_n$ 为不超过 $R^{1/5}$ 的最大二进数。因 $\mathcal B_{2l}\le C\mathcal B_l$，$\ell\asymp L$ 对大 $R$ 成立。可设 $\mathcal P_R\le\ell^6$，否则结论显然。为核实 (4)，若桥离开 $Q_R$，必在 $R/2\le |x|\le R$ 访问至少 $cR$ 个不同点。对 $b\in S_i,\ i\in I_n$，由 (3)、$G(x),G(x-b)\le C/R$ 以及 $G(b)\ge c r_n^{-2}$ 得
$$
     1-\rho_b\le
       \frac{C r_n^2}{R^2}
       \sum_{R/2\le |x|\le R}\!\!\big(P(x)+P(x-b)\big)
       \le C r_n^2 R^{-1/2}\sqrt{\mathcal P_{2R}} .
$$
为避免需要 $\mathcal P_{2R}$，直接把所数环带改为 $R/2\le |x|\le 3R/4$，仍有至少 $cR$ 个不同点，且 $x-b\in Q_R$。故 $1-\rho_b\le C R^{-1/10}\ell^3=o(1)$，其中 $\ell=O(\log R)$。这样每条所用桥都有 $\rho_b\ge1/2$。若 $\delta<B^{-1/24}$ 已足够，否则由 (10) 第二式和 (11) 得到 (1)。有界 $R$ 由增大常数吸收。

再证 (2)。若 $\Pr(D_\infty<\infty)>0$，固定 $t\ge1$ 使 $E=\{D_\infty\le t\}$ 有正概率 $\delta$，取 $T=\infty$。于是 (4) 总可用，且 $q,v,W$ 不随 $n$ 改变。令 $r_n=R_j$，则 $\ell=2^j+O(1)$。对足够大的 $j$，若 $\mathcal P_{R_j}\le\ell^6$，(11) 中两项不含 $W$ 的费用可吸收到左侧，故
$$
           \frac{2^{4j}}{\mathcal P_{R_j}}
               \le C\delta^{-2}\sum_{i\in I_n}W_i^2 .
$$
各 $I_n$ 在 $j$ 上重数有界，因为 $\log B_i$ 被夹在 $\ell/6$ 与 $\ell/3$ 之间。由 (10) 求和收敛。被略去的 $\mathcal P_{R_j}>\ell^6$ 的项本身至多 $C2^{-2j}$，证毕。

$\beta_\chi$ 用在单端极限与固定平移比、零红外振幅、滑动红外、[临界点态下界](../infrared/scale.md)和[普通泡图发散](strictreflection.md)。所有绝对比较常数只依赖固定模型。式 (2) 在普通单端泡图较小的情形排除了条件均值被少数第一条链主导的可能性。要由此得到非高斯性，仍需控制第二条链给定第一条链后的访问聚集，以及独立试验与四点连接的差别。此处没有得到全尺度 $\mathcal B_R\lesssim X_R^2/R^3$。
