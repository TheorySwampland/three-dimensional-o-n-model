# 先离开宏观邻域再回到标记附近的时间

研究推导，待复核。用[真表停后邻域](moat.md)的 $R,n,M,V,f,\Pi$，并取 $U$ 为 $V$ 内有固定余量的宏观格胞。普通端 $f$ 在两头相同且非负，按最大密度 $C/n$，与 $V$ 的距离为 $[cR,CR]$。取 $h>0$ 固定足够小。以
$$
                   d\mathscr M=M^{-1}\mathbf1_{\{x_v\in U\}}
                                       dv\,d\Pi
$$
计标记，$x_v$ 是时刻 $v$ 的位置，$v$ 按真实停留时间积分。从 $v$ 向前和向后各走到首次距 $x_v$ 至少 $hR$，记其后两段的合计时间表为 $T^{\rm out}_{v,h}$。本页只用二进小固定比率 $\delta>0,\ t=\delta R$，先取 $R\to\infty$。

## 结论

对某固定 $\epsilon'>0$，
$$
       \limsup_R\int\frac{T^{\rm out}_{v,h}(x_v+Q_{4t})}{M}\,
                           d\mathscr M\lesssim_h\delta^{3/2+\epsilon'} .
                                                                    \tag{1}
$$
若在所用列上一切固定小二进 $\delta$ 有 $W_{\delta R}\asymp W_R$，常数不读 $\delta$，则
$$
 \begin{gathered}
   \lim_{\eta\downarrow0}\limsup_R\mathscr M
                 \{\min(S_v^+,S_v^-)<\eta M\}=0,\\
   \lim_{\delta\downarrow0}\limsup_R\mathscr M
       \{\text{任一方向首达 }hR
                  \text{ 后还访问 }x_v+Q_{\delta R}\}=0 .           \tag{2}
 \end{gathered}
$$
$S_v^\pm$ 是各自首达以前的单向时间。采用[内部标记迟返](../../../ising-to-o-n/work/xy-cft/axis/marked.md)的分区，但不用在固定半径表的余图中直接作镜像。

## 整表普通链

用全格自由角图。对固定两端的未归一路律，可在递增自由盒中对每份有限链取单调极限。该极限的总质量在几乎每张表上恰为全格二点。确实对一座含两端的固定大盒，只读留在其中的链，配分比随恢复外边而减小。按[真表六面界](mirror.md#放大固定倍数)，在更大的任意固定自由图上读这类链，表平均不低于真周期极限中的同一类下界。先取该大图极限再放开限制，损失趋零。该操作对有限盒内可数步列用一个固定自由图的有限总质量支配；另一方面总量不超过角二点极限。因此有上述等号。两根同表条件独立的链按同一方式取出。用到任意前缀不等式时也可先在充分大的自由图上作，再传极限。若需[同址根闭迹](mirror.md#过点面的误差)在全格图出 $Q_l$ 的表平均上界，用总量减去上述留盒下界，得到 $C b_l$。这里的出盒估计只在**初始未改图**使用。

## 从一枚普通端离开以后的返回

写 $T^{\rm late}$ 为从 $z$ 出发首次离它至少 $hR$ 后的实际时间。对 $z$ 在 $V$ 内或稍微加厚，取 $t\ll hR$。有
$$
     \limsup_R\frac1{ng M}\sum_z
        \lambda\int T^{\rm late}(z+Q_{10t})d\nu_{zf}
                        \lesssim_h \delta^{3-\rho/2}.               \tag{3}
$$
上式可只积分具有本文要求的好表。角核补满的上盖及真实磁读数均按全格计算。取可能的时间标记 $i$，将 $|z-i|\vee1$ 按二进 $l$ 分壳。在该时间切口将近臂反向，从 $i$ 读到半径 $l/16$ 的首次出口 $u$，小 $l$ 用空前缀。$d\alpha$ 为不含余程的传递权，余图上标 $p$。只保留近臂后来走出 $Q_{hR/2}(i)$ 的部分。按[先把近臂读出 (3)–(4)](../../../ising-to-o-n/work/xy-cft/amplitude/first.md#只把一条臂读到小盒外)，其质量至多
$$
          \int \nu^p_{uz}\{\text{走出 }Q_{hR/2}(i)\}
                                      G^p(i,f)\,d\alpha .
$$
这里所有腿均含当前半径。取固定有限个网格窗 $D$ 覆盖必须穿过的环带，半径充分小的固定二进比例 $R$。所需完整倍数避开 $Q_{l/8}(i)$，且 $D$ 离 $f$ 至少 $cR/2$。仍以 $D$ 记各窗三倍盒的均匀概率。由[两个弱端的乘积 (1)](harbor.md#结论)，上式至多
$$
         C_h\sum_{D}\frac{G(z,D)}g B_{i,l,D},\qquad
         B_{i,l,D}=\int G^p(u,D)G^p(i,f)\,d\alpha.                 \tag{4}
$$
每个 $B_{i,l,D}$ **不再读**该壳中 $z$ 的位置。这里不用余图的反射正性。

由[同一前缀上的两个平方](../../../ising-to-o-n/work/xy-cft/amplitude/first.md#前缀上的两个平方)，对非负窗可先固定两枚实际终点再用 Cauchy 平均，得
$$
    B_{i,l,D}^2
       \le C(2i-D-f)\left[B_{i,l,D}+
             G(D,f)\mathcal C_i(l)\right],\qquad
          \mathcal C_i(l)=\int G^p(u,i)\,d\alpha .
$$
第一因子 $C$ 是初始表的荷矩，恢复所选的同号根前缀即可。$G(D,f)\lesssim_h g$ 于好表，$\lambda\mathcal C_i(l)\lesssim b_l$ 由初始根闭迹的六面界，$\lambda C(2i-D-f)\lesssim_h b g$ 由[普通历史的三点](history.md#适用于两块不等强的格点输入)。解二次式、对表用 Cauchy，得好表上 $B_{i,l,D}$ 的积分至多 $C_h g\sqrt{b b_l}$。对 $z$ 作壳平均，$G(z,D)/g$ 的上盖由[小窗 (3)](aperture.md#同时给任意一对终点窗的上盖)为 $C_h$，只在 $l<R^{1/3}$ 时改用 $R^{o(1)}$。这些小档在下式有负幂余量。故 (3) 的左侧在取极限前至多
$$
           C_h\sum_{l\le C t} (l/R)^3\sqrt{b_l/b}+o(1)
                                   \lesssim_h\delta^{3-\rho/2}+o(1).
$$

## 距前缀很近的点

只处理向前的标记，另一向反读。只让 $U$ 内的访问增加一只计时时钟，在时钟值 $wM$ 的所在位置取标记 $x_v$。其后首次到达与它相距至少 $hR$ 处停下，停前位置为 $\mathcal P_w$。对每个固定 $w$，该规则不读终端。取
$$
          L>3/2,\quad d=\delta^L,\qquad
    E_w=(x_v+Q_{4t})\cap
                  \{y:\operatorname{dist}(y,\mathcal P_w)\le C dR\}.
$$
$L$ 稍后指定，$C$ 足够大。所用的[加厚体积](moat.md#结论) $\bar E_w$ 仍在同类固定倍数放大内。逐路按标记位置求和，
$$
      \int|\bar E_w|\,dw
            \le C\sum_{y\in V}\mathbf1_{\{\operatorname{dist}
                       (y,\mathcal V)\le C'dR\}}\, T(y+Q_{C't})/M ,
$$
$\mathcal V$ 为全访问集。由[小盒命中与全程占据](moat.md#按离前缀的距离求和)及 Hölder，每个固定 $\gamma<1,\xi<3-\rho$ 有
$$
                   n^{-1}\int\!\int|\bar E_w|\,dw\,d\Pi
                                           \lesssim d^\gamma\delta^\xi .
$$
按[停后邻域 (2)](moat.md#结论)在 $0\le w\le\delta^{-\zeta}$ 积分用 Jensen，余下用任意阶总时间矩。故 (1) 中此项至多
$$
                    C\delta^{(\xi+L\gamma)\theta-\zeta(1-\theta)}
                                      +C\delta^3 ,
$$
任取 $\theta<1-\rho/3,\ \zeta>0$。所有余误差先在固定 $\delta$ 送 $R\to\infty$ 消去。

## 其它点换成新终点

对余下的点，用边长 $\asymp dR$ 的固定网格分格。相交小胞 $J$ 的所需固定倍邻域未动。按[远处窗与弱端的一访上盖 (3)](sprout.md#固定比例的三类上盖)，给定到达点 $u$ 及余图 $p$，
$$
          \int T_J\,d\nu^p_{u f}
                     \lesssim g\,(b_{dR}/g_{dR})
                                        \sum_{z\in J^+} G^p(u,z) .
$$
$J^+$ 为固定倍扩胞。该项只用该文假设 (A) 的上盖，来自[全格普通行](carrier.md#用同一个局部普通端单位)；下盖只在该文后面的正损失用到。这里远窗 $f$ 与所有小胞相距 $\asymp R$，故 $G^p(i,f)\lesssim g l_i$ 于核心点，端因子可在两固定比例尺度共同取用。对固定 $d$，无关 $d$ 的主常数及依赖 $d$ 的负幂误差已足够。

恢复前缀改以 $z$ 为终点，$J^+$ 重叠有界。$w$ 对应的一次时间位于 $z+Q_{10t}$，而该时间以后桥曾走到距 $z$ 至少 $hR/2$ 的位置。因此反读以后它是 (3) 的迟返时间。对 $z$ 及原起端求和，$dw=dv/M$，故 (1) 中此项至多
$$
             C_h\frac{g}{b}\frac{b_{dR}}{g_{dR}}\,
                         \delta^{3-\rho/2}
               \lesssim_h
                    \delta^{3-\rho/2-L(\rho-1-\epsilon)} .
$$
末步用[真普通严格上幂](board.md#用次幂亏损的首次到达取得全部普通相对幂)的 $\epsilon$ 及[二荷初步界](harbor.md#两桥相遇盒的个数)。先取 $L>3/2$ 使 $L(1/2-\epsilon)<3/4$，再取 $\rho$ 充分靠近 $3/2$，$\xi,\theta,\gamma$ 足够靠近 $3/2,1/2,1$，$\zeta$ 充分小。两项指数都严格超过 $3/2$，得 (1)。这一计算全在给定表实际桥上进行，只有单个远去的根闭迹用初始表平均。

## 从时间回到步列

在 $W_{\delta R}\asymp W_R$ 的列上，$M_t/M\asymp\delta^{3/2}$，故 (1) 除以 $M_t$ 仍有正幂余量。按[标记前后都有足够时间](../../../ising-to-o-n/work/xy-cft/aperture/interval.md#长区间上的标记迟返)的分格，标记所在 $t$ 格的全程时间低于 $c M_t$ 的质量至多 $C c$，用[单桥小格命中 (5)](harbor.md#两桥相遇盒的个数)对全部格求和。再去掉各格时间最初、最后 $\zeta$ 比例的标记，代价至多 $C\zeta$。若回到该格的迟返占据不足 $c\zeta M_t/2$，则两向在首达以前各有 $c\zeta M_t/2$ 时间。先选 $c,\zeta$，再取固定 $\delta$ 充分小，得 (2) 第一项。

第二项用[以剩余时间测已访问邻域](../../../ising-to-o-n/work/xy-cft/endpoint/clock.md#用余下时间测已经到达过的小邻域)。先由第一项及大盒时间高矩把总时间及单向时间截在两个固定正常数之间，单位为 $M$。因此纯步列迟返会出现为固定有限批停止之一的已有访问集小邻域中的剩余时间。因每次停留至多一，$M\to\infty$，时钟门槛可按该证明放在前后时段中间。该小邻域的平均加厚体积为 $O(\delta n)$，故[停后界](moat.md#结论)使相应标记质量趋零。两方向分别使用，即得 (2)。
