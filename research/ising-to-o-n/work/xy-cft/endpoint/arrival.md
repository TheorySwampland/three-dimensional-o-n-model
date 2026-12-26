# 三半端点下普通桥的时间标记与迟返

**条件推导，待复核。** 三维零场最近邻自由 XY 取 $\beta_\chi$。只假设有[非零全格距磁极限](../normalization.md)，反设真二荷维数 $D_2=3/2$。记
$$
   g_s=s^{-3}\sum_{Q_s}G(0,x),\qquad b_s^2=E[z_0^2\bar z_{s e_1}^2],
       \qquad \Gamma_s=s^3 b_s,\qquad W_s=s^3 b_s^2,\qquad
                  w_s=\sqrt{W_s}.
$$
这里的 $g_s$ 是[内点时间标记](../axis/marked.md)的 $a_s$，与普通轴二点相差趋于正常数的因子。全用最大范数。$g_s,b_s$ 分别正规变化，指数为 $-2\Delta,-3/2$，$W_s$ 缓变，由[磁指数](strict.md)及[真二荷](../pole/harmonic.md)。并且
$$
       \inf_{s\ge1} W_s>0,\qquad
          \sum_{Q_R} E[z_0^2\bar z_x^2]=R^{o(1)}.                  \tag{1}
$$
首项由[三荷卷积 (1)](../pole/peak.md#结论)。该处 $V_s\le W_s$，用缓变的双向任意小幂比较求和即得，全整数由固定倍数比较。第二项按壳用二荷位置上界。

以下只取[内点时间标记](../axis/marked.md)的正下密度列 $R=2^j,\ j\in\mathcal D$。取一座物理固定小盒 $U$，放大一固定倍仍与所有端窗有正隙。在全格上取普通复桥 $\mu_{ff}$，$f$ 非负，点权至多 $C/(R^3\sqrt{g_R})$，支在距 $RU$ 为 $[cR,CR]$ 的区域。此测度质量 $G(f,f)\lesssim1$，不另归一化。时间表为 $T$，时刻 $t$ 所在点为 $x_t$，用
$$
         \mathscr M(F)=\frac1{\Gamma_R}
              \int\!\!\int_{\{x_t\in R U\}} F(\gamma,t)\,dt\,d\mu_{ff}.
$$
除去格点整数时间终点的约定不影响积分。由[一访](../arm/weak.md#只需一次带弱端的平均)和分离三点上界，
$$
              \int T_i\,d\mu_{ff}\lesssim b_R
                    \quad(i\in R U),\qquad \mathscr M(1)\lesssim1.    \tag{2}
$$
文中各个局部结论可用于 $U$ 的小幅加厚，或在所述间隙下一致使用。所有桥都取有限图自由穷竭的路径律。

## 走远以后

给定 $0<h<c/20$，在标记 $t$ 的两个时间方向分别读到首次达到与 $x_t$ 相距至少 $\lceil hR\rceil$ 的地方。两方向都只计到首达以前的时间为 $T^{\rm in}_{t,h}$，其余合记为 $T^{\rm out}_{t,h}$。有 $\eta>0$，对固定 $h$ 有 $C_h$，使
$$
       \boxed{\quad
        \mathscr M\!\left[
          \frac{T^{\rm out}_{t,h}(x_t+Q_s)}{\Gamma_s}
                   \right]\le C_h(s/R)^\eta\qquad (1\le s\le R).
       \quad}                                                       \tag{3}
$$
对 $s\ge\sqrt R$，用[内部迟返 (1)](../axis/inner.md)并按 $f$ 的单位换算，两个方向分别求和。该页 $W_s$ 在这里写作
$$
        \widehat w_s=\max\{1,\max_{1\le l\le s}(l/s)^\epsilon w_l\}
                                  \lesssim w_s ,
$$
由 (1) 和缓变。因此 $M_s=s^{3/2}\widehat w_s\lesssim\Gamma_s$，并且 $\widehat w_s/w_R\lesssim_\xi(R/s)^\xi$，其中 $\xi$ 可任意小，保持严格正幂。对 $s<\sqrt R$，用[全半径迟返 (1)](../virial/latency.md)，充分大 $R$ 时 $s<hR/20$。这里可以把 $R^{o(1)}$ 吸收进 $(s/R)$ 的任意小负幂。由此得到 (3)；没有在固定小比例 $s/R$ 的位置直接丢一个 $R^{o(1)}$。

还有下列完整时间表上界。固定充分小 $0<\rho<1$，对 $RU$ 中的格盒，按[停后小集 (4)](../axis/marked.md#体窗的停后小集)第二行，对每个 $p<\infty$ 和固定 $0<\alpha<3/2$，
$$
 \int\left(\sup_{i\in R U,\,1\le l\le\rho R}
           \frac{T(i+Q_l)}{\Gamma_R (l/R)^\alpha}\right)^p d\mu_{ff}
                                   \le C_{p,\alpha}.
                                                                    \tag{4}
$$
该文的 $M$ 在此至多为 $C\Gamma_R$。特别 $T(RU)/\Gamma_R$ 有有界高矩，用固定个盒覆盖即可。因此 (4) 的任一固定矩上界亦可在 $\mathscr M$ 下用，由 Cauchy。

## 选择一列稀疏半径

将 $RU$ 分入固定多个二进母格，边长 $s_0=2^{-k}R$，$k$ 足够大，保证母格与所有端点的距离至少是母格宽度的 $100D$ 倍，$D$ 如[弱腿上包络](../arm/inherit.md#传递上界)。母格整格可略超出 $RU$，其扩大部分仍与端点有相同量级的间隙。固定一张二进格网，取
$$
             s_j=2^{-M j}s_0 ,\qquad 1\le j\le n_*(R),
$$
$M$ 取充分大的固定整数，$n_*$ 是使 $s_j\ge s_*$ 的末级，$s_*$ 固定充分大。$B_j(i)$ 是含 $i$ 的同级格块。存在 $u,c'>0$，对这列中任一段连续的 $n$ 个指标，都有
$$
      \mathscr M\!\left\{
           \#\{j:\ T(B_j(x_t))<2u\Gamma_{s_j}\}\ge n/4
                   \right\}\le C e^{-c'n}.                         \tag{5}
$$
只计所给指标段。事实上[任意抽档的标记下尾 (1)](../arm/free.md)用在全格，$H_0=g_{s_0} b_{s_0}\|f\|_1^2\lesssim b_R$。母格内的 $i$ 先全部求和，送穷竭可用标记桥的步列紧性或 Fatou。取原抽档间距为 $L$，指数为 $c_1$。按[分组](packet.md#从任意子集到超过一半的好级)，把 $m$ 个细级并为一组，$M=mL$，每个 $s_j$ 是组首，末级下截断随之扩大。取 $2u\,2^{3M}<c_1/2$。若有至少 $n/4$ 个组首不达标，指定其中 $\lceil n/4\rceil$ 组，其全部细级都低于 $c_1/2$。按这些细级组成的子集用指数下尾，得到 $C e^{-c_1 m n/8}$。选择数至多 $2^n$，固定 $m$ 足够大即得。此处用的是原格普通磁窗，故不需标准柱曲率。

## 首达以前的两份时间

对每个固定 $h$ 及任意 $\epsilon>0$，存在 $a>0$ 使
$$
     \limsup_R\mathscr M\left\{
        \min(S^+_{t,h},S^-_{t,h})<a\Gamma_R\right\}\le\epsilon ,
                                                                    \tag{6}
$$
其中 $S^\pm_{t,h}$ 是标记前后各自首达以前的总时间。确实先固定大整数 $n$ 使 (5) 的右侧充分小。对一条确定的桥和一个格块 $B$，当 $x_t\in B$ 时，以所在时刻以前在 $B$ 的累计时间作变量，$dt$ 恰推到 $[0,T(B)]$ 的 Lebesgue 测度。因此标记前后任一侧在 $B$ 内时间小于 $\zeta T(B)$ 的标记量至多 $2\zeta T(B)$。对该级全体母格内的格块求和，(2) 给所付的 $\mathscr M$ 质量至多 $C\zeta$。选 $\zeta$ 充分小使 $n$ 级的总费用充分小。再把这 $n$ 级的起始位置移到足够深但固定的地方，依 (3) 可使其中任一级的迟返时间超过 $\zeta u\Gamma_{s_j}$ 的费用充分小。余下标记至少有一级的两侧在首达以前各有 $\zeta u\Gamma_{s_j}$ 时间。所取各级与 $R$ 的比固定，用正规变化即得 (6)。

上述 (3)–(6) 的极限次序都是先固定物理比例再取格距极限。特别，(6) 给定 $h$ 后不要求一个关于 $h$ 的明确指数。
