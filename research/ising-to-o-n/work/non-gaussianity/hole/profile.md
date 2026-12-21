# 不预设上指数时的纪录稀疏障碍

**研究稿，待复核。** 取[逐段分摊](layer.md)的三维临界 XY、假设 W 及深窗 $K_0$。这里不先假定 $p_+=3/2$。只假定存在 $b_0<\infty$ 使
$$
                     \liminf_R D_R/(\log R)^{b_0}<\infty .
$$
给定 $b>\max(b_0,0)$，仍可取[相邻放大比的转折列](scale.md#选择转折列) $R=2^L$，满足
$$
 \begin{gathered}
 \limsup S_{2R}/S_R\le\sqrt8,\qquad
 \liminf S_{4R}/S_{2R}\ge\sqrt8,\qquad D_R/\mathcal B_R\lesssim 1/L,\\
              D_R\lesssim L^b,\qquad
              D_{2^i}\gtrsim D_R(i/L)^b\quad (1\le i\le L).
 \end{gathered}                                                     \tag{1}
$$
确实，$S_{2^i}^2/(2^{3i}i^b)$ 的新低趋零。不能从某个新低开始一直按固定几何比例下降，否则 $X_r\lesssim r^{3/2-\epsilon}$ 在所有充分大的半径成立，按[临界折叠下界](../../sector/fold.md)不可能。这里取小的固定 $0<\epsilon<1/2$，利用 $g(r)\lesssim X_r/r^3$ 估计 $1+\sum_{j\le r}jg(j)\lesssim r^{1/2-\epsilon}$ 即得矛盾。其余选点和[卷积比较](scale.md#选择转折列)均无需上指数假设。

## 两个推论

记 $\mathcal R$ 为[下降纪录](../../large-charge/rootring.md)的二进指标，即 $2^{5i/2}g(2^i)$ 不小于此前所有值，且 $g(2^{i+1})\le2^{-13/10}g(2^i)$。在 (1) 的同一列上，记
$$
        Z_R=A_R\limsup_{\rm box}\mathbb E C_+(F\cap R K_0).
$$

* 有只依赖 $b$ 和模型的 $\xi>0$，使 $p_+\le 3/2+\xi$ 时 $Z_R\lesssim 1/L$。这里并未证明 $p_+$ 落在此范围内。
* 无论上指数为何，如果 $\limsup Z_R>0$，那么沿子列有
$$
        \sqrt L\le J\le L/128,\qquad
             \#(\mathcal R\cap[J,4J])\le C .
                                                                    \tag{2}
$$
  上界是指数区间内的实际纪录个数。该结论可把 $1/2$ 次幂换成任何固定的 $1-\delta$，$0<\delta<1/2$，常数可依赖 $\delta$。特别是若 $\#(\mathcal R\cap[J,4J])\to\infty$，则 $Z_R\to0$，不要求有正密度。

因此在存在对数幂有界子列的范围内，若不能在转折尺度做低代价修正，必须既有严格的增长上指数增益，又存在整段下降纪录数有界的区间。若修正代价趋零，仍须处理[正源延拓](../../large-charge/positiveobstacle.md)的另一项。

## 允许去掉少数纪录邻域

先取 $J_1=\lceil\sqrt L\rceil$，以 $4096$ 倍放大，直到 $J_s\le L/128<J_{s+1}$。固定 $D>4b+12,\ q=2\epsilon<4096^{-2D}$，据[任意倍率的条件试验 (4)](scale.md)选定 $m,d,\theta$。取 $\ell=\lceil\log_2 d\rceil$。每一段 $J=J_j$ 按如下方式计量。记 $I_J=\mathcal R\cap[J,4J]$，定义
$$
 V_J=\min_{\substack{T\subseteq I_J\\ \#T\le m-1}}
       \sum_{\substack{i\in I_J\\ |i-t|\ge\ell\ \forall t\in T}}
                                    D_{2^i}.
$$
当 $V_J>0$ 时，逐次从 $I_J$ 中按 $D_{2^i}$ 正比抽取指标，每抽一次就禁止距所抽指标小于 $\ell$ 的位置，直至抽满 $m$ 个。每一步分母都至少是 $V_J$，且按大小排序后符合 (4) 的间距条件。此处 (4) 所在文的条件命中估计本身只用 W 及各所选壳的纪录条件。特别是 $m,d$ 的选择与本页尚待考察的 $p_+$ 无关。

把根前缀扩大至 $2^{32J}$，如[分段选壳](scale.md#分开选择多个高权壳)计算各纪录是否成功。若样本中该段所有成功纪录的总权低于 $V_J/(2m)$，上述抽取在每一步抽中成功纪录的概率至多 $1/(2m)$，故至少一半概率全部失败。将 (4) 对随机有序半径平均，便知[逐段分摊的低分估计 (2)](layer.md)仍对门槛 $T_j=c V_{J_j}$ 成立，$c>0$ 固定足够小。只要各段 $V_{J_j}>0$，同文的邻点计费和去偏给
$$
 \boxed{\quad
 Z_R\lesssim D_R L^{-D/2}
      +\sum_{k=0}^{s-1}
        \frac{D_R}{V_{J_{s-k}}}\left(q^{k/2}+L^{-D/2}\right).
 \quad}                                                            \tag{3}
$$
各段门槛无须满足单调关系。若某段 $V_{J_j}=0$，则它的纪录数已不超过 $(m-1)(2\ell-1)$。

令 $N=\min_j\# I_{J_j}$。当 $N>2m(2\ell-1)$ 时，由 (1) 得 $V_{J_j}\gtrsim N D_R(J_j/L)^b$。代入 (3) 作几何求和得 $Z_R\lesssim L^{b-D/2}+1/N$，这就证明了 (2)。将 $J_1$ 改为 $\lceil L^{1-\delta}\rceil$ 时，只需先减小 $q$ 使 $q<4096^{-2D/\delta}$，由首末两段的指标比即有 $q^{s/2}\lesssim L^{-D/2}$，其余估计不变。

## 保留一个严格的上指数区间

仍用 $J_1=\lceil\sqrt L\rceil$ 时的 $m,d$。取
$$
         \tau=\frac1{4m},\qquad \eta=\frac{\tau}{100},\qquad
                             \xi=\eta/2 .
$$
若 $p_+\le3/2+\xi$，则 $h_i=2^{3i/2}g(2^i)$ 满足
$$
                        c 2^{-\eta i}\le h_i\le C 2^{\eta i}.         \tag{4}
$$
上界由上指数定义，反向由前述折叠下界。每个 $[J,4J]$ 内取 $m$ 段 $[\alpha_u J,\beta_u J]$，其中 $\alpha_u=1+2(u-1)/m,\ \beta_u=\alpha_u+1/m$，$1\le u\le m$。这些段有间距 $J/m$。对任一段 $[\alpha J,\beta J]$，[选壳比较 (6)](scale.md)在 (4) 下仍成立。具体地，

* 对 $(\alpha+\tau)J\le i\le(\beta-\tau)J$，卷积 $\sum_{j\le i}2^{-3(i-j)/2} h_j$ 中 $j<(\alpha+\tau/2)J$ 的部分至多 $C2^{(-3\tau/4+4\eta)J}$，而 $h_i\gtrsim 2^{-4\eta J}$。
* 所余 $j$ 的最近左侧历史纪录指标 $k$ 必不小于 $\alpha J$，否则 $h_j\le2^{-(j-k)}h_k\lesssim2^{(-\tau/2+4\eta)J}$，与 (4) 矛盾。
* 向右推进到首个下降纪录时，若越过 $\beta J$，将连续至少 $\tau J-O(1)$ 步各放大 $2^{1/5}$ 倍，与 (4) 及 $\tau/5>8\eta$ 矛盾。

因此每一段的下降纪录总权至少为 $c_m D_R J(J/L)^b$。去掉至多 $m-1$ 个半径为 $\ell-1$ 的指标邻域后，至少还完整保留一段，故 $V_J\gtrsim D_R J(J/L)^b$。代回 (3)，如[逐段分摊](layer.md#求和)求和得 $Z_R\lesssim L^{-1}$。由[非负纠正](../../large-charge/boxcapacity.md)可对固定非负试探势使用同一上界。
