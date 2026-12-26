# 遍历段上的真终点迟返不需要第二次行和比较

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，用[停后时间](after.md)的记号并假设该页的普通超一次增长 (1)。在荷比有正平均降速的长段上，直接对普通桥证明以下迟返概率上界。由此在[统一增长](../endpoint/uniform.md)的证明中可删去[第二次换端的假设 (3)](../endpoint/bridge.md#两项待证的格点比较)。首入的 (2) 和[首次越过高度的平均比较](../endpoint/landing.md)仍开。

## 有限段的条件和结论

取 $R=2^N r$，$R,r$ 二进，$B=Q_r(o)$，$x\in Q_{2r}(o)$，$\delta R\le |p-o|\le C R$，其中 $0<\delta<C$ 固定。给定 $\gamma>0$，取 $\varepsilon_0>0$ 充分小。假设在所用段上有
$$
       \left|\log_2(d_r/d_{2^j r})-\gamma j\right|
                        \le \varepsilon_0 j \qquad(j_0\le j\le N).
                                                                    \tag{1}
$$
这里 $j_0$ 固定，可任意大。不要求以每个中间点为起点也有 (1)。按二点归一，取 $x\to p$ 的普通桥。存在 $c_1,C_1>0$，使得对所有充分大的 $m$ 和 $N\ge m+C_\delta$，
$$
 \boxed{\quad
 \mathbb P_{xp}\{\text{先到距 }o\text{ 至少 }2^m r
                         \text{ 处，以后再到 }B\}
                     \le C_1 e^{-c_1\sqrt m}.
 \quad}                                                            \tag{2}
$$
常数可依赖 (1) 和普通增长的常数及外端几何，阈值亦可依赖 $j_0$。先取固定各长度的大自由盒穷竭上极限。只需 $r$ 及 $N-m$ 足够大，估计不含另一个尺度的损失。

## 一条臂的晚到时间

在本文的普通增长下，有[首次走远以后的标记上界 (2)](../amplitude/first.md#首达前的时间和回头的代价)，无须该文的全格距极限。具体地，设 $D=|p-x|\ge 10h$，$1\vee|i-x|=l\le h/100$，$\tau_h$ 为由 $x$ 首次到达距 $x$ 为 $h$ 处。则
$$
              \mathbb E_{xp} T_i^{\ge\tau_h}
                               \lesssim \sqrt{b_l b_h}.           \tag{3}
$$
说明用到的输入。依所引证明，将时间标记处切成去 $x,p$ 的两臂，近臂必须走到距 $x$ 至少 $h$ 处。读近臂到距 $i$ 为 $\lfloor l/4\rfloor$ 的第一次出口 $z$，记前缀传递权为 $d\alpha$，余核为 $G_q$。对有界小 $l$ 可用空前缀。根闭迹触面给 $\int G_q(z,i)d\alpha\lesssim b_l$。用[推远镜面](../amplitude/reach.md)保留局部削弱时，走远的代价由每档有限项
$$
        J_w=\int G_q(z,w)G_q(i,p)d\alpha
$$
的和上界。镜像端 $w$ 满足 $|w-i|\asymp a$、$|w-p|\gtrsim a\vee D$，档距 $a$ 从 $h$ 的固定倍数起按至少 $3/2$ 的比值增长。以上只用固定几何与正性。由[前缀上的两个平方](../amplitude/first.md#前缀上的两个平方)，
$$
           J_w^2\le H_{wp}(i)\,[J_w+C b_l G(w-p)] .
$$
其中 $H_{wp}(i)=\langle z_i^2\bar z_w\bar z_p\rangle$。现在由[三条尺度比较 (3)](after.md#一次停步)及[一枚远端 (2)](../../large-charge/onefar.md)，有
$$
           H_{wp}(i)\lesssim b_{a\wedge D} a_{a\vee D},\qquad
           J_w\lesssim a_{a\vee D}\sqrt{b_l b_{a\wedge D}} .
$$
分别在 $a\le D$ 及 $a>D$ 几何求和，除以 $G(x-p)\asymp a_D$ 即得 (3)。所引镜像用到的单桥穷竭与固定条数桥的共同时间切口见[全格上的切口](../drift/triangle.md#两处时间切口)。

## 外端不太远时

令 $\chi$ 为[停后小盒时间 (2)](after.md)中的正指数。固定
$$
    0<\kappa<\min(1/10,\chi/20),\qquad
       0<\varepsilon_0<\gamma\kappa/100 .
$$
取 $H=2^k r$，$k$ 充分大，$k\le N$。本节暂把远端改名为 $p'$，只要求
$$
               16H\le |p'-o|\le 64H\,2^{\kappa k}.                \tag{4}
$$
用 $p'\to x$ 从 $p'$ 首入 $B$ 以后的时间记作 $T^+$，用 $x\to p'$ 从 $x$ 读到首次距 $x$ 为 $h=\lfloor H/2\rfloor$ **以前**的时间记作 $T^<$。对同一条桥反读即可同时定义。若从 $x$ 达到距 $o$ 至少 $H$ 后又回到 $B$，则逐点 $T^+\ge T^<$，因为从 $p'$ 首入的位置就是从 $x$ 最后一次在 $B$ 的位置。到达步的停留计在 $T^+$ 内。

取二进 $M\le |p'-o|<2M$。在
$$
             (1-\kappa)k\le j\le(1-\kappa/2)k
$$
中可选 $n\gtrsim\sqrt k$ 对半径 $s_i,\ell_i$，全为 $2^jr$，满足[端点指定环 (2)](../endpoint/annular.md#结论)，其中 $\epsilon=e^{-c_2\sqrt k}$，$c_2>0$ 可充分小。确实由 (1)，该区间内 $\log_2(d_r/d_{2^jr})$ 的总增长至少为 $c_3 k$，$c_3>0$。相邻增量由[二荷近纪录 (2)](../pole/history.md)一致有界。分成长度 $\lceil\sqrt k\rceil$ 的不交段，末尾不足一段可删，至少 $c_4\sqrt k$ 段的增量大于 $c_4\sqrt k$。取这些段中同一奇偶编号的一半以上，按半径由大到小排列，各自小端为 $s_i$、大端为 $\ell_i$。间距及降幅即够，且 $100\ell_1\le |p'-x|$、$100(1+|x-o|)\le s_n$。可取 $n\asymp\sqrt k$。

记 $I_s=Q_s(o)\setminus Q_{\lfloor s/2\rfloor}(o)$。指定环给
$$
       \mathbb P_{xp'}\Big\{\sum_i T(I_{s_i})/\Gamma_{s_i}
                                             \le1\Big\}
                            \lesssim e^{-c_5\sqrt k}.              \tag{5}
$$
对所选的 $s$ 及 $v\in I_s$，有 $|v-x|\asymp s$，且 $s/h\lesssim 2^{-\kappa k/2}$。用 (3) 求和，
$$
      \mathbb E_{xp'} (T-T^<)(I_s)/\Gamma_s
                      \lesssim\sqrt{b_h/b_s}\lesssim 2^{-\kappa k/4}.
$$
故除去概率 $O(e^{-c_6\sqrt k})$，所选各环的归一化 $T^<$ 之和至少为 $1/2$。另一方面由 (4)，$M/s\lesssim 2^{2\kappa k}$，$I_s\subset Q_{M/8}(o)$。$b_s\ge b_M$ 给 $\Gamma_M/\Gamma_s\le (M/s)^3$，所以[停后时间 (2)](after.md)给
$$
        \mathbb E_{xp'}\sum_i T^+(I_{s_i})/\Gamma_{s_i}
                  \lesssim n\,2^{6\kappa k}(r/M)^\chi
                  \lesssim\sqrt k\,2^{-(\chi-6\kappa)k}.           \tag{6}
$$
因而在 (4) 的外端范围内，
$$
 \mathbb P_{xp'}\{\text{达到距 }o\text{ 至少 }H\text{ 后回到 }B\}
                         \lesssim e^{-c_6'\sqrt k}.                \tag{7}
$$
这里不限制出去的最远距离。

## 只把有限前缀换到近一些的终端

若 $|p-o|>64H\,2^{\kappa k}$，取
$$
    A=2^{\lfloor(1+\kappa)k\rfloor}r,\qquad
    l=2^{\lfloor(1+4\kappa/5)k\rfloor}r,\qquad
                         p'=x+A e_1,\quad y=x+l e_1.
$$
大 $k$ 时 $p'$ 满足 (4)。若 $A>R$，则 $A/R$ 由 $C$ 约束，以下在对数中可用 $N$ 替换 $\log_2(A/r)$，代价为 $O_C(1)$。由 (1)、比值在固定倍率的可比性，
$$
                          d_A/d_l\lesssim 2^{-c_7 k}.              \tag{8}
$$
取足够大的 $k$ 时 $l<R$。按[单侧换元 (2)–(3)](../axis/exchange.md#一侧换元)的证明比较两条桥从 $x$ 首次到距 $x$ 为 $3H$ 的位置以前的前缀，包括入步而不读其停留。对任何这样的事件 $E$ 有
$$
 \mathbb P_{xp}(E)\le
       (1+C_2 2^{-c_8 k})\mathbb P_{xp'}(E)+C_2 2^{-c_8 k}.
                                                                    \tag{9}
$$
为说明此处无需额外纪录条件，记出口为 $v$，前缀传递权为 $d\omega$，当前余核为 $G_q,C_q$，后者记整数荷矩。用[差方向交换 (3)](../../large-charge/dipole.md#输入和交换)，
$$
  G_q(v,p)G_q(y,p')\le G_q(v,p')G_q(y,p)+C_q(v+y-p'-p).
$$
因 $q$ 只在 $Q_{3H}(x)$ 内可变，[块最大相关](../../non-gaussianity/transport/box.md)给
$$
     G_q(y,p')\ge G(y-p')-C(H/l)a_l
               \ge G(x-p')\,[1-O(l/A+(H/l)(A/l)^2)] .
$$
第一步同样只保留避开该小盒的步列，第二步用[相对梯度](../../large-charge/relativegradient.md)及[尺度比较 (3)](after.md#一次停步)。有限自由盒计算时可再减去自由穷竭下消失的量，界对前缀一致。两误差均呈指数衰减。又 $G_q(y,p)\le(1+O(l/A))G(x-p)$。按所引[真前缀积分](../axis/exchange.md#真前缀的总质量)，在 $E$ 上对 $d\omega$ 积分时最后一项至多 $C_\infty(x+y-p'-p)$。对该四点用[一端裂腿 (3)](../pole/history.md#结论)及 (8)，除以 $G(x-p')G(x-p)$ 后至多 $C d_A/d_l$。这证明 (9)，没有对裸前缀传递权的总质量作估计。

## 分档和应用

在 $k=m,\ldots,k_*$ 取 $H=2^k r$，$k_*$ 为满足 $16H\le |p-o|$ 的最大指标与 $N$ 的较小者。若 $|p-o|>64H\,2^{\kappa k}$，则只计达到距 $o$ 为 $H$ 以后、首次达到距 $o$ 为 $2H$ **以前**返回 $B$ 的事件。该事件可在 (9) 的前缀上判断。由 (9) 和 (7) 费用至多 $C_3e^{-c_9\sqrt k}$。首个满足 (4) 的指标，直接以原来的 $p$ 用 (7) 计全部以后的返回就够了。这样的指标一定存在，因为最末 $H$ 与 $|p-o|$ 可比，外端几何固定。若到达 $2^m r$ 以后返回 $B$，按这次返回以前的最大半径分档，必有上述事件之一。求和并略减指数常数即得 (2)。

现在假设[首越平均 (1)](../endpoint/landing.md)及[首入比较 (2)](../endpoint/bridge.md#两项待证的格点比较)，保留后者的有限环表与原来的量词。则[全区间超三半增长及各盒严格亏损 (1)](../endpoint/uniform.md)成立。原证明由首越平均得到普通增长及高斯不变概率的指数二。非高斯遍历分量的荷比平均降速 $\gamma$ 严格为正，且用首入比较的无附加筛选部分已排除普通增长率小于 $3/2$。这些步骤都不用迟返比较。

对剩下的增长率恰为 $3/2$ 的情形，在[原文的回返集合 (4)](../endpoint/uniform.md#排除恰好三半)上再要求
$$
        \left|\sum_{i=0}^{j-1}v_i-\gamma j\right|
                 \le \varepsilon_0 j/2\qquad(j\ge j_0),
        \qquad v_i=\log_2(d_{2^ir}/d_{2^{i+1}r})
$$
（右端指表上的相应增量）。由点态遍历，增大 $j_0$ 后仍有正测度。原证明选择的任意长有限段在原格实现到所需精度，就给 (1)，且仍有 $M_R/M_r\le16$ 和 $d_R/d_r\to0$，其中 $M_l=l^3a_l^2$。

在[第一次换端以后的估计](../endpoint/bridge.md#单次与两次换端)中，新桥从 $Q_{2r}(o)$ 的任一点反读，远端距 $o$ 在 $R$ 量级。先取 $m$ 使 (2) 的右侧任意小，再选原文的有限环表且 $s_n>2^{m+1}r$。表中各半径仍取 $r$ 的预定整数倍。若首入以后的部分承担了某个所列环的时间，它从首入点出发走到了距 $o$ 至少 $2^m r$ 的地方。反读时从新端点到过该处，随后必回到 $B$，质量已由 (2) 控制。否则所有环时间都在首入以前，用[整桥指定环](../endpoint/annular.md)即可。这给原文的 (5)，不再作第二次换端。其余相遇计数及遍历论证照用。这里没有由迟返概率的小量推出原假设 (3) 对一切区间和一切事件的结论。
