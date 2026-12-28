# 在取名单以前给内切口的恢复密度截幅

**原格推导，待复核。** 在 [W 反例窗口](../activation/velocity.md#先选反例列) 内，采用 [Z78 单孔试验](../sixshell/cavity.md#单个带孔试验) 及 [C101 四种图](screening.md#四种图)。这里的截幅在整张原角壁上完成，不增加任何需预先指定的检测字母。其例外只须在全格中支付。

## 两种高度的上盖

将内切口 $I$ 取在 $Q_t(y)$ 的穿界键。记 $r=2t$，$R=us/64$，$H=R/r$，整格取整使
$$
                  H\asymp L^B,\qquad B>0.
$$
外盒 $Q_T(x)$ 和 $F$ 同 C101。若存在实际支撑，$us\le T$，故 $Q_{4R}(y)$ 在外切口内。让 $S_r$ 是以 $y$ 为心的原格真壁。定义
$$
        Y=E_P[b_I\mid S_r],\qquad b_I=\frac{dp}{dP},
                       \qquad A_K=\{Y\le K\}.
$$
这里只给一张壁，不在 $Y$ 内再读 $F$。对任意固定 $D>0$ 及任意 $\alpha<3$、$\alpha>0$，有
$$
 \boxed{\quad
     P(A_{d^{-D}}^c)\le d^D,\qquad
     Q(F\mathbf1_{A_{d^{-D}}})\le C_{\alpha,D} H^{-\alpha}
                                   +C_{\alpha,D} e^{-c L^\nu}.
      \quad}                                                       \tag{1}
$$
$\nu>0$ 可取成 [无孔反向估计](../entropy/iterate.md) 的指数，必要时略减。若 $0<\epsilon<\gamma=\rho/2$，则任给 $M>0$，
$$
 \boxed{\quad
     P(A_{d^{-\gamma+\epsilon}}^c)\le d^{\gamma-\epsilon},\qquad
     Q(F\mathbf1_{A_{d^{-\gamma+\epsilon}}})\le C_{\epsilon,M} L^{-M}.
      \quad}                                                       \tag{2}
$$
(1) 的第一式可取任意高幂。(2) 的第二式则是任意负对数幂。两者在同一张真壁上使用不同截幅。

给定 $S_r$ 后，$I$ 一侧的条件律在 $\pi$ 和 $P$ 中相同。若 $Z=Y\mathbf1_{A_K}$，则有
$$
      Q(F\mathbf1_{A_K})=\frac{\pi(FZ)}{\chi},\qquad
          \chi=P(b_I b_O)\ge1,\qquad
          PZ\le1,\qquad m_r(Z)\le C .                              \tag{3}
$$
末项由 $Y$ 的四倍自由盒一阶恰为两道切口的 [配分交比](../smoothing/pair.md#反向比较的方向)，一刀切 $I$，一刀切 $Q_{4r}(y)$ 的穿界键。$PY=1$ 给出两项全格例外。

若 $Z\le d^{-D}$，对 $d^D Z$ 用 [内侧分解 (1)](../equator/remainder.md#内侧的分解)，误差先取到 $d^{2D+M}$。给定 $S_R$ 后，$\pi$ 与 $P$ 的内部核相同，故在两图上
$$
       E[Z\mid S_R]=Z_b+Z_e,\qquad
        \|Z_b\|_\infty\le C L,\qquad
        m_R(Z_e)\le C H^{-\alpha}+d^M .
$$
访问至右端的对数余量除以 $L$ 趋于无穷，允许任意固定 $D$。若 $Z\le d^{-\gamma+\epsilon}$，对 $d^{\gamma-\epsilon}Z$ 用 [任意幂有界分解 (5)](../extended/dim.md#一个或两个局部事件)，在高度项取严格余量。例如令该处 $h_0=d^{\gamma-\epsilon/2}$，先选 $A B>M+1$，得
$$
       \|Z_b\|_\infty\le C,\qquad
             m_R(Z_e)\le C(H^{-A}+d^{\epsilon/2}).
$$
该处距离条件用 [驻定参照的高度版本](../extended/wind.md)，或直接将一步估计换成 [E229 所用两向模板 (5)](../extended/both.md#同一批磁模板和两种范数) 第一行，由反例窗口可取所需 $h_0$。在两种情形都用
$$
       \pi(FZ)\le \|Z_b\|_\infty\pi(F)+C m_R(Z_e).
$$
因为 $F$ 在 $S_R$ 外，末项直接舍去 $F$ 并在 $\pi$ 切出 $Q_{4R}(y)$。无孔反向估计给 $\pi(F)$ 的上盖。这证明 (1)、(2)。

## 同时使用的费用

对 Z78 的每份预先列好的名单，作该处的取层、平移、选孔及选互离域。对每个有孔域的 $S_{2t}$ 加入高截幅条件 $A_{d^{-D}}$。它在本域内，与自己的孔壁有 $\asymp t$ 的间隙，与自己的外界、子域及其它层的切口也各有相应正比例间隙。于是 [Z78 同时取出](../sixshell/cavity.md#同时取出并求和) 的逐值支配能连同这些条件一起用。若想在全格留下 $e^{-M_0L}$ 的例外，对至多 $e^{C_{M_0}L}$ 份名单和每份 $O(L)$ 个孔，用 (1) 的第一式取 $D>C_{M_0}+M_0+2$ 即可。因而在名单上实际可用的版本为
$$
  \boxed{\quad
     P(\text{全命中})
       \le C e^{-M_0L}
        +\sum_{\text{名单 }j} C^{n_j} L^{-B\alpha n_j},
                     \qquad 0<\alpha<3 .
         \quad}                                                     \tag{4}
$$
$n_j$ 是抽出的互离域数，未挖孔处按无孔上界，随 $L$ 增大可给任意负幂。没有声称在整个 $Q$ 下大于 $d^{-D}$ 的尾也这样小。

还能同时要求，大部分选中域都必须有孔，且 $Y>d^{-\gamma+\epsilon}$。任给 $\delta>0$，对每份名单若至少 $\delta n_j$ 个域无孔或有孔而 $Y\le d^{-\gamma+\epsilon}$，先列出这些域。在这些位置用 (2) 第二式或无孔上盖，其余域费用各取一。因 $n_j\ge c_B L/\log L$，取 $M$ 充分大，全部名单及子集的总费用仍小于 $e^{-M_0L}$。这里 $\epsilon$ 可任意小，另一端仍有 $d^{-D}$ 的界。故每层命中的反例必须在所选的大多数域中同时给出
$$
                d^{-\gamma+\epsilon}<Y\le d^{-D}.                  \tag{5}
$$
按 (4) 只看一段无分叉的长链，若相邻尺度的比值是 $L^{B+C}$，中心按三维体积有 $O(L^{3(B+C)})$ 个位置，一节的 $L^{-B\alpha}$ 还不能给出严格收缩。这里已将任意高度的低底荷从有用的衰减幂中去掉，仍允许有限高度的三次正底。
