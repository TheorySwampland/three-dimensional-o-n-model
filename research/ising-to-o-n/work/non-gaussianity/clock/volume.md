# 任意停时选出的稀疏集合承担不了后段的自然时间

**研究推导，待复核。** 取[两个小偶极](dipole.md)的三维临界自由 XY，W 成立且没有纯接触子列。以下使用该文的 (1) 及普通上纪录，
$$
             X_r/X_R\le C_0(r/R)^{3/2}\qquad(1\le r\le R).
                                                                    \tag{1}
$$
特别存在[有整面预测差的同一列](../spectrum/rank.md)。记 $m_R=R^3 b_R$。此处 $R$ 可取二进；整数半径及固定比例的取整不改变估计。固定几何 $cR\le |a-t|\le C R$，从 $a$ 向 $t$ 取普通桥，按二点归一为概率。先在有限自由盒证明估计，再使盒穷竭，全部上界都取该上极限。实际时间记 $T_x$，包括重访及终点。

## 结论

允许在每次到达而未读这次时间及是否结束时停止，记为 $\tau$。可另用独立随机性。允许一直不停，此时以下后段和及所选集合均取空。停止时在 $a+Q_{\lfloor C'R\rfloor}$ 内选任意格点集 $B$，判定只能用已读资料。记 $\mathcal P$ 为停止前的步列含当前点，$T_x^+$ 为从本次到达起的实际时间。端点固定，可参与规则的选取。

有 $\gamma>0$ 及固定 $C_2<\infty$，一致于上述选择，使
$$
 \boxed{\begin{aligned}
   \mathbb E\left[\frac1{m_R}\sum_{x\in B} T_x^+\right]
           &\le C_2\big(\mathbb E|B|/R^3+R^{-1}\big)^\gamma ,\\
   \mathbb E\left[\frac1{m_R}\sum_{\substack{x\in a+Q_{\lfloor C'R\rfloor}\\
                              \operatorname{dist}(x,\mathcal P)\le r}} T_x^+\right]
           &\le C_2\big((1+r)/R\big)^\gamma \qquad(0\le r\le R).
 \end{aligned}}                                                      \tag{2}
$$
可把 $\gamma$ 取小到 $1/1000$。常数可依赖 (1) 及[荷比界 (1)](dipole.md#格点输入)的常数和固定几何。允许先抽一对这样的端点，按条件应用后再作 Jensen。

本页去掉了[环带停止体积界](../transport/volume.md)中的对数振幅，适用于任意停止。所用的额外条件是无纯接触时的荷比传递。关键在于对距前缀为 $dR$ 的点只须付 $q_{\lfloor c_1 d R\rfloor}/q_R\lesssim_\epsilon d^{-\epsilon}$，而且对**两枚**未来标记同时作换向；这允许用小体积压掉该损失。

## 近端、碰撞和步列的体积

令 $U_x=T_x/m_R$。由 (1) 及[荷比比较 (7)](../spectrum/transfer.md#普通二点与荷二的区间比较)，有 $g_r/g_R\lesssim(R/r)^{3/2}$ 和 $b_r/b_R\lesssim (R/r)^{7/4}$ 于 $1\le r\le R$。由[有限桥任意集合 (3)](../../large-charge/finitebridge.md)，对固定 $p\ge4$ 和边长 $l\le R$ 的格盒 $J$，
$$
                   \mathbb E\left(\sum_{x\in J}U_x\right)^p
                                      \lesssim_p(l/R)^{5p/4}.        \tag{3}
$$
该文带 $1/4$ 平滑指数的二荷权也满足同一尺度上界，且 $g_{\lfloor|a-t|/(Cp)\rfloor}\lesssim_p g_R\asymp G(a-t)$。大盒以有界个小盒覆盖，故全区域总和有所有固定阶一致矩。对边长 $l$ 的分格，取 $p=12$，各格的时间最大值在 $L^{12}$ 中至多 $C(l/R)$，因为格数至多 $C(R/l)^3$。同样适用于每格连同其邻格。

因此在二次矩中去掉相距小于 $l$ 的两枚标记，或任一标记距 $a,t$ 小于 $l$，总成本至多 $C l/R$。逐样本用上述最大值乘总时间，再作 Hölder。这些去掉的情形包括重合点。规则可以任意，先用全程时间上控即可。

另由[最大相关的小盒估计](../transport/box.md)，有
$$
     \mathbb E\#\{x\in a+Q_{\lfloor C'R\rfloor}:
                            \operatorname{dist}(x,\mathcal P)\le r\}
                                  \lesssim R^2(1+r).
                                                                    \tag{4}
$$
确实用整条桥的步列代替前缀。离较近端点距离 $j\ge8(r+1)$ 处，小盒命中概率至多 $C(r+1)g_{\lfloor j/2\rfloor}/(j g_R)$，每个 $j$ 有 $O(j^2)$ 个点。用 $g_{\lfloor j/2\rfloor}/g_R\lesssim(R/j)^{3/2}$ 求和，$j>R$ 的固定倍率段也成立。更近处的总体积直接足够。

## 有空隙时

取充分小的 $d\ge R^{-1/2}$，先要求 $B$ 满足
$$
         \operatorname{dist}(B,\mathcal P)\ge dR,\qquad
                            \mathbb E|B|\le C R^3d .
$$
不要求所有点都靠近 $\mathcal P$。丢弃 $|B|>R^3\sqrt d$ 的样本，对 (2) 左侧一阶矩的贡献由 Markov、Cauchy–Schwarz 和 (3) 至多 $C d^{1/4}$。余下规则中把过大集合换成空集。取
$$
       l=\lfloor R d^{1/40}\rfloor,\qquad
       s=\lfloor c_1 d R\rfloor,\qquad \epsilon=1/100 .
$$
$c_1>0$ 充分小。于充分小的 $d$、充分大的 $R$ 有 $C_0' s\le l\le |a-t|$ 且 $2C_1' s\le dR$，其中常数按[偶极 (3)](dipole.md#两点各有一小段未削弱)选。有限盒取足够大，未削弱小盒皆在其内。

给定前缀，后段按 $p$ 改图求和，活动点为 $u$。在 $x\ne y$ 作两个时间切口，得对其余位置满足相隔 $l$ 的项，
$$
 \mathbb E\sum_{x,y\in B}' T_x^+ T_y^+
  \le \frac C{G(a-t)}
      \int\sum_{x,y\in B}' C(2x-2y+t-u)\,d\nu_a .                    \tag{5}
$$
右端分母在有限图先用有限图值。这里的 $C(P),\nu_a$ 同[偶极的最后一节](dipole.md#对同一停时的总量)，不带自变量的 $C$ 表示常数。具体地，[带符号切口](../branch/cumulant.md#带符号的格点恒等式)中仅保留一条链且两切口都落在其上，按经过次序给相反的二荷，舍掉余下非负项。另一种经过顺序交换 $x,y$ 即可。各点 $p_x^2,p_y^2$ 已计入绝对时间。该式只用格点计数，不用连通核极限。

取 $N\asymp R^3,\ n\le R^3\sqrt d$ 于[偶极求和 (8)](dipole.md#对同一停时的总量)，得 (5) 除以 $m_R^2$ 后至多
$$
 \begin{aligned}
    C(q_s/q_R)^2(g_l/g_R)^3\left(\sqrt d+(s/l)^2\right)
      &\lesssim d^{-2\epsilon-9/80}\left(\sqrt d+d^{78/40}\right)
       \lesssim d^{1/4}.
 \end{aligned}
$$
加上近端、碰撞的 $C d^{1/40}$，再取平方根。因此满足上述空隙与平均体积条件时
$$
                      \mathbb E\sum_{x\in B} T_x^+/m_R
                              \lesssim d^{1/80}.                    \tag{6}
$$
注意该步在 (5) 中只把**改图的有源矩**转到原图。先对后段自身的二点作下界可能产生额外振幅。

## 最窄的一层

记 $d_0\asymp R^{-1/2}$，取不小于 $R^{-1/2}$ 的最小二进倍率。先控制 $\operatorname{dist}(x,\mathcal P)\le d_0R$ 的全部点。由 (4) 可与上段一样先丢弃集合体积大于 $R^3\sqrt{d_0}$ 的样本，贡献 $O(d_0^{1/4})$。若停点位于 $a+Q_{R^2}$ 外，整条桥先离开此盒的概率由[六面估计](../mirror/window.md#穿过窗口与绕开窗口)及滑动红外至多 $C/R$，同样可丢弃。

对停点在此大盒内的规则，有
$$
                        \int d\nu_a\lesssim R^6 .
$$
直接在[换终点 (7)](dipole.md#对同一停时的总量)取 $i=u$ 只读到 $F_{uu}=p_u^2$，它可能很小。对到达步上的停止，把已读步列最后一条入边 $z\to u$ 切掉，余下前段直接止于 $z$，最后一次在 $z$ 的时间已经读完。去掉所有触发规则及未停止限制，代价至多 $(\beta_\chi/2)G(a-z)$，由[绝对时间密度](../competition/stop.md#连续时间与改换终点)，配分比相同。对每一个可能长度都计入 $a\to z$ 的总质量，不多付长度。零步停下单独付一。对至多 $O(R^6)$ 个点和有界条入边相加即得。此论证允许重访。

给定前缀，对后段在指定集合中用[任意削弱图的集合矩 (3)](../../large-charge/finitebridge.md)，计步数已上控原份额。用 $g\le1$，不要求 $u,t$ 有距离，且 $G(a-t)\gtrsim R^{-2}$，所以对 $p=200$，
$$
  \mathbb E\left[\left(\sum_{x\in B}T_x^+/m_R\right)^p\right]
                   \lesssim_p R^8\left(d_0^{5/24}\right)^p .
$$
这里 $B$ 已在过大或停点过远时置空。幂 $5/24$ 来自体积比例 $\sqrt{d_0}$ 的 $5/12$ 次方。取 $p$ 次根后一阶矩小于 $C R^{-1/20}$。故最窄层含例外在内的代价为 $O(R^{-1/20})$。

## 求和

对 $d_0 R$ 以外的点，按距前缀的距离分成 $[dR,2dR)$ 的二进层。(4) 给各层所需的平均体积上界。对 $r/R\ge d_0$，把 (6) 几何求和到 $d\le r/R$ 即得 (2) 第二行，$r/R<d_0$ 用最窄层；固定大比例只须全程矩界。所得幂可取 $1/80$。

最后令 $d=\max\{d_0,\mathbb E|B|/R^3\}$，需要时用盒极限上界略加大。距前缀 $dR$ 内用第二行，余下用 (6)。这给出第一行，可取 $1/160$。特别是在这些上纪录上，[迟返检验 (2)](return.md#快离必使定标时间读到原格点上的迟返)成立，[起点快离](exit.md)所需的自适应小体积也已受控。此结论控制的是在过去稀疏集上的后续时间，仍需另行处理不再回该处的内部快穿。
