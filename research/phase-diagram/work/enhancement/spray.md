# 原表上逐点磁报告的局部预测

研究推导，待复核。取[定表接线](shoal.md)的单张好表。以下读数为含半径的 $P_i$，另给逐点独立双色白报告
$$
                     Y_i=\sqrt{u_i}\,P_i+Z_i.
$$
按实际先验取样并在同一先验作后验。$Z_i$ 为标准双色高斯，报告用的随机数彼此独立并独立于真场。记 $X_l\asymp l^3g_l$ 为真零场盒和。选
$$
         1/2<\nu<\nu'<3/4,\qquad
         a_d/a_l\lesssim (l/d)^\nu\quad(1\le d\le l).
$$
所有点和尺度均在外部最大格长 $n$ 的固定多项式区域。本文的 $\sigma>0$ 固定，可任意小。若需在估计中进一步用到 $n^{\sigma_0}$ 以上的环和格胞，预先按 $\sigma_0$ 取得好表。固定阶数可在取好表以前指定。

## 结论

给定任意固定 $p\ge2$ 及 $C_*<\infty$。以 $M_i(L)$ 表下列二色预测的 $p$ 阶范数上确界。在 $i+Q_L^\circ$ 内先验为保留原表键的零场角 Gibbs 核，整张外角有任意先验或固定。只须盒内各点总精度 $u_j\le C_*/X_L$。求 $E[P_i\mid Y]$，也可另给只看盒外真角和独立随机数的资料。$n^\sigma\le L\le n^C$，则同一张表上有
$$
      \boxed{\qquad
      \operatorname{av}_{i\in I} M_i(L)^p\lesssim_p a_L^p
                \quad\text{对边长至少 }L\text{ 的每座格胞 }I .
               \qquad}                                              \tag{1}
$$
允许在每一点单独取最坏先验和精度。另有在相同格胞中的普通二点平方和
$$
      \operatorname{av}_{i\in I}\ \sum_{j:\ |j-i|\le C_0L}
                           G_a(i,j)^2\lesssim_{C_0} L^3g_L^2 .       \tag{2}
$$
(2) 左端还可把 $i$ 限于小于 $L$ 的任意格胞，只要边长至少 $n^\sigma$，$L$ 仍在上述范围；这时用该格胞的平均。

## 一个根的换根归纳

这里只需[按距离揭示报告](../../../ising-to-o-n/work/xy-cft/witten/lattice.md#更新中的换根)的一根版本。记 $W_i(t)$ 为 $i+\partial Q_t$ 固定零角时 $P_i$ 的均值，$t<1$ 取一。任意壁条件下预测的模至多 $W_i(t)$。$t\ge n^{\sigma_0}$ 时由[格胞硬端 (3)](shoal.md)，
$$
                \operatorname{av}_{i\in J} W_i(t)^p\lesssim_p a_t^p
$$
对边长至少 $t$ 的格胞 $J$ 成立。确实可将 $J$ 切成边长 $\asymp t/10$ 小格，在各格按共同中心、半径 $t/2$ 的硬端上估。取 $\sigma_0\ll\sigma$，实际用上述结果时可把幂下限再减半。

固定 $L$。所有小尺度用**同一个**精度上限 $b^2=C_*/X_L$，相应上确界记为 $M_i(t;b)$。对 $n^{\sigma_0}\le t\le cL$，$c$ 稍后取小，在读数中先给距 $i$ 至少 $t/4$ 的点，其余从远到近更新。由所引文的创新布朗运动计算，
$$
 M_i(t;b)^2\le C_p\left[
     W_i(\lfloor t/4\rfloor)^2
     +b^2 n^{3\sigma_0}
     + b^2\!\sum_{d}\!
         W_i(\lfloor d/4\rfloor)^2
            \sum_{d\le |j-i|<2d} M_j(\lfloor d/2\rfloor;b)^2
                         \right] .                                  \tag{3}
$$
$d$ 为二进档，$4n^{\sigma_0}\le d\le t/4$。首项用尚未读的内盒直接预测。对于低于最小档的一切点，含 $i$ 本身，协方差用常数，支付第二项。其余更新点 $j$ 距 $i$ 至少 $d$，先把 $P_i$ 换成给定半径 $\lfloor d/4\rfloor$ 的角壁后的有界预测，再为 $P_j$ 使用半径 $\lfloor d/2\rfloor$ 的后验上确界。前一预测的支撑在后一开盒外，可先另给它再用条件 Jensen；部分时间的揭示相当于降低精度。两个条件均值之积也有同一 $L^p$ 上界，因为第一项的预测逐点有界。对更新的随机积分用[真实噪声的平方和](../../../ising-to-o-n/work/xy-cft/witten/lattice.md#按真实噪声分部积分)，即得 (3)。盒外可先全部给出，内报告的确定系数不随壁值变化。


取
$$
        B=\sup_{t,J}(\operatorname{av}_{i\in J}
                           M_i(t;b)^p)^{1/p}/a_t
$$
于 $n^{\sigma_0}\le t\le cL$、边长至少 $t$ 的格胞。可先对全空间取上确界于一座有限多项式盒内，只在其边缘缩去 $4t$ 层的格胞上取，使换根后的格胞仍合法。具体地，给定 $i$ 所需半径 $d$ 的内和可由 $i$ 周围边长 $4d+1$ 的盒上盖，该盒在边缘仍有 $4\lfloor d/2\rfloor$ 余量。于是 (3) 的内和至多 $C B^2 d^3 g_d$。对 $i$ 作 $p/2$ 范数，用三角不等式及各档 $W_i$ 的空间矩，得到
$$
 \begin{aligned}
    B^2&\le C_p+
       C_p\sup_{n^{\sigma_0}\le t\le cL}
       \frac{n^{3\sigma_0}+ B^2\sum_{d\le t} d^3g_d^2}{X_Lg_t}\\
       &\le C'_p+C'_p c^{3-2\nu} B^2 .
 \end{aligned}
$$
这里 $3-4\nu>0$，$\sigma_0$ 取到 $3\sigma_0<(3-4\nu)\sigma$。取小 $c$，得 $B\lesssim_p1$。在 $t=\lfloor cL\rfloor$ 用一次并按固定倍率换算，即得 (1)。

对 (2)，$d<n^{\sigma_0}$ 的内和直接用一。其余按二进 $d$ 分壳，$i$ 的格胞若太大则先切成较小胞。每个 $d$ 档用边长至少 $c n^{\sigma_0}$ 的分离格胞扩大端对求和区域。由[多份磁词 (4)](shale.md)于 $h=n^{-B_0}$，$B_0$ 固定足够大，及[磁词上盖 (1)](spar.md)和[低表单调](../passage/field.md)，同[二次时间的上盖](reef.md#二次时间只需两处二荷)，每档至多付 $C d^3g_d^2$。这就证得 (2)。同理每一固定正阶的普通二点在分离格胞上的空间范数以 $g_d$ 为单位有界。特别有
$$
     G_a(F_s,F_t)\lesssim
                  g_{\max(s,t,\operatorname{dist}(F_s,F_t))}
                                                                    \tag{4}
$$
于任意边长 $s,t\ge n^\sigma$ 的两个均匀格胞窗。分离时直接用普通窗，接近时对较小格胞平均 $i$，较大格胞的点按距 $i$ 的壳求和，近对的常数上盖仍能吸收。

## 有白底表时的信息密度

在 $Q_{CR}$ 内取任意点集 $U$，$R\ge n^\sigma$。$T,S$ 联合只读距 $U$ 至少 $hR$ 的真角和独立私有数，$0<h\le1$。另给确定位置的逐点白表 $Y$，总精度逐点至多 $M/X_R,\ M\ge1$。用 $i$ 表信息密度，$s_U$ 表单位真角。只在 $Q_{2(C+2)R}$ 内要求角图完整。则
$$
             \|i(T:s_U\mid S,Y)_+\|_{1+c}
                                    \lesssim (M+1/h)^{C'}           \tag{5}
$$
于某固定 $c>0$。这是[只在空隙内计费](../../../ising-to-o-n/work/xy-cft/transmission/cost.md#只在空隙中付高斯代价)的同一证明。用 $l=\lfloor c_0 R (M+1/h)^{-C_0}\rfloor$，取 $C_0$ 大使 $20l<hR,\ M X_l/X_R\lesssim1$。若 $l<n^{\sigma/2}$，则 $R$ 已至多为 $M+1/h$ 的固定幂，用有限能量和报告漂移的确定上界。否则分离支撑密度按多盒删边及[原表环曲率](beam.md#结论)支付，在剩余高斯似然的 Itô 公式中由 (1) 给
$$
        \sum_{j\in\operatorname{supp}Y_3} E|m_{u,j}|^p
                                    \lesssim_p R^3 a_l^p .
$$
$Y_3$ 表空隙中段的报告，$m_{u,j}$ 用 $P_j$ 的预测。即使 $Y$ 在盒外任意远，仍只须在这一段取矩。取 $2<p\le4$ 即得 (5)。


## 相隔两端的辅助报告可以贴住真角

取 $N\ge2$。在 $Q_{CR}$ 内两组点 $A,B$，相距至少 $RN^{-C_1}$，给独立白报告 $Y_A,Y_B$。已有真角记录 $s_S$ 和任意白底表，合记 $\mathcal F$，计划可预先随机独立选定并公开。三种白报告总精度逐点至多 $N^{C_1}/X_R$。假设
$$
         \#\{i\in(A\cup B)\setminus S:
                    \operatorname{dist}(i,S)\le d\}
                      \le C N^{C_1}R^2 d\quad(1\le d\le R).
$$
用原图**实际半径**的复普通桥 $\mu_{ij}^a$，给两根相遇时也按本图读。令
$$
       \Xi=R^{-6}g_R^{-1} E_{\rm 计划}
                    \sum_{i\in A,j\in B}
                        \mu_{ij}^a\{\gamma\cap S=\varnothing\}.
$$
有固定的 $c_2,C_2>0$，使
$$
           \boxed{\qquad I(Y_A:Y_B\mid\mathcal F)
                     \lesssim N^{C_2} \Xi^{c_2} .\qquad}           \tag{6}
$$
报告的取样和互信息都在同一张给定表上。图只须在指定区域再留固定倍率完整邻域。

按[两张白表的微分 (1)–(4)](../../../ising-to-o-n/work/xy-cft/separated/raw-touch.md#两个相邻根)，将两张新增表的精度分别乘 $[0,1]$ 内的参数，以 $F_{ij}$ 表给定现有全部资料后的 $P_i,P_j$ 二色协方差矩阵的 Hilbert–Schmidt 范数除以 $g_R$。给定计划后有
$$
       E F_{ij}\lesssim g_R^{-1}
                      \mu_{ij}^a\{\gamma\cap S=\varnothing\}.
$$
由[保留原图路的条件协方差 (2)](../../../ising-to-o-n/work/xy-cft/separated/aperture.md#条件比较中的桥)，对单位角使用现有耦合 $\beta r_i r_j$，起末两根各乘对应的半径。所有白报告直接换成单位角的精度 $r_i^2u_i$，丢去路上的附加折扣。该论证可以始终先在完整邻域足够大的有限自由耗尽图用，以下同样如此。右侧由 $G_a(i,j)/g_R$ 上盖，按 (2) 后的各阶版本在点对的归一计数下有所有固定阶范数上界 $C_p N^{C_p}$。这里如 $RN^{-C_1}<n^{\sigma/2}$，则 $R$ 至多为 $N$ 的固定幂，可直接用一。

取 $p$ 大固定，$\theta=(p-2)/(p-1)$，使 $(2-\theta)\nu'<1$。对 $i\notin S$，取二进数 $l_i$，在
$$
      \tfrac18\min\{\operatorname{dist}(i,S),RN^{-C_3}\}
$$
的相邻较小档，下截至一，$C_3$ 足够大使 $N^{C_1}X_{l_i}/X_R$ 有界，限 $l_i>1$，且两端邻域互离。定义 $U_i=M_i(l_i)/a_R$，用 (1) 中的 $2p$ 阶，在小于 $n^{\sigma_0}$ 的档则直接用 $1/a_R$。给两座开盒以外的所有角后两根条件独立，各自的全部本地报告均为白表，故由条件 Jensen 和 Hölder，
$$
                \|F_{ij}\|_p\lesssim U_i U_j .
$$
已钉位置直接记零。若有一个小尺度用一，则也可提前给出该点。

对某 $\zeta>0$，有 $R^{-3}\sum U_i^{(2-\theta)(1+\zeta)}\lesssim N^{C_4}$。确实在 $l_i=l\ge n^{\sigma_0}$ 的档，(1) 先对全位置给 $U_i$ 的固定高阶范数上盖 $C_p(R/l)^\nu$，再按该档体积比例至多 $C N^{C_5}l/R$ 用 Hölder。最高档用 $N^{C_5}$ 吸收其比值。因为 $(2-\theta)\nu'<1$，先取 $\zeta$ 小，再取高矩足够大，几何和就有界。$l_i<n^{\sigma_0}$ 时，取 $\sigma_0>0$ 足够小，$1/a_R\lesssim R^\nu\lesssim(R/l_i)^{\nu'}$，直接使用体积比例即可。若 $R$ 是 $N$ 的固定幂，也可全用一。

于是
$$
              E F_{ij}^2\lesssim
                       (E F_{ij})^\theta(U_i U_j)^{2-\theta}
$$
对两端及计划平均后，用 Hölder 及首矩的空间高阶上盖与 $\Xi$ 插值，至多 $C N^{C_6}\Xi^{c_2}$。这对两个精度参数一致。按[双表微分](../../../ising-to-o-n/work/xy-cft/pressure/covariance.md)，每项所乘 $u_i u_j g_R^2\lesssim N^{2C_1}R^{-6}$，即得 (6)。因已用两端正隙，未要求对角项和贴真角的奇性同时处理。
