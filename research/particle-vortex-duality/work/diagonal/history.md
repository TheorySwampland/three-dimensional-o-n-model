# 在有符号展开中读取中间步的涨落

**研究推导，待复核。** 这是[短距 Maxwell 归一化](maxwell.md)的有限格点部分。选参数时保留 [GG 的共同构造](tilt.md#一次缩小气体的参数)所用的中间结论。此处先按源码高度 $h$，最粗为 $0$，最细为 $N$。取
$$
 V_i=(M5^i)^3,\quad a_i=\delta_0 5^{-i},\quad
 g_i=e^{-\ell}5^{-i/2},\quad l_i=-\log g_i,\quad
 p_i=l_i^8,\quad r_i=\mathrm{rh}(i) .
$$
$V_i$ 为该高度的格点数。$r_i$ 在 $K l_i$ 与 $2K l_i$ 之间（$i\ge1$）。$K$ 是固定的大常数。注意本页 $g_i$ 随高度增大而减小，与[由细到粗编号](window.md#结论)不同。

## 所需结论

令 $i=h+1\le N$。给定最细圆周键表，按 GG 的[圆周平均](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAv.lean#L110-L128)逐步得到高度 $i$ 的键表 $U_i$。对任意有界 Borel 规范不变函数 $B(U_i)$ 有

$$
  \mathbb E_{\rm fine} B(U_i)
              =Z^{-1}\sum_\sigma\int w_\sigma(dp)
                              \mathbb E_{\sigma,p} B(U_i).          \tag{1}
$$

$\sigma$ 是无标记分离族，$p$ 表示末端数据和全部保留变量，$w_\sigma$ 是实际末层有符号测度，$Z=\sum_\sigma\int w_\sigma>0$。对给定 $\sigma,p$，期望用从最粗到最细依次生成的正条件概率。$H_h=\mathrm{HO}(\sigma,h)$ 为这一步在高度 $i$ 的保留站点集，$H_h^+$ 是它的 $5r_i$ 邻域。则
$$
 \boxed{\qquad
 Z^{-1}\sum_\sigma e^{c l_i |H_h^+|}\int |w_\sigma|(dp)
                                     \le e^{C V_0} .\qquad}         \tag{2}
$$
这里及下文的 $c,C$ 为与 $M,N,h$ 无关的正数。

在给定较粗各步后，添独立的虚设标签使每个位置的标签数和无保留时相同，令 $\eta$ 是 GG 中移心后的全体实标签。该步的条件概率有形如
$$
 \mathbf1_{\mathcal W}(\eta)
       \exp(-\tfrac12\eta^\mathsf T H\eta-R(\eta))\,d\eta
$$
的未归一密度。$\mathcal W$ 含立方体 $\|\eta\|_\infty\le K^2p_i/2$ 且包含于 $\|\eta\|_\infty\le9K^2p_i/8$ 的立方体中。$H$ 是相应的 $\mathrm{fmK}$，实对称且
$$
       c I\le H\le C I,\qquad |H_{uv}|\le C e^{-c\,d(u,v)},\qquad
           \sup_{\mathcal W}|R|\le C g_i^{1/4}V_i                   \tag{3}
$$
对所有充分大 $i$ 成立。$d(u,v)$ 用高度 $i$ 上两标签站点的格步距离。用 $G_H$ 表示中心高斯 $\mathcal N(0,H^{-1})$，则对任一非负函数 $T$ 有
$$
        \mathbb E_{\rm step} T(\eta)
              \le \exp(C g_i^{1/4} V_i)\,\mathbb E_{G_H} T .          \tag{4}
$$
(2) 与 (4) 的体积不同，这是以下应用的关键。另外，对从末层生成的每一个窗口内构形，都有[下节的局部尺度界](#全部窗口内的小参考场)。不把 (1) 解释成对各历史的正概率混合。

## 保留一步读数

与[末层粗面比较](../gauge/coarse.md#末层的输入)相同，取原两枚预留标记的观测均为一，使用无标记族。$w_\sigma$ 就是该文的分量密度乘积分测度。[末层插入等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNTs.lean#L99-L112)只直接给了 $i=0$ 的读数。以下核实如何在它的证明中保留 $i>0$ 的读数。

* 从最细模型先乘 $B$ 的逐层拉回，仍是有界可测规范不变因子。可用[第一步的一般积分公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperFirst.lean#L32-L40)，再按[无标记局部插入](local.md#把标量与键放入被保留的区域)所用的结构求和步骤。全局可测函数在该步也允许，原有限体积就是所需的有界域。每步的 $\mathrm{fib}$ 坐标使上一层的圆周键平均严格等于下一层键表，见[原恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAvProof.lean#L537-L548)。规范变换不影响 $B$。
* 在[保持原始活动变量的结构积分](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L166-L199)中，$B$ 只在高度 $i$ 的实际构形取值。这是按同一个变量换元的逐项乘法。拆分保留变量、面整数重编号、轴规范化和最粗幺正规范都不改变 $B$ 的值。位于更细层的活动积分完全不受影响。位于较粗层的积分暂时不消去，保留 $B$ 在被积函数内。所有这些步骤可先对各历史取绝对值验证可积，活动权非负，原分量绝对值积分有限。
* 固定历史和保留数据后，见[活动积分的递推式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L150)。每步的条件密度是这一步的窗口乘核，再乘所有更细步的活动积分，以它们的积分归一。[逐层积分恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L205-L220)给后一活动积分的正性和指数表达。在 $\mathrm{cn}$ 的实标签中减去平移 $\mathrm{shf}$，再添保留站点上独立的截窗标准高斯，得[准确的单步权 $\mathrm{wgS}$](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L104-L122)。这一步只用原式的条件分解，没有近似。正则性及沿步传递的条件见下节。无插入时各条件概率积分为一，剩余密度按[原有活动积分到末层密度的换算](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperHeldUse.lean#L29-L137)恰是 $w_\sigma$，给出 (1)。

这里使用的[逐层归纳](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegSum.lean)和[起始数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStartFProof.lean#L1140)，以及下文的逐步数值条件，均可在[原选数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L39-L106)中同时保留。具体由 [RPre 的量词](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L87-L94)先固定小场解和基准二次型，再分别对需要的速率上端、$K$ 下端、$c_R$ 上端及最后的小量上端取有限交。要保留的条件是 $\mathrm{RegInd}$、$\mathrm{StartF}$、[移心与二次型](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L130-L151)、[余项所用的假设](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L2700-L2707)和[塔的数值条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L3797-L3831)。在各自的共同选择中额外保留 $K\ge\max(100,300/\gamma)$。下文只用这样取得的深 Higgs 窗口。不会随中间高度再选一份反项。

## 全部窗口内的小参考场

最粗构形在 $w_\sigma$ 非零处满足[起始的可容许性与小参考场条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperExpG.lean#L141-L147)。沿原来只取零涨落的[中心塔](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L97-L100)，有 $\mathrm{Adm}$ 和 $\mathrm{RefU}$。这里需扩展至所有实际窗口。令
$$
      u_i=K^6(a_i+r_i\sqrt{g_i}\,p_i),\qquad
      \omega_i=K^6 r_i g_i p_i .
$$
若以站点 $q$ 为中心、半径 $r_i$ 的球不遇到深层站点 $\mathrm{dpS}$，则
$$
                g_i |z(q)|\le K u_i,\qquad
          |\operatorname{Arg}U(p)|\le \omega_i                    \tag{5}
$$
对所有从 $q$ 出发的面 $p$ 成立。$U(p)$ 是有向环量。所取深层站点均包含在上一步保留站点集 $H_h$ 内，见[深层定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L130-L145)及[逐步保留集](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L30-L43)。

核实原[塔的单步证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L3711-L3794)中的改动。仅读带一个值的参数系统，无开关。把 $\mathrm{lab}=0$ 换为该步任一实际 $\eta$。其绝对值至多 $9K^2p_i/8$，因为移心量至多 $K^2 p_i/8$。原来用于零标签的 $\mathrm{DBd}$ 取同一个上界 $c_R/(40C_m)$ 即可，实标量标签的两个坐标及自由键提升的倍数各至多六，只需 $6g_i(9K^2p_i/8)\le c_R/(40C_m)$。这在固定参数后由 $g_i=e^{-\ell}5^{-i/2}$ 统一满足，必要时一次增大 $\ell$ 下端。

[活动区的参考解引理](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L2349-L2359)允许这一范围的标签，且它最后的逐点差界只使用 $3K^2p_i$ 的窗口上界。故[塔的数值递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L3481-L3484)完全不变。完全位于保留集中的球仍用[保留区参考解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L2561)，构形由保留数据给出。用于固定参数的规范函数仍可取一，$\mathrm{OKw}$ 的传递只用[保留内部与活动标签无关](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L2003)。这就对全部实际标签给 $\mathrm{Adm}$ 和 $\mathrm{RefU}$ 的逐步归纳。最后用[塔的读数估计](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L3640-L3643)即得 (5)。该论证没有从中心塔的结论直接推断带涨落的塔。

## 高度增大时的单步误差

二次型上下界和指数衰减由[FormFl](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperShfProof.lean#L4986)。要取 (3) 中趋零的误差，需要用到 GG 顶点估计的证明，单用固定小量的最终声明不够。

在[该步的 Sml 条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L1745-L1762)取 $\lambda=g_i^{1/4}$。验证如下。$P=9K^2p_i/8$，$\mathrm{cl0}=c_R/(C_{2,k}g_i)$，所以 $\mathrm{s1}$ 至 $\mathrm{s4}$ 只需 $C g_i P\le\lambda$ 及固定的小量。$\mathrm{s5}$ 只需 $C g_i P^3\le\lambda^3$，$\mathrm{s6}$ 只需 $C g_i P^3+C P e^{-\gamma r_i/6}\le\lambda$，对所有大 $i$ 都成立。$\mathrm{s7}$ 由 $K\gamma\ge300$，$\mathrm{s8}$ 的和按[原几何级数界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L2666-L2699)至多 $12K g_i$。其余[数值条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTayRProof.lean#L803-L814)不涉及 $\lambda$。

逐站用[混合差分界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L2441-L2445)。在每个原点 $q$，对非空站点集 $U$ 的混合差分绝对值至多
$$
       10\lambda^{|U|} e^{-(69\gamma/100)\mathrm{net}(q,U)}
                P^{-1}\sum_{u\text{ 属于 }U}|\eta_u|
       \ \le\ 50|U|\lambda^{|U|} e^{-(69\gamma/100)\mathrm{net}(q,U)} .
$$
每个 $U$ 的网络绕行一周，按首次到达的顺序列出诸点，和[一步压力中的计数](window.md#变动窗口的实参数代价)相同，大小 $m$ 的集合的网络权总和至多 $C^m$。在零标签以上展开全部混合差分，按 $U$ 求和为 $O(\lambda)$。按[各原点余项之和的等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L733-L747)，总和恰为移心指数去掉二次部分后的 $R$，零标签处为零。这给出 (3)，没有改变全层归纳所用的固定小量。

取 $G_H$，由指数矩阵元界与正谱下端，$H^{-1/2}$ 的行绝对和有统一界，见[高斯行和论证](window.md#变动窗口的实参数代价)。故 $\mathcal W$ 的概率至少为 $\exp(-C V_i e^{-c p_i^2})$。在归一的分子分母各用一次 (3)，得 (4)。

## 保留区与有符号权重的总量

按[粗面比较](../gauge/coarse.md#末层的输入)中的同一个参考高斯 $Z_0$，逐项取模。指数中除二次型和各单分量项外的余项绝对值至多 $C V_0$。去掉外部窗口后，在全部未钉零的末层标签上高斯求积，给
$$
  \int |w_\sigma|
      \le Z_0 e^{C V_0}
         \operatorname{pinMass}_{1}
             \left(\prod_{c\in\sigma} E.\mathrm{fc}_c\right).
$$
此处的 $c$ 是分量，$\mathrm{fc}$ 已对该分量的保留变量取绝对值积分。由[分母下界](../gauge/coarse.md#分母)，$Z\ge Z_0 e^{-C V_0}$。

还可在右边保留一份 $\exp(-\mathrm{costF})$。具体地，[未计形状前的上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L120-L139)对无标记族给 $\exp(-\mathrm{gain}+C_t^{12}\mathrm{costF})$，其中 $\mathrm{gain}$ 是违反和失败所付的非负项。将这个上界乘 $\exp(\mathrm{costF})$ 后，在[价格证明](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriceProof.lean#L96-L126)中直接以 $C_t'=2C_t$ 支付即可。该证明的形状求和只要求 $K,\delta_0$ 已定、$C_t'\ge2$ 及 $\ell$ 充分大。使用的钉零参数正好为一。这给非负价格 $p_c$，每个末层单位点的支撑价格之和有界，且
$$
     \exp(\mathrm{costF}(\sigma))\int |w_\sigma|
                  \le Z_0 e^{C V_0}\prod_{c\in\sigma}p_c .
$$
放宽至所有子集求和，价格乘积和至多 $\exp(C V_0)$。由[成本定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L75-L80)，$\mathrm{costF}(\sigma)\ge l_i |H_h|$。

最后，$|H_h^+|\le C |H_h|$。由[保留集等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThreeProof.lean#L566-L589)，$H_h$ 是若干原始铺分胞的两层或十一层扩大之并。[铺分的距离条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L21-L29)保证每个这样的原始胞中任选一点，其 $r_i$ 球都包含在 $H_h$ 中，而该胞贡献的站点全在这一点的 $C r_i$ 球内。取这些中心的一组极大不相交 $r_i$ 球，再把半径增大固定倍数即可盖住 $H_h^+$。周期最大范数球的体积比一致有界。这就证明了 (2)。
