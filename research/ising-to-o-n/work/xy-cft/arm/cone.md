# 单端正锥里的真实时间

**原格推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零磁场全格距极限 W](../normalization.md)。沿用[指定两端的占据](fixed.md)的 $g_s,b_s,\Gamma_s=s^3b_s$ 及最大范数。用 $\Pi_{xy}$ 表总质量 $G_\infty(x,y)$ 的普通复桥，$T_B$ 是 $B$ 中的实际时间。以下不需标准柱曲率界。

## 每档可指定一个方向

取 $R\le |x-y|$，固定 $0<\rho<1/16$。有与桥及半径无关的 $L,R_0<\infty$ 和 $0<\theta<1$。置 $R_j=\lfloor RL^{-j}\rfloor$，$1\le j\le k$，要求 $R_k\ge R_0$。在每档取一个预定集合
$$
   I_j\subset\{R_j/2<|z-x|\le R_j\},\qquad
                        |I_j|\ge \rho R_j^3 .
$$
这里集合的大小表示点数。允许各档方向不同。存在固定的 $\lambda>0$ 使
$$
 \boxed{\qquad
    \int \exp\left(-\lambda\sum_{j=1}^k
                  \frac{T_{I_j}}{\Gamma_{R_j}}\right)d\Pi_{xy}
                      \le \theta^k G_\infty(x,y) .
       \qquad}                                                       \tag{1}
$$
例如给定坐标方向 $e$，可在正锥中取 $I_j=x+3R_j e/4+Q_{R_j/8}$，中心与半径按格点取整，$\rho$ 固定充分小。

核对[当前图的单层估计 (2)](fixed.md#当前图与一个环带)。该处的 $Q,f$ 仍是整个立方体及其均匀概率。只将 $I$ 换成 $I_j$，在 $d_*$ 中也作此替换。$d_x$ 控制 $G_q(i,x)$ 低于门槛的点数，$\sum f_i d_i$ 控制坏行数，$d_*$ 控制三点损失超标的点数。取 $\delta$ 充分小可以使三批点的合计数目少于 $\rho R_j^3/2$。在剩余点 $i$ 上，[移到指定根 (3)](fixed.md#在环带里移到指定根)只用 $|i-x|\ge R_j/2$ 及 $i\in Q$。该处引入的两枚辅助腿仍遍取整个 $Q$，分离三点下界在任意 $i\in Q$ 有同一常数，靠边时向盒内取分离小盒即可。因此单层两式保持，只改常数。

在[适应的退火估计](fixed.md#检查条件的平均费用)中，使用新 $I_j$ 时启用集 $J$ 仍在原环带内，速率仍逐点不超过 $\mathbf1_{Q_{R_j}}/\Gamma_{R_j}$。$d_*$ 的平均增量用原整环带上界，因为各项都沿删圈递增。较小邻域的微移估计只检查当前 $u\in J$ 到 $x$ 的距离。故[各级相对递推](fixed.md#各级质量的相对递推)原样给 $S_{k+1}\le \theta^kG_\infty(x,y)$。最后的确定速率上盖则取 $\mathbf1_{I_j}/\Gamma_{R_j}$，不扩大到整个盒。用普通复桥的质量单位即得 (1)。

## 内半径和首达截断

取 $1\le h\le R$，保留上式半径 $\ge h$ 的各档，记并为 $B$。若 $R_j<R_0$ 则无需在 $B$ 中保留该档。对任意 $0<z\le1$，
$$
 \boxed{\qquad
   \Pi_{xy}\{T_B\le z\Gamma_R\}
     \le C G_\infty(x,y)\,[z^c+(h/R)^c] .
       \qquad}                                                       \tag{2}
$$
也可只计在首次达到 $x+\partial Q_R$ 前的时间。此处 $h$ 是小尺度的截止，不能与 $R$ 有固定正比例而仍宣称任意小量。

确实，先取尚有 $R_j\ge \max(h,R_0,R z^{1/6})$ 的档，若 $z$ 过大或半径比过小则直接用总质量。由 $b_r$ 单调，
$$
   \sum_j T_{I_j}/\Gamma_{R_j}
              \le C z (R/R_k)^3\le C
$$
在左端事件上成立。将档数代入 (1)，$R_0/R\lesssim h/R$，得到 (2)。对只计首达前时间的情形，令 $a=\max(z,h/R)$，只取 $R^\prime=\lfloor R a^\nu\rfloor$ 内的档，$\nu>0$ 充分小。用最靠外保留档的前一档作 (2) 的起始尺度，必要时直接以原尺度开头。各档仍用原来的整数半径，直接在 (1) 中把实参数 $R$ 换为相应的 $RL^{-m}$ 即可。由[晚返上界 (2)](../amplitude/first.md#首达前的时间和回头的代价)，
$$
       \int T^>_{Q_{R^\prime}(x)}\,d\Pi_{xy}
                      \lesssim G_\infty(x,y)\Gamma_{R^\prime}
                                      \sqrt{b_R/b_{R^\prime}} .
$$
此式在 $a$ 充分小时适用。$\sqrt{b_R/b_{R^\prime}}\le C a^\eta$ 对某个 $\eta>0$ 成立，$z\Gamma_R/\Gamma_{R^\prime}\le C a^{1-3\nu}$。取 $0<\eta^\prime<\min(\eta,1-3\nu)$，以 $a^{\eta^\prime}\Gamma_{R^\prime}$ 作晚返门槛，Markov 后再用 (2) 即可，因 $h/R^\prime\lesssim a^{1-\nu}$。

## 挨近平面的真盒

给定 $b>0$，$D_2<d<3$。取 $x,y$ 的第一坐标满足
$$
         -\delta R\le x_1\le0,\qquad y_1\ge 2bR,\qquad
                     0<\delta<b/100 ,
$$
两端的其余坐标限于 $[-H R,H R]$，且 $|x-y|\le C_0R$。在 $0<x_1^\prime<bR$ 的开板里可公开抽取 $O_{b,H}(N^d)$ 个半径 $r=\lfloor R/N\rfloor$ 的真盒，使
$$
   \limsup_{N\to\infty}\limsup_{R\to\infty}
           \frac{ E_{\rm plan}\Pi_{xy}\{\text{未碰任一真盒}\} }
                       {G_\infty(x,y)}
                           \le C(\delta/b)^c .                       \tag{3}
$$
取上极限时允许任意选择上述端点。常数 $C,c$ 不依赖 $b,\delta$。在[正宽平板](../marked/slab.md#平板上的真盒筛选)的尺度选择下，这些真盒可以遵守该处的最小间隔和逐档壁距限制。计划不依赖端点。

取首档以前的半径 $\lfloor bR\rfloor$，每档选正第一坐标锥内的小盒，取 $h=\lceil8\delta R\rceil$。于是所计区域包含于
$$
        [2\delta R, bR/2]\times[-(H+b)R,(H+b)R]^2
$$
其中 $L\ge4$。以 $z=N^{-\epsilon}$ 用 (2)。选 $0<4\epsilon<d-D_2$。对这个固定区域按[均匀大块和随机原点](../marked/slab.md#平板上的真盒筛选)选真盒，中心范围稍放大，仍在板内。具体地，在边长 $r$ 的格子中每边约 $N^{1-d/3}$ 格组成大块，在各大块均匀独立选一格。若所选格中心距其它中心小于大块边长的小固定倍数就不保留。对指定格，先选中它，再使相邻大块的中心都离它足够远，概率至少为 $c N^{-3+d}$。若要保留[逐档壁](../fractal/thin.md#尺度选择)，先作共同随机平移。每个点落入扩大一格后的禁区的概率为 $O(N^{-\sigma})$，可先付该误差以保留至少半数的时间，和上引平板证明相同。

由[保留全格单位的上占据](../amplitude/occupation.md#允许重访)及对 $O_{b,H}(N^3)$ 个格求和，除去 $o_N(1)G_\infty(x,y)$ 的质量，每格时间不超过 $N^\epsilon\Gamma_r$。因此在 (2) 的例外及以上损失外至少 $c_b N^{3-D_2-3\epsilon}$ 格有可选点，由 $\Gamma_{\lfloor bR\rfloor}/\Gamma_r\gtrsim_{b,\epsilon} N^{3-D_2-\epsilon}$。其中取模三互离的一组，取盒全漏的概率至多 $\exp(-c_b N^{d-D_2-3\epsilon})$。这证明 (3)，也可对任意非负端权先积分再按总质量归一。这里只解决贴近一侧端点的回避项，未把任意深的负侧磁记录移成薄片，也未进行真盒到磁窗的替换。
