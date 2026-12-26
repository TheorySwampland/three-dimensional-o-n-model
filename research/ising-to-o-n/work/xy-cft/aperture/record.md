# 接近单根命中纪录的任意长后缀有超三半增长

**原格推导，待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场全格自由态。沿用[首越区间](height.md)的 $X_R,g_R,u_R$、$x_j=\log_2 X_{2^j}$、$a_j=\log_2 A_L(2^j)$。取该文 (1) 的 $\delta$ 及 $0<\alpha<\delta/2$，写
$$
 J_j=\max_{0\le i\le j}\big[(1+\alpha)(j-i)-x_j+x_i\big],\qquad
          D_j=1-\frac{E|\sum_{Q_{2^j}}z|^4}{2(E|\sum_{Q_{2^j}}z|^2)^2}.
$$
$J_j$ 是普通盒和增长的历史亏量，$D_j$ 是同盒四阶亏损。二者的原点均指当前指标，平移表中以根号零表示。

## 结论

有 $\epsilon_0,c>0$ 及 $C<\infty$，对任意两整数 $1\le N\le n$，若
$$
        a_n\ge a_i-\epsilon_0(n-i+N)\qquad(0\le i\le n),             \tag{1}
$$
则
$$
           \boxed{\qquad x_n-x_{n-N}\ge(3/2+c)N-C .\qquad}           \tag{2}
$$
特别，只要求**右端**接近既往命中纪录。常数可依赖固定的 $L$。证明不要求预先排除高斯子列。

## 两个有普通历史的端点

固定 $3-\alpha<\rho<3$。令 $b_R^2=C_\infty(2\cdot0-2Re_1)$，$d_R=b_R/g_R$。定义
$$
   U_j=\max_{k\le j}2^{-\rho(j-k)}u_{2^k},\quad
   B_j=\max_{k\le j}2^{-\rho(j-k)}b_{2^k},\quad
   V_j=\max_{k\le j}\log_2(U_k/B_k),\quad v_j=V_j-V_{j-1}.
$$
最大值下标均从零开始。由[两个历史最大值之比 (2)](../drift/ratio.md)，
$V_j=\log_2(U_j/B_j)+O(1)$，$v_j$ 非负有界。$J_j\le M$ 时，$R=2^j$ 满足
$$
      g_R\asymp_M u_R\asymp_M U_j,\qquad
               b_R\asymp_M B_j,\qquad 2^{-V_j}\asymp_M d_R
$$
由[普通纪录到二荷 (1)](../winding/record.md)。固定倍数的原格轴值仍上下可比。

设 $J_i,J_j\le M$，$i<j$，且 $D_j\ge d_*>0$。证明
$$
 \boxed{\quad
     x_j-x_i\ge \tfrac32(j-i)+\tfrac12(V_j-V_i)
                                   -\tfrac52 a_i-C_{M,d_*} .
       \quad}                                                        \tag{3}
$$
下文 $r=2^i,R=2^j$。取 $t=B r$，$B\ge100L$ 固定，$t/R$ 足够小，余下有界间隔只改常数。中心 $z$ 与两个普通端 $x,y$ 的距离均在 $[c_*R,C_*R]$，常数固定。取有限大自由盒的普通桥 $\mu_{xy}$，先读到首次进入 $Q_{11t}(z)$，记入口 $w$、未用振幅 $p$、未含余程的前缀权 $d\beta$。令 $F=\operatorname{unif} Q_{3t}(z)$。在余图中写
$$
  P'=\mu^p_{wy}\{\text{命中 } Q_t(z)\},\qquad
     M'=G^p(w,F)G^p(y,F),\quad H'=C^p(w+y-2F).
$$
余图 $Q_{10t}(z)$ 完整，$w,y$ 均在其外。由[单根的两次线性化 (1)](../screening/linear.md)的两个细尺度均取为 $r$，得
$$
          P'\lesssim 2^{2a_i} M'/g_r,\qquad
              M'\lesssim G^p(w,y)g_r .
$$
第二式用[完整窗的普通连接 (3)](../winding/quorum.md)，单行及两点下界由 $r$ 的合格性和 $Q_{10t}(z)$ 内部小窗给出。具体地，可将 $F$ 盖以固定多座边长 $c t$ 的格块，使每座格块的大固定倍邻域完整。相邻格块有固定比例重叠，用[完整窗单点下界 (2)](../column/pair.md#普通行下界)沿重叠传递两端均值，最后在中心小窗用零背景的一访二访，见[两个入口的比较 (6)](../wire/hard.md#两个入口间的实际二点)。所需 $c$ 和常数可依赖 $M$，与 $i,j$ 无关。也可直接用一份更大的固定倍首入盒，容纳整个 $F$ 的完整邻域。

用[两副本乘积下界及普通 Wick (5)](../recurrent/stopping.md#剩余响应与后半路)，
$$
          (M')^2\le H'[G^p(w,y)G^p(F,F)+M']
                          \lesssim H' G^p(w,y)g_r .
$$
在前缀上积分，$G^p(w,y)$ 重拼到命中首入盒，$H'$ 重拼回 $C(x+y-2F)$。后者因从 $x$ 到任一枚 $F$ 的路都必有该次入口，先读 $x$ 的链到首入步，保留余下全部标签即可，见[首入公式 (1)](../recurrent/relay.md)。于是
$$
 \mu_{xy}\{\text{命中 }Q_t(z)\}^2
    \lesssim 2^{4a_i}\,
      \mu_{xy}\{\text{命中 }Q_{11t}(z)\}\ C(x+y-2F)/g_r .             \tag{4}
$$
在放大盒上用固定多座 $r$ 盒覆盖，每座用一次[无穷小场 (2)](../screening/linear.md)，两个原端到该处的二点均至多 $C g_R$，故放大盒项至多 $C2^{a_i}g_R^2/g_r$。

最后由 Ginibre 恢复全格，[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)给
$$
                    C(x+y-2F)\lesssim g_R^2 d_R/d_r .
$$
实际应用中取 $k=8t$，由 $r$ 合格及固定倍率比较仍合格。外端的单臂比至多 $C d_R$，真二荷三点至多 $C b_R g_R$，由[合格半径的臂](../../embedding/association/residence-power.md)及[两腿同时远离](../../large-charge/pointmirror.md)。若 $d_R/d_r$ 未低于单段要求的固定门槛，直接用普通 Wick。合并 (4) 后对 $x,y$ 按 $\mathbf1_{Q_R}/(R^3\sqrt{u_R})$ 的端权求和，只取所述端距的部分，得命中质量至多
$$
                  C 2^{5a_i/2}\,(g_R/g_r)\sqrt{d_R/d_r}.
$$

由 $D_j\ge d_*$，两条独立这样的桥在 $Q_{C_*R}$ 内、距全部四端至少 $2c_*R$ 处相遇的质量有正下界。使用[只看参与相遇的首入 (5)](../recurrent/relay.md#只看参与两路相遇的首入)的证明，只须同盒亏损、固定倍数比较、六面截断和[小盒命中](../../non-gaussianity/transport/box.md)，$c_*$ 可取充分小，$C_*$ 可取充分大。以 $O((R/t)^3)$ 座 $t$ 盒覆盖，在每座盒各自限制两份桥的端点后按独立性求和，有
$$
               1\lesssim (R/r)^3\, 2^{5a_i}
                                     (g_R/g_r)^2\,d_R/d_r .
$$
取对数得 (3)。这一步只对原格有限盒取极限，未把条件余图上界替换成全格根的幂次。

## 近纪录后缀的普通历史紧性

反设有一列 (1) 的容差 $\epsilon_l\to0$，区间 $(m,n]$ 长 $N=n-m\to\infty$ 而
$$
                   \limsup(x_n-x_m)/N\le3/2 .                      \tag{5}
$$
若不存在这样的列，按否定量词选择统一的小容差和正隙，补短段即得 (2)。以下极限沿此列。对任意 $b\le n$ 有 $a_b\le a_n+\epsilon_l(n-b+N)$。还将用[单根从有历史的半径出发 (12)](../column/height.md#从一个有普通历史的半径开始)，即对固定 $M$、任意 $\varepsilon>0$，
$$
         J_i\le M,\quad j\ge i
       \quad\Longrightarrow\quad
                 a_j-a_i\le\varepsilon(j-i)+C_{\varepsilon,M}.
                                                                    \tag{6}
$$
特别 $(m,n]$ 内所有 $J_i\le M$ 的位置均有 $a_i=a_n+o(N)$，误差对这些位置一致。

断言在此区间等权取根，$J$ 紧。考虑 $x_i-(1+\alpha)i$ 的历史最大值，$J_i=0$ 时称为返回。两个相邻返回 $p<q$ 间有
$$
             x_q-x_p\le(1+\alpha)(q-p)+C
$$
因最后一步的增量有界。若只到下次返回前的中间点，则同式成立。因此[短段增量 (1)](height.md#短段的增量)给每一完整或尚未结束的这种段
$$
                  a_q-a_p\le C_1-c_1(q-p),\quad c_1>0.              \tag{7}
$$
取不超过 $m$ 的最后一处返回 $p_0$。对 $[p_0,n]$ 内长于 $B$ 的上述段用 (7)，其余位置合并成夹在长段间的若干区间。每个非空合并区间起点都是返回，故可用 (6)，$M=0$。设总长 $T=n-p_0$，长段总长度为 $T_>$。由长段个数至多 $T/B$，
$$
      -\epsilon_l(T+N)\le a_n-a_{p_0}
       \le -c_1T_>+\varepsilon T+(C_1+C_{\varepsilon,0})T/B
                                             +C_{\varepsilon,0}.
$$
先固定 $\varepsilon$ 再取 $B$ 充分大，$T_>/T$ 的上极限任意小。又 $T-N$ 至多是长段总长加 $B$，故 $T/N$ 有界，长段在原区间内占比亦可任意小。短段内有 $J_i\le(1+\alpha)B$，证得紧性。

以下对[磁场律的平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)保留 $J_i$ 的单点紧化、$D_i$、$x_i-x_{i-1}$、$v_i$ 及相应的全部平移。增量有界。盒四阶读数的连续性及 $D_0=0$ 等价于高斯见[高斯与非高斯两类表](../endpoint/uniform.md#在遍历表上分开两类场)。令 $\nu$ 为某个等权经验极限，平稳且 $J_0<\infty$ 几乎处处。区间中任意长度占固定正比例的子段所成的极限也有这两项性质。任一这样的子段 $(a,b]$ 若极限全高斯，则
$$
                  (x_b-x_a)/(b-a)\longrightarrow2 .                \tag{8}
$$
为证，先把两端向内各缩短至附近 $J\le M$ 的位置，移动距离至多 $\varepsilon N$，由紧性可先按 $\varepsilon$ 取 $M$。在缩短后的区间，(6) 与近纪录条件使两端 $a$ 读数之差为 $o(N)$，右端 $J$ 有界，每份极限仍全高斯。因此[长段结论 (5)](height.md#在全部高斯的区间上)适用。最后令 $\varepsilon\downarrow0$。这里允许端点按区间另选。

## 两类平稳极限的荷比

在任何上述极限中，若非高斯有正概率，则
$$
                       \int_{\{D_0>0\}} v_0\,d\nu>0 .              \tag{9}
$$
这是[联合纪录的平稳论证 (2)](../virial/slope.md#两项同时的单向比较)。若积分为零，该不变部分上几乎处处全部 $v_i=0$。在 $J_0<M$ 的典型样本上向内有无穷多个 $k$ 返回 $J_{-k}<M$。在原格逼近时，这两个位置都是统一的二荷近纪录，且其 $b/u$ 之比有统一正下界与上界，因为全部中间 $v$ 的和趋零。由[一次远标后的反射下界 (2)](../drift/visits.md)给出的同号平方反射配对有正下界，与固定 $k$ 无关。对每个 $k$ 先过格距极限，取可数交。这与[不变概率下的非高斯样本](../kelvin/orbit.md)在任意趋零的这些内窗上点裂消失矛盾。此处和下节中，固定 $k$ 后传入平稳表可用开集下极限，将 $J<M$ 放宽到 $J\le M+1$。

再设 $a_n/N$ 有固定正下界。断言此时 $\nu$ 必全高斯。取固定的 $M$，对任意固定 $k\ge10$、$J_i,J_{i-k}\le M$，若 $m\le i-k<i\le n$，且 $i$ 离右端至少 $\varepsilon N$，则
$$
                       d_{2^i}\ge c_M d_{2^{i-k}}                  \tag{10}
$$
对充分大的区间成立。$c_M$ 与固定的 $k,\varepsilon$ 无关。

事实上若 (10) 失败，可取 $c_M$ 为[两近纪录损失 (1)](../column/pair.md)的门槛。对 $s'=2^l$，$l-i$ 趋于无穷，[跨档比较 (4)](../twoleg/jump.md#局部要求与结论)给
$$
           a_l\le C_{M,k}+\max\{6(l-i),\ a_i-\gamma(l-i)\} ,
                                                                    \tag{11}
$$
$\gamma>0$ 固定。所需的局部输入与[末段的两个纪录 (7)](../column/height.md#末段中有界回看的部分只能高斯)完全相同。若需要较大的完整倍率 $L'\ge L$，先从 $l$ 降固定档到 $l-b$ 并换成 $L'$，由[普通覆盖 (2)](../column/height.md#带参数的纪录)只损 $O_{L,L'}(1)$，最后用 $A_{L'}(2^i)\le A_L(2^i)$。$b$ 可依赖 $M,k$，只在固定它们以后送 $N\to\infty$。

取 $\theta>0$ 使 $2\theta<\varepsilon$ 且 $12\theta<\liminf a_n/N$。由紧性可取 $M'$，使区间 $[i+\theta N,i+2\theta N]$ 内至少有一个 $l$ 满足 $J_l\le M'$。因 $a_i,a_l$ 均为 $a_n+o(N)$，(11) 矛盾。由此 (10) 成立。舍去右端的 $\varepsilon N$ 及左端的 $k$ 项，再令 $\varepsilon$ 趋零，就在平稳表中得到 (10) 所给的全部反射配对下界。按 (9) 中的复返与点裂消失论证，极限只能高斯。于是 (8) 与 (5) 矛盾。

## 非高斯部分的最后位置

余下可设 $a_n=o(N)$，故本区间内所有 $a_i=o(N)$，一致成立。若 $\nu$ 全高斯，已由 (8) 排除。否则在上述经验极限同时保留根的归一位置 $(i-m)/N\in[0,1]$，取联合极限 $\omega$。第一边缘是 Lebesgue 概率，第二边缘为 $\nu$。以 $b$ 表限制在 $D_0>0$ 后的第一边缘支撑的最右点，$b>0$。由 (9) 有
$$
                        \int_{\{t\le b\}}v_0\,d\omega>0 ,
$$
因为 $v_0\ge0$。若 $b<1$，位置在 $(b,1]$ 的子段极限全高斯，由 (8) 得该段对总增长除以 $N$ 的贡献为 $2(1-b)$。

取固定小的 $\varepsilon>0$。在 $[0,\varepsilon]$ 可选原格左端 $i$ 有 $J_i\le M$。在 $(b-\varepsilon,b+\varepsilon)$ 可选原格右端 $j$ 有 $J_j\le M$、$D_j\ge d_*>0$，常数先按 $\varepsilon$ 取定。确实联合极限在后一开区间的非高斯部分有正质量，$J$ 紧且 $D$ 连续。给该段用 (3)，$a_i=o(N)$。全部增量有界，故将两端移回 $0,b$ 的误差在 $N$ 单位至多 $C\varepsilon$。先送 $N$ 再送 $\varepsilon\downarrow0$，得到
$$
 \liminf\frac{x_n-x_m}{N}
       \ge \frac32 b+\frac12\int_{\{t\le b\}}v_0\,d\omega
                                  +2(1-b)>\frac32 .
$$
与 (5) 矛盾，证明 (2)。

证明还给出一个以后要用的情形。在 (1) 容差趋零、$N\to\infty$ 及 $\liminf a_n/N>0$ 下，区间经验极限全高斯，且 $x$ 的平均增量趋于二。此结论不需要反设 (5)，前面的紧性及 (10) 证明均未使用 (5)。
