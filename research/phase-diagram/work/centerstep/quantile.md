# 一只方环的冻结接线分位数与任意 Gibbs 态

**研究推导，待复核。** 三维最近邻 XY，$\beta=\beta_\chi$，$\pi$ 为全格自由态。用[无伸缩假设的柱曲率界](../../../ising-to-o-n/work/xy-cft/operator/uniform.md)，下称 H。$\eta$ 为任意 Gibbs 态，记 $Q_r=[-r,r]^3\cap\mathbb Z^3$ 及
$$
 d(r)=D(\eta_{Q_r}\Vert\pi_{Q_r}).
$$
对 $\pi$ 的实际自旋写 $a_i=X_i^2$。在 $Q_{4l}$ 上以 $\beta\sqrt{a_i a_j}$ 为边强作零场 Ising 图。把 $Q_l$ 和 $\partial Q_{4l}$ 分别接成一根，令 $j_l(a)$ 是两根的二点的反双曲正切。与[单色紧性问题](../../../ising-to-o-n/work/xy-cft/clock/shell.md#真图中的一项尾)相同，**不改变原振幅律**。记 $M_l(s)=\pi(e^{s j_l})$。

## 单尺度结论

有统一常数 $C$，对每个整数 $l\ge1$、$0<s\le1$ 和 $R\ge C l/s$，
$$
 \boxed{\qquad
 d(R)\le C (R/l)^2\,s^{-1}(1+\log M_l(s)).
 \qquad}                                                       \tag{1}
$$
因此只要在任意一列 $l\to\infty$ 有某个固定正阶指数矩一致有界，就有全部 Gibbs 态唯一。若不唯一，则对每个固定 $s>0$ 有 $M_l(s)\to\infty$，没有例外尺度子列。

更有常数 $\delta_0,c,C>0$。设
$$
 b_L=\min\{b\ge1:\ \max_{1\le l\le L}\pi(j_l>b)\le\delta_0\}.
$$
则有
$$
 \boxed{\qquad
 \max_{1\le l\le L}\pi(j_l>t b_L)\le C e^{-c t^{3/2}},
 \qquad
 d(\lceil C b_L L\rceil)\le C' b_L^3 .
 \qquad}                                                       \tag{2}
$$
首式适用于 $t\ge0$。于是单色紧性已足以推出任意边界唯一。下文首式把[紧性提高 (7)](../../../ising-to-o-n/work/xy-cft/clock/shell.md#紧性可自行提高)中的未指定正幂提高到严格超一次，保留有限尺度。未证明 $b_L$ 有界。

## 两种分片

以下所有删边都在零场图上。H 及[曲率分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)给一项通用比较。若 $k$ 只平移的 $Q_{4l}$ 各自所对应的 $Q_{8l}$ 互离，在这些小盒内读 $a$，则联合律被各盒 $\pi$ 边缘的乘积乘 $e^{Ck}$ 上盖。确实按[任意删边集合 (9)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)同时切出所有八倍盒，每处与读数保留 $l$ 阶余量。再用[单轴双向比较 (1)](../../../ising-to-o-n/work/xy-cft/risk/wiring.md#单轴真记录对远端接线的双向密度)把每份振幅参考换回全格。正向切出时可读全角，反向换回时才要求只读单轴或其平方。

另取两面间距至少 $10l$ 的立方环，半径在 $[R,4R]$。给定 $a$ 后记环内两沿的单色接线为 $J$，仍取反双曲正切。用 $O((R/l)^2)$ 个半径 $l$ 的小盒覆盖内沿，中心在内沿，按面取 $l$ 分离网，则
$$
                         J\le 2\sum_i j_l^{(i)} .                    \tag{3}
$$
右侧用平移后的格盒函数。先用[接线并集 (1)](../../../ising-to-o-n/work/xy-cft/clock/union.md#并集的接线上界)，再补齐格边、扩大本片到小盒、扩大远端到该盒四倍外沿及其以外。补回内沿以内的边时，原端已拆片，其余内沿点不再接线。若未给全图振幅，可先任意补全。应用时让四倍盒全部落在已读区即可。一族这样的内沿若相互间距至少 $20l$，所有盒可染成固定 $K$ 类，使同类八倍盒互离，$K$ 与层数和 $R/l$ 均无关。由首项比较及 Hölder，对所用的 $k$ 只盒
$$
       \log\pi\exp\big(s\sum_i j_l^{(i)}\big)
                       \le C k+k\log M_l(Ks),\qquad s\ge0 .         \tag{4}
$$

## 固定小盒尺度累加全部层

记 $m=R/l$，取 $m$ 大。在 $Q_{2R}\setminus Q_R$ 排 $k\asymp m$ 道互离的立方环 $P_i$，每道厚 $200l$，中央厚 $100l$ 的子环记作 $U_i$，正中完整一层为 $S_i$。令 $\rho_i$ 为该 $P_i$ 的自由图。和[壳层相对熵 (2)](../interface/layer.md#两个参考律)一样同时切出各环，以 H 将每处两侧均按 $O(m^2)$ 片计费，有
$$
       \sum_i D(\eta_{U_i}\Vert(\rho_i)_{U_i})
                           \le d(2R)+C m^3 .                      \tag{5}
$$
两图在 $U_i$ 上只读完整有符号 $Y$ 时，单轴双向比较使对数密度比的绝对值至多 $Cm^2$。

给定 $Y_{U_i}$ 后，$X$ 符号在环内是共同的 Ising 相互作用，允许两侧任意给号再各自混合。两图在 $S_i$ 号表的条件概率比，其对数绝对值至多 $4(J_{i,-}+J_{i,+})$。这里 $J_{i,\pm}$ 取在中层两侧、距中层 $10l$ 到 $30l$ 的分隔带上，故 (3) 的全部读数均在 $U_i$。确实改变任一侧外号，用[单色两端交比 (3)](../../../ising-to-o-n/work/xy-cft/channel/sign.md#从单色两端到接线关联)，向带外延续正核不增加交比。逐侧改变后对任意混合同样成立。条件号的这一步只比较 $\pi,\rho_i$。相对熵用 $(Y_{U_i},\operatorname{sign}X_{S_i})$ 这份记录，因恢复整个中层后可由共同核恢复 $Q_R$，得到
$$
 d(R)\le D(\eta_{U_i}\Vert(\rho_i)_{U_i})+Cm^2
                          +4\eta(J_{i,-}+J_{i,+}).
$$
由 (3)–(5)，对所用的 $O(m^3)$ 只盒按 $\pi_{Q_{2R}}$ 作熵变分，参数取 $s/K$。总和除以 $k$ 得
$$
      d(R)\le \frac{C}{ms} d(2R)
                       + C m^2 s^{-1}(1+\log M_l(s)).
$$
取 $ms$ 充分大使首项系数至多 $1/8$，向外倍增 $R$，保持 $l,s$ 不变。因 DLR 给 $d(r)=O(r^2)$，余项消失，得 (1)。若所述指数矩沿子列有界，取 $R=\lceil C l/s\rceil$，则 $d(r)$ 全程有界，即 $\eta\ll\pi$。由[自由态的 Gibbs 极端性](../../../ising-to-o-n/work/continuity/order.md)，两者相同。这里不需在观测到小指数矩的那一列另选熵倍增良好的半径。

## 从单个分位数起步

在 $Q_r$ 至 $\partial Q_{4r}$ 中排 $m$ 道等距小环，$m\ge1$ 为任意整数。若 $r\ge100m$ 则可取 $l=\lfloor r/(100m)\rfloor$，内沿间距至少 $20l$，每道宽 $10l$。扩大两端到各道的两沿便知 $j_r$ 不超过每道的 $J$。对全部 $O(m^3)$ 只盒用 (3)、(4)，有绝对几何常数 $A,B\ge1$（也允许依赖 H）使
$$
        \log M_r(s)\le A m^3\big[1+\log M_l(Bs/m)\big].
                                                                    \tag{6}
$$
若 $r<100m$，则切断内沿的确定能量上界给 $j_r\le C_0 m^2$。两处 $m$ 均能任意选取，尤要紧的是 $B$ 不随 $m$ 增长。

先固定 $m_0\ge2B$。取 $D\ge\max(3 A m_0^3,C_0m_0^2)$，再取 $\delta_0\le e^{-D}$。设 $s_0=1/b_L$，按 $1\le r\le L$ 归纳得 $\log M_r(s_0)\le D$。小半径已满足。若 $r\ge100m_0$，对相应 $l<r$，分位数条件和 Cauchy 给
$$
        M_l(Bs_0/m_0)\le e^{1/2}+\sqrt{\delta_0 M_l(s_0)}\le 3 .
$$
代回 (6) 即可。现在对 $u\ge1$ 用 $m=\lceil Bu\rceil$ 再作一次 (6)，或小半径确定界，得 $\log M_r(u s_0)\le C u^3$。指数 Markov 优化即为 (2) 首式。最后在 (1) 用 $l=L,s=s_0$ 即得余式。

## 非唯一要求超过每个对数倍数

还能从现有的预测速率读出无条件的下界。若 $\eta\ne\pi$，则
$$
 \boxed{\quad
    \frac{d(R)}{\log R}\longrightarrow\infty,\qquad
    \frac{\log M_l(s)}{\log l}\longrightarrow\infty
          \quad(s>0\text{ 固定}),\qquad
    \frac{b_L}{(\log L)^{1/3}}\longrightarrow\infty .
 \quad}                                                         \tag{7}
$$
确实固定小窗 $Q_r$ 和其中一个事件使两态概率相差 $\epsilon>0$。给定 $\partial Q_R$ 后两态补回此事件的概率是同一函数 $f$。由[完整外部预测的所有固定阶 (1)](../../../ising-to-o-n/work/xy-cft/entropy/tower.md)，有 $\alpha>1/2$ 使
$$
       \pi\{|f-\pi(f)|\ge\epsilon/2\}\le C_{r,\epsilon,p}R^{-\alpha p}
$$
对所有固定 $p\ge1$ 成立。条件于整层可用原式中给出 $Q_{R-1}$ 外部的版本，因而没有更换边界分布。左端事件在 $\eta$ 下概率至少 $\epsilon/2$。二值熵给出 $\liminf d(R)/\log R\ge\epsilon\alpha p/2$，令 $p$ 任意大即得首式。再由 (1) 取 $R=\lceil C l/s\rceil$，并由 (2) 及 $d$ 单调性得到其余两式。

例如若单色紧性失败但在任一子列、任一固定正阶的矩 $M_l(s)$ 只按 $l$ 的多项式增长，仍可得全部 Gibbs 态唯一。这里判据用的只是普通自由态的一个局部可测量，未要求按待排除的外角态平均。

## 可以排除只有很早的尺度贡献分位数

给定 $0<\theta<1/3$，有 $\delta_\theta>0$。令 $b_L(\theta)$ 为与 (2) 中同样的门槛，但只在 $L^\theta\le l\le L$ 取最大，并以 $\delta_\theta$ 代替 $\delta_0$。若 $\eta\ne\pi$，则
$$
 \boxed{\qquad
          \lim_{L\to\infty}\frac{b_L(\theta)}{(\log L)^{1/3}}
                                       =\infty .
       \qquad}                                                    \tag{8}
$$
甚至在此区间内只取以下一次下降递推实际访问的尺度即可，若门槛事先给定为 $D_1(\log L)^{1/3}$。

选 $0<\nu,\sigma<1$ 使 $\theta(2+\nu)<\sigma\nu$。把 $m_0$ 增大至
$$
             (200m_0)^\nu B/m_0\le1/2
$$
并按上述选择 $D,\delta_\theta$。设有固定 $D_1>0$ 及无界的 $L$，使得在所列尺度上 $\pi(j_l>b)\le\delta_\theta$，其中 $b=D_1(\log L)^{1/3}$。改取
$$
           s_r=b^{-1}\min\{1,(r/L^\sigma)^\nu\}.
$$
对 $r<200m_0 L^\theta$，因 $j_r\le C r^2$，有 $s_r j_r=o(1)$ 一致。对更大的 $r\le L$，在 (6) 中用 $m=m_0$，则 $l=\lfloor r/(100m_0)\rfloor\ge L^\theta$ 且 $B s_r/m_0\le s_l/2$。和分位数起步的证明相同，由 $s_l b\le1$ 得 $\log M_r(s_r)\le D$。

最后对 $r=L$ 先使用 $m=\lceil B b\rceil$，所得 $l=\lfloor L/(100m)\rfloor\ge L^\sigma$，故 $s_l=1/b$。由 (6) 得 $\log M_L(1)=O(b^3)=O(\log L)$，违反 (7)。实际从这个 $l$ 开始只需递推 $r\mapsto\lfloor r/(100m_0)\rfloor$ 至首次落入起步范围，分位数只在取 (6) 右端期望时用到。

## 将预测阶数增加到对数的平方根

还可定量提高 (7)、(8)。若 $\eta\ne\pi$，则对固定 $s>0,\ 0<\theta<1/3$，充分大的尺度上有
$$
 \boxed{\quad
 d(R)\gtrsim_\eta (\log R)^{3/2},\quad
 \log M_l(s)\gtrsim_{\eta,s}(\log l)^{3/2},\quad
 b_L(\theta)\gtrsim_{\eta,\theta}\sqrt{\log L}.
 \quad}                                                        \tag{9}
$$
在 $b_L$ 上也有同一下界。所需新的一步是对[整层预测](../../../ising-to-o-n/work/xy-cft/entropy/tower.md#一层多取一阶矩)跟踪常数。沿用该文 $M=R/r$，内盒半径 $r$，$a_{j,i}$ 是给出第 $j$ 张整层后第 $i$ 处内盒相对全格的全变差，$B=M^{3/2-\alpha}$。对 $2\le m\le cR$ 的整数和 $M$ 充分大有
$$
       \left\|\|\mu_Y-\mu\|_{\rm TV}\right\|_m
                            \le e^{C m^2} M^{-\alpha}.             \tag{10}
$$
这里 $Y$ 表整个 $Q_R$ 以外的真角，$\mu_Y,\mu$ 是给出外部后及原来的内盒律。

具体说明原证明中哪些常数需计费。取该文的 $m+1$ 张整层，间距及各层至自身两道切口的距离均至少 $c_0 R/m$，$c$ 取充分小。该文 (2) 的 $K$ 可统一取成 $\exp(C m^2)$。每次比较最多涉及固定张数的面，各面至多拆成 $C m^2$ 个直径小于余量的片，使用 H 及曲率分片。两组互离删边因子的乘积均值上界也是同一次分片的代价。内盒群至最内层的自由参考切口有 $R$ 阶余量，所用平方和亚高斯界与 $m$ 无关。因此原文 (3) 可写
$$
        \sum_i a_{j,i}(z)^2\le C B^2\log(e K v_j(z))
$$
其中 $C$ 为绝对模型常数，$u_j,v_j$ 为向外、向内删边的两个似然比，均值各为一，$u_jv_j$ 的均值至多 $K$。故原文 (4) 在第 $b$ 步可取
$$
           a_{b,i}\le c_i v_b^{1/b},\qquad
            \sum_i c_i^2\le D_b B^2,\qquad
                 D_1\le C K^2\log(eK^2).
$$
确实首步 $c_i=K\int u_0 a_{0,i}\,dp_0$，用上一式和 Jensen 得初值。

在第 $b$ 步取 $h=b+1$，按 $2^l\le K v_b<2^{l+1}$ 分组。原文 (5) 对应组的上界为
$$
       C B^2 D_b^{1-2/h} K^{4/h}
                  (1+l)^{2/h}2^{-2l/(bh)} .
$$
这里 $K^{4/h}$ 来自该组的 $u_b$ 积分至多 $K^2 2^{-l}$。对全部 $l\ge0$ 将最后两因子相加至多 $C h^4$。转到下一层再用一次条件核上界，因而可取
$$
             D_h=C h^4 K^{6/h} D_{h-1}^{1-2/h}.
$$
取对数归纳给 $\log D_h\le C_1(\log(eK)+h\log(eh))$。末步 $v_m$ 均值为一，按原文用 $N\asymp M^3$ 个平移中心中的最小值，得到 (10)。此处只用原文的无群平均一行。

在 (7) 的固定事件上取 $m=\lfloor c_1\sqrt{\log R}\rfloor$，$c_1$ 充分小。(10) 及 Markov 使该坏事件在 $\pi$ 下概率至多 $\exp(-c_2(\log R)^{3/2})$，故二值熵及 (1) 给 (9) 前两式。最后若有 $b_L(\theta)=o(\sqrt{\log L})$ 的子列，用 (8) 证明中的 $b=b_L(\theta)$ 和同一个 $m_0$。末步 $\log M_L(1)=O(b^3)$ 给出矛盾。
