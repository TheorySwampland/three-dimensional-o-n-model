# 每个含正比例可用尺度的长区间都增加二荷费用

**研究推导，待复核。** 采用[预选半径](cost.md)的三维临界自由 XY、$R_j=2^{m_j}$、$w_j=W_{R_j}=R_j^3 K(R_j e_1)$。固定 $q=e^{-\nu}\in(0,1)$，其中 $\nu$ 不超过该文 (1)、(5)、(6) 的各个指数。记
$$
             L_0=1,\quad L_j=\min(L_{j-1},\,w_j^{-1}+q L_{j-1}),
                          \qquad h_j=-\log L_j .
$$
由[任意选层的最小值 (2)–(3)](../arm/ledger.md#将所有子集同时计入)，$h_j$ 非降，$w_j\gtrsim e^{h_j}$。若 $w_j^{-1}\ge(1-q)L_{j-1}/2$ 则称 $j$ 为保留指标，此时 $w_j\asymp e^{h_j}$。

对每个 $\gamma>0$，存在 $\eta>0$ 和 $C<\infty$，使
$$
 \boxed{\quad
    h_k-h_i\ge\eta(k-i)-C
      \qquad (0\le i<k,\quad k-i\ge\gamma(m_k-m_i)).
 \quad}                                                             \tag{1}
$$
取 $m_0=0$。特别，若 $i$ 是保留指标且上述密度成立，则
$$
            W_{R_k}/W_{R_i}\gtrsim_\gamma(R_k/R_i)^{\eta'}             \tag{2}
$$
对某个固定 $\eta'>0$；右端的 $k$ 不必保留。取 $i=0$ 则重得[所有充分大半径的盒和幂下界](power.md)。

## 在任意长段中选择母根

反设有一列 $[i,k]$ 满足密度条件，$N=k-i\to\infty$ 而 $h_k-h_i=o(N)$。将[母根选取 (4)–(6)](../arm/ledger.md)的证明用于这段。具体地，以 $m_{i+l}-m_i$ 及 $h_{i+l}-h_i$ 代替原序列，$1\le l\le N$，保留指标仍按原定义。证明只用到 $m_k-m_i\le N/\gamma$、$h_k-h_i=o(N)$、两项非降及
$$
   \#\{\text{任意子段内未保留指标}\}
           \le C\,(\text{该段上 } h \text{ 的总增量}),
$$
不要求 $h_i$ 有界。事实上由两侧最大函数删去至多小比例的根，得到距左端至少 $cN$ 且仍在段内的保留根 $n$，对一切 $i\le l\le k$ 有
$$
       |m_l-m_n|\le C_0 |l-n|,\qquad
           |h_l-h_n|\le\epsilon_N|l-n|,\qquad \epsilon_N\to0 .
                                                                    \tag{3}
$$
还可以要求该文 (6) 的配对半径条件。该证明在这里对 $[m_i,m_k]$ 中保留点的间隙求和，总长度仍为 $O_\gamma(N)$。

置 $R=R_n$。每个固定的向内偏移 $j>0$ 有
$$
     1\le m_n-m_{n-j}\le C_0 j,\qquad
        c\le W_R/W_{R_{n-j}}\le C                                    \tag{4}
$$
对充分大的 $N$ 成立，末式常数与固定的 $j$ 无关。因为任何未保留指标都有固定正增量，按 (3)，固定长的邻域内最终全都保留。再取子列使各有限段的整数间距最终固定。该文 (6) 及末节在这段上给出[单侧时间输入](clock.md#一个可取的输入)所需的两档半径。于是[单侧时间 (1) 及无权迟返 (2)](clock.md)均成立。下文的第 $j$ 级用 $s_j=R_{n-j}$，不必限定为这些配对半径。

## 较早历史只用完整时间

取[相遇事件 (2)](cost.md#半径序列)的 $P,E_R$ 及交点集 $\mathcal I$。固定 $m,p$，对第 $m+1,\ldots,m+p$ 级的格块，查两桥完整时间是否都达到 $(u/2)\Gamma_{s_j}$。若有交点在这些级内从未共同达标，可以再用全部更早指标 $1,\dots,n-m-p-1$ 的**任意子集**继续查。对这一事件应用[首次共同达标 (5)–(6)](cost.md#按首次共同达标收费)，只计继续查的收费和末项。取达到 $L_{n-m-p-1}$ 的子集，得到
$$
 \begin{split}
  &P\{E_R,\ \exists i'\in\mathcal I
              \text{ 在所查的 }p\text{ 级都不共同达标}\}\\
  &\hspace{22mm}\le C w_n q^p L_{n-m-p-1}
             \le C q^p e^{\epsilon_N(m+p+1)}.                     \tag{5}
 \end{split}
$$
末步用 (3) 与 $n$ 保留。这里 $N$ 只要对所给 $m,p$ 足够大。没有把 $w_n$ 当作 $e^{o(N)}$。

对每个固定 $r>0$，取固定 $m$ 使 $2^{-m}<r$。一座被查格块最多包含一枚间隔至少 $rR$ 的点。按同一方法对全部先查及继续查的格块个数、末项交点个数求和，所需积分至多
$$
                C w_n L_{n-m-1}\le C e^{\epsilon_N(m+1)}.
$$
即从 $m+1$ 起直接用达到最小值的子集。故有[相遇集打包 (2)](sequence.md#整个相遇集的打包)，常数不随 $r$ 变化。

## 一定有一对同格标记

如[分开不同相遇位置](chronology.md#隔开不同位置的相遇)，可再取一次子列和固定的 $\sigma,d_0>0$，使对任何充分大的固定 $m$，下列事件的质量下极限至少为 $4d_0$，
$$
     E_R,\qquad
     \forall i',i''\in\mathcal I,\qquad
            |i'-i''|<2^{-m}R\ \text{或}\ |i'-i''|>8\sigma R .
                                                                    \tag{6}
$$
取固定 $p$ 使 (5) 的上极限小于 $d_0$。在 (6) 下，对第一条桥取时刻 $v$，位置 $x$；第二条取时刻 $v'$，位置 $y$。记
$$
     I_j(F)=\frac{1}{\Gamma_{s_j}^2}
      \int\!\!\int\!\!\int
          \mathbf1_{\{D(x),\,|x-y|\le s_j\}} F\,dv\,dv'\,dP ,
$$
其中 $D(x)$ 是 $|x|\le2 C_*R$ 及四个端点到 $x$ 的距离都在 $[c_*R/2,3 C_*R]$。置 $F_j$ 为 (6) 且 $\operatorname{dist}(x,\mathcal I)\le s_j$。则
$$
          \liminf_N\sum_{j=m+1}^{m+p}I_j(\mathbf1_{F_j})
                                  \ge 3d_0(u/2)^2.                 \tag{7}
$$
确实除去 (5) 后，任选一个交点及其某个共同达标格，分别取两条路在此格中的**全部**停留时间。标记可以在完全不同的游程，式 (7) 未对此作要求。格宽小于 $2^{-m}R$，故上述位置要求成立。

给任意充分小的固定 $\lambda>0$，$\lambda<\sigma/100$。在 $F_j$ 上，每个交点到 $x$ 的距离或至多 $2^{1-m}R$，或超过 $7\sigma R$。删去两路各自从标记向任一方走远 $\lambda R/3$ 后还命中本标记 $3\cdot 2^{-m}R$ 盒的情况。相应费用有
$$
  \lim_{m\to\infty}\limsup_N
       \sum_{j=m+1}^{m+p} I_j(\mathbf1_{\{\text{发生上述迟返}\}})=0 .
                                                                    \tag{8}
$$
事实上按固定多个小盒分别放宽两端窗。发生迟返的一路用[无权迟返 (2)](clock.md)，另一路在相应盒内按[逐点一访 (3)](cost.md#标记下尾)积分至多为 $C s_j^3 b_R$。故只多出 $C\Gamma_R s_j^3 b_R/\Gamma_{s_j}^2=C W_R/W_{s_j}$ 的系数，由 (4) 有界。第二路迟返时也可交换两路，因 $|x-y|\le s_j$，只须把 $D(x)$ 中的间隔略微放宽。

记 $\mathcal J$ 为[移动标记 (5)](power.md#一团的所有相遇都能留在首段)的收费集，取共同中心 $x$ 及 $L=\lfloor\lambda R\rfloor,\ S=\lfloor\sigma R\rfloor$。对充分大的 $m$，删去 (8) 后，近处交点的每次到访都在两桥各自首达 $\partial Q_L(x)$ 以前，远处交点均在 $\partial Q_S(x)$ 以外，故 $\mathcal J=\varnothing$。

## 最后仍只须两处宏观标记

因此任意上述 $\lambda$ 都有
$$
     \liminf_{m\to\infty}\liminf_N
         \sum_{j=m+1}^{m+p} I_j(\mathbf1_{\{\mathcal J=\varnothing\}})
                               \ge 3d_0(u/2)^2.
$$
反之，由[单侧时间 (1)](clock.md)、[全程小盒时间 (3)](pairing.md#只在指定半径用二荷历史)及[反向配偶上界 (2)](../virial/couple.md#结论)，按[反向平方](power.md#反向项不容许这一团)的证明，对给定 $\varepsilon>0$ 可取 $\theta,\tau_*>0$，使对一切充分小的 $\lambda$ 及充分大的固定 $m$，
$$
   \limsup_N\sum_{j=m+1}^{m+p}I_j(\mathbf1_{\{\mathcal J=\varnothing\}})
       \le C p\left[\varepsilon+
              \lambda^{\epsilon_0}\theta^{-C_0'}(1+1/\tau_*)\right].
$$
确实 $s_j$ 仅影响第二路的标记位置数和归一，两者合计的费用仍是 (4) 中的比值。此次的首达前时间用 $h=\sigma/2$，故 $\theta,\tau_*$ 都不依赖 $\lambda,m$。先取 $\varepsilon$ 再取 $\lambda$ 便得到矛盾，证明 (1)。
