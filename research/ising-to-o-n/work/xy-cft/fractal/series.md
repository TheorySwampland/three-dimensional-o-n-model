# 多道带逐次撤去剂量与对数精度的屏蔽

**条件推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，假设 [W](../normalization.md) 和 [H](../../os/vector/twist.md)。改进[整壳磁屏蔽](near.md)的长度比。证明把各条过渡带都留在同一份计权路上，一次只撤一条带，不在每条带的出口按原格边数求和。

## 结论

沿用[整壳结论 (1)–(2)](near.md#结论)的 $R,r,N=R/r,P,Q,\chi_R,q,d$。其中的长度比条件可以改为
$$
          \boxed{\qquad N\ge(\log(2+R))^{A_0} \qquad}               \tag{1}
$$
$A_0$ 取充分大的固定常数。所有其余幂次结论均成立，常数可调整。特别存在固定 $B,c>0$，在 $Q_{b_R^*}\setminus Q_{2R}$ 上每点给同一精度 $u_R$ 的独立双色高斯磁报告 $\mathcal G$，可使
$$
  \boxed{\quad
   5R/2\le b_R^*\le3R,\qquad
   u_R\chi_R\le(\log(2+R))^B,\qquad
   I(P:Q\mid\mathcal G)\le C(\log(2+R))^{-c}.
     \quad}                                                        \tag{2}
$$
还未将磁化率单位的精度取成与格距无关。

## 小盒接触及两阶接线

由[中间正场的二次对数剂量 (2)](../arm/nearly.md)，或只用[单个对数的屏蔽长度](../arm/annular.md)，中间混合压强降至任意预定小常数所需的正场剂量至多为 $(\log(2+s))^C$。因而下列三处同时可用
$$
                         L(s)=C(\log(2+s))^C .
$$

* 在[小盒硬端替换 (1)](../smoothing/exchange.md#小盒替换)中，对一枚或两枚同号外腿用该剂量。缩盒时所有待处理半径都不超过初始半径，分支几何和仍可事先收敛，至多对两枚腿分别付一次剂量。
* [普通桥命中到时间 (2)](diagonal.md#命中与时间)因此可用 $\mathscr L(s)=L(s)$，只需改常数。仍保留任意外图的真实右端。
* [两阶接线及完整外部高矩 (1)、(4)](../channel/mesoscopic.md)中可用 $L(s)$，幂允许依赖预定阶数。确实上游一、二阶接线先各用一次小盒替换，两端反射后只用两次接线，位置求和时小盒半径固定。该文将整列矩同时估计时只用 $L$ 不减和两荷的跨倍率比较。故[在两尺度间检查损失 (5)](block.md#检查长度比的限制)的证明中，每个先给定的 $\eta'>0$ 都能用 (1) 达到 $L(s)\le N^{\eta'}$。截断误差中每个越界读数付的 $R$ 的固定幂同样能被 $\exp(-cN^{b^\prime/2})$ 吸收，只须 $A_0 b^\prime/2>1$。这说明[有旧报告时整盒稀释 (7)](block.md#从格盒开始的稀释)在 (1) 下仍成立。

还须处理普通桥上的各项误差，因为[平方对数下尾](mesh.md#一次穿越)本身不足以为 (1) 支付全部原格位置数。

## 每撤去一条带付固定折扣

取内外半径至多 $C R$、宽度至少 $cR N^{-\beta}$ 的中间立方壳 $A$，要求 $A$ 内保留全部格边及单位振幅。端点 $u,v$ 在两侧，$A$ 外可删弱。$\mu$ 是总质量为当前复二点的单份普通桥，$G_\infty$ 为全格复二点。固定充分小的 $\eta>0$，
$$
    \lambda=\eta/4,\qquad
          0<\beta,\gamma<\lambda/16,\qquad s=\lfloor R N^{-\lambda}\rfloor .
$$
先只要求 $N$ 足够大且 $\mathscr L(s)\le N^{\lambda/8}$。则对任意固定 $M$，
$$
 \begin{aligned}
  \mu\{T_A\le \Gamma_R N^{-\eta}\}
       &\le C_M N^{-M}G_\infty(u,v),\\
  \mu\{T_A\le \Gamma_R N^{-\eta}\}
       &\le C\exp(-c N^\theta)
                       \qquad \text{某个固定 }\theta>0 .             \tag{3}
 \end{aligned}
$$
第一行保留全格端距单位，第二行不付端距因子。两行同样上界 $\int\exp(-N^\eta T_A/\Gamma_R)d\mu$。

在 $A$ 中取 $k\asymp N^\gamma$ 道互不相交的带 $U_j$，每道宽 $\asymp R N^{-\beta-\gamma}$。置
$$
       t=N^{-\lambda/2}/\Gamma_s,\qquad
         F(S)=\int\exp\left(-t\sum_{i\in S}T_{U_i}\right)d\mu ,
                      \quad S\subseteq\{1,\ldots,k\}.
$$
固定 $j\in S$。用至多 $C N^{3\lambda}$ 座半径 $s$ 的格盒 $J$ 盖住 $U_j$ 的中三分之一，每座固定倍数的放大盒都在 $U_j$ 内且重数有界。每一路命中其中至少 $c N^{\lambda-\beta-\gamma}$ 盒。对每个 $J$ 用[保护后的命中估计 (3)](transit.md#在一道过渡区先取得任意负幂)，把其中整个给剂量区换成 $\bigcup_{i\in S}U_i$。该估计只须核心盒外的删圈不碰保留盒，故可保留其余所有带的衰减。给 $J$ 的大固定保护区记为 $J^*$，计当前带的指数因子只在 $J^*$ 漏掉。恢复该因子时，$T_{J^*}\le1/t$ 付常数，另一部分付
$$
              t^{p-1}\int T_{J^*}^p d\mu
          \le C_p\Gamma_s N^{-(p-1)\lambda/2}G_\infty(u,v)
$$
对任意固定整数 $p\ge2$ 成立，由[上占据 (1)](../amplitude/occupation.md#允许重访)。若放弃 $G_\infty$ 因子，可把 $C_p$ 明取为 $(Cp)^{Cp}$，见[变阶费用 (3)](../amplitude/relative.md#随阶数的费用)。

求和、除以每路的命中盒数，使用 $T_{U_j}e^{-tT_{U_j}}\le 1/t$，得到
$$
 \begin{aligned}
     F(S)&\le
        C\mathscr L(s) N^{-\lambda/2+\beta+\gamma}
                                 F(S\setminus\{j\})+E_p,\\
     E_p&\le C_p N^{4\lambda} N^{-(p-1)\lambda/2}G_\infty(u,v).
 \end{aligned}                                                      \tag{4}
$$
不支付切口和原格端点计数。前面系数至多 $1/2$。对第一行目标取足够大的固定 $p$，从全部带逐次删到空集，误差和至多 $2E_p$，最后还有 $2^{-k}G_\infty(u,v)$。对第二行目标改用变阶费用，取 $p=\lceil N^{c_0}\rceil$，$c_0>0$ 充分小，使 $C c_0<\lambda/8$，同样迭代得到伸缩指数。最后 $t\Gamma_R\le C N^{5\lambda/2}\le N^\eta$，由单调性和指数 Markov 得 (3)。特别此处不需要从任一首达点重新开始计量。

## 禁区与局部时间仍能支付原格位置数

取[三个时间事件 (3)](near.md#每道带内的三个时间事件)中的所有几何参数。以下 $\lambda_0$ 是该页分离长度 $s_0=\lfloor R N^{-\lambda_0}\rfloor$ 中的指数，区别于上节的 $\lambda$。第一个事件用本页 (3) 第二行，只须 (1) 中 $A_0$ 足够大。对后两项将该页的阶数 $\lceil\log N\rceil$ 换成 $p=\lceil N^{c_0}\rceil$，允许减小 $c_0$。三处高阶估计分别为
$$
 \begin{array}{ll}
 \text{半径 }2r\text{ 的盒}&
          (Cp)^{Cp}N^{-\eta p},\\
 \text{半径 }2s_0\text{ 的聚集}&
          (Cp)^{Cp}N^{-(\lambda_0\tau-2\eta+o(1))p},\\
 \text{禁区的分离步骤}&
          (Cp)^{Cp}N^{-(\sigma-\lambda_0D_2-2\eta+o(1))p}.
 \end{array}
$$
所列括号内三个幂都有固定正下界。第二项的 $100p^2$ 及第三项的 $p!$ 已吸入 $(Cp)^{Cp}$。分离步骤只用每个标记最近距离至少 $s_0$ 的[变阶割步](../amplitude/relative.md#随阶数的费用)，可以增加 $p$。预取 $c_0$ 足够小使各项不超过 $\exp(-c N^{c_0})$。按所有盒位置取并至多损 $C R^3$。真盒漏选还有 $\exp(-cN^{d-D_2-3\eta})$，两张分隔表至多付 $C R^4$。所有这些指数及 $c_0$ 固定后再取 $A_0$ 使其乘上述每个正指数都大于二，即能覆盖全部的原格计数，仍留比 $N$ 的任意负幂小的误差。

这就恢复了[选真盒再替换](near.md#选真盒后替换)所需的初始整表。在 (1) 下，该文后续步骤只用[已核算的真壁稀释](block.md#从格盒开始的稀释)、长度比上的普通正规变化和 $N$ 的正负幂。拆分高斯后只按 $O(N^d)$ 份窗作有界字母的熵比较。因而 (1) 足够。选 $r=\lfloor R/(\log(2+R))^{2A_0}\rfloor$ 即得 (2)。

## 保留全格端距单位的取盒界

另给一项无需吸收原格位置数的结论。两端分居所选带两侧且 $|u-v|\le C R$，先只要求 $\mathscr L(\lfloor R N^{-\eta/4}\rfloor)\le N^{\eta/32}$。保持[禁区和分离长度](near.md#每道带内的三个时间事件)的 $\sigma,\eta,\lambda_0$ 条件。按[小格和大块取盒](near.md#选真盒后替换)的原计划随机选真盒，记所选真盒的并为 $S$。则每个固定 $M$ 都有
$$
       E_{\rm 计划}\,\mu_{uv}\{\gamma\cap S=\varnothing\}
                              \le C_M N^{-M}G_\infty(u,v).           \tag{5}
$$

只需把 (3) 第一行用于穿越。禁区聚集及单个小格上占据用[保留全格端距的上占据](../amplitude/occupation.md#允许重访)，取充分大固定阶。只须在步长 $s_0$ 或 $r$ 的网格上查半径大固定倍数的盒，所付盒数至多 $C N^3$。分离禁区中的每组 $p$ 枚步骤，按[分离步骤](../amplitude/occupation.md#分离的步骤)的割步和[逐腿最近距离界](../row.md)，其质量至多
$$
              C_p g_{s_0} b_{s_0}^p
                 \le C_p N^{3\lambda_0} G_\infty(u,v)b_{s_0}^p ,
$$
其中 $g_{s_0}$ 是全格轴向普通二点。确实全部互距至少 $s_0$，两普通外腿各保留 $\sqrt{g_{s_0}}$，所有二荷腿各付 $b_{s_0}$。最后用端距上限及正规变化。于是只比上节的对应项多 $N^{3\lambda_0}$，先固定足够大的 $p$ 即可。剩余路径上的计划漏读概率已有伸缩指数。以上合成 (5)。如果只要一对相隔正距离的整窗，可直接对 (5) 按非负的终端权求和，不对全表点对数取并。
