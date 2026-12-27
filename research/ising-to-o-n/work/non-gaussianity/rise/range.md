# 共同三荷纪录再取严格向外幂

**研究推导，待复核。** 取[近远桥](transit.md#结论)的三维零场最近邻球面、偶周期磁化率端点同温周期热力学极限和 $g_s,b_s,k_s,d_s$。首节适用全部固定有限 $N\ge3$。第二节起取 $N=3,4$，并加磁四点 Wick 反设 W。$k_s$ 全文均指三荷二点。

## 任意固定阶数共用一张表

沿用[近远桥 (2)](transit.md#结论)的 $L,r_i,\sigma<6,\nu>6,E_i,K_i$。即 $r_i=L^i$，$E_i$ 计前 $i$ 档中不满足固定正指数 $\rho'$ 二荷纪录的档数，
$$
                   k_{r_j}\le K_i L^{\sigma(i-j)-\nu(E_i-E_j)}
                                      \quad(0\le j\le i).
$$
即使 $L$ 已经固定，该文 (5) 的界也可对任意充分大的固定偶数 $m$ 使用，常数另依 $m$。这包括 (3) 中任意接近一的磁指数。选出的 $R$ 如果同时满足所用的三荷可见性，增加 $m$ 无需重新选取 $R$。

事实上取固定正整数 $a$ 使 $L^a$ 达到新分格公比的要求。从 $i$ 起每 $a$ 档取一档，最小档落在 $0,\ldots,a-1$，底档用有界常数处理。若原先 $j-a+1,\ldots,j$ 中有任一好档，则在 $r_j$ 也有同指数的纪录，放宽一个仅依 $a,L$ 与原参数的常数即可。这用[固定倍率 (6)](../twoplane/envelope.md#二荷纪录处的普通轴值)，对任意固定 $\rho'>0$ 有效。故新表每经过一档坏尺度，原来至少经过 $a$ 档坏尺度。原罚分足够给出公比 $L^a$ 所需的 $\nu$ 罚分，底格的点数也只是常数。照同一个分格证明即可。

特别在[同时选取的纪录](transit.md#把二荷比也计入纪录) $r\le R$ 上，两者各有内档判据，可取 $K_i=k_r$。对每个 $\epsilon>0$，
$$
  \boxed{\quad
           \frac{\sqrt{k_R}}{g_R^{3/2}}
               \lesssim_\epsilon
             (R/r)^\epsilon\,\frac{d_R}{d_r}
                            \frac{\sqrt{k_r}}{g_r^{3/2}} .
        \quad}                                                     \tag{1}
$$
直接用该文 (3) 及 $g_r/g_R\lesssim (R/r)^\rho$ 即得。

## 向外幂

以下 $N=3,4$，假定 W、$x=\limsup\log_R X_R<2$ 和[选取条件 (6)](transit.md#把二荷比也计入纪录)。将 $\sigma$ 取在 $\max(\kappa,9/2)<\sigma<6$，$\sigma/3<\rho<2$。取该文的纪录，允许将 $\rho'$ 再取大。则有 $\delta>0$，存在无穷多个这样的半径 $R$ 同时满足
$$
    \boxed{\qquad
             g_l\lesssim (R/l)^{1+\delta}g_R\qquad(l\ge R).
             \qquad}                                               \tag{2}
$$
特别适用于 $p=9/8$，能取 $\rho<19/10$。相应的内档高矩适用于任意固定阶数。这里没有把 (2) 本身的密度取成正数。

写 $a_i=X_{r_i}/r_i^3$，对数用 $L$ 作底。记
$$
        P_i=\sigma i+\log_L(k_{r_i} D(r_i))-\nu E_i,
$$
$D$ 用[同一递减包络](transit.md#把二荷比也计入纪录)。从一个充分大的严格刷新 $P$ 的下标 $i$ 出发。取 $t\ge i$ 最大化
$$
                         \log_L a_j+(1+\delta)j\qquad (j\ge i).
$$
这里 $0<\delta<2-x$ 将充分小，故最大值达到。令 $l$ 为不超过 $t$ 的最后一个严格刷新 $P$ 的下标，$n=t-l$。将证 $n=O(1)$，从而 $r_l$ 可作 (2) 的 $R$。

### 移到峰值

$t$ 的最大性给
$$
                 a_j/a_t\le L^{(1+\delta)(t-j)}\quad(j\ge i).
$$
由 $l$ 的二荷纪录，$X_u/X_{r_l}\lesssim (u/r_l)^{3-\rho}$ 对 $u\le r_l$ 成立。两项合用，夹在相邻档间用盒和单调，得 $t$ 也满足相同的普通磁纪录，故 $g_{r_t}\asymp a_t$，见[普通磁纪录](../newton/magnetic.md#只在取得二荷最大值处用内端条件)。沿用[向外移动](../frame/outward.md#从上指数纪录向后移动)并用同时适用于三、四分量的[一次行列式 (4)](../newton/minor.md#跨距)，有
$$
  \begin{gathered}
    g_{r_t}/g_{r_l}\gtrsim L^{-(1+\delta)n},\qquad
    b_{r_t}/b_{r_l}\gtrsim_\delta L^{-(1+3\delta)n},\qquad
    D(r_t)/D(r_l)\gtrsim_\delta L^{-2\delta n},\\
                   b_{u}\lesssim_\delta(r_t/u)^\rho b_{r_t}
                                     \qquad(1\le u\le r_t).        \tag{3}
  \end{gathered}
$$
说明最后两项。取 $\rho_1$ 在 $1+3\delta$ 与 $\rho$ 之间，在 $[l,t]$ 选 $j$ 最大化 $L^{\rho_1 j}b_{r_j}$。按 $l$ 的原纪录，$j$ 满足 $\rho$ 的二荷纪录。于是
$$
    b_{r_t}/b_{r_j}\gtrsim_\delta
       L^{(1/2-\delta)(t-j)}(g_{r_t}/g_{r_j})^{3/2}
                       \gtrsim_\delta L^{-(1+3\delta)(t-j)} .
$$
用最大性即得末行。取 $j=l$ 直接用同一行列式估计，可得 $d_{r_t}/d_{r_l}\gtrsim_\delta L^{-3\delta n/2}$。由两端 $D\asymp d$ 得第三项。

记 $M_j=\max_{a\le j}\log_L(L^{\rho' a}b_{r_a})$。在坏档不升，好档每步最多升 $\rho'$。由 $M_l\le\log_L(L^{\rho' l}b_{r_l})+O(1)$ 和 (3)，
$$
           E_t-E_l\le(1+3\delta)n/\rho'+O_\delta(1).               \tag{4}
$$

### 绝大部分距离用固定倍率传递

在 $[l,t]$ 内将 $l$ 以及满足
$$
             L^{\rho j} b_{r_j}
                   =\max_{l\le a\le j} L^{\rho a} b_{r_a}
$$
的 $j$ 标上。它们都是同一常数的 $\rho$ 纪录。再把 $t$ 标上，由 (3) 只可能扩大常数。若 $l=t$ 无须下文的分段。令 $h$ 为大固定整数，从 $l$ 起每次向前走到相距至少 $h$ 的第一个标记。若已没有，就走到 $t$。记各步长度为 $q$，总步数至多 $1+n/h$。

在一步 $j\to j+q$，一方面
$$
       \log_L(b_{r_j}/b_{r_{j+q}})\ge q-C_\delta .
$$
这是因为 $d_{r_{j+q}}\lesssim d_{r_j}$ 且 $g_{r_{j+q}}\lesssim L^{-q}g_{r_j}$。后者由[六面传播](../../continuity/prediction.md#逐点的尺度比较)得到。另一方面若 $q>h$，到 $j+q-1$ 为止的运行最大值在 $j+h-1$ 以前已经取得。对其中所有从 $j$ 开始的标记同用前式，知此最大值至多为 $C_\delta L^{\rho j}b_{r_j}L^{(\rho-1)h}$。故由轴向单调性，
$$
       \log_L(b_{r_j}/b_{r_{j+q}})\ge q+(\rho-1)(q-h)-C_\delta .
$$
对各步相加，用 (3)，得到
$$
       \sum_{q>2h} q\le 2\sum(q-h)_+
             \le \frac{6\delta}{\rho-1} n + C_\delta(1+n/h).        \tag{5}
$$

取[固定倍率的真实响应](../blocktilt/carrier.md#结论)中同一小轴盒及 $m_3$，各标记两端所需的普通磁增长、磁矩平方和趋零分别由[普通增长](../twoplane/regular.md#结论)及[磁累积量](../fock/cumulant.md#结论)给出。若 $h\le q\le2h$，在 $h$ 固定、初始指标充分大后有
$$
                    m_3(r_{j+q})\gtrsim_\delta m_3(r_j)
$$
且隐常数不依赖 $h$。选 $h$ 时令 $L^h$ 达到所引页的最小倍率。对 $q>2h$ 和可能的最后一段 $q<h$，改用[无中间假设的幂下界 (2)](../reconnect/polynomial.md#结论)得
$$
       m_3(r_{j+q})\gtrsim_\delta
           (g_{r_{j+q}}/g_{r_j})^3 m_3(r_j)
                      \gtrsim_\delta L^{-3\rho q} m_3(r_j).
$$
其中在[壳窗与轴盒之间](../blocktilt/compare.md#结论)使用同一尺度的三荷比较，根势一时各窗总权都与磁轴值倒数可比。将各步相乘，用 (5) 得
$$
   \log_L\frac{m_3(r_l)}{m_3(r_t)}
          \le C_\rho\delta n+C_\delta(1+n/h)+3\rho h .
$$
此处 $C_\rho$ 只须付 $18\rho/(\rho-1)$。在 $l$ 有[投影下界](transit.md#结论) $m_3(r_l)\gtrsim\sqrt{k_{r_l}}/g_{r_l}^{3/2}$。在 $t$ 取一枚轴盒窗，对 $r_t/2$ 的面用反射 Cauchy，三枚同号窗腿的反射平方只需三次普通配对，得 $m_3(r_t)\lesssim\sqrt{k_{r_t}}/g_{r_t}^{3/2}$。这里还未知道 $t$ 处的三荷纪录。

### 末次刷新不能太早

综上及 (3)–(4)，
$$
 \begin{aligned}
   P_t-P_l\ \ge\
   \left[\sigma-3-(5+2C_\rho)\delta
                  -\nu(1+3\delta)/\rho'-C'_\delta/h\right]n
                      -C_{\delta,h}.
 \end{aligned}
$$
先取 $\rho'$ 充分大，再取 $\delta$ 充分小，最后取 $h$ 充分大，方括号严格为正。这些参数在同一组 $P_j$ 中可预先固定，格距门槛最后再取。按 $l$ 的定义 $P_t\le P_l$，所以 $t-l$ 有界。

由 $t$ 对 $j\ge i$ 的最大性及 $a_t\lesssim a_l\asymp g_{r_l}$，(2) 对 $R=r_l$ 成立。二进档之外用轴值单调。$i\to\infty$ 时 $l\ge i$，故有无穷多个。

若原 $P$ 严格纪录有正对数上密度，则与[只对二荷选取时](../frame/outward.md#若只能找到很少的这类半径)一样，满足 (2) 的共同纪录也有正对数上密度，或有共同纪录上的磁核极限满足
$$
               G(u e_1)\lesssim u^{-1-\delta}\qquad(0<u<\infty).
$$
的确若 $l-i$ 有界，前项成立。否则沿差趋于无穷的列，在 $r_l$ 的任意固定内外倍率上使用 $t$ 的最大性，因为这些倍率对应的下标最终都不小于 $i$。得到后一结论。它在零点附近给极限核的平方可积性，未给原格的平方和界。
