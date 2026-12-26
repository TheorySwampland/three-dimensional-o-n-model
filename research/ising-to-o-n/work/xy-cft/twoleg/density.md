# 二荷增长纪录上的单根命中一致有界

**原格推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 和零场全格自由穷竭。写
$$
  X_s=\sum_{i\in Q_s}G_\infty(i),\quad
  u_s=X_s/s^3,\quad
  Y_s=\sum_{i\in Q_s}\langle z_0^2\bar z_i^2\rangle_\infty,\quad
  y_n=\log_2 Y_{2^n}.
$$
取 $L\ge10$，记 $A_L(s)\ge1$ 为[跨尺度比较 (1)](jump.md)的最优常数。也就是有限原格删弱图在 $Q_{Ls}$ 中完整，纵场 $h\ge0$ 支撑在外，$x$ 在外或边界上。$F_s$ 为 $Q_{3s}$ 上的均匀概率，$G$ 为本图撤场点积。对每个
$\max_{Q_{3s}} m_h\le f\le\sqrt{u_s}$、$f>0$，要求
$$
     \mu_{xh,h}\{\gamma\cap Q_s\ne\varnothing\}
              \le A_L(s) f\,G(x,F_s)/u_s .                          \tag{1}
$$
$\mu_{xh,h}$ 是实际横向路，未归一，总质量为 $m_h(x)$。

对 $0<\sigma<1$，记
$$
   \mathcal R_\sigma=\{n\ge0:\ y_n-\sigma n>
                 y_i-\sigma i\ (0\le i<n)\},\qquad
   D_n^\sigma=\max_{0\le i\le n}[\sigma(n-i)-y_n+y_i].
$$
这些量只用全格零场的二荷磁化率。

## 结论

任意 $\epsilon>0$ 下，
$$
 \boxed{\qquad
     A_L(2^n)\le C_{\sigma,\epsilon,L}\,2^{\epsilon D_n^\sigma},
       \qquad
     \sup_{n\in\mathcal R_\sigma} A_L(2^n)<\infty .
       \qquad}                                                     \tag{2}
$$
故充分小的固定 $\sigma$ 给一组**正下密度**的二进尺度，其上 (1) 可用同一常数，见[二荷正幂](../endpoint/power.md)。取任意固定 $0<c<C<\infty$，在 $c\,2^n\le s\le C\,2^n$ 也可用 (2) 的首式右端，另付依赖 $c,C$ 的固定因子。还可把 $f$ 的上限换为 $C'\sqrt{u_s}$，常数依赖固定的 $C'$。未假定全格距极限、柱曲率上界或磁场所有子列均非高斯。

## 从纪录往后走两种长度

先只证 $\mathcal R_\sigma$ 上的一致界。取 $\tau=\sigma/2$，$L'$ 取[单个二荷纪录](../column/record.md)及[跨尺度比较 (10)](jump.md#二荷纪录与空档)用于 $\tau$ 所需的充分大固定值。记 $a_n=\log_2 A_{L'}(2^n)$。对每个充分大的 $m\in\mathcal R_\tau$ 可用以下两式，常数与 $m$ 无关。

* 固定 $0<\delta<1/6$。取整数 $d_0$ 充分大。对每个 $d\ge d_0$，[跨尺度比较 (11)](jump.md#二荷纪录与空档)给
  $$
         a_{m+d}\le\max\{7d,\ a_m-\delta d\}.                       \tag{3}
  $$
  这里 $m+d$ 无须是纪录。
* 任给 $\eta>0$，存在 $C_\eta$，对所有 $d\ge d_0$ 有
  $$
                 a_{m+d}\le a_m+C_\eta+\eta d .                    \tag{4}
  $$
  这是[单根首越的长段筛选 (12)](../column/height.md#从一个有普通历史的半径开始)从任一超一次历史起步的结论。确实 $m\in\mathcal R_\tau$ 给出 $X_l/X_{2^m}\lesssim_\tau(l/2^m)^{(3+\tau)/2}$ 于所有 $1\le l\le 2^m$，见[同列的两个性质](../winding/record.md#同一列的两个性质)。故所引结论的起点条件统一成立。

强调 (4) 需要**从 $m$ 起步**，只知道从零起步的 $a_n=o(n)$ 还不能消除长空档。也可直接在所引证明中反设 $a_n-a_m\ge 2\eta(n-m)$，在 $[m,n]$ 上最大化 $a_j-\eta(j-m)$。最大点 $j$ 满足 $a_j-a_i\ge\eta(j-i)$ 于 $i\in[m,j]$，由[网格覆盖 (5)](jump.md#局部要求与结论)及滑动红外，$j-m\gtrsim_\eta n-m$。所引证明的超一次回看对 $i\ge m$ 由这一局部纪录得到，对 $i<m$ 接上 $m$ 的历史。把该证明的末段长度改用 $j-m$ 的固定小倍数即可。

于是可先固定任意小的 $\eta>0$，再取 $M\ge d_0$ 足够大使 $\eta M\ge C_\eta+\delta d_0$。由 (3) 用于 $d\le M$、(4) 用于 $d>M$，合得
$$
      a_{m+d}\le
       \max\{7M,\ a_m+2\eta d-\delta d_0\}\qquad(d\ge d_0).         \tag{5}
$$
长空档也能扣去一次 $\delta d_0$，其余增长按斜率 $2\eta$ 计。

## 每一段后缀都足够

记 $H_k=\max_{0\le i\le k}(y_i-\tau i)$。在 $n\in\mathcal R_\sigma$ 时，对全部 $l\le n$ 有 $H_n-H_l\ge(\sigma-\tau)(n-l)$。单步增量有固定上界，正增量处必属 $\mathcal R_\tau$，故
$$
      \#\big(\mathcal R_\tau\cap(l,n]\big)\ge c_\sigma(n-l)
                   \qquad(0\le l\le n).                            \tag{6}
$$
这是[向内的纪录计数](../winding/prefix.md#每段向内区间都可选层)。这里 $c_\sigma$ 与 $d_0,M,\eta$ 都无关。

固定 (5) 的最小适用起点 $m_*$。从 $r_0=n$ 开始，倒选 $r_{j+1}$ 为在 $[m_*,r_j-d_0]$ 中最大的 $\mathcal R_\tau$ 指标，直到无可选指标，末项记为 $r_J$。对每个已有的 $r_j$，$(r_j,n]$ 中的每个 $\mathcal R_\tau$ 指标都在某个 $(r_i-d_0,r_i]$ 中，$0\le i<j$，由倒选的最大性。故 (6) 给
$$
                         j d_0\ge c_\sigma(n-r_j).                  \tag{7}
$$
取 $2\eta<c_\sigma\delta$，这一步可在选 $M$ 前完成。对任意一段从 $r_j$ 到 $n$ 的加法项，(7) 给出
$$
      \sum_{i=0}^{j-1}\big[2\eta(r_i-r_{i+1})-\delta d_0\big]
                    \le -(c_\sigma\delta-2\eta)(n-r_j)\le0 .
$$
依次展开 (5)，任一项从 $7M$ 或 $a_{r_J}$ 开始，后面接的正是一段这样的和。所以 $a_n\le\max\{7M,a_{r_J}\}$。若适用的 $\mathcal R_\tau$ 指标非空，$r_J$ 小于其中首个指标加 $d_0$。若为空，则 $\mathcal R_\sigma$ 也只有有限个指标。由[固定半径的有限性](grid.md#纪录)，两种情形都给出一致上界。

## 改变倍率与局部历史误差

前两节已对每个 $0<\sigma<1$ 给出某个足够大的 $L'(\sigma)$ 上的纪录结论。现固定 $L\ge10$ 及 $s\in[c\,2^n,C\,2^n]$。选固定大整数 $b$，使得 $s/2^{n-b}$ 足以用网格覆盖，从 $L$ 改为 $L'(\sigma/2)$，并使 $C'\sqrt{u_s}\le\sqrt{u_{2^i}}$ 于全部 $i\le n-b$，后者用[滑动红外](../../infrared/scale.md)。$n<b$ 只有有界半径。令 $j$ 为 $n-b$ 以前最后一个 $\mathcal R_{\sigma/2}$ 指标，允许等号。则
$$
  (\sigma/2)(n-b-j)\le D_{n-b}^\sigma
             \le D_n^\sigma+C_\sigma b .
$$
左式由 $y_{n-b}-y_j\le(\sigma/2)(n-b-j)$，右式由 $y$ 的单步增量有界。$j$ 本身的 $A_{L'(\sigma/2)}(2^j)$ 已一致有界。再从 $j$ 起步用 (4) 的同一长段结论，取斜率小于 $\epsilon\sigma/2$，得到
$$
         \log_2 A_{L'(\sigma/2)}(2^{n-b})
                        \le C_{\sigma,\epsilon,b}+\epsilon D_n^\sigma .
$$
最后从 $2^{n-b}$ 用一次[网格覆盖及改变完整倍率 (2)](../column/height.md#带参数的纪录)到 $s$，固定倍率费用进常数。该覆盖直接保留同一个 $f$，故前述扩大后的上限可用。证得 (2) 和所有固定倍率的说法。

若只有未知间距的若干超一次增长纪录，(6) 的每一段后缀计数可以失效。此时 (4) 仍能给长空档的斜率任意小，尚未由此得到任意半径的一致上界。
