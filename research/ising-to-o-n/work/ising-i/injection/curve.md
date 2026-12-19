# 沿一条增长荷序列检验谱界

三维最近邻铁磁 XY，固定 $0<\beta<\infty$。边长 $n$ 的方横截面分别用自由侧壁或双周期侧壁，相应荷能记为 $E_q^{\mathrm f}(n)$、$E_q^{\mathrm p}(n)$，都是相对于同截面零荷首值的负对数比。记 $\lambda_q^{\mathrm p}(n)$ 为周期截面的绝对首值。$g=g_\beta$ 为[体化学势增压](../../lee/potential.md)，$I(x)=\sup_u(xu-g(u))$。

## 一条序列

任选一列横截面边长 $n_j$ 与正整数荷 $q_j$，使
$$
 q_j\to\infty,\qquad
 l_j=n_j/\sqrt{q_j}\to\infty,\qquad
 \sup_j l_{j+1}/l_j<\infty.
$$
无需单调性。可取 $n_j=2^j$，$q_j=\lfloor n_j^\delta\rfloor$，其中 $0<\delta<2$，或 $q_j=\lfloor n_j^2/\log n_j\rfloor$。则
$$
\boxed{\quad
 \sup_R\mathcal T_R<\infty
 \iff \liminf_j\frac{n_j E^{\mathrm f}_{q_j}(n_j)}{q_j^{3/2}}>0
 \iff \liminf_j\frac{n_j E^{\mathrm p}_{q_j}(n_j)}{q_j^{3/2}}>0 .
 \quad}                                                               \tag{1}
$$
每种条件都只需给定的一条序列。在 $\beta=\beta_\chi$，若条件成立，任意 $1\le q\le n^2$ 上还有一致双边界
$$
 c\,q^{3/2}/n\le E_q^{\mathrm p}(n)\le E_q^{\mathrm f}(n)
                       \le C\,q^{3/2}/n                                 \tag{2}
$$
（$n\ge4$）。本页没有证明临界上界 $\sup_R\mathcal T_R<\infty$。

**把增长荷传回每个固定荷。** 增加铁磁横边使电荷能量不增，可用轴向两点和 Ginibre，故周期条件推出自由条件。设自由条件成立并固定 $p\ge1$，取充分大 $j$ 使 $q_j\ge p$。能在大截面内放下 $k=\lceil q_j/p\rceil$ 个边长 $8R+1$ 的互不相交方块时，有
$$
 E^{\mathrm f}_{q_j}(n_j)\le k E_p^{\mathrm f}(8R+1).
$$
确实，给每块放至多 $p$ 荷使总数为 $q_j$，在时间两端作相应同形插入。固定截面后其轴向衰减率等于该总荷能量，因为在相应首向量上有非零投影。删去小柱外的边并使小柱相互独立，点积型荷余弦不增，指数率相加，见[平铺估计](../../large-charge/packing.md)。最后用电荷能量关于正荷不减。

令 $D=\sup l_{j+1}/l_j$。任给充分大的 $R$，取第一个使 $l_j\ge 4(8R+1)/\sqrt p$ 的 $j$，则 $l_j\le4D(8R+1)/\sqrt p$。因 $\lceil\sqrt{k}\rceil\le 4\sqrt{q_j/p}$，放置条件满足。得
$$
 R E_p^{\mathrm f}(8R+1)
 \ge cR\frac{q_j^{3/2}}{n_j k}
 \ge c' R p/l_j\ge c'' p^{3/2}.
$$
常数不依赖 $p$，允许从何处起成立依赖 $p$。由[固定荷谱判据](../../lee/spectrum.md)得曲率上界。

**周期下界。** 若曲率有界，令 $P=K(n)/\lambda_0^{\mathrm p}(n)$。对每个偶数 $4\le t\le n$，
$$
 \log\operatorname{Tr}(e^Q P^t)\le C n^2/t^2,                           \tag{3}
$$
其中 $Q$ 为整体荷。无偏移项是[长方热迹界](../../ising-ii/winding.md)。偏移增量按[周期接线比较](../../continuity/winding.md)式 (7) 至多为固定端曲率的 $\cosh(1)-1$ 倍。为核对长宽比，将一端分为 $O(n^2/t^2)$ 块，每块直径至多 $t/32$。逐片用[分片次加](../../lee/series.md)，再锁到内外同心盒，以[环带上界](../../os/vector/twist.md)及假设统一控制。半径均小于横向半周长，没有自重叠。有限小 $t$ 可直接用均摊角差。

由 (3) 的单一首态项，$q-tE_q^{\mathrm p}(n)\le C n^2/t^2$。取足够大的固定 $A$，对 $q\ge4A^2$、$q\le n^2$ 取不小于 $An/\sqrt q$ 的最小偶数。可保证 $4\le t\le n$ 及右端至多 $q/2$，故 $E_q^{\mathrm p}(n)\gtrsim q^{3/2}/n$。余下有限多个荷用[热迹推出的一荷下界](../../continuity/winding.md) $n E_1^{\mathrm p}(n)\ge c$ 和整数凸性处理。这证明 (1) 及 (2) 的下界。

**临界上界。** 在 $\beta=\beta_\chi$，曲率有界时[自由柱的一荷上界](../../lee/series.md)给出 $m E_1^{\mathrm f}(m)\le C$，非标准边长取可嵌入的最大标准截面比较。放置 $q$ 个边长 $\lfloor n/\lceil\sqrt q\rceil\rfloor\gtrsim n/\sqrt q$ 的方块，各一荷，得 (2)。

## 无条件的边界误差与相邻加倍

对任意固定 $\beta>0$，任意 $q\in\mathbb Z$ 及 $n\ge4$，
$$
 \left|\log\lambda_q^{\mathrm p}(n)
        -n^2[p_\infty-I(q/n^2)]\right|\le C_\beta n .                  \tag{4}
$$
相同估计适用于自由横截面。常数一致到任意大荷。

为证此式，固定实数 $u$，在每层的时间转移中使用 $K_u=e^{uQ}K$，正自伴有界。把两个截面的横向边相接，层内指数增加 $V$，转移变为 $e^{V/2}K_u e^{V/2}$，因 $V$ 保持整体荷。正反两向用算子范数，得对数范数改变至多 $\|V\|_\infty$，与 $u$ 无关。把边长 $N$ 的大自由截面平铺成边长 $n$ 的方块，$N$ 取 $n$ 的倍数。切断和补周期的横边总数为 $O(N^2/n)$，不相连时范数相乘。固定 $u$ 送 $N\to\infty$ 得
$$
 \left|n^{-2}\log\|K_u(n)\|-(p_\infty+g(u))\right|\le C_\beta/n .
$$
大自由截面的极限由[体化学势](../../lee/potential.md)得到，任意边长和标准边长可用同一边界估计补一条有界宽度余条。逐荷的对数范数是 $\log\lambda_q(n)+uq$，$\log\lambda_q(n)$ 关于整数 $q$ 凹。因此对上式两边作凸共轭即得 (4)。

若给定序列再满足 $q_j/n_j^{4/3}\to\infty$，则 (1) 还等价于
$$
 \boxed{\quad\liminf_j \frac{n_j}{q_j^{3/2}}
 \log\frac{\lambda_{q_j}^{\mathrm p}(2n_j)^{1/4}}
              {\lambda_{q_j}^{\mathrm p}(n_j)}>0 .\quad}                \tag{5}
$$
这里只把横向边长加倍一次，仍取相同的荷。写 $x=q/n^2$，按 (4)，(5) 内对数等于 $n^2[I(x)-I(x/4)]+O_\beta(n)$，并有 $E_q^{\mathrm p}(n)=n^2 I(x)+O_\beta(n)$。因 $I(0)=0$ 且 $I$ 凸，括号介于 $3I(x)/4$ 与 $I(x)$。假设恰保证 $n=o(q^{3/2}/n)$，故 (5) 与 (1) 的相对谱判据等价。同一结论也适用于自由首值。对固定荷，这个误差没有该精度，应使用[允许固定放大倍数的另一判据](absolute.md)。

## 只读相邻两荷

对自由或周期截面均记 $d_k(n)=E_k(n)-E_{k-1}(n)$，
$\gamma_k(n)=d_{k+1}(n)-d_k(n)$。整数凸性与[倍荷界](../../continuity/winding.md)给出
$$
 \frac{E_q(n)}q\le d_q(n)\le d_{q+1}(n)
 \le\frac{E_{2q}(n)-E_q(n)}q\le\frac{3E_q(n)}q.                        \tag{6}
$$
因此 (1) 也等价于
$$
 \liminf_j\frac{n_j}{\sqrt{q_j}}
        \log\frac{\lambda_{q_j-1}(n_j)}{\lambda_{q_j}(n_j)}>0 .
$$
每个截面只用相邻两个首值，既不要求零荷基态的绝对归一化，也不要求把周期边切开。

在 $\beta=\beta_\chi$，(1) 还等价于存在某个固定整数 $D\ge2$ 使
$$
 \liminf_j\frac{n_j}{\sqrt{q_j}}
       \sum_{k=q_j}^{Dq_j}\gamma_k(n_j)>0 .                             \tag{7}
$$
确实，由 (2)、(6)，若曲率有界，则
$$
 n_j(d_{D q_j+1}-d_{q_j})\ge
 (c\sqrt D-3C)\sqrt{q_j}
$$
对每个固定 $D$ 及所有充分大 $j$ 成立。反向 (7) 给出 $d_{Dq_j+1}$ 的所需下界，改用荷序列 $Dq_j+1$ 即可。由[荷扇区谱隙](../../large-charge/gap.md)，在此条件下把 (7) 的 $\gamma_k$ 换成各扇区激发隙 $\Delta_k$ 仍有同一下界。仅知道 $\Delta_k$ 的下界不能通过该比较反推 (7)。
