# 条件角图两条不同开迹的近处相遇

研究推导，待复核。采用[齐次场的无损分离词 (2)](pier.md#结论)，包括三、四分量约定。$s$ 为[真实磁化所取尺度](spar.md#结论)，$\tau=hms^3$。先在有限偶周期体积 $V$ 抽真实有场半径表 $a_i=r_i^2$，给定表后始终只在角图上使用[重复配偶检验 (1)](../../../ising-to-o-n/work/xy-cft/surplus/local.md)，角边为 $\beta r_i r_j$、场为 $h r_i$。用空心上标记不带物理半径的角读数，令
$$
 \begin{gathered}
 m_i=r_i m_i^\circ,\quad U_i=r_i^2 U_i^\circ,\quad
 L_{ij}=r_i^2r_j^2 L_{ij}^\circ,\quad P_{ij}=r_i^2 r_j P_{ij}^\circ,\\
   \mathcal S_i=r_i^4 S_i,\qquad Y(l)=l^3 b_l^2 .
 \end{gathered}
$$
$S_i$ 为两条不同开迹于 $i$ 处的单纯形份额之积，按有序迹对求和。下文 $E$ 同时平均真实表与所需的条件角图随机量，$\limsup_V$ 先固定 $h$ 及外部尺度。

## 近对上盖

对任意固定 $p\ge1$，$1\le l\le s$，边长 $l$ 的格盒 $F$，
$$
      \boxed{\qquad
        \limsup_V E\left(\sum_{i\in F}\mathcal S_i\right)^p
                                       \lesssim_p Y(l)^p .
            \qquad}                                                 \tag{1}
$$
因此对任意逐表选择的 $0\le w_i\le r_i^4$，取所引检验的近对 $\mathcal N=\{(i,j):|i-j|\le s\}$，令 $Q_{\rm 近},D_{\rm 近}$ 为 $Q,D$ 在近对上的部分，含对角线，则
$$
      \boxed{\qquad
          \limsup_V V^{-1} E(Q_{\rm 近}+D_{\rm 近})
                         \lesssim s^3 b_s^4 .
             \qquad}                                               \tag{2}
$$
相应误差乘 $hm/b_s^4$ 正好为 $O(\tau)$。

取固定大整数 $k$。对 $k$ 个互异点上可沿每条开迹交替赋号的段选择，按[小盒相遇 (5)](../../../ising-to-o-n/work/xy-cft/conductance/square.md#小盒内的相遇质量)，给定表的 $\prod_i\mathcal S_i$ 中这部分期望至多
$$
             \sum_{\sigma_i=\pm1}
             \left\langle\prod_i P_{x_i}^{(2\sigma_i)}
                                               \right\rangle_{a,h}^{2}.
$$
$P_x^{(2)}=r_x^2e^{2\mathrm i\theta_x}$，负号取共轭。每个 $r_i^4$ 正好补入两份物理角图的二荷半径。给定 $h,l$，用[角图局部截断](../passage/local.md#磁词对边的响应)在任一周期表聚点取得乘积极限。当位置互距至少 $l/(2L)$ 时，[无损分离词 (2)](pier.md#结论)给该平方和的表平均至多 $C_{k,L} b_l^{2k}$，$L$ 为固定大整数。非中性表也有此界。

说明相遇点选择。按 $\mathcal S_i$ 在 $F$ 内及其段分解归一后独立抽 $k$ 点，零质量时无需抽。按所引[小盒相遇](../../../ising-to-o-n/work/xy-cft/conductance/square.md#小盒内的相遇质量)中的组合论证，以至少 $c_k>0$ 的概率能赋交替号。具体先独立抽充分大的 $P(k)$ 枚，有某 $k$ 枚的迹对互不相交，或共用一个迹且另迹各异，或同一对且沿两条迹的次序相同或相反。前二者用极大匹配的端覆盖，后一种用单调子列。均匀挑一个 $k$ 元子集即得，允许先给平手独立排序号。此结论对各点各段的任意权都成立。

若抽到某对距离小于 $l/(2L)$ 的概率至少 $c_k/2$，则在各坐标分为 $L$ 份后，至少一格占质量 $\gtrsim_k1$，因为近对只分布在有界数目的邻格内。否则有至少 $c_k/2$ 的概率能同时赋号及分离。将两种情形相加，$A_k(l)$ 记 (1) 左端的 $k$ 次矩上确界，则
$$
         A_k(l)\le C_k L^3 A_k(\lceil l/L\rceil)+C_{k,L} Y(l)^k .
$$
取 $k$ 足够大使 $k(3-2p_*)>3$，$p_*<3/2$ 是二荷相对幂 $b_d/b_l\lesssim(l/d)^{p_*}$。再取 $L$ 大，使 $l>2L$ 时递推可在 $Y(l)^k$ 单位下吸收。小尺度 $\mathcal S_i\le1$，其余阶数由 Hölder 得 (1)。

环面按 $s$ 格距分盒，近对仅在有界多个邻盒内，(1) 的二阶及 Cauchy 给 (2) 的 $Q$ 部分。$D$ 对角至多 $\sum_i U_i^2$，除以 $V$ 后按 (2) 的[无损上盖](pier.md#结论)给 $C b_s^2\lesssim s^3 b_s^4$。非对角近对至多 $U_iU_jL_{ij}$，而
$$
           0\le 2L_{ij}\le\langle P_i^2\bar P_j^2\rangle_{a,h}.
$$
故按同一上盖和 Hölder，各对的表均值在极限中至多 $C b_s^2 b_{|i-j|}^2$。对 $|i-j|\le s$ 求和用 $2p_*<3$ 即证 (2)。

## 在有下界的端上只需控制远处平方和

更一般地，选任意可依赖表的权 $w_i=r_i^4 v_i$，$0\le v_i\le1$。假设在 $v_i>0$ 的点上
$$
                  m_i\ge \delta m,\qquad U_i\le \delta^{-1} b_s
$$
某固定 $\delta>0$。记
$$
      Q_{\rm 远}=\sum_{|i-j|>s}v_i v_j L_{ij}^2 .
$$
则逐表有
$$
        D_{\rm 远}\le C_\delta Q_{\rm 远}^{1/2}
                                      (V b_s^4/(hm))^{1/2}.
$$
事实上该项正是
$$
          \sum_{|i-j|>s} v_i v_j L_{ij} U_j
                              \min\{U_i,2P_{ij}/m_j\}.
$$
用 Cauchy，另一平方和逐对按 $2v_i v_j U_j^2 U_i P_{ij}/m_j$ 上盖。横向 Ward $h\sum_j P_{ij}=2U_i$ 直接给所需上界。因此在所取端上仅需处理 $Q_{\rm 远}$。以上阈值本身的坏点概率随 $\delta\downarrow0$ 一致趋零，先取周期上极限，再令 $h\downarrow0$，由[一端因子 (1)](pier.md#结论)及 $L_0>0$。若造成的损失仅按 $h\partial_h U_i$ 读，则同样可忽略到 $o_\delta(1)b_s$，因为[单份角图场导数 (2)](../passage/slope.md#一枚磁词的复参数)给 $|h\partial_h U_i|\le C U_i$，后者有二阶矩上盖。

## 只在截断角图上验证的充分条件

也可直接取 $\Lambda_h$ 为边长至少 $h^{-3}$ 的有限格盒，$V=|\Lambda_h|$。用 $\lambda_h$ 抽真场的无限表，只截角图，在 $\Lambda_h$ 内取自由边界，场 $h$ 不变。其余记号改读此有限角图。若沿每个 $h\downarrow0,\ \tau\to0$ 的列，对任意固定 $\delta_0>0$，可选取盒及任一可测的表依赖点集 $A$ 使
$$
     E|\Lambda_h\setminus A|\le\delta_0 V,\qquad
     \frac{hm}{V b_s^4}
       E\sum_{\substack{i,j\in A\\ |i-j|>s}}L_{ij}^2=o(1),          \tag{R}
$$
则
$$
       \boxed{\qquad
          \tau\asymp1,\qquad m(h_j)\asymp a_j,\qquad
                       U(h_j)\asymp b_j,\qquad h_j=(j^3 a_j)^{-1}.
              \qquad}                                              \tag{3}
$$
相应[原表齐次场 (M)](beam.md#结论)即由冻结均值不超过真值给出。这里 (R) 仍为待输入条件。

在截断图中，(1)–(2) 可去掉 $\limsup_V$ 直接使用。上述每项分离角磁词可按角 Ginibre 添边增场至该表的全格值，每次只给一个完整词作上盖。置 $v_i$ 为 $A$ 中满足前节两个门槛且距盒外至少 $h^{-2}$ 的点的指标。按[角图局部截断](../passage/local.md#磁词对边的响应)及全格的单点门槛，先按 $\delta_0$ 选定充分小的固定 $\delta$，有
$$
           V^{-1} E\sum_i(1-v_i)\le 3\delta_0
$$
于充分小的 $h$。截断误差低于任意预先指定的 $h$ 次幂，边缘比例为 $O(h)$。

在[有限图检验 (1)](../../../ising-to-o-n/work/xy-cft/surplus/local.md#任意一组场端与一组观测点)取全部场腿及 $w_i=r_i^4v_i$。令 $\dot U_i=h\partial_h U_i$，对固定表只微分角期望，$v_i$ 在检验中为给定系数。右侧 $\mathcal A=h\sum_i m_i$ 的均值不超过 $Vhm$，$E(Q+D)=o(V b_s^4/(hm))$ 由 (2)、(R) 及前节成立。对表取 Cauchy 得
$$
             V^{-1} E\sum_i v_i \dot U_i^2=o(b_s^2).
$$
而 $\dot U_i\lesssim U_i$ 且 $E U_i^2\lesssim b_s^2$。故 $V^{-1} E\sum_i\dot U_i\le [C\sqrt{\delta_0}+o(1)]b_s$。在深处把 $\dot U_i$ 换成全格固定表导数代价仍是任意幂小，直接在 $[h/2,2h]$ 用中心差商及[复场界 (2)](../passage/slope.md#一枚磁词的复参数)即可。边缘上两份读数的均值均按 $C b_s$ 上估。由[真实场导数 (3)–(4)](../passage/slope.md#三种取表次序)及 $U\asymp b_s$，令 $\delta_0\downarrow0$ 得
$$
               h\partial_h\log U(h)\to0
                       \qquad(h\downarrow0,\ \tau(h)\to0).
$$

以[稍弱场的选取](../../../ising-to-o-n/work/xy-cft/surplus/selection.md#选一段稍弱的场)结束。由[真场定标](spar.md#结论)，对 $v\le h$，
$$
     1\le s(v)/s(h)\lesssim[m(h)/m(v)]^2,\qquad
          U(v)/U(h)\lesssim[m(v)/m(h)]^2 .
$$

若 $\tau(h_0)\to0$，固定 $\alpha=1/10$，取 $u\in(0,1)$ 足够小。沿 $h=h_0 u^k$ 取首个 $m(uh)\le u^\alpha m(h)$ 的 $k\ge0$，必可取到，因 $m(h)\lesssim h^{1/5}$。则
$$
       \tau(h)\lesssim\tau(h_0)(h/h_0)^{1-5\alpha}\to0,
                \qquad U(uh)\le U(h)/2 .
$$
由 $m(uh)\ge u m(h)$，$[uh,h]$ 上 $\tau(v)\to0$ 一致。对 $\log U$ 作一次中值定理即有矛盾。于是 $\tau$ 有正下界，既有上界又给 $h\asymp h_{s(h)}$。由于各格距的严格相对幂，$h=h_j$ 时必有 $s(h)\asymp j$，再用真场定标得 (3)。
