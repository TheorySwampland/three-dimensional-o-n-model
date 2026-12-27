# 用次幂亏损的首次到达取得全部普通相对幂

研究推导，待复核。取[四分量真实无序带 (A)](interior.md#结论)的好参数。以[真表单根](aperture.md)、[分离相遇](link.md)、[普通纪录](track.md)的 $R_i=2^i,\ a_i=a_{i,N},\ D_i,\ z_i,\ x_i,\ J_i$。$z_i$ 是给定表亏损均值的负二进对数加固定常数，非负，增量绝对值至多 $B_0$。所有条件角图的分母按[终点窗](aperture.md#分母与结论)取。则有 $\epsilon>0$，
$$
 \boxed{\begin{gathered}
      \inf_i D_i>0,\qquad X_R\asymp R^3 g_R,\qquad
      (R/s)^{1+\epsilon}\lesssim g_s/g_R
                               \lesssim(R/s)^{3/2-\epsilon},\\
                        d_R/d_s\lesssim (s/R)^\epsilon
                                  \qquad(1\le s\le R).
 \end{gathered}}                                                     \tag{1}
$$
此页 $d_R=b_R/g_R$ 是[真二荷比](history.md#结论)。任意普通磁场聚点均非高斯。另有任意固定 $h_0\ge2$，
$$
           \boxed{\quad \sup_N\ \sup_{N/h_0\le i\le N} a_{i,N}<\infty .\quad}
                                                                    \tag{2}
$$
因此在 $\lambda$ 概率至少 $1-O(2^{-10N})$ 的事件上，$[R_N^{1/h_0},R_N]$ 内所有合格中心和端点均有[两任意弱端的命中 (2)](aperture.md#分母与结论)和内端比较 (4) 的常数上盖。这里的单根仍然限于**零场普通链**。

与[用亏损修正纪录](../../../ising-to-o-n/work/xy-cft/aperture/drift.md)的区别是 $a$ 依赖顶格距，且[向外放大](amplify.md#次幂量级的条件四阶亏损向外严格放大)一开始只在 $D_i\ge R_i^{-o(1)}$ 的列上可用。因此先在亏损向零的一次下降途中，选一处已经满足这个下界的纪录。

## 纪录处的矛盾

固定 $h$ 足够大，$\tau,\eta,\sigma$ 取[终点纪录](track.md#结论)的常数，$\sigma$ 取得足够小使 $J_i^\star(4\sigma)=o(i)$。在 $N/h\le i\le N$ 记
$$
                S_i=a_i+\alpha z_i,\qquad
                     0<\alpha B_0<\eta/2 .
$$
设 $p<n,\ J_p=0$，且在 $[p,n]$ 有
$$
     S_n\ge S_i-\theta_N(n-i),\qquad
       \theta_N\to0,\quad n-p\to\infty,\qquad
                      J_p^\star(4\sigma)=o(n-p) .                 \tag{3}
$$
则沿这列 $n$，
$$
       J_n^\star(\sigma)\le C,\qquad
              \text{不可能有 } z_n\to\infty\text{ 且 }z_n=o(n).
                                                                    \tag{4}
$$
确实 $a_n\ge a_i-\eta(n-i)$，由[全部内端 (2)](track.md#结论)，从 $p$ 到 $n$ 已有三半加 $2\sigma$ 的上盖，$p$ 以前用 (3) 拼接即可。若 $z_n\to\infty$ 且 $z_n=o(n)$，则[条件亏损放大 (1)](amplify.md)给每个足够大固定 $k$ 有
$$
                        z_{n-k}-z_n\ge \sigma k                   \tag{5}
$$
在充分大的 $N$ 成立。任给足够大固定 $K$，取 $i\le n-K$ 最后一次 $J_i=0$，则 $K\le n-i\le C_1K$。因为
$$
   (1/2+\sigma-\tau)(n-i)-C
      \le x_n-x_i-(1+\tau)(n-i)
      \le (1-\tau)K+C'
$$
用 $J_n^\star(\sigma)\le C$ 及 $n-K$ 以前的普通历史最大值。特别 $i\ge p$。故 (3)、(5) 给 $a_n-a_i\ge(\alpha\sigma-\theta_N)(n-i)$。在[从有界历史起算 (4)](track.md#从有界普通历史起算)取增长率 $\alpha\sigma/3$，再取 $K$ 充分大，矛盾。所用 $k$ 只在固定有限集内变化。

## 排除亏损的指数下降

断言
$$
                              z_N=o(N).                             \tag{6}
$$
若有子列 $z_N\ge cN$，先在 $[2N/h,N]$ 取得 $p$ 满足
$$
        J_p=0,\qquad z_p=o(N),\qquad N-p\gtrsim N .
$$
说明存在性。在 $[3N/h,N]$ 上取根的平稳极限，若无[有限普通历史的非高斯部分](altitude.md#两种固定块的估计)，则该区间的 $x$ 平均增量为二。具体将两端移至附近 $J=0$ 处，只需 $o(N)$ 档，由[一次幂余量 (5)](ceiling.md#从盒和到每个点)。右端有 $a\ge-C$，左端有 $a\le o(N)$，按[有限块平均](altitude.md#有限块的平稳平均)用于 $\widehat a=a-W$ 及[第二历史的扣费](ceiling.md#只有高斯和无界历史的尾区间)即得。这里 $h$ 足够大，与[严格上幂](seal.md)给 $x_N\le(2-\epsilon)N+C$ 冲突。因此有正质量非高斯根，存在 $l\in[3N/h,N]$ 使 $D_l\ge d_*>0$，取其前最近的 $J_p=0$。$l-p=o(N)$，由 $z$ 增量有界及 $z_N\ge cN$ 即得要求。

选 $M_N\to\infty,\ M_N=o(N)$，使下列量均为 $o(M_N)$，
$$
       z_p,\quad J_p^\star(4\sigma),\quad
        \max_{N/h\le i\le N} a_i^+,\quad
       \text{与该区间相交的相邻普通纪录间距的最大值}.
$$
这些量都是 $o(N)$，第三项由[校正单根次幂](aperture.md#分母与结论)。从 $p$ 向上首次有 $z_j\ge M_N$ 时，改到随后最近的 $J_l=0$ 处，$l-j=o(M_N)$，故 $z_l=M_N+o(M_N)$ 且 $l\le N$。最后一点用 $z_N\ge cN$ 及增量有界。于是 $a_l\ge-C$，而 $[p,l]$ 上的 $z_i$ 均至多 $M_N+o(M_N)$。

取 $[p,l]$ 中 $S_i$ 最大处 $n$。有
$$
                z_n=M_N+o(M_N),\qquad n-p\gtrsim M_N .
$$
上式来自 $S_n\ge S_l\ge\alpha M_N-o(M_N)$ 及 $\max a_i^+=o(M_N)$。所以满足 (3)，违反 (4)。这证明 (6)。此处没有在亏损已为负幂小的尺度做重叠替换。

## 同一批好表中的大纪录

现在证明 $S_i$ 于 $N/h_0\le i\le N$ 一致有上界。$h$ 可先取得大于 $10h_0$。反之取 $n_0$ 在该范围，$S_{n_0}\to\infty$。取 $p\in[n_0/3,n_0/2]$ 为 $J_p=0$ 的一处。由 (6) 和单根次幂界，$\sup_{[p,n_0]} S_i^+=o(N)$。故可取 $\theta_N\downarrow0$ 使 $\theta_N N$ 比该量大任意多倍。在 $[p,n_0]$ 取 $S_i+\theta_N i$ 最大处 $n$，则 $n_0-n=o(N)$，$S_n\ge S_{n_0}$，满足 (3)。由 (4)、(6)，$z_n$ 有界，故 $a_n\to\infty$。第二次再用 (3) 得
$$
           a_n-a_i\ge-O(1)-\theta_N(n-i)\qquad(p\le i\le n).       \tag{7}
$$

取 $K=\lfloor a_n/20\rfloor$，到 $n-K$ 以前最后一次 $J=0$ 处 $m$，$T=n-m\asymp K$。这是 (5) 以下所用的同一历史计算，且 $K=o(N)$。由 (7) 满足[从普通纪录走到近纪录 (6)](track.md#从一处-j0-走到近纪录)的高 $a_n$ 情形，故
$$
       x_n-x_m=2T-o(T),\qquad
       \#\{m<j\le n:D_j>c\}=o(T)\quad(c>0\text{ 固定}).             \tag{8}
$$
第二项由经验极限高斯及同窗亏损判别；在 $J$ 有界处对应窗矩在经验表上连续，$J=\infty$ 无质量。

取充分小固定 $\lambda_0>0$，则在 $[n-\lambda_0 T,n]$ 除去 $o(T)$ 档均有 $J_j^\star(\sigma/2)\le M$，$M$ 固定。确实 $i<m$ 的历史由 $J_n^\star(\sigma)\le C$ 及 $x_n-x_j\le2(n-j)+C'$ 支配，取 $\lambda_0$ 小即可。对 $m\le i\le j$ 令 $B_j=\max_{m\le l\le j}(2l-x_l)$。$0\le B_j-(2j-x_j)\le C'$，且 $B_n-B_m=o(T)$。故对超过门槛的每个 $j$，有 $B_j-B_i\ge(1/2-\sigma/2)(j-i)$，$i<j$。从最右见证起每次跳过一整段，所有这些不交段的总长度为 $o(T)$。

在 $[n-\lambda_0 T,n-\lambda_0 T/2]$ 取 $i$ 使 $J_i^\star(\sigma/2)\le M$。用 (6)、(8) 和[向外放大 (1)](amplify.md)，对某个充分大固定 $k$，除 $o(T)$ 档外 $i<j\le n$ 有 $z_{j-k}-z_j\ge \sigma k/2$。否则沿违反列取 $D_j\to0$ 即矛盾。例外项仍至少为 $-B_0 k$。求和用增量有界得
$$
       k(z_i-z_n)+O(k^2)\ge(\sigma k/2)(n-i)-o(T) .
$$
代回 (3) 得 $a_n-a_i\gtrsim n-i$，与[有界 $J_i$ 起点](track.md#从有界普通历史起算)矛盾。故 $S$ 上界成立。$z$ 非负，推出 (2)。

## 传到全格距

由 (2) 和[见证 (1)](aperture.md#分母与结论)，相邻 $J=0$ 处的 $a$ 上下有界，所用表取末指标为 $N$。两处间距先由[一次幂余量](ceiling.md#从盒和到每个点)知为 $o(N)$，故在同一固定 $h_0$ 范围。由[中间空白 (7)](track.md#补齐所有内端)间距其实有固定上界。因此所有 $J_i$ 有界。$a_{N,N}$ 有下界，由 $S$ 上界知 $z_N$ 有界。这就得到 $\inf D_i>0$，每个磁聚点非高斯。

对 $N/h_0\le i\le N$，现有 $a_{i,N}$ 的共同上下界。$J=0$ 起点到右端的一切充分长区间都符合[近纪录容差](track.md#从一处-j0-走到近纪录)，左端移至相邻的 $J=0$ 处只付常数。得 $x_N-x_i\ge(3/2+c)(N-i)-C$。$i<N/h_0$ 的范围以绝对三半幂及 $x_i\le 2i+C$ 补足，预先让 $h_0$ 充分大。由[轴谱平坦则高斯 (7)](seal.md#近一次幂不可能)有普通盒和的严格相对上幂，否则 $S_{j+1}^{\rm ax}/S_j^{\rm ax}\to1$ 于某无界列，$S_j^{\rm ax}$ 为该处的轴谱量。于是 $g_R\asymp X_R/R^3$ 及 (1) 的普通相对幂均成立。

最后若 $V_j-V_i$ 在某个长度趋无穷的区间上平均趋零，该平稳表有界 $J$、全非高斯且 $v_0=0$ 几乎处处，违反[非高斯部分 (2)](top.md#结论)。故 $V_j-V_i\ge c(j-i)-C$。由[包络 (4)](refocus.md#保留在平移表中的量)得二荷比的相对上幂。非二进尺度用[普通历史及固定倍比较](history.md#结论)补齐，证得 (1)。
