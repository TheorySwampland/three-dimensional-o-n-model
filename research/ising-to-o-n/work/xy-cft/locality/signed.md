# 任意有号高方差方向都有足量的独立小簇

**条件定理，研究推导待复核。** 沿用[低频方向](frequency.md)的三维临界自由 XY 全格态、标准柱曲率有界及单面或双层信号。写
$$
       0<\alpha=1-2\epsilon<1,\qquad b=2-\alpha=1+2\epsilon .
$$
本页处理任意有号、任意振荡的面系数。局部簇未必在这些系数上同号。先用**小直径簇的平均谱**与一个低频方向配对，再用[各盒独立反号的比较](sign.md)使足够多的小簇在实际样本中出现。

## 结论

$U=\sum_x a_x Z_x$，$V=E U^2$，其中 $a$ 实数、非零且支在边长 $O(L)$ 的格片。以第一色作 Edwards–Sokal 开边。簇 $C$ 的系数为
$$
        a_C=\sum_x a_x\big(
              u |s_{(x,0)}^1|\mathbf1_{(x,0)\in C}
             +v |s_{(x,1)}^1|\mathbf1_{(x,1)\in C}\big).
$$
固定任意小的 $\eta>0$ 和任意 $\delta>0$。取满足
$$
        L^\delta\le M\le c_0
           \left(\frac{V}{\|a\|_2^2\log(2L)}\right)^{1/\alpha}        \tag{1}
$$
的实数，$c_0$ 充分小。则有 $c,\kappa>0$，除去概率至多 $C e^{-c M^\kappa}$ 的事件，
$$
 \boxed{\qquad
      \sum_{\substack{C:\ \operatorname{diam} C\le C_0 L/M\\
                         a_C^2\le V M^{-b+2\eta}}}
                  a_C^2\ge V M^{-\alpha-2\eta} .
       \qquad}                                                       \tag{2}
$$
常数可依赖 $\eta,\delta$，不依赖系数表。若 (1) 非空而 $L$ 大，必有 $V\gg\|a\|_2^2$。特别可取 $M=V/\|a\|_2^2$，只要这个比值至少为 $L^\delta$ 且 $L$ 足够大。$b>\alpha$，故门槛平方比下界小一个正幂。

所有这些簇的符号可同时独立保留。具体地先读两色振幅与两色开闭边，再给定其他簇的符号。全部直径不超过 $C_0 L/M$ 且碰到支撑的有限簇都留在支撑的小邻域内，它们各自的符号独立公平，逐簇交换符号即可验证。允许在资料中给出相距 $c_1 L$ 的全部实际自旋。所列失败概率是原联合律中的概率，未要求任意指定外角下的一致下界。对两个分量的实线性组合，取各自方差较大的一色即可，其方差至少为总方差一半，适当缩小 (1) 的常数并在 (2) 中保留固定因子。

## 小直径簇的平均谱

用最大范数取直径。给定 $r\ge1$，定义平面卷积核 $H_r$，
$$
      \langle a,H_r a'\rangle
              =E\sum_{C:\operatorname{diam} C\le r} a_C a'_C .
$$
它移位不变、半正定、逐项非负，支在距离 $r$ 以内。且
$$
       c B_r\le\sum_y H_r(0,y)\le C B_r,\qquad
       \widehat H_r(p)\ge c B_r\quad (|p|\le\rho/r) .                \tag{3}
$$
这里 $B_r$ 为[面内权重](frequency.md#面内权重)，$\rho>0$ 是充分小的常数。上界可用半径 $2r$ 平面方块的指标作两槽，左侧真实簇和不超过面磁量的二阶矩，因为只保留部分独立符号。每个核值在方块内至少出现 $c r^2$ 次。下界只用 $u,v$ 中较大的一层，在该层半径 $l=\lfloor c_2r\rfloor$ 的方块上用[内簇磁量 (2)](../screen/cluster.md#内部簇)。取 $c_2$ 足够小使该文成功簇的直径至多 $r$。有固定正概率，簇平方和至少为 $c l^2 B_l$，$B_l$ 与 $B_r$ 可比。小 $r$ 只用孤立点，其邻边全关闭有固定正概率。最后一项由核支撑及实部直接得到。

取[低频选择 (3)](frequency.md#选择一个尺度)给出的 $h$，记 $a'=\Pi_h a$，$r=\lfloor h/M\rfloor\ge1$，这里用 (1) 保证 $h/M\ge2$。令
$$
             S=B_r\|a'\|_2^2,\qquad
             c V M^{-\alpha}/\log(2L)\le S\le C V .                 \tag{4}
$$
两侧分别用尺度比和面内谱密度。由于 $a'$ 是正交频率投影，(3) 给出
$$
                 E\sum_{C:\operatorname{diam} C\le r} a_C a'_C
                           =\langle a',H_r a'\rangle\ge c S .         \tag{5}
$$
尽管 $a'$ 不要求紧支，在左侧只有接触 $a$ 的有限多个小簇有贡献。低频投影和紧支核可先在 $\ell^2$ 中计算。

## 分给小方块

以边长 $r$ 的平面方块编号 $j\in\mathbb Z^2$。把触到 $a$ 且直径至多 $r$ 的每个簇按其所触两层中支撑位置的字典序最小者分给一块，记
$$
       A_j=\sum_{C\to j}a_C^2,\qquad
       B_j'=\sum_{C\to j}(a'_C)^2,\qquad
       R_j=\sum_{C\to j} a_C a'_C .
$$
这些读数只用以该块为中心、半径 $O(r)$ 的立方盒中的真实自旋和内部开闭边。沿开边探索至超过直径门槛即可舍去过大的簇，不必知道远处的分划。三项均在本盒全体自旋同时反号下不变。

取[局部化窗](frequency.md#平滑局部化) $\psi_j$，使它在该方块的 $2r$ 邻域等于一，置
$$
    L_j=V(\psi_j a),\qquad W_j=B_r\|\psi_j a'\|_2^2,\qquad
                          d_j=\sqrt{L_j W_j}.
$$
有
$$
      \sum L_j\le C V,\quad \sum W_j\le C S,\quad
      \max W_j\le C S/M^2,\quad \sum d_j\le C\sqrt{VS}.              \tag{6}
$$
第三式用低频支撑得 $\|a'\|_\infty\le C h^{-1}\|a'\|_2$。上面及以下的和可限于 $a$ 所在大方块的至多 $C L^2$ 个编号。

对任意固定 $p\ge1$，
$$
     \|A_j\|_p\le C_p\log^{C_p}(2L)L_j,\qquad
     \|B_j'\|_p\le C_p W_j,\qquad
     \|R_j\|_p\le C_p\log^{C_p}(2L)d_j .                            \tag{7}
$$
给定开边和振幅并保留这些簇的符号，$A_j$ 不超过 $\sum(\psi_j a)_x Z_x$ 的条件二阶矩。用 Jensen 和[有符号高矩](../screen/khintchine.md#单层带符号测试的高矩与真实二点单位)的全格单面证明即得，双层只须各层分别估计并用[面内密度 (2)](frequency.md#面内权重)比较方差。对 $B'_j$ 直接用取绝对系数后的 Wick 和半径 $O(r)$ 的行和界。最后用 $|R_j|\le\sqrt{A_j B_j'}$。

## 截断

可将 $\eta$ 减小，固定
$$
            \frac{\alpha}{2 b}<\theta<\frac b2,\qquad
     \theta b>\alpha/2+3\eta,\qquad 2\theta<b-3\eta .              \tag{8}
$$
可选是因为 $\alpha<1<b$。先略去 $L_j> V M^{-b+\eta}$ 的块。其数目至多 $C M^{b-\eta}$，故由 (6)、(7)，它们对 (5) 的绝对贡献至多
$$
           C\log^C(2L)\sqrt{VS}\,M^{-\alpha/2-\eta/2}=o(S).
$$
对余下 $d_j>0$ 的块令
$$
          Y_j=(R_j)_+\mathbf1_{\{A_j\le M^\eta L_j,\
                                       B'_j\le M^\eta W_j\}},
       \qquad e_j=M^\eta d_j,\qquad m_j=E Y_j .
$$
则 $0\le Y_j\le e_j$。由 (7) 选足够高的固定阶，舍去的两种大值造成的绝对误差至多 $C_p \log^{C_p}(2L) M^{-\eta p}\sum d_j=o(S)$。因此 $\sum m_j\ge c S$。再略去
$$
                  m_j< M^{-\alpha/2-2\eta}e_j
                 \quad\text{或}\quad e_j\le S L^{-4}
$$
的块，仍有 $\sum m_j\ge c' S$。第一种总损失至多 $C M^{-\alpha/2-\eta}\sqrt{VS}=o(S)$，第二种直接用编号数。所有保留块满足
$$
                  e_j\le C M^{-1-b/2+3\eta/2}\sqrt{V S}.             \tag{9}
$$

## 同时留下足够多的簇

按 $e_j$ 的二进大小分组，再按 $j$ 的两坐标模 $\lceil C_3 M^\theta\rceil$ 分组，$C_3$ 足够大。由 (4)、(9) 及下截断，组数至多 $C M^{2\theta}\log(2L)$。在每个总均值
$$
                 m_*=\sum_{j\text{ 在该组}}m_j
                           \ge \frac{c_3 S}{M^{2\theta}\log(2L)}
$$
的组上单独估计，取 $c_3$ 充分小使这些组的总均值至少 $c_4 S$。写 $N$ 为组中块数，$e_*$ 为最大 $e_j$。由 (4)、(8)、(9)，
$$
        \frac{m_*}{e_*}\ge c N M^{-\alpha/2-2\eta},\qquad
        \frac{m_*}{e_*}\ge
          \frac{c M^{b-2\theta-3\eta/2}}{\log^{3/2}(2L)}
                       \ge M^{\kappa_1}                              \tag{10}
$$
对某个 $\kappa_1>0$ 及充分大的 $L$ 成立。

由[反号不变多盒比较 (3)](sign.md#许多小盒)，组内各项的联合律至多为独立自由盒律的乘积乘 $\exp(C N M^{-b\theta})$。单独用同一比较，独立律下各项的均值至少为 $m_j/2$。对 $e^{-Y_j/e_*}$ 在 $0\le Y_j/e_*\le1$ 用弦上界，得
$$
       \Pr\left\{\sum_{j\text{ 在该组}}Y_j<c_5 m_*\right\}
              \le \exp(C N M^{-b\theta}-c_6 m_*/e_*) .
$$
正因 (8) 的左端不等式，(10) 第一项可吸收联合律代价。第二项给出指数小量。对所有这些组并界，不需要组间独立，得除去至多 $C e^{-c M^\kappa}$ 的概率后 $\sum Y_j\ge c_7 S$。此处只需 $0<\kappa<\kappa_1$。

只保留 $Y_j>0$ 的这些方块，跨全部保留簇作 Cauchy，
$$
      c_7^2 S^2\le\left(\sum A_j\right)\left(\sum B'_j\right)
                            \le C M^\eta S\sum A_j .
$$
又每簇 $a_C^2\le A_j\le M^\eta L_j\le V M^{-b+2\eta}$。使用 (4) 及 $M\ge L^\delta$ 吸收常数和对数，得 (2)。

## 一维频率读法

在 (1) 的范围内取 $|t|=\sqrt{M/V}$。由 $b>1$，$\eta$ 取得足够小时，(2) 内每一簇满足 $|t a_C|\le1$。把其余一切已给资料记作 $\mathcal A$，用条件独立公平符号得
$$
          E\,|E[e^{it U}\mid\mathcal A]|
                    \le C e^{-c M^{\kappa'}} ,\qquad \kappa'>0 .
$$
事实上好事件上只用 $\prod|\cos(t a_C)|\le\exp(-c t^2\sum a_C^2)$，其指数至少为 $c M^{1-\alpha-2\eta}$。资料中可包含间隙正比例的全部实际外角。条件律可将更多簇符号也留下，或将部分已知资料忘掉。这是单频率方向的界，多个方向同时使用时还须在同一张表上安排所需的门槛。
